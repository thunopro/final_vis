"""Step 4 - All statistics and figures for RQ1-RQ3.
Outputs: figures/*.pdf (IEEE single-column, vector) and data/stats.json
"""
import json, os
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from scipy import stats
from markers import MARKERS, NOVICE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA, FIG = os.path.join(ROOT, "data"), os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
COL = 3.5
mpl.rcParams.update({
    "font.family": "serif", "font.serif": ["STIXGeneral", "DejaVu Serif"], "mathtext.fontset": "stix",
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "pdf.fonttype": 42, "figure.constrained_layout.use": True,
    "figure.constrained_layout.h_pad": 0.02, "figure.constrained_layout.w_pad": 0.02})
PER = ["Pre", "2023", "2024", "2025"]
PER_LAB = {"Pre": "Pre-ChatGPT\n(2019–Nov 2022)", "2023": "Dec 2022–\n2023", "2024": "2024", "2025": "2025"}
PER_COL = {"Pre": "#9a9a9a", "2023": "#9ecae1", "2024": "#4292c6", "2025": "#08306b"}

TOPIC_LABEL = {
    0: "AI writing tools & feedback", 1: "ChatGPT in HE: perceptions", 2: "ChatGPT for EFL academic writing",
    3: "Publishing ethics & authorship", 4: "AI in teaching & learning", 5: "GenAI adoption in HE",
    6: "Peer review", 7: "ChatGPT in scientific writing", 8: "Academic integrity",
    9: "Clinical ML (off-scope)", 10: "ChatGPT in healthcare", 11: "Plagiarism-detection methods",
    12: "AI in English teaching", 13: "Institutional governance", 14: "Medical writing & journals",
    15: "Assessment redesign", 16: "AI-text detection", 17: "Medical & nursing education",
    18: "Copyright & IP", 19: "Bibliometrics of the field", 20: "Plagiarism behaviour"}
MACRO = {
    "M1 Writing & language support": [0, 2, 12],
    "M2 GenAI in teaching & learning": [1, 4, 5, 17],
    "M3 Integrity, detection & governance": [8, 11, 13, 15, 16, 20],
    "M4 Publishing & research workflow": [3, 6, 7, 14, 19],
    "M5 Adjacent domains / off-scope": [9, 10, 18]}
MACRO_COL = {"M1 Writing & language support": "#1b9e77", "M2 GenAI in teaching & learning": "#7570b3",
             "M3 Integrity, detection & governance": "#d95f02", "M4 Publishing & research workflow": "#1f78b4",
             "M5 Adjacent domains / off-scope": "#b3b3b3"}
T2M = {t: m for m, ts in MACRO.items() for t in ts}

d = pd.read_csv(os.path.join(DATA, "doc_topics.csv"))
d["period"] = np.where(d.era == "Pre-ChatGPT", "Pre", d.publication_year.clip(lower=2023).astype(str))
d["macro"] = d.topic.map(T2M)
ref = json.load(open(os.path.join(DATA, "reference_counts.json")))
S = {"n": len(d), "period_n": d.period.value_counts().reindex(PER).to_dict(),
     "screening": json.load(open(os.path.join(DATA, "screening_log.json")))}

def wilson(k, n, z=1.959964):
    """Wilson score 95% interval for a proportion, in percent."""
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round((c - h) * 100, 1), round((c + h) * 100, 1)]

# ------------------------------------------------------------------ RQ1
years = list(range(2019, 2026))
cnt = d.publication_year.value_counts().reindex(years).fillna(0)
allw = pd.Series({int(k): v for k, v in ref["all_en_articles_with_abstract"].items()}).reindex(years)
aiw = pd.Series({int(k): v for k, v in ref["ai_in_title"].items()}).reindex(years)
per_m = cnt / allw * 1e6
S["rq1"] = {"counts": cnt.astype(int).to_dict(), "per_million": per_m.round(1).to_dict(),
            "growth_2019_2025": {"corpus": round(cnt[2025] / cnt[2019], 1), "ai_titled": round(aiw[2025] / aiw[2019], 1),
                                 "all_works": round(allw[2025] / allw[2019], 2),
                                 "corpus_per_million": round(per_m[2025] / per_m[2019], 1)},
            "ai_share_of_ai_titled_pct": (cnt / aiw * 100).round(2).to_dict()}
# linear pre-trend extrapolation
b, a = np.polyfit(years[:4], cnt[years[:4]].values, 1)
S["rq1"]["pretrend_2025_expected"] = round(a + b * 2025, 1)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(COL, 3.3), height_ratios=[1, 1])
ax1.bar(years, cnt.values, color=[PER_COL["Pre"]] * 4 + [PER_COL["2025"]] * 3, width=0.7)
for x, v in zip(years, cnt.values):
    ax1.text(x, v + 40, f"{int(v):,}", ha="center", va="bottom", fontsize=6.5)
ax1.axvline(2022.5, color="k", lw=0.6, ls="--")
ax1.text(2022.4, 2900, "ChatGPT\n30 Nov 2022", ha="right", va="top", fontsize=6.5)
ax1.set_ylabel("Publications (n)"); ax1.set_ylim(0, 3600); ax1.set_xticks(years)
ax1.set_title("(a) Corpus size per year", fontsize=8, loc="left")
for s, lab, c, ls in [(cnt, "This corpus", "#08306b", "-"), (aiw, "All works with AI term in title", "#d95f02", "--"),
                      (allw, "All English articles/reviews", "#777777", ":")]:
    ax2.plot(years, s / s[2019], color=c, ls=ls, marker="o", ms=2.5, lw=1.1, label=lab)
ax2.set_yscale("log"); ax2.set_ylabel("Growth index (2019 = 1, log)")
ax2.axvline(2022.5, color="k", lw=0.6, ls="--"); ax2.set_xticks(years)
ax2.legend(frameon=False, loc="upper left")
ax2.set_title("(b) Growth relative to the wider literature", fontsize=8, loc="left")
fig.savefig(os.path.join(FIG, "fig_rq1_volume.pdf")); plt.close(fig)

# field mix
top_f = d.field.value_counts().head(4).index.tolist()
d["field4"] = d.field.where(d.field.isin(top_f), "Other")
fm = pd.crosstab(d.period, d.field4, normalize="index").reindex(PER) * 100
fm = fm[top_f + ["Other"]]
S["rq1"]["field_mix"] = fm.round(1).to_dict()
chi_f = stats.chi2_contingency(pd.crosstab(d.period, d.field4))
S["rq1"]["field_chi2"] = {"chi2": round(chi_f[0], 1), "dof": int(chi_f[2]), "p": float(f"{chi_f[1]:.1e}")}
fig, ax = plt.subplots(figsize=(COL, 1.65))
left = np.zeros(len(PER)); fcols = ["#7570b3", "#1b9e77", "#d95f02", "#1f78b4", "#cccccc"]
for f, c in zip(fm.columns, fcols):
    ax.barh(range(len(PER)), fm[f].values, left=left, color=c, label=f, height=0.65)
    for i, v in enumerate(fm[f].values):
        if v >= 7:
            ax.text(left[i] + v / 2, i, f"{v:.0f}", ha="center", va="center", fontsize=6.5,
                    color="white" if c != "#cccccc" else "black")
    left += fm[f].values
ax.set_yticks(range(len(PER))); ax.set_yticklabels([PER_LAB[p].replace("\n", " ") + f" (n={S['period_n'][p]:,})" for p in PER])
ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("Share of period's publications (%)")
fig.legend(*ax.get_legend_handles_labels(), frameon=False, ncol=5, loc="outside upper center", fontsize=6, handlelength=0.9, columnspacing=0.8)
fig.savefig(os.path.join(FIG, "fig_rq1_fields.pdf")); plt.close(fig)

# ------------------------------------------------------------------ RQ2
tp = pd.crosstab(d.topic, d.period).reindex(columns=PER).fillna(0)
share = tp / tp.sum() * 100
chi = stats.chi2_contingency(tp)
n = tp.values.sum()
S["rq2"] = {"chi2": round(chi[0], 1), "dof": int(chi[2]), "p": float(f"{chi[1]:.1e}"),
            "cramers_v": round(np.sqrt(chi[0] / (n * (min(tp.shape) - 1))), 3),
            "topic_share": share.round(1).to_dict(), "topic_n": d.topic.value_counts().sort_index().to_dict()}
# post-era only test (robust to tiny pre-era)
tp_post = tp[["2023", "2024", "2025"]]
chi_p = stats.chi2_contingency(tp_post)
S["rq2"]["post_only"] = {"chi2": round(chi_p[0], 1), "dof": int(chi_p[2]), "p": float(f"{chi_p[1]:.1e}"),
                         "cramers_v": round(np.sqrt(chi_p[0] / (tp_post.values.sum() * 2)), 3)}
mac = pd.crosstab(d.macro, d.period).reindex(columns=PER)
S["rq2"]["macro"] = {m: {p: {"pct": round(mac.loc[m, p] / mac[p].sum() * 100, 1),
                             "ci": wilson(mac.loc[m, p], mac[p].sum())} for p in PER} for m in mac.index}
# robustness: core (non-outlier) assignments only
core = d[d.topic_raw >= 0]
tpc = pd.crosstab(core.topic_raw, core.period).reindex(columns=PER).fillna(0)
sc = tpc / tpc.sum() * 100
S["rq2"]["robust_core_vs_all_spearman"] = {p: round(stats.spearmanr(share[p], sc[p].reindex(share.index).fillna(0))[0], 3) for p in PER}
S["rq2"]["core_n"] = int(len(core))
# peak year per topic (post-era)
S["rq2"]["peak_period"] = share.idxmax(axis=1).to_dict()

# topic map
from umap import UMAP
E = np.load(os.path.join(DATA, "embeddings_minilm.npy"))
xy = UMAP(n_neighbors=15, n_components=2, min_dist=0.1, metric="cosine", random_state=42).fit_transform(E)
fig, ax = plt.subplots(figsize=(COL, 3.0))
for m, c in MACRO_COL.items():
    k = d.macro == m
    ax.scatter(xy[k, 0], xy[k, 1], s=1.2, color=c, alpha=0.45, lw=0, label=m, rasterized=True)
for t in TOPIC_LABEL:
    k = (d.topic_raw == t).values
    if k.sum() == 0:
        k = (d.topic == t).values
    cx, cy = np.median(xy[k, 0]), np.median(xy[k, 1])
    ax.text(cx, cy, f"T{t}", fontsize=6, ha="center", va="center", weight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec=MACRO_COL[T2M[t]], lw=0.6, alpha=0.85))
pre = (d.period == "Pre").values
ax.scatter(xy[pre, 0], xy[pre, 1], s=4, facecolor="none", edgecolor="k", lw=0.35, label="Pre-ChatGPT work")
ax.set_xticks([]); ax.set_yticks([]); ax.spines[["left", "bottom"]].set_visible(False)
lg = ax.legend(frameon=False, fontsize=6, loc="upper center", bbox_to_anchor=(0.5, -0.0), ncol=2, markerscale=4, handletextpad=0.3)
fig.savefig(os.path.join(FIG, "fig_rq2_map.pdf"), dpi=400); plt.close(fig)

# heatmap topic x period, rows grouped by macro theme
order = [t for m in MACRO for t in MACRO[m]]
H = share.loc[order, PER]
fig, ax = plt.subplots(figsize=(COL, 3.9))
im = ax.imshow(H.values, cmap="Blues", aspect="auto", vmin=0, vmax=max(20, H.values.max()))
for i in range(H.shape[0]):
    for j in range(H.shape[1]):
        v = H.values[i, j]
        ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=6, color="white" if v > 11 else "black")
ax.set_xticks(range(4)); ax.set_xticklabels([{"Pre": "Pre", "2023": "2023$^*$", "2024": "2024", "2025": "2025"}[p] + f"\nn={S['period_n'][p]:,}" for p in PER], fontsize=6.5)
ax.xaxis.tick_top()
ax.set_yticks(range(len(order))); ax.set_yticklabels([f"T{t} {TOPIC_LABEL[t]}" for t in order], fontsize=6.5)
for lab, c in zip(ax.get_yticklabels(), [MACRO_COL[T2M[t]] for t in order]):
    lab.set_color("black"); lab.set_bbox(dict(fc=c, alpha=0.18, ec="none", pad=0.6))
pos = 0
for m in MACRO:
    pos += len(MACRO[m])
    if pos < len(order):
        ax.axhline(pos - 0.5, color="white", lw=2)
ax.spines[:].set_visible(False); ax.tick_params(length=0)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02); cb.set_label("% of period's publications", fontsize=6.5)
cb.ax.tick_params(labelsize=6)
fig.savefig(os.path.join(FIG, "fig_rq2_heatmap.pdf")); plt.close(fig)

# ------------------------------------------------------------------ RQ3
text = (d.title.fillna("") + ". " + d.abstract.fillna("")).str.lower()
audit = pd.read_csv(os.path.join(DATA, "marker_audit.csv")).groupby("marker").relevant.mean()
d["novice"] = text.str.contains(NOVICE, regex=True)
rows = []
for lab, rx, g in MARKERS:
    m = text.str.contains(rx, regex=True)
    d["mk_" + lab] = m
    r = {"label": lab, "group": g, "audit_precision": round(audit.get(lab, np.nan), 2)}
    for p in PER:
        k, nn = int(m[d.period == p].sum()), int((d.period == p).sum())
        r[p] = round(k / nn * 100, 1); r[p + "_ci"] = wilson(k, nn)
    r["chi2_p_post_trend"] = float(f"{stats.chi2_contingency(pd.crosstab(d.period[d.period != 'Pre'], m[d.period != 'Pre']))[1]:.1e}")
    r["novice_pct"] = round(m[d.novice].mean() * 100, 1); r["non_novice_pct"] = round(m[~d.novice].mean() * 100, 1)
    rows.append(r)
mk = pd.DataFrame(rows)
S["rq3"] = {"markers": mk.to_dict(orient="records"),
            "novice_share_by_period": (d.groupby("period").novice.mean() * 100).reindex(PER).round(1).to_dict()}
# marker prevalence within macro themes (post era)
post = d[d.period != "Pre"]
S["rq3"]["marker_by_macro_post"] = {lab: (post.groupby("macro")["mk_" + lab].mean() * 100).round(1).to_dict() for lab, _, _ in MARKERS}

fig, ax = plt.subplots(figsize=(COL, 3.0))
grp_order = ["Opportunity", "Risk", "Governance"]
mk["g_ord"] = mk.group.map({g: i for i, g in enumerate(grp_order)})
mk = mk.sort_values(["g_ord", "2025"], ascending=[False, True]).reset_index(drop=True)
y = np.arange(len(mk))
for i, r in mk.iterrows():
    vals = [r[p] for p in PER]
    ax.plot([min(vals), max(vals)], [i, i], color="#dddddd", lw=1.6, zorder=1)
for p in PER:
    ax.scatter(mk[p], y, s=13, color=PER_COL[p], zorder=2, label={"Pre": "Pre-ChatGPT", "2023": "Dec 2022–2023"}.get(p, p),
               edgecolor="k" if p == "Pre" else "none", lw=0.3)
ax.set_yticks(y); ax.set_yticklabels([f"{l} [{a:.1f}]" for l, a in zip(mk.label, mk.audit_precision)], fontsize=6.5)
prev = None
for i, g in enumerate(mk.group):
    if prev is not None and g != prev:
        ax.axhline(i - 0.5, color="k", lw=0.4)
    prev = g
for g in grp_order:
    idx = mk.index[mk.group == g]
    ax.text(47, idx.max(), g, ha="right", va="center", fontsize=6.5, style="italic")
ax.set_xlim(0, 47); ax.set_xlabel("Abstracts mentioning marker (% of period)")
fig.legend(*ax.get_legend_handles_labels(), frameon=False, fontsize=6, loc="outside upper center", ncol=4,
           columnspacing=0.8, handletextpad=0.2)
fig.savefig(os.path.join(FIG, "fig_rq3_markers.pdf")); plt.close(fig)

json.dump(S, open(os.path.join(DATA, "stats.json"), "w"), indent=1, default=str)
print(json.dumps({k: S[k] for k in ["period_n"]}, indent=0))
print(json.dumps(S["rq1"], indent=0, default=str)[:1500])
print({k: v for k, v in S["rq2"].items() if k not in ("topic_share", "macro", "peak_period")})
for m, v in S["rq2"]["macro"].items(): print(m, {p: v[p]["pct"] for p in PER})
print(pd.DataFrame(S["rq3"]["markers"])[["label", "audit_precision"] + PER + ["chi2_p_post_trend", "novice_pct", "non_novice_pct"]].to_string())
print(S["rq3"]["novice_share_by_period"])
