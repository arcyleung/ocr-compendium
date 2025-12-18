# OCR and GLM-4.6V Pipeline for Conference Slide Analysis

This project provides a comprehensive pipeline for processing conference presentation slides and posters using OCR (Optical Character Recognition) and GLM-4.6V (a vision-language model) to automatically extract and summarize content from presentation materials.

## Overview

The pipeline combines:
- **EasyOCR**: High-performance OCR with GPU acceleration for text extraction
- **GLM-4.6V**: Advanced vision-language model for intelligent content analysis and summarization
- **Parallel Processing**: Efficient batch processing for large collections of slides
- **Structured Output**: JSON analysis files and markdown compendium generation

## Pipeline Architecture

```mermaid
flowchart TD
    A[Input Images<br/>source_images/] --> B[OCR Processing<br/>EasyOCR - GPU/CPU]
    B --> C[Text Extraction<br/>Bounding Boxes + Confidence]
    C --> D[VLLM Server<br/>GLM-4.6V Model]
    D --> E[Vision-Language Inference<br/>Image + OCR Context]
    E --> F[Structured Analysis<br/>Title, Authors, Methods, etc.]
    F --> G[Output Generation<br/>JSON + Markdown]

    style B fill:#e1f5fe
    style D fill:#f3e5f5
    style E fill:#e8f5e8

    B -.->|Local GPU/CPU| B
    D -.->|Remote VLLM Server| D
```

**Inference Locations:**
- **OCR Processing**: Runs locally on your machine (GPU accelerated if available)
- **GLM-4.6V Inference**: Runs on remote VLLM server via HTTP API calls

## Example Results

The pipeline has been successfully tested on conference slides, producing detailed analyses like:

### Example 1: Model Merging Techniques
![IMG20251202101734.jpg](source_images/IMG20251202101734.jpg)

**Analysis Output:**
- **Title**: "Connecting simple averaging, Fisher merging, and RegMean"
- **Content**: Mathematical framework unifying three model merging techniques with parameter weighting formulas
- **Key Insight**: All methods follow a common weighted parameter averaging structure

### Example 2: Task Vectors for Model Editing
![IMG20251202101804.jpg](source_images/IMG20251202101804.jpg)

**Analysis Output:**
- **Title**: "Task vectors provide an alternative way of merging"
- **Content**: Arithmetic-based method for model editing using task vectors
- **Applications**: Forgetting (negation), multi-task learning (addition), task analogies

## Prerequisites

### System Requirements
- Python 3.8+
- CUDA-compatible GPU (recommended for OCR acceleration)
- 8GB+ RAM minimum
- Storage space for model weights and processed images

### Dependencies
```bash
pip install -r requirements.txt
```

Key packages:
- `easyocr`: OCR engine with GPU support
- `torch`: PyTorch for model operations
- `aiohttp`: Async HTTP client for VLLM API calls
- `PIL`: Image processing
- `pyyaml`: Configuration file parsing
- `tqdm`: Progress bars

### Model Setup
1. **GLM-4.6V Model**: Download and configure the model at the path specified in `config.yaml`
   ```yaml
   model:
     name: "/home/original_models/GLM-4.6V-FP8"
   ```

2. **VLLM Server**: Set up a VLLM server endpoint for GLM-4.6V inference
   ```yaml
   vllm_endpoint: "http://your-vllm-server:8000"
   vllm_api_key: "your-api-key"  # Optional
   ```

## Configuration

The pipeline is configured via [`config.yaml`](config.yaml):

### Key Configuration Sections

```yaml
# VLLM server endpoint
vllm_endpoint: "http://localhost:8000"
vllm_api_key: ""

# Source image configuration
source_paths:
  slides_dir: "./source_images"
  pattern: "*.jpg"

# Output configuration
output:
  directory: "conference_analysis"
  compendium_file: "compendium.md"

# Model configuration
model:
  name: "/home/original_models/GLM-4.6V-FP8"
  max_tokens: 32768
  temperature: 0.2

# OCR configuration
ocr:
  languages: ["en"]
  gpu: true
  max_image_dimension: 4096

# Parallel processing
parallel:
  ocr_workers: 2
  vllm_workers: 10
  batch_size: 10
  enable_resume: true
```

## Quick Start

### 1. Prepare Your Images
Place your conference slides/posters in the `source_images/` directory:
```bash
# Example directory structure
source_images/
├── IMG20251202101734.jpg
├── IMG20251202101804.jpg
└── your_slide.jpg
```

### 2. Configure the Pipeline
Edit [`config.yaml`](config.yaml) to match your setup:
- Set the correct VLLM endpoint
- Verify the model path
- Adjust worker counts based on your hardware

### 3. Run the Pipeline
```bash
python ocr_pipeline.py
```

The pipeline will:
1. **Stage 1**: Extract OCR text from all images in parallel
2. **Stage 2**: Send images + OCR context to GLM-4.6V for analysis
3. **Stage 3**: Generate individual JSON files and a combined compendium

### 4. Check Results
Results are saved in the `conference_analysis/` directory:
```
conference_analysis/
├── IMG20251202101734_analysis.json    # Individual analysis
├── IMG20251202101804_analysis.json    # Individual analysis
├── all_summaries.json                 # Combined results
└── compendium.md                      # Markdown compendium
```

## Output Format

### Individual Analysis JSON
Each image generates a detailed analysis file containing:

```json
{
  "image_path": "source_images/IMG20251202101734.jpg",
  "exif_metadata": {
    "DateTime": "2025:12:02 10:17:34",
    "Make": "OnePlus",
    "Model": "OnePlus 13"
  },
  "ocr": {
    "text": "Extracted text content...",
    "regions": [...],
    "avg_confidence": 0.85
  },
  "summary": "### 1. Title\n...\n### 2. Authors\n...\n### 3. Main Contribution\n...",
  "model_info": "/home/original_models/GLM-4.6V-FP8",
  "stage": "complete"
}
```

### Structured Summary
The GLM-4.6V analysis includes:
1. **Title**: Presentation title
2. **Authors**: Author names and affiliations
3. **Main Contribution**: Problem solved or presented
4. **Methods**: Key approaches and techniques
5. **Results**: Main findings and metrics
6. **Figures/Charts**: Description of visualizations
7. **Conclusions**: Key takeaways

### Markdown Compendium
A human-readable compilation of all analyses:
```markdown
# Conference Proceedings Compendium

Total presentations analyzed: 2

---

## Presentation 1

**Source**: `IMG20251202101734.jpg`

[Detailed summary content...]

---

## Presentation 2

**Source**: `IMG20251202101804.jpg`

[Detailed summary content...]
```

## Advanced Usage

### Processing Specific Directories
```python
from ocr_pipeline import SlidePipeline

pipeline = SlidePipeline()
results = pipeline.process_directory("/path/to/your/images")
pipeline.generate_compendium(results)
```

### Custom Prompts
Modify the analysis prompt in [`ocr_pipeline.py`](ocr_pipeline.py:179):
```python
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
```

### Resume Processing
The pipeline automatically skips already processed images when `enable_resume: true` is set in the configuration.

## Performance Optimization

### GPU Acceleration
- Enable GPU for OCR: `ocr.gpu: true`
- Ensure CUDA drivers are properly installed
- Monitor GPU memory usage with large batches

### Parallel Processing
- Increase `ocr_workers` for faster text extraction (CPU-bound)
- Increase `vllm_workers` for more concurrent API calls
- Adjust `batch_size` based on your VLLM server capacity

### Memory Management
- Large images are automatically resized to `max_image_dimension`
- Process in batches for very large collections
- Monitor system memory usage during processing

## Troubleshooting

### Common Issues

1. **VLLM Connection Errors**
   - Verify the VLLM server is running
   - Check network connectivity to the endpoint
   - Confirm API key if authentication is required

2. **OCR Performance Issues**
   - Enable GPU acceleration in config
   - Reduce `max_image_dimension` for memory constraints
   - Adjust `ocr_workers` based on CPU cores

3. **Memory Errors**
   - Reduce `batch_size` and `vllm_workers`
   - Enable image resizing
   - Process images in smaller batches

4. **Poor OCR Quality**
   - Ensure images are high-resolution and well-lit
   - Try different language settings if needed
   - Consider pre-processing images for better contrast

### Debug Mode
Add logging to identify issues:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Citation

If you use this pipeline in your research, please cite:

```bibtex
@software{ocr_glm_pipeline,
  title={OCR and GLM-4.6V Pipeline for Conference Slide Analysis},
  author={Arthur Leung},
  year={2025},
  url={https://github.com/arcyleung/ocr_summarizer}
}
```

## Support

For issues and questions:
- Create an issue on GitHub
- Check the troubleshooting section above
- Review the configuration documentation