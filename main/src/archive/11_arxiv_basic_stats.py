"""Feasibility run: basic descriptive statistics on the full arXiv metadata (course methods only).

Windows (36 months each, same calendar months):
  earlier  = 2016-12 .. 2019-11   (baseline growth)
  pre      = 2019-12 .. 2022-11   (before ChatGPT, released 30 Nov 2022)
  post     = 2022-12 .. 2025-11   (after ChatGPT)
Methods: counts, % with denominators, % change, percentage-point (pp) differences,
median [IQR], two-sided Mann-Whitney U. Descriptive only, no causal claim.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy.stats import mannwhitneyu
from paths import INTERIM, OUT

TAB, FIG = OUT / "tables", OUT / "figures"
CHATGPT = pd.Timestamp("2022-11-30")
GROUP4 = {"cs": "Computer science", "math": "Mathematics", "physics": "Physics"}
COL = {"Computer science": "#257de0", "Mathematics": "#f47230", "Physics": "#00b894", "Other fields": "#d28e05"}
INK, INK2 = "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#bbbbbb", "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e8e8e8", "grid.linewidth": 0.6, "lines.linewidth": 2})

m = pd.read_parquet(INTERIM / "arxiv_meta.parquet")
m["month"] = m["v1"].dt.to_period("M")
m["year"] = m["v1"].dt.year
m["field"] = m["group"].map(GROUP4).fillna("Other fields")
m["window"] = np.select(
    [m.month.between(pd.Period("2016-12"), pd.Period("2019-11")),
     m.month.between(pd.Period("2019-12"), pd.Period("2022-11")),
     m.month.between(pd.Period("2022-12"), pd.Period("2025-11"))],
    ["earlier", "pre", "post"], default="")
print("papers:", len(m), "| last v1:", m.v1.max())
LAST_FULL = pd.Period("2026-09")  # snapshot ends 22 Oct 2026 -> Oct is partial
out = {}

# ---------- RQ1  volume ----------
yr = m[m.year.between(2017, 2026)].groupby("year").agg(
    papers=("id", "size"),
    cs_share=("group", lambda s: (s == "cs").mean() * 100),
    llm_share=("mentions_llm", lambda s: s.mean() * 100),
    authors_median=("n_authors", "median"))
yr["yoy_growth_%"] = yr.papers.pct_change() * 100
yr.loc[2026, "yoy_growth_%"] = np.nan  # partial year
yr = yr.round(1).reset_index()
yr["note"] = np.where(yr.year == 2026, "Jan-22 Oct only", "")
yr.to_csv(TAB / "T1_yearly_overview.csv", index=False)
out["T1"] = yr

monthly = m[(m.month >= pd.Period("2016-12")) & (m.month <= LAST_FULL)].groupby(["month", "field"]).size().unstack(fill_value=0)
monthly["All"] = monthly.sum(axis=1)

rows = []
for f in ["All", *COL]:
    s = monthly[f]
    e, a, b = (s[(s.index >= pd.Period(x)) & (s.index <= pd.Period(y))] for x, y in
               [("2016-12", "2019-11"), ("2019-12", "2022-11"), ("2022-12", "2025-11")])
    u = mannwhitneyu(b, a, alternative="two-sided")
    rows.append({"field": f, "earlier_total": e.sum(), "pre_total": a.sum(), "post_total": b.sum(),
                 "growth_earlier_to_pre_%": (a.sum() / e.sum() - 1) * 100,
                 "growth_pre_to_post_%": (b.sum() / a.sum() - 1) * 100,
                 "pre_monthly_median": a.median(), "post_monthly_median": b.median(),
                 "share_pre_%": a.sum() / monthly["All"][a.index].sum() * 100,
                 "share_post_%": b.sum() / monthly["All"][b.index].sum() * 100,
                 "MannWhitney_p_monthly_counts": u.pvalue})
t2 = pd.DataFrame(rows)
t2["share_change_pp"] = t2["share_post_%"] - t2["share_pre_%"]
t2 = t2.round(2)
t2.to_csv(TAB / "T2_pre_post_by_field.csv", index=False)
out["T2"] = t2

pp = m[m.window.isin(["pre", "post"])]
cat = pd.crosstab(pp.primary, pp.window)
share = cat / cat.sum() * 100
t3 = pd.DataFrame({"papers_pre": cat["pre"], "papers_post": cat["post"],
                   "share_pre_%": share["pre"], "share_post_%": share["post"]})
t3["change_pp"] = t3["share_post_%"] - t3["share_pre_%"]
t3 = pd.concat([t3.nlargest(10, "change_pp"), t3.nsmallest(5, "change_pp")]).round(2).reset_index()
t3.to_csv(TAB / "T3_categories_biggest_share_change.csv", index=False)
out["T3"] = t3

# ---------- RQ2  thematic focus: LLM mentions ----------
t4 = (m[m.year.between(2019, 2026)].pivot_table(index="year", columns="field", values="mentions_llm", aggfunc="mean") * 100)
t4["All"] = m[m.year.between(2019, 2026)].groupby("year").mentions_llm.mean() * 100
t4 = t4.round(2).reset_index()
t4.to_csv(TAB / "T4_llm_mention_share_by_year.csv", index=False)
out["T4"] = t4

# ---------- RQ3  writing style + authorship ----------
wcols = [c for c in m.columns if c.startswith("w_")]
t5 = (m[m.year.between(2019, 2026)].groupby("year")[wcols].mean() * 100).T
t5["ratio_2025_vs_2022"] = t5[2025] / t5[2022]
t5.index = t5.index.str[2:]
t5 = t5.round(3).reset_index(names="word")
t5.to_csv(TAB / "T5_style_words_share_of_abstracts.csv", index=False)
out["T5"] = t5

rows = []
for var in ["n_authors", "abs_words", "n_cats"]:
    a, b = pp.loc[pp.window == "pre", var], pp.loc[pp.window == "post", var]
    q = lambda s: f"{s.median():.0f} [{s.quantile(.25):.0f}-{s.quantile(.75):.0f}]"
    rows.append({"variable": var, "pre_median[IQR]": q(a), "post_median[IQR]": q(b),
                 "pre_mean": round(a.mean(), 2), "post_mean": round(b.mean(), 2),
                 "n_pre": len(a), "n_post": len(b),
                 "MannWhitney_p": mannwhitneyu(a, b, alternative="two-sided").pvalue})
t6 = pd.DataFrame(rows)
t6.to_csv(TAB / "T6_paper_characteristics_pre_post.csv", index=False)
out["T6"] = t6

for k, v in out.items():
    print(f"\n=== {k}\n{v.to_string(index=False)}")

# ---------- figures ----------
def mark_chatgpt(ax):
    ax.axvline(CHATGPT, color=INK2, lw=1, ls="--")
    ax.text(CHATGPT, ax.get_ylim()[1], " ChatGPT\n (30 Nov 2022)", va="top", fontsize=8, color=INK2)

x = monthly.index.to_timestamp()
fig, ax = plt.subplots(figsize=(8, 4))
for f, c in COL.items():
    ax.plot(x, monthly[f] / 1000, color=c)
    ax.text(x[-1] + pd.Timedelta(days=20), monthly[f].iloc[-3:].mean() / 1000, f, color=INK, fontsize=8, va="center")
ax.set_ylabel("New papers per month (thousands)")
ax.set_title("F1. Monthly arXiv submissions by field, Dec 2016 - Sep 2026", loc="left", fontsize=11)
ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.set_xlim(x[0], x[-1] + pd.Timedelta(days=500)); ax.set_ylim(0)
mark_chatgpt(ax)
fig.text(0.01, 0.01, "Source: arXiv Dataset (Cornell, CC0), snapshot 27 Oct 2026; n = first-version date.", fontsize=7, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(FIG / "F1_monthly_by_field.png", dpi=200); plt.close(fig)

g = t2.set_index("field")
fig, ax = plt.subplots(figsize=(7, 4.4))
fl = list(COL)
yy = np.arange(len(fl))
ax.barh(yy + 0.2, g.loc[fl, "growth_earlier_to_pre_%"], 0.38, color="#bdbdbd", label="Dec 2016-Nov 2019 -> Dec 2019-Nov 2022")
ax.barh(yy - 0.2, g.loc[fl, "growth_pre_to_post_%"], 0.38, color=[COL[f] for f in fl], label="Dec 2019-Nov 2022 -> Dec 2022-Nov 2025 (after ChatGPT)")
for i, f in enumerate(fl):
    for off, col in [(0.2, "growth_earlier_to_pre_%"), (-0.2, "growth_pre_to_post_%")]:
        ax.text(g.loc[f, col] + 1, i + off, f"{g.loc[f, col]:.0f}%", va="center", fontsize=8, color=INK)
ax.set_yticks(yy, fl); ax.invert_yaxis(); ax.axvline(0, color=INK2, lw=0.8)
ax.set_xlabel("Growth in number of papers vs previous 36 months (%)"); ax.grid(axis="y", visible=False)
ax.legend(fontsize=7.5, frameon=False, loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=1)
ax.set_title("F2. Growth before vs after ChatGPT, by field", loc="left", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "F2_growth_before_after.png", dpi=200); plt.close(fig)

lm = m[(m.month >= pd.Period("2019-01")) & (m.month <= LAST_FULL)].pivot_table(index="month", columns="field", values="mentions_llm", aggfunc="mean") * 100
fig, ax = plt.subplots(figsize=(8, 4))
for f, c in COL.items():
    ax.plot(lm.index.to_timestamp(), lm[f], color=c)
    yoff = {"Physics": 1.2, "Mathematics": -0.4}.get(f, 0)
    ax.text(lm.index[-1].to_timestamp() + pd.Timedelta(days=20), lm[f].iloc[-3:].mean() + yoff, f, fontsize=8, va="center", color=INK)
ax.set_ylabel("% of new papers mentioning LLM / ChatGPT / GPT-3/4")
ax.set_title("F3. Share of papers mentioning large language models, by field", loc="left", fontsize=11)
ax.set_xlim(right=lm.index[-1].to_timestamp() + pd.Timedelta(days=420)); ax.set_ylim(0)
mark_chatgpt(ax)
fig.tight_layout(); fig.savefig(FIG / "F3_llm_mentions.png", dpi=200); plt.close(fig)

wm = m[(m.month >= pd.Period("2019-01")) & (m.month <= LAST_FULL)].groupby("month")[["w_delve", "w_showcase", "w_underscore", "w_CONTROL_results"]].mean()
wm = wm / wm[wm.index.year == 2022].mean() * 100  # index: 2022 average = 100
fig, ax = plt.subplots(figsize=(8, 4))
for (cname, lab), c in zip([("w_delve", "delve"), ("w_showcase", "showcase"), ("w_underscore", "underscore"), ("w_CONTROL_results", "results (control word)")],
                           ["#257de0", "#f47230", "#00b894", "#888888"]):
    ax.plot(wm.index.to_timestamp(), wm[cname], color=c)
    ax.text(wm.index[-1].to_timestamp() + pd.Timedelta(days=20), wm[cname].iloc[-3:].mean(), lab, fontsize=8, va="center", color=INK)
ax.set_yscale("log"); ax.set_ylabel("Share of abstracts using the word\n(index, 2022 average = 100, log scale)")
ax.set_title("F4. 'LLM-style' words in arXiv abstracts", loc="left", fontsize=11)
ax.set_xlim(right=wm.index[-1].to_timestamp() + pd.Timedelta(days=420))
mark_chatgpt(ax)
fig.tight_layout(); fig.savefig(FIG / "F4_style_words.png", dpi=200); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 3.6))
data = [pp.loc[pp.window == w, "n_authors"].clip(upper=30) for w in ["pre", "post"]]
ax.boxplot(data, vert=False, showfliers=False, widths=0.5, tick_labels=["Before\nDec 2019-Nov 2022", "After\nDec 2022-Nov 2025"],
           medianprops={"color": "#257de0", "lw": 2})
ax.set_xlabel("Authors per paper (whiskers 1.5 IQR, outliers hidden)")
ax.set_title("F5. Authors per paper before vs after ChatGPT", loc="left", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "F5_authors_boxplot.png", dpi=200); plt.close(fig)
print("\nfigures written to", FIG)
