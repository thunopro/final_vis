"""Step 3 — BERTopic main run + Results (RQ2) and interpretation frame (RQ3).
Outputs: data/processed/doc_topics.pkl, model/, tables topic_info.csv, topic_change.csv,
topics_over_time.csv, topic_words_pre_post.csv; figures F08–F12; interactive HTML.
"""
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm
from umap import UMAP
from config import PROC, TAB, FIG, ROOT, SEED, PRE, POST, INK, INK2, CAT, save
from topiclib import embeddings, fit, shares
from labels import LABELS, THEME, THEME_ORDER, THEME_COLOR


def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p)
    q = np.empty(n); q[o] = np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1)


def change_table(topics, period):
    cnt, sh = shares(topics, period)
    n1, n2 = cnt["Pre"].sum(), cnt["Post"].sum()
    p1, p2 = sh["Pre"], sh["Post"]
    pp = (cnt["Pre"] + cnt["Post"]) / (n1 + n2)
    z = (p2 - p1) / np.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    out = pd.DataFrame({"n_pre": cnt["Pre"].astype(int), "n_post": cnt["Post"].astype(int),
                        "share_pre": 100 * p1, "share_post": 100 * p2, "diff_pp": 100 * (p2 - p1),
                        "ci_lo": 100 * (p2 - p1 - 1.96 * se), "ci_hi": 100 * (p2 - p1 + 1.96 * se),
                        "z": z, "p": 2 * norm.sf(np.abs(z)),
                        "cohen_h": 2 * np.arcsin(np.sqrt(p2)) - 2 * np.arcsin(np.sqrt(p1))})
    out["q_bh"] = bh(out["p"].values)
    return out


def main():
    c = pd.read_pickle(PROC / "corpus.pkl")
    emb = embeddings(c["text"])
    model, raw, final = fit(c["text"], emb)
    info = model.get_topic_info()
    words = {t: [w for w, _ in model.get_topic(t)][:10] for t in info["Topic"] if t != -1}
    n_topics = len(words)
    print("topics", n_topics, "raw outliers %.1f%%" % (100 * (raw == -1).mean()),
          "final outliers %.1f%%" % (100 * (final == -1).mean()))
    for t, w in words.items():
        print(t, (final == t).sum(), ", ".join(w[:8]))
    # keep the auto labels so new topics are visible even before manual naming
    pd.DataFrame({"topic": list(words), "top_words": [", ".join(w) for w in words.values()]}).to_csv(
        TAB / "topic_words_auto.csv", index=False)
    model.save(ROOT / "outputs" / "model", serialization="safetensors", save_ctfidf=True,
               save_embedding_model=False)
    xy = UMAP(n_neighbors=15, n_components=2, min_dist=0.1, metric="cosine", random_state=SEED).fit_transform(emb)
    dt = c[["id", "doi", "title", "year", "date", "period", "field", "source", "cited"]].copy()
    dt["topic_raw"], dt["topic"], dt["x"], dt["y"] = raw, final, xy[:, 0], xy[:, 1]
    dt.to_pickle(PROC / "doc_topics.pkl")

    if not LABELS:
        print("No manual labels yet — fill src/labels.py and re-run."); return
    lab = lambda t: LABELS.get(int(t), f"T{t}")
    ch = change_table(final[final != -1], c["period"].values[final != -1])
    ch["label"] = [lab(t) for t in ch.index]; ch["theme"] = [THEME.get(int(t), "Other") for t in ch.index]
    ch["top_words"] = [", ".join(words[t][:8]) for t in ch.index]
    ch = ch.sort_values("diff_pp")
    ch.round(4).to_csv(TAB / "topic_change.csv")

    # topics over time (yearly shares) + representation change pre vs post (BERTopic topics_over_time)
    tot = pd.crosstab(dt["year"], dt["topic"], normalize="index").mul(100)
    tot = tot.drop(columns=-1, errors="ignore"); tot.to_csv(TAB / "topics_over_time.csv")
    rep = model.topics_over_time(list(c["text"]), list(c["period"].map({"Pre": 0, "Post": 1})), nr_bins=None,
                                 global_tuning=True, evolution_tuning=True)
    rep["period"] = rep["Timestamp"].map({0: "Pre", 1: "Post"})
    rep[["Topic", "period", "Words", "Frequency"]].to_csv(TAB / "topic_words_pre_post.csv", index=False)

    figures(dt, ch, tot, rep, words, lab, model)
    # interactive BERTopic views for the repo
    try:
        model.visualize_topics().write_html(FIG / "interactive_intertopic_map.html")
        model.visualize_hierarchy().write_html(FIG / "interactive_hierarchy.html")
        model.visualize_barchart(top_n_topics=n_topics, n_words=8).write_html(FIG / "interactive_topic_words.html")
    except Exception as e:
        print("interactive skipped:", e)
    summary = dict(n_docs=len(c), n_topics=n_topics, raw_outlier_pct=round(100 * (raw == -1).mean(), 1),
                   final_outlier_pct=round(100 * (final == -1).mean(), 1),
                   n_sig=int((ch["q_bh"] < 0.05).sum()), n_up=int(((ch["q_bh"] < 0.05) & (ch["diff_pp"] > 0)).sum()),
                   n_down=int(((ch["q_bh"] < 0.05) & (ch["diff_pp"] < 0)).sum()))
    (TAB / "topic_summary.json").write_text(json.dumps(summary, indent=1))
    print(summary); print(ch[["label", "share_pre", "share_post", "diff_pp", "q_bh"]].round(2))


def figures(dt, ch, tot, rep, words, lab, model):
    # F08 document map coloured by theme
    d = dt[dt["topic"] != -1]
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.scatter(dt.loc[dt["topic"] == -1, "x"], dt.loc[dt["topic"] == -1, "y"], s=2, color="#dddddd", lw=0)
    for th in THEME_ORDER:
        s = d[d["topic"].map(lambda t: THEME.get(int(t), "Other")) == th]
        ax.scatter(s["x"], s["y"], s=3, color=THEME_COLOR[th], lw=0, alpha=0.55, label=th)
    for t, g in d.groupby("topic"):
        ax.text(g["x"].median(), g["y"].median(), lab(t), fontsize=7.5, ha="center", va="center", color=INK,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values(): s.set_visible(False)
    ax.legend(markerscale=5, loc="lower left", fontsize=9, title="Interpretive theme (RQ3)")
    ax.set_title("Topic map: each dot is a paper, placed by meaning (2-D UMAP of abstract embeddings)")
    save(fig, "F08_topic_map")

    # F09 prevalence change pre -> post (main RQ2 figure)
    k = ch.copy(); yy = np.arange(len(k))
    fig, ax = plt.subplots(figsize=(10, 0.36 * len(k) + 1.6))
    sig = k["q_bh"] < 0.05
    ax.hlines(yy, k["share_pre"], k["share_post"], color="#c9ced6", lw=2.5)
    ax.scatter(k["share_pre"], yy, color=PRE, s=40, zorder=3, label="Pre-ChatGPT (≤ Nov 2022)")
    ax.scatter(k["share_post"], yy, color=POST, s=40, zorder=3, label="Post-ChatGPT")
    for i, (_, r) in enumerate(k.iterrows()):
        ax.text(max(r.share_pre, r.share_post) + 0.4, i, f"{r.diff_pp:+.1f} pp" + ("" if r.q_bh < 0.05 else "  (n.s.)"),
                va="center", fontsize=8, color=INK if r.q_bh < 0.05 else INK2)
    ax.set_yticks(yy, [f"{r.label}" for _, r in k.iterrows()], fontsize=8.5)
    for tl, (_, r) in zip(ax.get_yticklabels(), k.iterrows()):
        tl.set_color(THEME_COLOR.get(r.theme, INK))
    ax.set_xlabel("% of papers in the period assigned to the topic"); ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", fontsize=8.5)
    ax.set_title("RQ2 — Which themes grew and shrank after ChatGPT (share of papers, BH-adjusted tests)")
    save(fig, "F09_prevalence_change")

    # F10 topics over time: small multiples, 6 largest movers
    movers = list(k.sort_values("diff_pp").index[:3]) + list(k.sort_values("diff_pp").index[-3:][::-1])
    fig, axes = plt.subplots(2, 3, figsize=(11, 5.4), sharex=True)
    for ax, t in zip(axes.ravel(), movers):
        s = tot[t] if t in tot else pd.Series(0, index=tot.index)
        col = POST if k.loc[t, "diff_pp"] > 0 else PRE
        ax.plot(s.index, s.values, color=col, lw=2, marker="o", ms=4)
        ax.axvline(2022.9, color=INK2, ls="--", lw=0.8)
        ax.set_title(lab(t), fontsize=9.5); ax.set_ylim(0, max(1, s.max() * 1.25))
        ax.set_xticks([2019, 2021, 2023, 2025])
    axes[0, 0].set_ylabel("% of papers that year"); axes[1, 0].set_ylabel("% of papers that year")
    fig.suptitle("Topics over time: the three largest gains (top) and declines (bottom)", x=0.01, ha="left",
                 fontsize=12, fontweight="bold")
    # reorder rows: gains on top
    save(fig, "F10_topics_over_time")

    # F11 theme-level shares by year (RQ3 frame)
    th = dt[dt["topic"] != -1].assign(theme=lambda x: x["topic"].map(lambda t: THEME.get(int(t), "Other")))
    ty = pd.crosstab(th["year"], th["theme"], normalize="index").mul(100).reindex(columns=THEME_ORDER).fillna(0)
    ty.to_csv(TAB / "theme_by_year.csv")
    fig, ax = plt.subplots(figsize=(9, 4))
    for t in THEME_ORDER:
        ax.plot(ty.index, ty[t], color=THEME_COLOR[t], lw=2.2, marker="o", ms=4)
        ax.text(2025.15, ty[t].iloc[-1], t, color=INK, fontsize=8.5, va="center")
    ax.axvline(2022.9, color=INK2, ls="--", lw=0.8)
    ax.set_xlim(2018.7, 2027.3); ax.set_ylabel("% of papers that year")
    ax.set_title("RQ3 — Opportunity and challenge themes both grew; method-centred AI research shrank")
    save(fig, "F11_theme_trends")

    # F12 topic similarity (cosine of topic embeddings), hierarchical order
    from scipy.cluster.hierarchy import linkage, leaves_list
    te = np.array(model.topic_embeddings_)[1:] if -1 in model.get_topic_info()["Topic"].values else np.array(model.topic_embeddings_)
    ids = [t for t in sorted(words)]
    te = te[:len(ids)]
    te = te / np.linalg.norm(te, axis=1, keepdims=True); S = te @ te.T
    o = leaves_list(linkage(te, "average", metric="cosine"))
    S = S[np.ix_(o, o)]; names = [lab(ids[i]) for i in o]
    fig, ax = plt.subplots(figsize=(8.5, 7.5))
    im = ax.imshow(S, cmap="Blues", vmin=max(0, S[np.triu_indices_from(S, 1)].min()), vmax=1)
    ax.set_xticks(range(len(names)), names, rotation=90, fontsize=7.5); ax.set_yticks(range(len(names)), names, fontsize=7.5)
    for tl, i in zip(ax.get_yticklabels(), o): tl.set_color(THEME_COLOR.get(THEME.get(ids[i], "Other"), INK))
    for tl, i in zip(ax.get_xticklabels(), o): tl.set_color(THEME_COLOR.get(THEME.get(ids[i], "Other"), INK))
    ax.grid(False); fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02, label="Cosine similarity of topic centroids")
    ax.set_title("Topic similarity: related themes sit in blocks")
    save(fig, "F12_topic_similarity")


if __name__ == "__main__":
    main()
