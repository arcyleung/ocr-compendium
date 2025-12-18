#!/usr/bin/env python3
"""
Generate a summary report from analysis_results.json.
"""
import json
import os
from collections import Counter
from datetime import datetime

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def format_time(iso_str):
    """Convert ISO string to readable date/time."""
    dt = datetime.fromisoformat(iso_str.replace('Z', '+00:00'))
    return dt.strftime('%Y-%m-%d %H:%M')

def main():
    # Paths
    analysis_path = os.path.join(os.path.dirname(__file__), 'analysis_results.json')
    summaries_path = os.path.join(os.path.dirname(__file__), 'all_summaries.json')
    output_path = os.path.join(os.path.dirname(__file__), 'conference_summary.md')

    # Load data
    data = load_json(analysis_path)
    summaries = load_json(summaries_path)

    total_images = len(summaries)
    top_terms = data['top_terms']
    clusters = data['clusters']
    cluster_assignments = data['cluster_assignments']
    temporal_groups = data['temporal_groups']

    # Count images per cluster
    cluster_counts = Counter()
    for entry in cluster_assignments:
        cluster_counts[entry['cluster']] += 1

    # Determine dominant cluster per temporal group
    # Build mapping from image path to cluster
    img_to_cluster = {entry['image_path']: entry['cluster'] for entry in cluster_assignments}
    for group in temporal_groups:
        clusters_in_group = [img_to_cluster[img] for img in group['image_paths']]
        group['cluster_distribution'] = dict(Counter(clusters_in_group))
        # Dominant cluster
        if clusters_in_group:
            group['dominant_cluster'] = max(set(clusters_in_group), key=clusters_in_group.count)
        else:
            group['dominant_cluster'] = None

    # Generate Markdown
    with open(output_path, 'w') as f:
        f.write('# Conference Analysis Summary\n\n')
        f.write(f'*Generated on {datetime.now().strftime("%Y-%m-%d %H:%M")}*\n\n')

        f.write('## Overview\n')
        f.write(f'- **Total images analyzed**: {total_images}\n')
        f.write(f'- **Number of topic clusters**: {len(clusters)}\n')
        f.write(f'- **Number of temporal groups**: {len(temporal_groups)}\n')
        f.write(f'- **Temporal grouping threshold**: 30 minutes\n\n')

        f.write('## Top 20 TF‑IDF Terms\n')
        f.write('| Rank | Term | Score |\n')
        f.write('|------|------|-------|\n')
        for i, term_info in enumerate(top_terms[:20], 1):
            f.write(f'| {i} | `{term_info["term"]}` | {term_info["score"]:.2f} |\n')
        f.write('\n')

        f.write('## Topic Clusters\n')
        f.write('Each cluster is described by its top 10 representative terms.\n\n')
        for cid, terms in clusters.items():
            f.write(f'### Cluster {cid} ({cluster_counts[int(cid)]} images)\n')
            f.write('**Terms**: ' + ', '.join(f'`{t}`' for t in terms) + '\n')
            # Assign a human‑readable label based on terms
            label = infer_label(terms)
            f.write(f'**Interpretation**: {label}\n\n')

        f.write('## Temporal Groups\n')
        f.write('Groups of images taken within 30 minutes of each other.\n\n')
        for group in temporal_groups:
            gid = group['group_id']
            start = format_time(group['start_time'])
            f.write(f'### Group {gid} ({group["count"]} images, starting {start})\n')
            f.write(f'**Images**: {len(group["image_paths"])}\n')
            f.write('**Cluster distribution**: ')
            dist = group['cluster_distribution']
            if dist:
                dist_str = ', '.join(f'Cluster {k}: {v}' for k, v in sorted(dist.items()))
                f.write(dist_str + '\n')
                dominant = group['dominant_cluster']
                if dominant is not None:
                    f.write(f'**Dominant topic**: Cluster {dominant} – {infer_label(clusters[str(dominant)])}\n')
            f.write('\n')

        f.write('## Appendix: Cluster Assignments\n')
        f.write('| Image | Cluster |\n')
        f.write('|-------|---------|\n')
        for entry in cluster_assignments[:50]:  # limit to first 50 for brevity
            f.write(f'| `{os.path.basename(entry["image_path"])}` | {entry["cluster"]} |\n')
        if len(cluster_assignments) > 50:
            f.write(f'| ... and {len(cluster_assignments)-50} more | ... |\n')

    print(f'Report written to {output_path}')

def infer_label(terms):
    """Heuristically assign a label to a cluster based on its top terms."""
    term_set = set(terms)
    if 'reasoning' in term_set and 'rl' in term_set:
        return "Reinforcement Learning & Reasoning"
    elif 'memory' in term_set and 'agents' in term_set:
        return "Memory‑Augmented Agents"
    elif 'code' in term_set and 'generation' in term_set:
        return "Code Generation & Verification"
    elif 'latency' in term_set and 'serving' in term_set:
        return "LLM Serving & Performance"
    elif 'data' in term_set and 'scaling' in term_set:
        return "Data Scaling & Generalization"
    elif 'multi' in term_set and 'tasks' in term_set:
        return "Multi‑Task & Agent Frameworks"
    elif 'rag' in term_set and 'evaluation' in term_set:
        return "RAG & Evaluation"
    elif 'training' in term_set and 'fine' in term_set:
        return "Fine‑Tuning & Model Merging"
    else:
        return "General AI/ML"

if __name__ == '__main__':
    main()