import json
import re
import os

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_authors(summary_text):
    """Extract author names from summary text."""
    # The summary includes a section "### 2. Authors"
    # We'll use a simple regex to capture lines after that until next ###
    lines = summary_text.split('\n')
    in_authors = False
    authors = []
    for line in lines:
        if line.strip().startswith('### 2. Authors'):
            in_authors = True
            continue
        if in_authors and line.strip().startswith('###'):
            break
        if in_authors and line.strip():
            # Remove markdown formatting
            clean = re.sub(r'\*\*|\*|_', '', line.strip())
            if clean and not clean.startswith('###'):
                authors.append(clean)
    if authors:
        return '; '.join(authors)
    return "Unknown"

def main():
    base_dir = os.path.dirname(__file__)
    # Load data
    all_summaries = load_json(os.path.join(base_dir, 'all_summaries.json'))
    preset_insights = load_json(os.path.join(base_dir, 'preset_insights.json'))
    analysis_results = load_json(os.path.join(base_dir, 'analysis_results.json'))

    # Build mapping from image_path to cluster
    image_to_cluster = {}
    for entry in analysis_results['cluster_assignments']:
        image_to_cluster[entry['image_path']] = entry['cluster']

    # Build mapping from cluster to list of (image_path, title, authors)
    cluster_to_images = {}
    for entry in all_summaries:
        img = entry['image_path']
        cluster = image_to_cluster.get(img)
        if cluster is None:
            continue
        summary = entry['summary']
        # Extract title from summary (### 1. Title)
        title_match = re.search(r'### 1\. Title\s*\\n(.*?)\\n', summary)
        if not title_match:
            title_match = re.search(r'### 1\. Title\s*\n(.*?)\n', summary)
        title = title_match.group(1).strip() if title_match else "No title"
        authors = extract_authors(summary)
        cluster_to_images.setdefault(cluster, []).append({
            'image': img,
            'title': title,
            'authors': authors
        })

    # Map preset topics to clusters
    preset_to_clusters = {}
    for topic, data in preset_insights.items():
        preset_to_clusters[topic] = data['clusters']

    # For each preset topic, collect images
    preset_to_images = {}
    for topic, clusters in preset_to_clusters.items():
        images = []
        for cluster in clusters:
            images.extend(cluster_to_images.get(cluster, []))
        preset_to_images[topic] = images

    # Read existing slide content
    slide_path = os.path.join(base_dir, 'slide_content.md')
    with open(slide_path, 'r', encoding='utf-8') as f:
        slide_content = f.read()

    # We'll insert a new section after each slide's "d) Technical highlights..."
    # but before the "---" separator.
    # Let's split by slide sections.
    slides = slide_content.split('---')
    new_slides = []
    for slide in slides:
        # Determine which preset topic this slide corresponds to.
        # We can match by the slide title line.
        lines = slide.strip().split('\n')
        if not lines:
            new_slides.append(slide)
            continue
        # Find the slide header like "## Slide 1: High Performance Frameworks / Distributed AI Frameworks"
        # Extract the topic name after colon.
        topic = None
        for line in lines:
            if line.startswith('## Slide'):
                # Extract after colon
                if ':' in line:
                    topic = line.split(':', 1)[1].strip()
                    break
        if not topic:
            new_slides.append(slide)
            continue

        # Map slide title to preset topic key (need to match)
        # We'll use a heuristic: compare lowercase and remove extra words.
        # Let's define mapping manually based on earlier mapping.
        mapping = {
            "High Performance Frameworks / Distributed AI Frameworks": "high performance frameworks/ distributed AI frameworks",
            "High Performance Model Inference": "high performance model inference",
            "Model Reasoning, Coding": "model reasoning, coding",
            "Agentic Models, Coding": "agentic models, coding",
            "Edge AI Devices": "edge AI devices",  # not in preset_insights, treat as empty
            "Model Trustworthiness, Safety": "model trustworthiness, safety",
            "Miscellaneous (Fine‑Tuning & Model Merging)": "miscellaneous"
        }
        preset_key = mapping.get(topic)
        if not preset_key:
            # If not found, try case-insensitive partial match
            for key in preset_insights.keys():
                if key.lower() in topic.lower() or topic.lower() in key.lower():
                    preset_key = key
                    break

        if preset_key and preset_key in preset_to_images:
            images = preset_to_images[preset_key]
            # Limit to maybe top 5 examples
            sample = images[:5]
            # Create a bullet list
            ref_section = "\n\n**Referenced posters/slides:**\n"
            for item in sample:
                # Extract filename from image path
                filename = item['image'].split('/')[-1]
                ref_section += f"- **{item['title']}** (by {item['authors']}) – `{filename}`\n"
            # Insert after the "d) Technical highlights..." section
            # We'll find the line that starts with "d) Technical highlights"
            # and insert after the next blank line or before the next "---" (but we split already)
            # Since we split by '---', we can just append before the end of slide.
            slide = slide.rstrip() + ref_section
        new_slides.append(slide)

    new_content = '---'.join(new_slides)

    # Write updated slide content
    output_path = os.path.join(base_dir, 'slide_content_with_references.md')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"Generated {output_path}")

if __name__ == '__main__':
    main()