"""Generate IEEE-style (single-column, vector) figures and summary statistics
for the IEEE mini paper. All numbers are computed from data/openalex_with_topics.csv.

Usage (from repo root):  python3 paper_ieee/make_figures.py
"""
import json
import os

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper_ieee", "figs")
os.makedirs(OUT, exist_ok=True)

COL_W = 3.5  # IEEE single column width (in)
PRE, POST = "#8a8f98", "#1f5fbf"  # consistent era colours across figures
mpl.rcParams.update({
    "font.family": "serif", "font.serif": ["STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "pdf.fonttype": 42, "figure.constrained_layout.use": True,
    "figure.constrained_layout.h_pad": 0.02, "figure.constrained_layout.w_pad": 0.02,
})

d = pd.read_csv(os.path.join(ROOT, "data", "openalex_with_topics.csv"))
S = {}  # statistics exported for the paper

# ---------------------------------------------------------------- Fig. 1 (RQ1)
yr = d.groupby(["publication_year", "era"]).size().unstack(fill_value=0)
oa = d.groupby("publication_year").is_oa.mean() * 100
years = yr.index.values
fig, ax = plt.subplots(figsize=(COL_W, 1.9))
ax.bar(years, yr["Pre-ChatGPT"], color=PRE, width=0.7, label="Pre-ChatGPT")
ax.bar(years, yr["Post-ChatGPT"], bottom=yr["Pre-ChatGPT"], color=POST,
       width=0.7, label="Post-ChatGPT")
for x, v in zip(years, yr.sum(1)):
    ax.text(x, v + 15, f"{v}", ha="center", va="bottom", fontsize=6.5)
ax.axvline(2022.5, color="k", lw=0.6, ls="--")
ax.text(2022.42, 760, "ChatGPT\nrelease\n30 Nov 2022", ha="right", va="top", fontsize=6.5)
ax.set_ylabel("Publications (n)")
ax.set_ylim(0, 1000)
ax.set_xticks(years)
ax2 = ax.twinx()
ax2.plot(years, oa.values, color="#c0392b", marker="o", ms=2.5, lw=1,
         label="Open access (%)")
ax2.set_ylim(60, 100)
ax2.set_ylabel("Open access (%)", color="#c0392b")
ax2.tick_params(axis="y", colors="#c0392b")
ax2.spines["right"].set_visible(True)
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="upper left", frameon=False, ncol=1)
fig.savefig(os.path.join(OUT, "fig_volume.pdf"))
plt.close(fig)

S["n"] = len(d)
S["year_counts"] = yr.sum(1).to_dict()
S["era_counts"] = d.era.value_counts().to_dict()
S["oa_by_era"] = (d.groupby("era").is_oa.mean() * 100).round(1).to_dict()
oa_tab = pd.crosstab(d.era, d.is_oa)
chi_oa = stats.chi2_contingency(oa_tab)
S["oa_chi2"] = [round(chi_oa[0], 2), float(f"{chi_oa[1]:.2e}")]
S["field_by_era"] = (pd.crosstab(d.era, d.field, normalize="index") * 100).round(1).to_dict()
S["abstract_words_median"] = float(d.abstract_word_count.median())
S["work_type"] = d.work_type.value_counts().head(5).to_dict()

# ---------------------------------------------------------------- Fig. 3 (RQ2): topic share per year
LAB = {0: "T0 Journals & peer review", 1: "T1 GenAI in education",
       2: "T2 Machine translation / NLP", 4: "T4 LLM QA & RAG"}
share = pd.crosstab(d.publication_year, d.topic_id, normalize="index") * 100
other = share.drop(columns=list(LAB)).sum(1)
fig, ax = plt.subplots(figsize=(COL_W, 2.0))
styles = {0: ("#4d4d4d", "-", "s"), 1: (POST, "-", "o"),
          2: ("#e08214", "--", "^"), 4: ("#1b9e77", ":", "D")}
for t, lab in LAB.items():
    c, ls, m = styles[t]
    ax.plot(years, share[t], color=c, ls=ls, marker=m, ms=2.8, lw=1.1, label=lab)
ax.plot(years, other, color="#bbbbbb", lw=0.9, label="Other topics + outliers")
ax.axvline(2022.5, color="k", lw=0.6, ls="--")
ax.set_ylabel("Share of year's publications (%)")
ax.set_ylim(0, 62)
ax.set_xticks(years)
ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.30),
          columnspacing=1.0, handlelength=2.2)
fig.savefig(os.path.join(OUT, "fig_topic_trend.pdf"))
plt.close(fig)
S["topic_share_by_year"] = share.round(1).to_dict()

# ---------------------------------------------------------------- Fig. 4 (RQ2): era-normalised dumbbell
NAMES = {0: "T0 Journals & peer review", 1: "T1 GenAI in education",
         2: "T2 Machine translation / NLP", 3: "T3 AI in healthcare",
         4: "T4 LLM QA & RAG", 5: "T5 Medical imaging",
         6: "T6 Precision medicine", 7: "T7 Indonesian-language"}
era_share = pd.crosstab(d.topic_id, d.era, normalize="columns") * 100
era_share = era_share.loc[list(NAMES)]
era_share["delta"] = era_share["Post-ChatGPT"] - era_share["Pre-ChatGPT"]
era_share = era_share.sort_values("delta")
fig, ax = plt.subplots(figsize=(COL_W, 2.1))
y = np.arange(len(era_share))
for i, (t, r) in enumerate(era_share.iterrows()):
    ax.plot([r["Pre-ChatGPT"], r["Post-ChatGPT"]], [i, i], color="#cccccc", lw=1.6, zorder=1)
    ax.text(max(r["Pre-ChatGPT"], r["Post-ChatGPT"]) + 1.5, i,
            f"{r['delta']:+.1f} pp", va="center", fontsize=6.5,
            color=POST if r["delta"] > 0 else "#555555")
ax.scatter(era_share["Pre-ChatGPT"], y, color=PRE, s=14, zorder=2, label="Pre-ChatGPT")
ax.scatter(era_share["Post-ChatGPT"], y, color=POST, s=14, zorder=2, label="Post-ChatGPT")
ax.set_yticks(y)
ax.set_yticklabels([NAMES[t] for t in era_share.index])
ax.set_xlabel("Share of era's publications (%)")
ax.set_xlim(0, 60)
ax.legend(frameon=False, loc="center right")
fig.savefig(os.path.join(OUT, "fig_era_shift.pdf"))
plt.close(fig)
S["era_share"] = era_share.round(1).to_dict()
tab = pd.crosstab(d.topic_id[d.topic_id >= 0], d.era[d.topic_id >= 0])
chi = stats.chi2_contingency(tab)
n = tab.values.sum()
S["topic_chi2"] = {"chi2": round(chi[0], 1), "dof": int(chi[2]), "p": float(f"{chi[1]:.1e}"),
                   "cramers_v": round(np.sqrt(chi[0] / (n * (min(tab.shape) - 1))), 3)}
S["outlier_rate"] = round((d.topic_id == -1).mean() * 100, 1)
S["topic_sizes"] = d.topic_id.value_counts().sort_index().to_dict()

# ---------------------------------------------------------------- Fig. 5 (RQ3): discourse markers
text = (d.title.fillna("") + " " + d.abstract.fillna("")).str.lower()
MARKERS = [  # (label, regex, group)
    ("Efficiency / productivity", r"efficien|productiv|time-saving|save time", "Opportunity"),
    ("Feedback", r"\bfeedback", "Opportunity"),
    ("Lit. review / summarising", r"literature review|literature search|summari[sz]", "Opportunity"),
    ("EFL / non-native writers", r"non-native|\befl\b|\besl\b|second language|english as a foreign|l2 writ", "Opportunity"),
    ("Ethics", r"\bethic", "Risk"),
    ("Policy / guidelines", r"polic(?:y|ies)|guideline", "Risk"),
    ("Integrity / plagiarism", r"plagiar|academic integrity|cheat|misconduct", "Risk"),
    ("Hallucination / accuracy", r"hallucinat|fabricat|inaccura|misinformation", "Risk"),
    ("Critical thinking / over-reliance", r"critical thinking|over-?relian|dependen(?:ce|cy) on", "Risk"),
    ("Authorship / disclosure", r"authorship|disclos|co-author|coauthor", "Risk"),
]
rows = []
for lab, rx, g in MARKERS:
    m = text.str.contains(rx, regex=True)
    p = m.groupby(d.era).mean() * 100
    ct = pd.crosstab(d.era, m)
    pval = stats.chi2_contingency(ct)[1]
    rows.append({"label": lab, "group": g, "pre": p["Pre-ChatGPT"], "post": p["Post-ChatGPT"],
                 "n_post": int(m[d.era == "Post-ChatGPT"].sum()), "p": pval})
mk = pd.DataFrame(rows)
mk["ratio"] = mk.post / mk.pre
mk = mk.sort_values(["group", "post"], ascending=[True, True]).reset_index(drop=True)
fig, ax = plt.subplots(figsize=(COL_W, 2.4))
y = np.arange(len(mk))
for i, r in mk.iterrows():
    ax.plot([r.pre, r.post], [i, i], color="#cccccc", lw=1.6, zorder=1)
    ax.text(r.post + 0.8, i, f"×{r.ratio:.1f}", va="center", fontsize=6.5, color=POST)
ax.scatter(mk.pre, y, color=PRE, s=14, zorder=2, label="Pre-ChatGPT")
ax.scatter(mk.post, y, color=POST, s=14, zorder=2, label="Post-ChatGPT")
ax.set_yticks(y)
ax.set_yticklabels(mk.label)
split = (mk.group == "Opportunity").sum() - 0.5
ax.axhline(split, color="k", lw=0.5)
ax.text(31, split - 0.35, "Opportunity markers", ha="right", va="top", fontsize=6.5, style="italic")
ax.text(31, split + 0.35, "Risk markers", ha="right", va="bottom", fontsize=6.5, style="italic")
ax.set_xlabel("Abstracts mentioning marker (% of era)")
ax.set_xlim(0, 31)
ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.0, -0.02))
fig.savefig(os.path.join(OUT, "fig_markers.pdf"))
plt.close(fig)
S["markers"] = mk.round(4).to_dict(orient="records")
genai = text.str.contains(r"chatgpt|large language model|\bllms?\b|generative ai|genai", regex=True)
S["genai_mention_by_era"] = (genai.groupby(d.era).mean() * 100).round(1).to_dict()

with open(os.path.join(OUT, "stats.json"), "w") as f:
    json.dump(S, f, indent=1, default=str)
print(json.dumps(S, indent=1, default=str)[:6000])
