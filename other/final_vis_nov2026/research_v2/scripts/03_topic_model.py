"""Step 3 - Final BERTopic model (configuration chosen from 03a_sensitivity.py).

Embeddings : all-MiniLM-L6-v2 (384-d, L2-normalised), title + abstract
UMAP       : n_neighbors=15, n_components=5, min_dist=0, cosine, random_state=42
HDBSCAN    : min_cluster_size=60, min_samples=10, leaf selection  (ARI=0.986 across 5 seeds)
c-TF-IDF   : 1-2-grams, min_df=5, English + domain stop-words, reduce_frequent_words
Outliers   : kept as topic -1 in `topic_raw`; re-assigned to nearest topic by embedding
             similarity in `topic` (BERTopic.reduce_outliers, strategy='embeddings').
Dynamics   : topics_over_time on publication year.
Outputs    : data/doc_topics.csv, data/topic_info.csv, data/topics_over_time.csv,
             data/topic_hierarchy.csv
"""
import os
import numpy as np, pandas as pd
from bertopic import BERTopic
from bertopic.vectorizers import ClassTfidfTransformer
from hdbscan import HDBSCAN
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from umap import UMAP

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
d = pd.read_csv(os.path.join(DATA, "corpus_clean.csv"))
E = np.load(os.path.join(DATA, "embeddings_minilm.npy"))
docs = d.doc.tolist()

DOMAIN_STOP = {"ai", "artificial", "intelligence", "study", "studies", "research", "paper", "use",
               "using", "used", "results", "findings", "based", "article", "analysis", "aims",
               "approach", "potential", "significant", "new", "role", "impact", "however", "also"}
vec = CountVectorizer(stop_words=list(ENGLISH_STOP_WORDS | DOMAIN_STOP), ngram_range=(1, 2), min_df=5)
model = BERTopic(
    embedding_model=SentenceTransformer("all-MiniLM-L6-v2"),
    umap_model=UMAP(n_neighbors=15, n_components=5, min_dist=0.0, metric="cosine", random_state=42),
    hdbscan_model=HDBSCAN(min_cluster_size=60, min_samples=10, cluster_selection_method="leaf",
                          prediction_data=True),
    vectorizer_model=vec,
    ctfidf_model=ClassTfidfTransformer(reduce_frequent_words=True),
    top_n_words=10, calculate_probabilities=False, verbose=False)
topics_raw, _ = model.fit_transform(docs, embeddings=E)
d["topic_raw"] = topics_raw
topics = model.reduce_outliers(docs, topics_raw, strategy="embeddings", embeddings=E)
d["topic"] = topics
model.update_topics(docs, topics=topics, vectorizer_model=vec,
                    ctfidf_model=ClassTfidfTransformer(reduce_frequent_words=True))

info = model.get_topic_info()
info["n_core"] = info.Topic.map(pd.Series(topics_raw).value_counts())
reps = {t: [x for x in model.get_representative_docs(t)] if t in model.get_representative_docs() else []
        for t in info.Topic}
info["rep_titles"] = info.Topic.map(lambda t: " || ".join(r.split(". ")[0][:140] for r in reps.get(t, [])))
info.to_csv(os.path.join(DATA, "topic_info.csv"), index=False)

tot = model.topics_over_time(docs, d.publication_year.astype(int).tolist(), global_tuning=True, evolution_tuning=True)
tot.to_csv(os.path.join(DATA, "topics_over_time.csv"), index=False)
hier = model.hierarchical_topics(docs)
hier.to_csv(os.path.join(DATA, "topic_hierarchy.csv"), index=False)
d.drop(columns=["doc"]).to_csv(os.path.join(DATA, "doc_topics.csv"), index=False)

pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 200)
print("outlier share (raw):", round((np.array(topics_raw) == -1).mean() * 100, 1))
print(info[["Topic", "Count", "n_core", "Representation"]].to_string())
print(hier[["Parent_ID", "Parent_Name", "Child_Left_Name", "Child_Right_Name", "Distance"]].tail(12).to_string())
