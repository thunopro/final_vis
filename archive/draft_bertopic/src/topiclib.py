"""BERTopic pipeline used by the main run and every validation re-run (identical settings)."""
import numpy as np
import pandas as pd
from umap import UMAP
from hdbscan import HDBSCAN
from bertopic import BERTopic
from bertopic.vectorizers import ClassTfidfTransformer
from bertopic.representation import MaximalMarginalRelevance
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from config import PROC, SEED, EMBED_MODEL

STOP = list(ENGLISH_STOP_WORDS | {
    "study", "studies", "paper", "papers", "article", "articles", "results", "result", "using", "used", "use",
    "based", "also", "however", "approach", "approaches", "method", "methods", "findings", "analysis", "new",
    "different", "including", "related", "provide", "provides", "present", "proposed", "aim", "aims", "et", "al",
    "potential", "significant", "various", "role", "current", "future", "research", "researchers",
    "ai", "artificial", "intelligence", "2019", "2020", "2021", "2022", "2023", "2024", "2025"})
MIN_CLUSTER = 40


def embeddings(texts, model=EMBED_MODEL):
    path = PROC / f"emb_{model}.npy"
    if path.exists():
        e = np.load(path)
        if len(e) == len(texts):
            return e
    from sentence_transformers import SentenceTransformer
    e = SentenceTransformer(model, device="cpu").encode(list(texts), batch_size=64, show_progress_bar=False,
                                                        normalize_embeddings=True)
    np.save(path, e); return e


def build(seed=SEED, min_cluster=MIN_CLUSTER):
    return BERTopic(
        umap_model=UMAP(n_neighbors=15, n_components=5, min_dist=0.0, metric="cosine", random_state=seed),
        hdbscan_model=HDBSCAN(min_cluster_size=min_cluster, min_samples=10, metric="euclidean",
                              cluster_selection_method="eom", prediction_data=True),
        vectorizer_model=CountVectorizer(stop_words=STOP, ngram_range=(1, 2), min_df=5,
                                         token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z-]{2,}\b"),
        ctfidf_model=ClassTfidfTransformer(reduce_frequent_words=True),
        representation_model=MaximalMarginalRelevance(diversity=0.3),
        calculate_probabilities=False, verbose=False)


def fit(texts, emb, seed=SEED, min_cluster=MIN_CLUSTER, reduce_outliers=True):
    """Returns (model, raw topics, final topics). Outliers (-1) are reassigned to the nearest topic
    by embedding similarity (threshold 0.3); the raw assignment is kept for the sensitivity check."""
    m = build(seed, min_cluster)
    raw, _ = m.fit_transform(list(texts), emb)
    final = raw
    if reduce_outliers:
        final = m.reduce_outliers(list(texts), raw, strategy="embeddings", embeddings=emb, threshold=0.3)
    return m, np.array(raw), np.array(final)


def shares(topics, period):
    t = pd.crosstab(pd.Series(topics, name="topic"), pd.Series(period, name="period"))
    t = t.reindex(columns=["Pre", "Post"]).fillna(0)
    return t, t / t.sum()
