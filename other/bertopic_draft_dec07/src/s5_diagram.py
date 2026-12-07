"""Step 5 — Technique diagrams (course W9: left->right, colour by role, dashed = checks, legend).
F07a architecture with real numbers from this run; F07 worked example on 8 toy abstracts
(real MiniLM embeddings + real c-TF-IDF on the toy texts)."""
import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import PCA
from config import TAB, EMBED_MODEL, PRE, POST, INK, INK2, save

ROLE = {"data": ("#f1f3f6", "#8a8f98"), "method": ("#e8f1fc", PRE), "output": ("#fff1e8", POST),
        "check": ("#e9f8f4", "#00a888")}


def box(ax, x, y, w, h, title, body, role, dashed=False):
    fc, ec = ROLE[role]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec,
                                lw=1.5, ls="--" if dashed else "-"))
    ax.text(x + w / 2, y + h - 0.28, title, ha="center", va="top", fontsize=10, fontweight="bold", color=INK)
    ax.text(x + w / 2, y + h - 0.75, body, ha="center", va="top", fontsize=8.6, color=INK, linespacing=1.35)


def arrow(ax, x0, y0, x1, y1, label=None, dashed=False):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2,
                                                         ls="--" if dashed else "-"))
    if label:
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.16, label, ha="center", fontsize=7.8, color=INK2)


def architecture():
    F = json.loads((TAB / "screening_flow.json").read_text())
    S = json.loads((TAB / "topic_summary.json").read_text())
    fig, ax = plt.subplots(figsize=(15, 6.2)); ax.set_xlim(0, 30); ax.set_ylim(0, 12.4); ax.axis("off")
    W, H, Y = 3.6, 3.6, 6.9
    xs = [0.2, 4.4, 8.6, 12.8, 17.0, 21.2, 25.6]
    spec = [("Data", f"OpenAlex API\n15 phrase queries\n× AI terms\n{F['retrieved']:,} records", "data"),
            ("Preparation", f"dedupe, validity,\nscreening rule\n→ {F['included']:,} papers\n(title + abstract)", "data"),
            ("1 Embed", f"MiniLM sentence\nencoder\neach paper →\n384 numbers", "method"),
            ("2 Reduce (UMAP)", "384 → 5 dims,\nkeeps neighbours\nclose", "method"),
            ("3 Cluster (HDBSCAN)", f"dense groups =\ntopics; sparse =\noutliers\n→ {S['n_topics']} topics", "method"),
            ("4 Describe (c-TF-IDF)", "words that are\nfrequent in a topic\nbut rare elsewhere", "method"),
            ("Outputs", f"topic labels,\nshares Pre vs Post,\ntopics over time\n{S['n_sig']} topics changed\n(BH q<0.05)", "output")]
    for x, (t, b, r) in zip(xs, spec):
        box(ax, x, Y, W if t != "Outputs" else 4.1, H, t, b, r)
    labels = ["JSON", f"{F['included']:,} texts", f"{F['included']:,}×384", f"{F['included']:,}×5", "topic id", "words"]
    for i in range(6):
        arrow(ax, xs[i] + W, Y + H / 2, xs[i + 1], Y + H / 2, labels[i])
    ax.add_patch(FancyBboxPatch((8.4, Y - 0.35), 16.6, H + 1.25, boxstyle="round,pad=0.02,rounding_size=0.2",
                                fc="none", ec=PRE, lw=1, ls=":"))
    ax.text(16.7, Y + H + 0.55, "BERTopic", ha="center", fontsize=11, fontweight="bold", color=PRE)
    checks = [(2.2, "V1 Corpus audit", "random papers read\nby hand → precision\nof screening rule"),
              (10.6, "V3 Stability", "5 random seeds:\nsame groups?\nsame direction?"),
              (19.0, "V2 Topic quality", "NPMI coherence,\ndiversity vs LDA\nbaseline"),
              (25.8, "V4 Robustness", "other encoder, cluster\nsize, outliers kept,\nwithout 2025")]
    for x, t, b in checks:
        box(ax, x, 0.6, 3.9, 3.3, t, b, "check", dashed=True)
        arrow(ax, x + 1.95, 3.9, x + 1.95, Y - 0.05, dashed=True)
    ax.legend(handles=[Patch(fc=ROLE[r][0], ec=ROLE[r][1], label=l) for r, l in
                       [("data", "Data / preparation"), ("method", "Method step"), ("output", "Output"), ("check", "Validation check (dashed)")]],
              loc="upper left", fontsize=8.5, ncol=4, bbox_to_anchor=(0, 1.02))
    ax.set_title("Technique architecture — input → BERTopic → outputs, with validation checks (numbers from this study)",
                 y=1.04)
    save(fig, "F07a_architecture")


TOY = ["ChatGPT helps students draft and polish academic writing",
       "Large language models improve grammar and writing of manuscripts",
       "Using ChatGPT to write a research paper introduction",
       "Detecting AI-generated text in student essays and plagiarism",
       "Plagiarism detectors fail on ChatGPT-generated text",
       "Academic integrity policies for AI-generated plagiarism",
       "Machine learning to screen citations for systematic reviews",
       "Automating literature screening in systematic reviews with NLP"]
GROUP = [0, 0, 0, 1, 1, 1, 2, 2]
GCOL = ["#00b894", POST, PRE]


def worked_example():
    from sentence_transformers import SentenceTransformer
    e = SentenceTransformer(EMBED_MODEL, device="cpu").encode(TOY, normalize_embeddings=True)
    xy = PCA(2, random_state=0).fit_transform(e)
    cv = CountVectorizer(stop_words="english"); X = cv.fit_transform(TOY).toarray(); vocab = cv.get_feature_names_out()
    G = np.array([X[np.array(GROUP) == g].sum(0) for g in range(3)])           # class-term matrix
    tf = G / G.sum(1, keepdims=True); A = G.sum() / 3
    ctfidf = tf * np.log(1 + A / G.sum(0))                                      # BERTopic c-TF-IDF
    fig, axes = plt.subplots(1, 4, figsize=(16, 4.6), gridspec_kw=dict(width_ratios=[1.5, 1, 1, 1.15]))
    ax = axes[0]; ax.axis("off"); ax.set_title("1  Eight toy abstracts", fontsize=11)
    for i, t in enumerate(TOY):
        ax.text(0, 1 - i * 0.125, f"d{i+1}  {t}", fontsize=8.2, va="top", transform=ax.transAxes, wrap=True)
    ax = axes[1]; ax.set_title("2  Embed → 2-D: similar meaning = close", fontsize=11)
    ax.scatter(xy[:, 0], xy[:, 1], s=60, color=INK2)
    for i, (a, b) in enumerate(xy): ax.text(a + 0.02, b + 0.02, f"d{i+1}", fontsize=8.5)
    ax.set_xticks([]); ax.set_yticks([])
    ax = axes[2]; ax.set_title("3  Cluster: dense groups = topics", fontsize=11)
    for g in range(3):
        m = np.array(GROUP) == g
        ax.scatter(xy[m, 0], xy[m, 1], s=60, color=GCOL[g])
    for i, (a, b) in enumerate(xy): ax.text(a + 0.02, b + 0.02, f"d{i+1}", fontsize=8.5)
    ax.set_xticks([]); ax.set_yticks([])
    ax = axes[3]; ax.axis("off"); ax.set_title("4  c-TF-IDF: words that name each topic", fontsize=11)
    names = ["Topic A (writing aid)", "Topic B (integrity)", "Topic C (review screening)"]
    for g in range(3):
        top = ctfidf[g].argsort()[::-1][:4]
        ax.text(0, 0.95 - g * 0.32, names[g], color=GCOL[g], fontsize=10, fontweight="bold", transform=ax.transAxes, va="top")
        ax.text(0, 0.86 - g * 0.32, ",  ".join(f"{vocab[j]} {ctfidf[g, j]:.2f}" for j in top), fontsize=8.6,
                transform=ax.transAxes, va="top")
    ax.text(0, 0.0, "Then: share of papers per topic,\nPre vs Post ChatGPT → RQ2", fontsize=9, color=INK2, transform=ax.transAxes)
    fig.suptitle("Worked example — how BERTopic turns abstracts into named topics (real MiniLM embeddings and c-TF-IDF; grouping illustrative)",
                 x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.02)
    save(fig, "F07_worked_example")


if __name__ == "__main__":
    architecture(); worked_example()
