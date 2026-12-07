"""Step 4 — Model validation (kiểm định mô hình).
V1 Corpus validity: manual relevance audit of a random sample (precision of the screening rule).
V2 Topic quality: NPMI coherence and topic diversity, BERTopic vs an LDA baseline with the same k.
V3 Stability: 5 UMAP seeds -> ARI with the main partition, agreement of the pre/post change direction.
V4 Robustness of the RQ2 conclusion: other embedding model, smaller/larger min_cluster_size,
   outliers not reassigned, excluding 2025 (indexing lag).
Outputs: tables validation_*.csv, figures F13–F14.
"""
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import adjusted_rand_score
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
from config import PROC, TAB, SEED, PRE, POST, INK, INK2, save
from topiclib import embeddings, fit, STOP, MIN_CLUSTER
from s3_topics import change_table
from labels import LABELS


def npmi_coherence(topic_words, X, vocab_index, top=10):
    Xb = (X > 0).astype(np.float32).tocsc(); N = Xb.shape[0]
    df = np.asarray(Xb.sum(0)).ravel()
    scores = []
    for ws in topic_words:
        idx = [vocab_index[w] for w in ws[:top] if w in vocab_index]
        vals = []
        for i in range(len(idx)):
            for j in range(i + 1, len(idx)):
                a, b = idx[i], idx[j]
                co = Xb[:, a].multiply(Xb[:, b]).sum()
                if co == 0:
                    vals.append(-1.0); continue
                pij, pi, pj = co / N, df[a] / N, df[b] / N
                vals.append(np.log(pij / (pi * pj)) / -np.log(pij))
        scores.append(np.mean(vals) if vals else np.nan)
    return np.array(scores)


def diversity(topic_words, top=10):
    allw = [w for ws in topic_words for w in ws[:top]]
    return len(set(allw)) / len(allw)


def map_change(ref, other, period, ch_ref):
    """For each reference topic, find the topic in `other` sharing most documents, and compare the
    pre/post change direction of significant reference topics."""
    m = pd.crosstab(pd.Series(ref, name="ref"), pd.Series(other, name="oth"))
    m = m.drop(index=-1, errors="ignore").drop(columns=-1, errors="ignore")
    keep = other != -1
    ch_o = change_table(other[keep], period[keep])
    rows = []
    for t in ch_ref.index:
        if t not in m.index: continue
        o = m.loc[t].idxmax(); jac = m.loc[t, o] / ((ref == t).sum() + (other == o).sum() - m.loc[t, o])
        rows.append(dict(topic=t, match=o, jaccard=jac, d_ref=ch_ref.loc[t, "diff_pp"], d_oth=ch_o.loc[o, "diff_pp"],
                         sig_ref=ch_ref.loc[t, "q_bh"] < 0.05))
    r = pd.DataFrame(rows)
    s = r[r["sig_ref"]]
    return dict(matched_jaccard=round(r["jaccard"].median(), 2),
                sign_agree=round(100 * (np.sign(s["d_ref"]) == np.sign(s["d_oth"])).mean(), 0),
                corr_change=round(np.corrcoef(r["d_ref"], r["d_oth"])[0, 1], 2))


def main():
    c = pd.read_pickle(PROC / "corpus.pkl")
    dt = pd.read_pickle(PROC / "doc_topics.pkl")
    ref, period = dt["topic"].values, dt["period"].values
    ch_ref = pd.read_csv(TAB / "topic_change.csv", index_col=0)
    emb = embeddings(c["text"])
    out = {}

    # ---------- V2 coherence & diversity vs LDA ----------
    words = pd.read_csv(TAB / "topic_words_auto.csv")
    bt_words = [w.split(", ") for w in words["top_words"]]
    k = len(bt_words)
    cv = CountVectorizer(stop_words=STOP, ngram_range=(1, 2), min_df=5, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z-]{2,}\b")
    X = cv.fit_transform(c["text"]); vocab = {w: i for i, w in enumerate(cv.get_feature_names_out())}
    lda = LatentDirichletAllocation(n_components=k, random_state=SEED, learning_method="batch", max_iter=30, n_jobs=-1).fit(X)
    fn = cv.get_feature_names_out()
    lda_words = [[fn[i] for i in comp.argsort()[::-1][:10]] for comp in lda.components_]
    q = pd.DataFrame({"model": ["BERTopic", "LDA (same k)"],
                      "npmi_mean": [np.nanmean(npmi_coherence(bt_words, X, vocab)), np.nanmean(npmi_coherence(lda_words, X, vocab))],
                      "diversity": [diversity(bt_words), diversity(lda_words)], "k": [k, k]}).round(3)
    q.to_csv(TAB / "validation_quality.csv", index=False)
    per_topic = pd.DataFrame({"topic": words["topic"], "npmi": npmi_coherence(bt_words, X, vocab)})
    per_topic.to_csv(TAB / "validation_topic_npmi.csv", index=False)
    print(q)

    # ---------- V3 seeds, V4 robustness ----------
    specs = []
    texts = c["text"]
    for s in [1, 2, 3, 4, 5]:
        _, _, f = fit(texts, emb, seed=s)
        specs.append(("V3 seed %d" % s, f, period))
    _, raw0, _ = fit(texts, emb, reduce_outliers=False); specs.append(("V4 outliers kept (-1)", raw0, period))
    for mc in [MIN_CLUSTER // 2, MIN_CLUSTER * 2]:
        _, _, f = fit(texts, emb, min_cluster=mc); specs.append((f"V4 min_cluster_size={mc}", f, period))
    emb2 = embeddings(texts, "all-MiniLM-L12-v2")
    _, _, f = fit(texts, emb2); specs.append(("V4 embedding MiniLM-L12", f, period))
    rows = []
    for name, f, per in specs:
        ok = (ref != -1) & (f != -1)
        r = dict(spec=name, n_topics=len(set(f) - {-1}), outlier_pct=round(100 * (f == -1).mean(), 1),
                 ARI=round(adjusted_rand_score(ref[ok], f[ok]), 2))
        r.update(map_change(ref, f, per, ch_ref)); rows.append(r)
    # excluding 2025: refit not needed — recompute change on the main partition without 2025
    m25 = (dt["year"] != 2025).values & (ref != -1)
    ch25 = change_table(ref[m25], period[m25])
    sig = ch_ref[ch_ref["q_bh"] < 0.05].index
    rows.append(dict(spec="V4 exclude 2025 papers", n_topics=len(set(ref) - {-1}), outlier_pct=np.nan, ARI=1.0,
                     matched_jaccard=1.0, sign_agree=round(100 * (np.sign(ch_ref.loc[sig, "diff_pp"]) == np.sign(ch25.reindex(sig)["diff_pp"])).mean(), 0),
                     corr_change=round(np.corrcoef(ch_ref["diff_pp"], ch25.reindex(ch_ref.index)["diff_pp"].fillna(0))[0, 1], 2)))
    v = pd.DataFrame(rows); v.to_csv(TAB / "validation_stability.csv", index=False); print(v)
    fig_quality(q, per_topic)
    fig_stability(v)


def fig_quality(q, per_topic):
    fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.6), gridspec_kw=dict(width_ratios=[1, 1, 1.6]))
    for ax, col, ttl in [(axes[0], "npmi_mean", "Coherence (mean NPMI, higher = better)"),
                         (axes[1], "diversity", "Diversity (unique top words)")]:
        ax.bar(q["model"], q[col], color=[PRE, "#c9ced6"], width=0.55)
        for i, v in enumerate(q[col]): ax.text(i, v, f"{v:.3f}", ha="center", va="bottom", fontsize=9)
        ax.set_title(ttl, fontsize=10); ax.grid(axis="x", visible=False)
        ax.axhline(0, color=INK2, lw=0.8)
    p = per_topic.copy(); p["label"] = p["topic"].map(lambda t: LABELS.get(int(t), f"T{t}")); p = p.sort_values("npmi")
    ax = axes[2]; ax.barh(p["label"], p["npmi"], color=PRE, height=0.6)
    ax.axvline(0, color=INK2, lw=0.8); ax.tick_params(axis="y", labelsize=7); ax.grid(axis="y", visible=False)
    ax.set_title("NPMI per BERTopic topic", fontsize=10)
    fig.suptitle("V2 — Topic quality: BERTopic vs LDA baseline on the same corpus and vocabulary",
                 x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.04)
    save(fig, "F13_topic_quality")


def fig_stability(v):
    fig, axes = plt.subplots(1, 2, figsize=(11, 0.38 * len(v) + 1.6), sharey=True)
    yy = np.arange(len(v))[::-1]
    axes[0].barh(yy, v["ARI"], color=PRE, height=0.6)
    axes[0].set_xlim(0, 1); axes[0].set_title("Same documents grouped together? (ARI vs main run)", fontsize=10)
    for y, a in zip(yy, v["ARI"]): axes[0].text(a + 0.01, y, f"{a:.2f}", va="center", fontsize=8.5)
    axes[1].barh(yy, v["sign_agree"], color=POST, height=0.6)
    axes[1].set_xlim(0, 105); axes[1].set_title("Same direction of pre→post change?\n(% of significant topics)", fontsize=10)
    for y, a in zip(yy, v["sign_agree"]): axes[1].text(a + 1, y, f"{a:.0f}%", va="center", fontsize=8.5)
    axes[0].set_yticks(yy, v["spec"], fontsize=8.5)
    for ax in axes: ax.grid(axis="y", visible=False)
    fig.suptitle("V3–V4 — Stability and robustness of topics and of the RQ2 conclusion",
                 x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.03)
    save(fig, "F14_stability")


if __name__ == "__main__":
    main()
