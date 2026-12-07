"""Step 2 - Exploratory data analysis on the cleaned arXiv set (Dec 2016 - Sep 2026).

Descriptive only (course method: Describe -> Notice -> Limit -> Check).
The before/after-ChatGPT comparison is left for the Results step.
Outputs: outputs/tables/E1..E3, outputs/figures/E1..E5
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from paths import PROCESSED, OUT

TAB, FIG = OUT / "tables", OUT / "figures"
INK, INK2, BLUE, GREY = "#191919", "#666666", "#257de0", "#bdbdbd"
COL = {"Computer science": "#257de0", "Mathematics": "#f47230", "Physics": "#00b894", "Other fields": "#d28e05"}
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#bbbbbb",
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": "#ebebeb",
                     "grid.linewidth": 0.6, "lines.linewidth": 2})
SRC = "Source: arXiv Dataset (Cornell, CC0), cleaned, Dec 2016 - Sep 2026, n = {n:,} papers."

d = pd.read_parquet(PROCESSED / "arxiv_clean.parquet")
N = len(d)
print("papers:", N)


def save(fig, name, note=True):
    if note:
        fig.text(0.01, 0.005, SRC.format(n=N), fontsize=7, color=INK2)
        fig.tight_layout(rect=(0, 0.03, 1, 1))
    else:
        fig.tight_layout()
    fig.savefig(FIG / name, dpi=200)
    plt.close(fig)


# ---------- E1 numeric summary ----------
rows = []
for v, lab in [("n_authors", "Authors per paper"), ("abs_words", "Abstract length (words)"), ("n_cats", "Categories per paper")]:
    s = d[v]
    rows.append({"variable": lab, "n": len(s), "mean": s.mean(), "sd": s.std(), "min": s.min(), "Q1": s.quantile(.25),
                 "median": s.median(), "Q3": s.quantile(.75), "P99": s.quantile(.99), "max": s.max(), "skewness": s.skew()})
e1 = pd.DataFrame(rows).round(2)
e1.to_csv(TAB / "E1_numeric_summary.csv", index=False)

# ---------- E2 categorical summary ----------
f = d.field.value_counts()
e2 = pd.DataFrame({"papers": f, "share_%": (f / N * 100).round(1),
                   "cross_listed_%": (d.groupby("field").is_cross.mean() * 100).round(1),
                   "median_authors": d.groupby("field").n_authors.median(),
                   "median_abstract_words": d.groupby("field").abs_words.median()}).rename_axis("field").reset_index()
e2.to_csv(TAB / "E2_fields.csv", index=False)

top = d.groupby(["primary", "primary_name", "field"]).size().rename("papers").reset_index().nlargest(15, "papers")
top["share_%"] = (top.papers / N * 100).round(2)
top.to_csv(TAB / "E3_top15_categories.csv", index=False)

for name, t in [("E1", e1), ("E2", e2), ("E3", top)]:
    print(f"\n=== {name}\n{t.to_string(index=False)}")

# ---------- figures ----------
# E1: monthly total + 12-month moving average
mon = d.groupby("month").size()
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(mon.index, mon / 1000, color=GREY, lw=1.2, label="Monthly count")
ax.plot(mon.index, mon.rolling(12, center=True).mean() / 1000, color=BLUE, label="12-month moving average")
ax.set_ylabel("New papers per month (thousands)"); ax.set_ylim(0)
ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.set_title("E1. Monthly arXiv submissions, all fields", loc="left", fontsize=11)
save(fig, "E1_monthly_total.png")

# E2: seasonality - each month relative to its year's average
s = mon.to_frame("n")
s["yr"], s["m"] = s.index.year, s.index.month
s = s[s.yr.between(2017, 2025)]
s["rel"] = s.n / s.groupby("yr").n.transform("mean") * 100
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.boxplot([s.loc[s.m == k, "rel"] for k in range(1, 13)], tick_labels=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
           widths=0.5, medianprops={"color": BLUE, "lw": 2}, showfliers=True)
ax.axhline(100, color=INK2, lw=0.8, ls="--")
ax.set_ylabel("Papers in month\n(% of that year's monthly average)")
ax.set_title("E2. Seasonality: submissions by calendar month, 2017-2025", loc="left", fontsize=11)
save(fig, "E2_seasonality.png")

# E3: composition - fields + top 15 categories
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.9]})
ff = e2.set_index("field").loc[list(COL)]
a1.barh(ff.index, ff["share_%"], color=[COL[k] for k in ff.index], height=0.6)
for y, (k, r) in enumerate(ff.iterrows()):
    a1.text(r["share_%"] + 0.8, y, f"{r['share_%']:.1f}%\n({int(r.papers):,})", va="center", fontsize=8, color=INK)
a1.invert_yaxis(); a1.set_xlim(0, 50); a1.set_xlabel("% of all papers"); a1.grid(axis="y", visible=False)
a1.set_title("a. Four field groups", loc="left", fontsize=10)
tt = top.iloc[::-1]
a2.barh([f"{p} - {n}" for p, n in zip(tt.primary, tt.primary_name)], tt["share_%"], color=[COL[k] for k in tt.field], height=0.6)
for y, v in enumerate(tt["share_%"]):
    a2.text(v + 0.1, y, f"{v:.1f}%", va="center", fontsize=8, color=INK)
a2.set_xlabel("% of all papers (primary category)"); a2.grid(axis="y", visible=False); a2.tick_params(axis="y", labelsize=8)
a2.set_title("b. 15 largest primary categories (colour = field group)", loc="left", fontsize=10)
fig.suptitle("E3. What is on arXiv? Field composition", x=0.01, ha="left", fontsize=11)
save(fig, "E3_composition.png")

# E4: distributions of authors and abstract length
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
bins = np.arange(0.5, 31.5, 1)
a1.hist(d.n_authors.clip(upper=30), bins=bins, color=BLUE, edgecolor="white", linewidth=0.5)
q1, md, q3 = d.n_authors.quantile([.25, .5, .75])
a1.axvline(md, color=INK, lw=1, ls="--"); a1.text(8, a1.get_ylim()[1] * 0.8, f"median {md:.0f} [IQR {q1:.0f}-{q3:.0f}]\nmean {d.n_authors.mean():.1f}, max {d.n_authors.max():,}", fontsize=8, color=INK)
a1.set_xlabel("Authors per paper (30+ grouped at 30)"); a1.set_ylabel("Papers")
a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
a1.set_title("a. Authors per paper: strongly right-skewed", loc="left", fontsize=10)
a2.hist(d.abs_words.clip(upper=400), bins=np.arange(0, 405, 10), color="#00b894", edgecolor="white", linewidth=0.5)
q1, md, q3 = d.abs_words.quantile([.25, .5, .75])
a2.axvline(md, color=INK, lw=1, ls="--"); a2.text(md + 8, a2.get_ylim()[1] * 0.9, f"median {md:.0f} [IQR {q1:.0f}-{q3:.0f}]", fontsize=8, color=INK)
a2.set_xlabel("Abstract length in words (400+ grouped at 400)"); a2.set_ylabel("Papers")
a2.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
a2.set_title("b. Abstract length: near-symmetric, few above 300 words", loc="left", fontsize=10)
fig.suptitle("E4. Distributions of paper characteristics", x=0.01, ha="left", fontsize=11)
save(fig, "E4_distributions.png")

# E5: medians by field (boxplots)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
for ax, v, lab in [(a1, "n_authors", "Authors per paper"), (a2, "abs_words", "Abstract length (words)")]:
    bp = ax.boxplot([d.loc[d.field == k, v] for k in COL], vert=False, showfliers=False, widths=0.5, patch_artist=True,
                    tick_labels=list(COL), medianprops={"color": INK, "lw": 1.5})
    for b, c in zip(bp["boxes"], COL.values()):
        b.set_facecolor(c); b.set_alpha(0.55)
    ax.invert_yaxis(); ax.set_xlabel(lab + " (outliers hidden)")
a1.set_title("a. Authors per paper by field", loc="left", fontsize=10)
a2.set_title("b. Abstract length by field", loc="left", fontsize=10); a2.set_yticklabels([])
fig.suptitle("E5. Paper characteristics differ by field", x=0.01, ha="left", fontsize=11)
save(fig, "E5_by_field.png")

print("\nfigures written")
