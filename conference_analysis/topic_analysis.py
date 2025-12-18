import json
import re
from collections import defaultdict
from datetime import datetime
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import argparse
import os

def load_summaries(json_path):
    """Load the all_summaries.json file."""
    with open(json_path, 'r') as f:
        data = json.load(f)
    return data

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

def preprocess_text(text):
    """Basic preprocessing: lowercase, remove punctuation, extra spaces."""
    text = text.lower()
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def extract_topics_tfidf(texts, max_features=100, n_top_words=10):
    """Extract top TF-IDF terms across all texts."""
    vectorizer = TfidfVectorizer(max_features=max_features, stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(texts)
    feature_names = vectorizer.get_feature_names_out()
    # Sum TF-IDF scores across documents
    scores = np.asarray(tfidf_matrix.sum(axis=0)).flatten()
    # Get top indices
    top_indices = np.argsort(scores)[::-1][:n_top_words]
    top_terms = [(feature_names[i], scores[i]) for i in top_indices]
    return top_terms

def cluster_texts(texts, n_clusters=5):
    """Cluster texts using KMeans on TF-IDF vectors."""
    vectorizer = TfidfVectorizer(max_features=200, stop_words='english')
    X = vectorizer.fit_transform(texts)
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X)
    return labels, vectorizer, kmeans

def extract_datetime(entry):
    """Extract datetime from exif_metadata."""
    exif = entry.get('exif_metadata', {})
    # Prefer DateTimeOriginal, else DateTime
    dt_str = exif.get('DateTimeOriginal') or exif.get('DateTime')
    if dt_str:
        # Format: "2025:12:02 10:17:34"
        try:
            return datetime.strptime(dt_str, '%Y:%m:%d %H:%M:%S')
        except ValueError:
            pass
    return None

def group_by_time(entries, time_threshold_minutes=30):
    """Group entries by temporal proximity."""
    entries_with_dt = []
    for entry in entries:
        dt = extract_datetime(entry)
        if dt:
            entries_with_dt.append((dt, entry))
    # Sort by datetime
    entries_with_dt.sort(key=lambda x: x[0])
    groups = []
    current_group = []
    prev_dt = None
    for dt, entry in entries_with_dt:
        if prev_dt is None:
            current_group.append(entry)
        else:
            delta = (dt - prev_dt).total_seconds() / 60.0  # minutes
            if delta <= time_threshold_minutes:
                current_group.append(entry)
            else:
                if current_group:
                    groups.append(current_group)
                current_group = [entry]
        prev_dt = dt
    if current_group:
        groups.append(current_group)
    return groups

def main():
    parser = argparse.ArgumentParser(description='Analyze conference slide summaries.')
    parser.add_argument('--json', default='all_summaries.json',
                        help='Path to JSON file (relative to script location)')
    parser.add_argument('--output', default='analysis_results.json',
                        help='Output JSON file for results')
    parser.add_argument('--time-threshold', type=int, default=30,
                        help='Time threshold in minutes for grouping')
    parser.add_argument('--n-clusters', type=int, default=8,
                        help='Number of clusters for topic grouping')
    args = parser.parse_args()

    json_path = os.path.join(os.path.dirname(__file__), args.json)
    print(f"Loading {json_path}...")
    data = load_summaries(json_path)
    print(f"Loaded {len(data)} entries.")

    # Extract summary texts
    summaries = []
    for entry in data:
        summary_text = entry.get('summary', '')
        # Combine Main Contribution and Conclusions for topic analysis
        main_contrib = extract_section(summary_text, '3. Main Contribution')
        conclusions = extract_section(summary_text, '7. Conclusions')
        combined = main_contrib + ' ' + conclusions
        if not combined.strip():
            combined = summary_text  # fallback
        summaries.append(combined)

    # Preprocess
    processed = [preprocess_text(s) for s in summaries]

    # TF-IDF top terms
    top_terms = extract_topics_tfidf(processed, max_features=200, n_top_words=20)
    print("\nTop 20 terms by TF-IDF:")
    for term, score in top_terms:
        print(f"  {term}: {score:.4f}")

    # Clustering
    n_clusters = min(args.n_clusters, len(data))
    labels, vectorizer, kmeans = cluster_texts(processed, n_clusters=n_clusters)

    # Assign each entry to a cluster
    for i, entry in enumerate(data):
        entry['cluster'] = int(labels[i])

    # For each cluster, find representative terms
    cluster_terms = {}
    X = vectorizer.transform(processed)
    order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]
    terms = vectorizer.get_feature_names_out()
    for i in range(n_clusters):
        cluster_top_terms = [terms[ind] for ind in order_centroids[i, :10]]
        cluster_terms[i] = cluster_top_terms

    # Temporal grouping
    time_groups = group_by_time(data, time_threshold_minutes=args.time_threshold)
    print(f"\nTemporal groups (threshold {args.time_threshold} min): {len(time_groups)} groups")
    for idx, group in enumerate(time_groups):
        print(f"  Group {idx}: {len(group)} images")
        if group:
            dt = extract_datetime(group[0])
            print(f"    Start time: {dt}")

    # Prepare output
    output = {
        'top_terms': [{'term': t, 'score': float(s)} for t, s in top_terms],
        'clusters': cluster_terms,
        'cluster_assignments': [
            {'image_path': entry['image_path'], 'cluster': entry['cluster']}
            for entry in data
        ],
        'temporal_groups': [
            {
                'group_id': idx,
                'count': len(group),
                'image_paths': [entry['image_path'] for entry in group],
                'start_time': extract_datetime(group[0]).isoformat() if group and extract_datetime(group[0]) else None
            }
            for idx, group in enumerate(time_groups)
        ]
    }

    out_path = os.path.join(os.path.dirname(__file__), args.output)
    with open(out_path, 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\nResults saved to {out_path}")

    # Optional: print cluster summaries
    print("\nCluster topics:")
    for cluster_id, terms in cluster_terms.items():
        entries = [entry for entry in data if entry['cluster'] == cluster_id]
        print(f"Cluster {cluster_id} ({len(entries)} entries): {', '.join(terms)}")

if __name__ == '__main__':
    main()