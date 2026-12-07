"""Step 3a - Sensitivity of the clustering to HDBSCAN min_cluster_size and UMAP seed.
For each setting: number of topics, outlier share, and stability (mean pairwise
Adjusted Rand Index of non-outlier assignments across 5 UMAP seeds).
Output: data/sensitivity.csv
"""
import itertools, os
import numpy as np, pandas as pd
from umap import UMAP
from hdbscan import HDBSCAN
from sklearn.metrics import adjusted_rand_score

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
E = np.load(os.path.join(DATA, "embeddings_minilm.npy"))
SEEDS = [42, 1, 2, 3, 4]
red = {s: UMAP(n_neighbors=15, n_components=5, min_dist=0.0, metric="cosine", random_state=s).fit_transform(E) for s in SEEDS}
rows = []
for method, mcs in [(m, c) for m in ["eom", "leaf"] for c in [20, 30, 40, 60, 80, 120]]:
    labs = {s: HDBSCAN(min_cluster_size=mcs, min_samples=10, metric="euclidean",
                       cluster_selection_method=method).fit_predict(red[s]) for s in SEEDS}
    aris = []
    for a, b in itertools.combinations(SEEDS, 2):
        keep = (labs[a] >= 0) & (labs[b] >= 0)
        aris.append(adjusted_rand_score(labs[a][keep], labs[b][keep]))
    rows.append({"selection": method, "min_cluster_size": mcs,
                 "n_topics_mean": np.mean([labs[s].max() + 1 for s in SEEDS]),
                 "n_topics_range": f"{min(labs[s].max()+1 for s in SEEDS)}-{max(labs[s].max()+1 for s in SEEDS)}",
                 "outlier_pct_mean": np.mean([(labs[s] < 0).mean() * 100 for s in SEEDS]),
                 "ARI_mean": np.mean(aris), "ARI_min": np.min(aris)})
    print(rows[-1], flush=True)
pd.DataFrame(rows).round(3).to_csv(os.path.join(DATA, "sensitivity.csv"), index=False)
