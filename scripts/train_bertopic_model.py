#!/usr/bin/env python3
"""
train_bertopic_model.py
Executes BERTopic neural topic modeling on the collected OpenAlex publication dataset.
Produces:
1. Discovered semantic topics & c-TF-IDF keyword representations
2. Dynamic Topics over Time (2019-2025)
3. Topic shift comparison between Pre-ChatGPT and Post-ChatGPT eras
4. Topic probability assignments and representative papers for each topic
"""

import os
import sys
import numpy as np
import pandas as pd

# Set environment variables for stable single-thread execution in container
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

# Ensure packages path
sys.path.insert(0, '/home/khacthu/snap/antigravity-cli/common/local/lib/python3.14/dist-packages')

from sklearn.feature_extraction.text import CountVectorizer
from bertopic import BERTopic
from bertopic.vectorizers import ClassTfidfTransformer
from sentence_transformers import SentenceTransformer
from umap import UMAP
from hdbscan import HDBSCAN

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
INPUT_CSV = os.path.join(DATA_DIR, 'openalex_ai_academic_research_2019_2025.csv')
EMBEDDINGS_FILE = os.path.join(DATA_DIR, 'document_embeddings.npy')
OUTPUT_ENRICHED_CSV = os.path.join(DATA_DIR, 'openalex_with_topics.csv')
OUTPUT_TOPICS_SUMMARY = os.path.join(DATA_DIR, 'topics_summary.csv')
OUTPUT_TOPICS_OVER_TIME = os.path.join(DATA_DIR, 'topics_over_time.csv')
OUTPUT_ERA_TOPIC_STATS = os.path.join(DATA_DIR, 'topic_era_comparison.csv')

def load_data() -> pd.DataFrame:
    print(f"Loading data from: {INPUT_CSV}")
    df = pd.read_csv(INPUT_CSV)
    print(f"Loaded {len(df)} records.")
    
    # Text representation: Title + Abstract
    df['doc_text'] = df['title'].fillna('') + ". " + df['abstract'].fillna('')
    df['publication_date'] = pd.to_datetime(df['publication_date'], errors='coerce')
    # Default missing dates to mid-year
    df['publication_date'] = df['publication_date'].fillna(pd.to_datetime(df['publication_year'].astype(str) + '-06-30', errors='coerce'))
    
    return df

def get_embeddings(docs: list, embedding_model: SentenceTransformer) -> np.ndarray:
    if os.path.exists(EMBEDDINGS_FILE):
        print(f"Loading cached embeddings from: {EMBEDDINGS_FILE}")
        return np.load(EMBEDDINGS_FILE)
    
    print(f"Computing embeddings for {len(docs)} documents using all-MiniLM-L6-v2...")
    embeddings = embedding_model.encode(docs, batch_size=64, show_progress_bar=True, normalize_embeddings=True)
    np.save(EMBEDDINGS_FILE, embeddings)
    print(f"Saved embeddings to: {EMBEDDINGS_FILE} (shape: {embeddings.shape})")
    return embeddings

# Monkey-patch pd.to_datetime to support bertopic in pandas 3.0+
_orig_to_datetime = pd.to_datetime
def _patched_to_datetime(*args, **kwargs):
    kwargs.pop('infer_datetime_format', None)
    return _orig_to_datetime(*args, **kwargs)
pd.to_datetime = _patched_to_datetime

def build_bertopic_pipeline() -> Tuple[SentenceTransformer, BERTopic]:
    """Configures deterministic, robust BERTopic pipeline."""
    print("Initializing embedding model (all-MiniLM-L6-v2)...")
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
    
    print("Configuring UMAP and HDBSCAN...")
    umap_model = UMAP(
        n_neighbors=15,
        n_components=5,
        min_dist=0.0,
        metric='cosine',
        random_state=42,
        n_jobs=1
    )
    
    hdbscan_model = HDBSCAN(
        min_cluster_size=25,
        min_samples=10,
        metric='euclidean',
        cluster_selection_method='eom',
        prediction_data=True
    )
    
    vectorizer_model = CountVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        min_df=3,
        max_df=0.6
    )
    
    ctfidf_model = ClassTfidfTransformer(reduce_frequent_words=True)
    
    topic_model = BERTopic(
        embedding_model=embedding_model,
        umap_model=umap_model,
        hdbscan_model=hdbscan_model,
        vectorizer_model=vectorizer_model,
        ctfidf_model=ctfidf_model,
        top_n_words=10,
        verbose=True
    )
    
    return embedding_model, topic_model

def run_modeling():
    df = load_data()
    docs = df['doc_text'].tolist()
    timestamps = df['publication_date'].dt.strftime('%Y-%m-%d').tolist()
    
    embedding_model, topic_model = build_bertopic_pipeline()
    embeddings = get_embeddings(docs, embedding_model)
    
    print("\nFitting BERTopic on publication corpus with precomputed embeddings...")
    topics, probs = topic_model.fit_transform(docs, embeddings=embeddings)
    
    df['topic_id'] = topics
    topic_info = topic_model.get_topic_info()
    print("\nDiscovered Topics Overview:")
    print(topic_info.head(15))
    
    # Compute human-readable descriptive topic labels
    custom_labels = {}
    for idx, row in topic_info.iterrows():
        t_id = row['Topic']
        if t_id == -1:
            custom_labels[t_id] = "Outlier / General AI Literature"
        else:
            top_words = [w for w, _ in topic_model.get_topic(t_id)[:4]]
            custom_labels[t_id] = f"T{t_id}: " + " / ".join(top_words).title()
            
    df['topic_label'] = df['topic_id'].map(custom_labels)
    topic_info['CustomName'] = topic_info['Topic'].map(custom_labels)
    
    # Dynamic Topics Over Time
    print("\nCalculating Dynamic Topics Over Time (2019-2025)...")
    valid_mask = df['publication_date'].notna()
    valid_docs = [docs[i] for i, v in enumerate(valid_mask) if v]
    valid_topics = [topics[i] for i, v in enumerate(valid_mask) if v]
    valid_timestamps = [timestamps[i] for i, v in enumerate(valid_mask) if v]
    
    topics_over_time = topic_model.topics_over_time(
        valid_docs,
        valid_timestamps,
        nr_bins=14,
        evolution_tuning=True,
        global_tuning=True
    )
    
    # Pre-ChatGPT vs Post-ChatGPT Cross-Era Comparison
    print("\nCalculating Era Breakdown (Pre-ChatGPT vs Post-ChatGPT)...")
    era_cross = pd.crosstab(df['topic_id'], df['era'], margins=False)
    if 'Pre-ChatGPT' in era_cross.columns and 'Post-ChatGPT' in era_cross.columns:
        era_cross['Total'] = era_cross['Pre-ChatGPT'] + era_cross['Post-ChatGPT']
        era_cross['Pct_Pre'] = (era_cross['Pre-ChatGPT'] / era_cross['Total'] * 100).round(1)
        era_cross['Pct_Post'] = (era_cross['Post-ChatGPT'] / era_cross['Total'] * 100).round(1)
        era_cross['Shift_Ratio'] = (era_cross['Post-ChatGPT'] / (era_cross['Pre-ChatGPT'] + 1)).round(2)
        era_cross['Topic_Label'] = era_cross.index.map(custom_labels)
    
    # Save artifacts
    print(f"\nSaving enriched dataset to: {OUTPUT_ENRICHED_CSV}")
    df.to_csv(OUTPUT_ENRICHED_CSV, index=False)
    
    print(f"Saving topics summary to: {OUTPUT_TOPICS_SUMMARY}")
    topic_info.to_csv(OUTPUT_TOPICS_SUMMARY, index=False)
    
    print(f"Saving topics over time to: {OUTPUT_TOPICS_OVER_TIME}")
    topics_over_time.to_csv(OUTPUT_TOPICS_OVER_TIME, index=False)
    
    print(f"Saving era comparison to: {OUTPUT_ERA_TOPIC_STATS}")
    era_cross.to_csv(OUTPUT_ERA_TOPIC_STATS)
    
    print("\nBERTopic modeling pipeline completed successfully!")

if __name__ == "__main__":
    from typing import Tuple
    run_modeling()
