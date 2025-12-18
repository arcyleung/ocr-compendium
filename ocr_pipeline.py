"""
Conference Slides OCR + VLM Pipeline
Processes high-res slides through OCR and GLM 4.6V for compendium generation
"""

# Summarize key trends etc from each slide

import os
import json
import base64
import yaml
from pathlib import Path
from typing import Dict, List
import aiohttp
import asyncio
from PIL import Image
from PIL.ExifTags import TAGS
import easyocr
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import queue
import threading

class SlidePipeline:
    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize pipeline with configuration from YAML file

        Args:
            config_path: Path to configuration YAML file
        """
        # Load configuration
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.vllm_endpoint = self.config['vllm_endpoint']
        self.vllm_api_key = self.config.get('vllm_api_key')
        self.output_dir = Path(self.config['output']['directory'])
        self.output_dir.mkdir(exist_ok=True)

        # Model configuration
        self.model_config = self.config['model']

        # OCR configuration
        self.ocr_config = self.config['ocr']
        self.max_image_dimension = self.ocr_config['max_image_dimension']

        # Parallel processing configuration
        self.parallel_config = self.config['parallel']
        self.ocr_workers = self.parallel_config['ocr_workers']
        self.vllm_workers = self.parallel_config['vllm_workers']
        self.batch_size = self.parallel_config['batch_size']
        self.enable_resume = self.parallel_config['enable_resume']

        # Initialize EasyOCR (supports 80+ languages, GPU-accelerated)
        print("Initializing OCR model...")
        self.ocr_reader = easyocr.Reader(
            self.ocr_config['languages'],
            gpu=self.ocr_config['gpu']
        )

    def extract_exif_metadata(self, image_path: str) -> Dict:
        """
        Extract EXIF metadata from image file

        Returns:
            Dict with extracted metadata
        """
        try:
            with Image.open(image_path) as img:
                exif_data = img._getexif()
                if exif_data is not None:
                    metadata = {}
                    for tag_id, value in exif_data.items():
                        tag = TAGS.get(tag_id, tag_id)

                        # Convert various EXIF data types to JSON-serializable formats
                        if isinstance(value, datetime):
                            metadata[tag] = value.isoformat()
                        elif isinstance(value, bytes):
                            try:
                                metadata[tag] = value.decode('utf-8')
                            except:
                                metadata[tag] = str(value)
                        elif hasattr(value, 'numerator') and hasattr(value, 'denominator'):
                            # Handle IFDRational and similar fraction types
                            if value.denominator != 0:
                                metadata[tag] = float(value.numerator) / float(value.denominator)
                            else:
                                metadata[tag] = str(value)
                        elif isinstance(value, tuple):
                            # Handle tuples that might contain non-serializable objects
                            try:
                                metadata[tag] = [str(item) if not isinstance(item, (int, float, str, bool, type(None))) else item for item in value]
                            except:
                                metadata[tag] = str(value)
                        elif isinstance(value, list):
                            # Handle lists that might contain non-serializable objects
                            try:
                                metadata[tag] = [str(item) if not isinstance(item, (int, float, str, bool, type(None))) else item for item in value]
                            except:
                                metadata[tag] = str(value)
                        elif isinstance(value, (int, float, str, bool, type(None))):
                            metadata[tag] = value
                        else:
                            # Fallback for any other type
                            try:
                                # Try to convert to string representation
                                metadata[tag] = str(value)
                            except:
                                metadata[tag] = f"Non-serializable type: {type(value).__name__}"
                    return metadata
                else:
                    return {}
        except Exception as e:
            print(f"Warning: Could not extract EXIF from {image_path}: {e}")
            return {}

    def extract_ocr_text(self, image_path: str) -> Dict:
        """
        Extract text and layout information from slide

        Returns:
            Dict with 'text', 'regions', and 'confidence'
        """
        # Read image
        img = Image.open(image_path)

        # Resize if too large (maintains aspect ratio)
        if max(img.size) > self.max_image_dimension:
            ratio = self.max_image_dimension / max(img.size)
            new_size = tuple(int(dim * ratio) for dim in img.size)
            img = img.resize(new_size, Image.Resampling.LANCZOS)
            img.save(image_path.replace('.jpg', '_resized.jpg'))

        # Run OCR
        results = self.ocr_reader.readtext(str(image_path), detail=1)

        # Parse results
        regions = []
        full_text_parts = []

        for bbox, text, conf in results:
            # Convert numpy types to native Python types for JSON serialization
            bbox_converted = [[int(point[0]), int(point[1])] for point in bbox]
            regions.append({
                'bbox': bbox_converted,
                'text': text,
                'confidence': float(conf)
            })
            full_text_parts.append(text)

        # Sort by vertical position (top to bottom)
        regions.sort(key=lambda r: r['bbox'][0][1])

        return {
            'text': '\n'.join(full_text_parts),
            'regions': regions,
            'avg_confidence': sum(r['confidence'] for r in regions) / len(regions) if regions else 0
        }

    def image_to_base64(self, image_path: str) -> str:
        """Convert image to base64 string"""
        with open(image_path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')

    async def query_llava_async(self, session: aiohttp.ClientSession, image_path: str, ocr_text: str, prompt: str = None) -> Dict:
        """
        Send image + OCR context to LLaVA via vLLM using async HTTP

        Args:
            session: aiohttp ClientSession
            image_path: Path to slide image
            ocr_text: Extracted OCR text for context
            prompt: Custom prompt (optional)
        """
        if prompt is None:
            prompt = f"""You are analyzing a conference presentation slide/poster.
The OCR system extracted this text:

{ocr_text}

Please provide a structured summary with:
1. **Title**: The presentation title
2. **Authors**: Author names and affiliations
3. **Main Contribution**: What problem is solved or what is presented
4. **Methods**: Key approaches, algorithms, or techniques used
5. **Results**: Main findings, metrics, or outcomes
6. **Figures/Charts**: Describe any important visualizations
7. **Conclusions**: Key takeaways

Be concise but complete. If information is unclear or missing, indicate that."""

        # Encode image
        img_base64 = self.image_to_base64(image_path)

        # Prepare request for vLLM OpenAI-compatible API
        payload = {
            "model": self.model_config['name'],
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{img_base64}"
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ],
            "max_tokens": self.model_config['max_tokens'],
            "temperature": self.model_config['temperature']
        }

        # Call vLLM endpoint
        headers = {"Content-Type": "application/json"}
        if self.vllm_api_key:
            headers["Authorization"] = f"Bearer {self.vllm_api_key}"

        try:
            async with session.post(
                f"{self.vllm_endpoint}/v1/chat/completions",
                json=payload,
                headers=headers,
                timeout=aiohttp.ClientTimeout(total=300)  # 5 minute timeout
            ) as response:
                if response.status != 200:
                    error_text = await response.text()
                    raise Exception(f"vLLM request failed with status {response.status}: {error_text}")

                result = await response.json()
                return {
                    'summary': result['choices'][0]['message']['content'],
                    'model': result['model'],
                    'usage': result.get('usage', {})
                }
        except asyncio.TimeoutError:
            raise Exception(f"vLLM request timed out for {image_path}")
        except Exception as e:
            raise Exception(f"vLLM request failed for {image_path}: {str(e)}")

    def query_llava(self, image_path: str, ocr_text: str, prompt: str = None) -> Dict:
        """
        Synchronous wrapper for query_llava_async
        """
        return asyncio.run(self.query_llava_async(None, image_path, ocr_text, prompt))

    def process_slide(self, image_path: str) -> Dict:
        """
        Full pipeline: EXIF + OCR + VLM analysis
        """
        print(f"Processing: {image_path}")

        # Step 1: Extract EXIF metadata
        exif_metadata = self.extract_exif_metadata(image_path)

        # Step 2: Extract OCR
        ocr_result = self.extract_ocr_text(image_path)

        # Step 3: Query LLaVA with image + OCR context
        vlm_result = self.query_llava(image_path, ocr_result['text'])

        # Combine results
        return {
            'image_path': image_path,
            'exif_metadata': exif_metadata,
            'ocr': ocr_result,
            'summary': vlm_result['summary'],
            'model_info': vlm_result['model']
        }

    def is_already_processed(self, img_path: Path) -> bool:
        """
        Check if an image has already been processed
        """
        output_file = self.output_dir / f"{img_path.stem}_analysis.json"
        return output_file.exists()

    def ocr_process_image(self, img_path: Path) -> Dict:
        """
        Process OCR and EXIF extraction for a single image
        """
        try:
            # Step 1: Extract EXIF metadata
            exif_metadata = self.extract_exif_metadata(str(img_path))

            # Step 2: Extract OCR
            ocr_result = self.extract_ocr_text(str(img_path))

            return {
                'image_path': str(img_path),
                'exif_metadata': exif_metadata,
                'ocr': ocr_result,
                'stage': 'ocr_complete'
            }

        except Exception as e:
            print(f"Error in OCR processing {img_path}: {e}")
            return {
                'image_path': str(img_path),
                'error': f"OCR processing error: {str(e)}",
                'stage': 'ocr_error'
            }

    async def vllm_process_result_async(self, session: aiohttp.ClientSession, ocr_result: Dict) -> Dict:
        """
        Process VLLM inference for OCR-processed image using async HTTP
        """
        try:
            if 'error' in ocr_result:
                return ocr_result

            # Step 3: Query LLaVA with image + OCR context
            vlm_result = await self.query_llava_async(session, ocr_result['image_path'], ocr_result['ocr']['text'])

            # Combine results
            final_result = {
                'image_path': ocr_result['image_path'],
                'exif_metadata': ocr_result['exif_metadata'],
                'ocr': ocr_result['ocr'],
                'summary': vlm_result['summary'],
                'model_info': vlm_result['model'],
                'stage': 'complete'
            }

            # Save individual result
            img_path = Path(ocr_result['image_path'])
            output_file = self.output_dir / f"{img_path.stem}_analysis.json"
            with open(output_file, 'w') as f:
                json.dump(final_result, f, indent=2)

            return final_result

        except Exception as e:
            print(f"Error in VLLM processing {ocr_result['image_path']}: {e}")
            error_result = {
                'image_path': ocr_result['image_path'],
                'exif_metadata': ocr_result.get('exif_metadata', {}),
                'ocr': ocr_result.get('ocr', {}),
                'error': f"VLLM processing error: {str(e)}",
                'stage': 'vllm_error'
            }

            # Save error result
            img_path = Path(ocr_result['image_path'])
            output_file = self.output_dir / f"{img_path.stem}_analysis.json"
            with open(output_file, 'w') as f:
                json.dump(error_result, f, indent=2)

            return error_result

    def vllm_process_result(self, ocr_result: Dict) -> Dict:
        """
        Synchronous wrapper for vllm_process_result_async
        """
        return asyncio.run(self.vllm_process_result_async(None, ocr_result))

    def process_single_image(self, img_path: Path) -> Dict:
        """
        Process a single image and save its result
        """
        try:
            result = self.process_slide(str(img_path))

            # Save individual result
            output_file = self.output_dir / f"{img_path.stem}_analysis.json"
            with open(output_file, 'w') as f:
                json.dump(result, f, indent=2)

            return result

        except Exception as e:
            print(f"Error processing {img_path}: {e}")
            error_result = {
                'image_path': str(img_path),
                'error': str(e)
            }

            # Save error result
            output_file = self.output_dir / f"{img_path.stem}_analysis.json"
            with open(output_file, 'w') as f:
                json.dump(error_result, f, indent=2)

            return error_result

    async def process_directory_async(self, directory: str = None) -> List[Dict]:
        """
        Process all slides in directory specified in config with async OCR and VLLM processing
        """
        slides_dir = self.config['source_paths']['slides_dir'] or directory
        pattern = self.config['source_paths']['pattern']

        slides_path = Path(slides_dir)
        image_files = sorted(slides_path.glob(pattern))

        print(f"Found {len(image_files)} slides to process")

        # Filter out already processed images if resume is enabled
        if self.enable_resume:
            unprocessed_files = [img for img in image_files if not self.is_already_processed(img)]
            skipped_count = len(image_files) - len(unprocessed_files)
            if skipped_count > 0:
                print(f"Resuming: Skipping {skipped_count} already processed images")
            image_files = unprocessed_files

        if not image_files:
            print("No new images to process.")
            return []

        print(f"Processing {len(image_files)} new images with async approach")
        print(f"OCR workers: {self.ocr_workers}, VLLM workers: {self.vllm_workers}")

        results = []
        ocr_failed = 0
        vllm_failed = 0

        # Create aiohttp session for VLLM requests
        connector = aiohttp.TCPConnector(limit=self.vllm_workers, limit_per_host=self.vllm_workers)
        timeout = aiohttp.ClientTimeout(total=600)  # 10 minute timeout

        async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
            # Process OCR in parallel using ThreadPoolExecutor
            print("\n=== Stage 1: OCR Processing ===")
            ocr_results = []

            with ThreadPoolExecutor(max_workers=self.ocr_workers) as ocr_executor:
                # Submit OCR tasks
                ocr_futures = {
                    ocr_executor.submit(self.ocr_process_image, img_path): img_path
                    for img_path in image_files
                }

                # Collect OCR results as they complete
                for future in as_completed(ocr_futures):
                    img_path = ocr_futures[future]
                    try:
                        ocr_result = future.result()
                        ocr_results.append(ocr_result)

                        if ocr_result.get('stage') == 'ocr_complete':
                            print(f"✓ OCR completed: {img_path.name}")
                        else:
                            print(f"✗ OCR failed: {img_path.name}")
                            ocr_failed += 1
                    except Exception as e:
                        print(f"✗ OCR error for {img_path}: {e}")
                        ocr_failed += 1
                        ocr_results.append({
                            'image_path': str(img_path),
                            'error': f"OCR error: {str(e)}",
                            'stage': 'ocr_error'
                        })

            # Process VLLM in parallel using asyncio
            print(f"\n=== Stage 2: VLLM Processing ===")
            successful_ocr_results = [r for r in ocr_results if r.get('stage') == 'ocr_complete']
            print(f"Processing {len(successful_ocr_results)} images with VLLM")

            # Create semaphore to limit concurrent VLLM requests
            semaphore = asyncio.Semaphore(self.vllm_workers)

            async def process_vllm_with_semaphore(ocr_result):
                async with semaphore:
                    return await self.vllm_process_result_async(session, ocr_result)

            # Process VLLM tasks in batches
            vllm_tasks = []
            for i in range(0, len(successful_ocr_results), self.batch_size):
                batch_results = successful_ocr_results[i:i + self.batch_size]
                print(f"\nVLLM batch {i//self.batch_size + 1}/{(len(successful_ocr_results) + self.batch_size - 1)//self.batch_size}")

                # Create tasks for this batch
                batch_tasks = [process_vllm_with_semaphore(ocr_result) for ocr_result in batch_results]
                vllm_tasks.extend(batch_tasks)

                # Wait for this batch to complete before starting next
                batch_results_completed = await asyncio.gather(*batch_tasks, return_exceptions=True)

                for result in batch_results_completed:
                    if isinstance(result, Exception):
                        print(f"✗ VLLM batch error: {result}")
                        vllm_failed += 1
                    else:
                        if result.get('stage') == 'complete':
                            img_path = Path(result['image_path'])
                            print(f"✓ VLLM completed: {img_path.name}")
                        else:
                            img_path = Path(result['image_path'])
                            print(f"✗ VLLM failed: {img_path.name}")
                            vllm_failed += 1
                        results.append(result)

            # Add failed OCR results to final results
            failed_ocr_results = [r for r in ocr_results if r.get('stage') != 'ocr_complete']
            results.extend(failed_ocr_results)

        # Load existing results if resuming
        all_results = results
        if self.enable_resume:
            # Load all existing analysis files
            for img_path in slides_path.glob(pattern):
                output_file = self.output_dir / f"{img_path.stem}_analysis.json"
                if output_file.exists():
                    try:
                        with open(output_file, 'r') as f:
                            existing_result = json.load(f)
                            # Add to results if not already included
                            if not any(r['image_path'] == existing_result['image_path'] for r in all_results):
                                all_results.append(existing_result)
                    except Exception as e:
                        print(f"Error loading existing result for {img_path}: {e}")

        # Sort results by image path for consistency
        all_results.sort(key=lambda x: x['image_path'])

        # Save combined results
        combined_file = self.output_dir / "all_summaries.json"
        with open(combined_file, 'w') as f:
            json.dump(all_results, f, indent=2)

        print(f"\n=== Processing Complete ===")
        print(f"Results saved to {self.output_dir}")
        print(f"Successfully processed: {len([r for r in results if r.get('stage') == 'complete'])}")
        print(f"OCR failed: {ocr_failed}")
        print(f"VLLM failed: {vllm_failed}")
        return all_results

    def process_directory(self, directory: str = None) -> List[Dict]:
        """
        Synchronous wrapper for process_directory_async
        """
        return asyncio.run(self.process_directory_async(directory))

    def generate_compendium(self, results: List[Dict]):
        """
        Generate a markdown compendium from all results using config
        """
        output_file = self.config['output']['compendium_file']
        compendium_path = self.output_dir / output_file

        with open(compendium_path, 'w') as f:
            f.write("# Conference Proceedings Compendium\n\n")
            f.write(f"Total presentations analyzed: {len(results)}\n\n")
            f.write("---\n\n")

            for i, result in enumerate(results, 1):
                if 'error' in result:
                    f.write(f"## Slide {i}: ERROR\n")
                    f.write(f"File: {result['image_path']}\n")
                    f.write(f"Error: {result['error']}\n\n")
                    continue

                f.write(f"## Presentation {i}\n\n")
                f.write(f"**Source**: `{Path(result['image_path']).name}`\n\n")
                f.write(result['summary'])
                f.write("\n\n---\n\n")

        print(f"Compendium saved to {compendium_path}")


# Example usage
if __name__ == "__main__":
    # Initialize pipeline with config
    pipeline = SlidePipeline()

    # Process all slides using config
    results = pipeline.process_directory()

    # Generate final compendium using config
    pipeline.generate_compendium(results)