#!/usr/bin/env python3
"""
Create a PowerPoint outline based on preset topics and cluster mapping.
"""
import json
import os
import re
from collections import defaultdict

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def extract_section(summary_text, section_title):
    """Extract content of a specific section from the summary text.
    Sections are marked with '### X. Title' format.
    """
    # Use regex to find the section
    pattern = rf'### {section_title}[^#]*'
    match = re.search(pattern, summary_text, re.DOTALL)
    if match:
        content = match.group(0)
        # Remove the title line and any trailing '###'
        lines = content.split('\n')
        # Skip the title line
        lines = lines[1:]
        # Remove empty lines and any lines that are just '###'
        cleaned = []
        for line in lines:
            if line.strip().startswith('###'):
                break
            cleaned.append(line.strip())
        return ' '.join(cleaned).strip()
    return ""

def main():
    analysis_path = os.path.join(os.path.dirname(__file__), 'analysis_results.json')
    summaries_path = os.path.join(os.path.dirname(__file__), 'all_summaries.json')
    data = load_json(analysis_path)
    summaries = load_json(summaries_path)

    # Build mapping from image path to summary (string)
    summary_by_image = {s['image_path']: s.get('summary', '') for s in summaries}

    # Cluster assignments
    assignments = data['cluster_assignments']
    clusters = data['clusters']
    temporal_groups = data['temporal_groups']

    # Map cluster to preset topics (as decided)
    preset_mapping = {
        0: "model reasoning, coding",
        1: "agentic models, coding",
        2: "model reasoning, coding",
        3: "high performance model inference",
        4: "high performance frameworks/ distributed AI frameworks",
        5: "high performance frameworks/ distributed AI frameworks",
        6: "model trustworthiness, safety",
        7: "miscellaneous"
    }

    # Invert mapping: preset -> list of clusters
    preset_to_clusters = defaultdict(list)
    for cid, preset in preset_mapping.items():
        preset_to_clusters[preset].append(cid)

    # For each preset, gather images and temporal groups
    preset_data = {}
    for preset, cids in preset_to_clusters.items():
        # Images belonging to these clusters
        image_paths = []
        for entry in assignments:
            if entry['cluster'] in cids:
                image_paths.append(entry['image_path'])
        # Count
        count = len(image_paths)
        # Sample summaries (up to 3)
        sample_summaries = []
        for img in image_paths[:3]:
            summary_text = summary_by_image.get(img, '')
            if summary_text:
                title = extract_section(summary_text, '1. Title')
                if not title:
                    # fallback: first line of summary
                    title = summary_text.split('\n')[0].strip()
                contribution = extract_section(summary_text, '3. Main Contribution')
                if not contribution:
                    contribution = summary_text[:200] + '...'
                else:
                    contribution = contribution[:200] + '...'
                sample_summaries.append({
                    'title': title,
                    'contribution': contribution
                })
        # Temporal groups that include these images
        involved_groups = []
        for group in temporal_groups:
            common = set(group['image_paths']) & set(image_paths)
            if common:
                involved_groups.append({
                    'group_id': group['group_id'],
                    'start_time': group['start_time'],
                    'count': len(common),
                    'total_in_group': len(group['image_paths'])
                })
        preset_data[preset] = {
            'clusters': cids,
            'image_count': count,
            'sample_summaries': sample_summaries,
            'involved_temporal_groups': involved_groups,
            'cluster_terms': {str(cid): clusters[str(cid)] for cid in cids}
        }

    # Generate outline
    outline = []
    outline.append("# PowerPoint Outline: Conference Insights\n")
    outline.append("Based on analysis of 199 conference slide/posters.\n")

    # Preset order as given
    preset_order = [
        "high performance frameworks/ distributed AI frameworks",
        "high performance model inference",
        "model reasoning, coding",
        "agentic models, coding",
        "edge AI devices",
        "model trustworthiness, safety",
        "miscellaneous"
    ]

    for preset in preset_order:
        if preset not in preset_data:
            outline.append(f"\n## {preset}")
            outline.append("*No dedicated cluster identified.*")
            outline.append("**Insights**: This topic may have been less prominent in the captured material.")
            outline.append("**Suggested content**: Review external sources for edge AI developments.")
            continue

        info = preset_data[preset]
        outline.append(f"\n## {preset}")
        outline.append(f"**Clusters**: {', '.join(f'Cluster {cid}' for cid in info['clusters'])}")
        outline.append(f"**Number of images**: {info['image_count']} ({info['image_count']/199*100:.1f}% of total)")
        outline.append("**Key terms**: " + "; ".join(
            f"Cluster {cid}: {', '.join(terms[:3])}" for cid, terms in info['cluster_terms'].items()
        ))
        # Temporal trends
        groups = info['involved_temporal_groups']
        if groups:
            outline.append("**Temporal spread**:")
            for g in groups[:5]:  # limit
                outline.append(f"  - Group {g['group_id']} (start {g['start_time']}): {g['count']} images")
        # Sample insights
        outline.append("**Sample presentation titles**:")
        for samp in info['sample_summaries']:
            outline.append(f"  - {samp['title']}")
        # Structure for slide
        outline.append("\n### Slide Structure")
        outline.append("a) **Title**: [To be crafted]")
        outline.append("b) **Current background and pain point**: [Based on summaries]")
        outline.append("c) **Key technological clue revealed by insight**: [From cluster terms]")
        outline.append("d) **Technical highlights to inspire future business pursuits**: [Potential applications]")
        outline.append("")

    # Write to file
    output_path = os.path.join(os.path.dirname(__file__), 'powerpoint_outline.md')
    with open(output_path, 'w') as f:
        f.write('\n'.join(outline))
    print(f"Outline written to {output_path}")

    # Also generate a more detailed JSON for further use
    detailed_path = os.path.join(os.path.dirname(__file__), 'preset_insights.json')
    with open(detailed_path, 'w') as f:
        json.dump(preset_data, f, indent=2)
    print(f"Detailed data written to {detailed_path}")

if __name__ == '__main__':
    main()