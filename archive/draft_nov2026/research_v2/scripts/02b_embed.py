"""Step 2b - Sentence embeddings (all-MiniLM-L6-v2, normalised) -> data/embeddings_minilm.npy"""
import os, numpy as np, pandas as pd, torch
from sentence_transformers import SentenceTransformer
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
d = pd.read_csv(os.path.join(DATA, "corpus_clean.csv"))
m = SentenceTransformer("all-MiniLM-L6-v2", device="cuda" if torch.cuda.is_available() else "cpu")
E = m.encode(d.doc.tolist(), batch_size=64, show_progress_bar=True, normalize_embeddings=True)
np.save(os.path.join(DATA, "embeddings_minilm.npy"), E)
