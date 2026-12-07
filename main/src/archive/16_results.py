"""Step 4 - Results, findings and validation for RQ1-RQ3 (basic statistics only).

Periods (equal Dec-Nov windows): earlier Dec16-Nov19 | before Dec19-Nov22 | after Dec22-Nov25 | extension Dec25-Sep26.
Statistics: counts, % with denominators, % change, pp change, ratios, median [IQR], two-sided Mann-Whitney U on
monthly values (36 before vs 36 after months).
Outputs: outputs/tables/R*.csv, V*.csv ; outputs/figures/R*.png
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy.stats import mannwhitneyu
from paths import PROCESSED, INTERIM, OUT

TAB, FIG = OUT / "tables", OUT / "figures"
INK, INK2, GREY = "#191919", "#666666", "#9a9a9a"
COL = {"Computer science": "#257de0", "Mathematics": "#f47230", "Physics": "#00b894", "Other fields": "#d28e05"}
PCOL = {"before": "#9fc3ee", "after": "#257de0", "extension": "#0b3f7a"}
CHATGPT = pd.Timestamp("2022-11-30")
E, B, A, X = "earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)", "extension (Dec25-Sep26)"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#bbbbbb",
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": "#ebebeb",
                     "grid.linewidth": 0.6, "lines.linewidth": 2})

d = pd.read_parquet(PROCESSED / "arxiv_clean.parquet")
w = pd.read_parquet(INTERIM / "arxiv_word_flags.parquet")
d = d.merge(w, on="id", how="left")
STY = [c for c in w.columns if c.startswith("s_")]
CTL = [c for c in w.columns if c.startswith("c_")]
d["any_style"] = d[STY].any(axis=1)
N = len(d)
SRC = f"Source: arXiv Dataset (Cornell, CC0), cleaned, n = {N:,} papers. Dashed line: ChatGPT release (30 Nov 2022)."
print("papers", N, "| word flags missing:", d[STY[0]].isna().sum())


def save(fig, name):
    fig.text(0.01, 0.005, SRC, fontsize=7, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / name, dpi=200)
    plt.close(fig)


def chatgpt_line(ax, label=True):
    ax.axvline(CHATGPT, color=INK2, lw=1, ls="--")
    if label:
        ax.text(CHATGPT, ax.get_ylim()[1], " ChatGPT", va="top", fontsize=8, color=INK2)


def end_labels(ax, series: dict, colors: dict, fmt=lambda v: "", min_gap=None):
    """Direct labels at line ends, nudged apart so they do not overlap."""
    items = sorted(((s.iloc[-3:].mean(), k) for k, s in series.items()), reverse=True)
    lo, hi = ax.get_ylim()
    gap = min_gap or (hi - lo) * 0.06
    placed = []
    for y, k in items:
        if placed and placed[-1] - y < gap:
            y = placed[-1] - gap
        placed.append(y)
        s = series[k]
        ax.text(s.index[-1] + pd.Timedelta(days=25), y, f"{k}{fmt(s.iloc[-1])}", fontsize=8, va="center", color=INK)


def mw(a, b):
    return mannwhitneyu(a, b, alternative="two-sided").pvalue


monthly = d.groupby(["month", "field"]).size().unstack(fill_value=0)
monthly["All"] = monthly.sum(axis=1)
pm = d.groupby("month").period.first()
res = {}

# =====================================================================  RQ1
yr = d[d.year <= 2026].groupby("year").agg(papers=("id", "size"))
for f in COL:
    yr[f + " %"] = d[d.year <= 2026].groupby("year").field.apply(lambda s, f=f: (s == f).mean() * 100)
yr["growth vs previous year %"] = yr.papers.pct_change() * 100
yr = yr[yr.index >= 2017].round(1)
yr.loc[[2017, 2026], "growth vs previous year %"] = np.nan  # 2016 has only Dec; 2026 partial
yr = yr.reset_index()
yr["note"] = np.where(yr.year == 2026, "Jan-Sep only", "")
yr.to_csv(TAB / "R1a_yearly.csv", index=False)

rows = []
for f in ["All", *COL]:
    s = monthly[f]
    e, b, a = (s[pm.reindex(s.index) == p] for p in (E, B, A))
    rows.append({"field": f, "earlier": e.sum(), "before": b.sum(), "after": a.sum(),
                 "growth earlier->before %": (b.sum() / e.sum() - 1) * 100,
                 "growth before->after %": (a.sum() / b.sum() - 1) * 100,
                 "share before %": b.sum() / monthly["All"][b.index].sum() * 100,
                 "share after %": a.sum() / monthly["All"][a.index].sum() * 100,
                 "median monthly before": b.median(), "median monthly after": a.median(),
                 "MW p (36 vs 36 months)": mw(b, a)})
r1 = pd.DataFrame(rows)
r1["share change pp"] = r1["share after %"] - r1["share before %"]
r1["acceleration pp"] = r1["growth before->after %"] - r1["growth earlier->before %"]
r1 = r1.round(3)
r1.to_csv(TAB / "R1b_before_after_by_field.csv", index=False)

pp_ = d[d.period.isin([B, A])]
ct = pd.crosstab([pp_.primary, pp_.primary_name, pp_.field], pp_.period)
sh = ct / ct.sum() * 100
r1c = pd.DataFrame({"papers before": ct[B], "papers after": ct[A], "share before %": sh[B], "share after %": sh[A]})
r1c["change pp"] = r1c["share after %"] - r1c["share before %"]
r1c = pd.concat([r1c.nlargest(10, "change pp"), r1c.nsmallest(6, "change pp")]).round(2).reset_index()
r1c.to_csv(TAB / "R1c_category_share_change.csv", index=False)
res.update(R1a=yr, R1b=r1, R1c=r1c)

# R1 figure a: monthly by field
x = monthly.index
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ser = {}
for f, c in COL.items():
    ax.plot(x, monthly[f] / 1000, color=c)
    ser[f] = (monthly[f] / 1000)
ax.set_ylim(0); ax.set_xlim(x[0], x[-1] + pd.Timedelta(days=480))
end_labels(ax, ser, COL)
ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.set_ylabel("New papers per month (thousands)")
ax.set_title("R1a. Monthly submissions by field, Dec 2016 - Sep 2026", loc="left", fontsize=11)
chatgpt_line(ax)
save(fig, "R1a_monthly_by_field.png")

# R1 figure b: growth earlier->before vs before->after
g = r1.set_index("field")
order = ["All", *COL]
fig, ax = plt.subplots(figsize=(7.5, 4.4))
yy = np.arange(len(order))
ax.barh(yy - 0.2, g.loc[order, "growth earlier->before %"], 0.38, color="#c9c9c9", label="Dec16-Nov19 -> Dec19-Nov22 (baseline)")
ax.barh(yy + 0.2, g.loc[order, "growth before->after %"], 0.38, color=[COL.get(k, INK2) for k in order], label="Dec19-Nov22 -> Dec22-Nov25 (after ChatGPT)")
for i, k in enumerate(order):
    for off, c in [(-0.2, "growth earlier->before %"), (0.2, "growth before->after %")]:
        ax.text(g.loc[k, c] + 1, i + off, f"{g.loc[k, c]:.0f}%", va="center", fontsize=8, color=INK)
ax.set_yticks(yy, ["All arXiv", *COL]); ax.invert_yaxis(); ax.grid(axis="y", visible=False)
ax.set_xlabel("Growth in papers vs previous 36 months (%)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color="#c9c9c9"), plt.Rectangle((0, 0), 1, 1, color="#257de0")],
          ["Dec16-Nov19 -> Dec19-Nov22 (baseline)", "Dec19-Nov22 -> Dec22-Nov25 (after ChatGPT, coloured by field)"],
          frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.45, -0.17))
ax.set_title("R1b. Growth after ChatGPT compared with the baseline window", loc="left", fontsize=11)
save(fig, "R1b_growth_vs_baseline.png")

# R1 figure c: category share change (pp)
q = r1c.sort_values("change pp")
fig, ax = plt.subplots(figsize=(8.5, 5))
ax.barh([f"{p} - {n}" for p, n in zip(q.primary, q.primary_name)], q["change pp"],
        color=[COL[f] for f in q.field], height=0.62)
for i, v in enumerate(q["change pp"]):
    ax.text(v + (0.05 if v >= 0 else -0.05), i, f"{v:+.2f}", va="center", ha="left" if v >= 0 else "right", fontsize=8, color=INK)
ax.axvline(0, color=INK2, lw=0.8); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", labelsize=8)
ax.set_xlim(q["change pp"].min() - 0.6, q["change pp"].max() + 0.5)
ax.set_xlabel("Change in share of all papers, after vs before ChatGPT (pp)")
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in COL.values()]
ax.legend(handles, COL.keys(), frameon=False, fontsize=8, loc="lower right")
ax.set_title("R1c. Categories with the largest share changes", loc="left", fontsize=11)
save(fig, "R1c_category_share_change.png")

# =====================================================================  RQ2
per = d.groupby("period")[STY + CTL + ["any_style"]].mean() * 100
r2 = per.T[[E, B, A, X]]
r2.columns = ["earlier %", "before %", "after %", "extension %"]
r2["after/before"] = r2["after %"] / r2["before %"]
r2["extension/after"] = r2["extension %"] / r2["after %"]
yrs = d[d.year <= 2026].groupby("year")[STY + CTL].mean()
r2["peak year"] = yrs.idxmax().reindex(r2.index)
r2["type"] = ["style" if i.startswith("s_") else ("control" if i.startswith("c_") else "composite") for i in r2.index]
r2.index = [i[2:] if i[:2] in ("s_", "c_") else "ANY of 20 style words" for i in r2.index]
r2 = r2.sort_values(["type", "after/before"], ascending=[False, False]).round(3).rename_axis("word").reset_index()
r2.to_csv(TAB / "R2a_words_by_period.csv", index=False)

comp = d.groupby(["month", "field"]).any_style.mean().unstack() * 100
comp["All"] = d.groupby("month").any_style.mean() * 100
comp_nollm = d[~d.mentions_llm].groupby("month").any_style.mean() * 100
rows = []
for f in ["All", *COL]:
    s = comp[f]
    b, a, xx = (s[pm.reindex(s.index) == p] for p in (B, A, X))
    peak = s.rolling(3, center=True).mean().idxmax()
    rows.append({"field": f, "before median %": b.median(), "after median %": a.median(), "extension median %": xx.median(),
                 "change pp (after-before)": a.median() - b.median(), "MW p before vs after": mw(b, a),
                 "change pp (extension-after)": xx.median() - a.median(), "MW p after vs extension": mw(a, xx),
                 "peak month (3-mo avg)": peak.strftime("%Y-%m")})
s = comp_nollm
b, a, xx = (s[pm.reindex(s.index) == p] for p in (B, A, X))
rows.append({"field": "All, papers NOT mentioning LLMs", "before median %": b.median(), "after median %": a.median(),
             "extension median %": xx.median(), "change pp (after-before)": a.median() - b.median(), "MW p before vs after": mw(b, a),
             "change pp (extension-after)": xx.median() - a.median(), "MW p after vs extension": mw(a, xx),
             "peak month (3-mo avg)": s.rolling(3, center=True).mean().idxmax().strftime("%Y-%m")})
r2b = pd.DataFrame(rows).round(4)
r2b.to_csv(TAB / "R2b_style_composite_tests.csv", index=False)
res.update(R2a=r2, R2b=r2b)

# R2 figure a: composite share by field + control
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ser = {}
for f, c in COL.items():
    ax.plot(comp.index, comp[f], color=c)
    ser[f] = comp[f]
ax.plot(comp_nollm.index, comp_nollm, color=INK, lw=1.2, ls=":")
ax.set_ylim(0); ax.set_xlim(comp.index[0], comp.index[-1] + pd.Timedelta(days=480))
ser["All, no LLM mention (dotted)"] = comp_nollm
end_labels(ax, ser, COL)
ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.set_ylabel("% of abstracts with at least one\nof 20 'LLM-style' words")
ax.set_title("R2a. Abstracts using LLM-style vocabulary, by field", loc="left", fontsize=11)
chatgpt_line(ax)
save(fig, "R2a_style_composite.png")

# R2 figure b: after/before ratio per word (dot plot, log), controls in grey
q = r2[r2.type != "composite"].sort_values("after/before")
fig, ax = plt.subplots(figsize=(7.5, 6.2))
yy = np.arange(len(q))
ax.scatter(q["after/before"], yy, s=40, color=[GREY if t == "control" else "#257de0" for t in q.type], zorder=3)
ax.scatter(q["extension/after"] * q["after/before"], yy, s=40, facecolors="none", edgecolors=[GREY if t == "control" else "#f47230" for t in q.type], zorder=3)
for i, (r_, e_) in enumerate(zip(q["after/before"], q["extension/after"] * q["after/before"])):
    ax.plot([r_, e_], [i, i], color="#cccccc", lw=1, zorder=1)
ax.set_xscale("log"); ax.axvline(1, color=INK2, lw=0.8)
ax.set_yticks(yy, [f"{wd} ({t})" if t == "control" else wd for wd, t in zip(q.word, q.type)]); ax.tick_params(axis="y", labelsize=8)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"x{v:g}"))
ax.grid(axis="y", visible=False)
ax.set_xlabel("Share of abstracts using the word, relative to BEFORE period (log scale)")
ax.scatter([], [], color="#257de0", label="after (Dec22-Nov25) / before")
ax.scatter([], [], facecolors="none", edgecolors="#f47230", label="extension (Dec25-Sep26) / before")
ax.scatter([], [], color=GREY, label="control words (expected ~x1)")
ax.legend(frameon=False, fontsize=8, loc="lower right")
ax.set_title("R2b. How much each word rose after ChatGPT - and whether it lasted", loc="left", fontsize=11)
save(fig, "R2b_word_ratios.png")

# R2 figure c: rise and fall of selected words (index 2019-2022 before period = 100)
sel = ["s_delve", "s_underscore", "s_showcase", "s_comprehensive", "c_results"]
wm = d.groupby("month")[sel].mean()
base = wm[pm.reindex(wm.index) == B].mean()
wi = (wm / base * 100).rolling(3, center=True, min_periods=1).mean()
cols = {"s_delve": "#257de0", "s_underscore": "#00b894", "s_showcase": "#f47230", "s_comprehensive": "#d28e05", "c_results": GREY}
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ser = {}
for c in sel:
    ax.plot(wi.index, wi[c], color=cols[c])
    ser[c[2:] + (" (control)" if c.startswith("c_") else "")] = wi[c]
ax.set_yscale("log"); ax.set_xlim(wi.index[0], wi.index[-1] + pd.Timedelta(days=480))
ax.axhline(100, color=INK2, lw=0.6)
nudge = {"comprehensive": 1.18, "results (control)": 0.85}
for k, v in ser.items():
    ax.text(v.index[-1] + pd.Timedelta(days=25), v.iloc[-2] * nudge.get(k, 1), k, fontsize=8, va="center", color=INK)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.set_ylabel("Share of abstracts using the word\n(index: before-period average = 100, log scale)")
ax.set_title("R2c. Rise and fall: selected words, 3-month average", loc="left", fontsize=11)
chatgpt_line(ax)
save(fig, "R2c_rise_and_fall.png")

# =====================================================================  RQ3
G8 = {"cs": "Computer science", "stat": "Statistics", "eess": "Electrical eng. & systems", "econ": "Economics",
      "q-fin": "Quantitative finance", "q-bio": "Quantitative biology", "physics": "Physics", "math": "Mathematics"}
d["g8"] = d.group.map(G8)
lm = d.groupby(["month", "g8"]).mentions_llm.mean().unstack() * 100
lm3 = lm.rolling(3, min_periods=3).mean()
after_m = lm3.index[lm3.index > CHATGPT]
rows = []
for gname in G8.values():
    s = lm[gname]
    b, a, xx = (s[pm.reindex(s.index) == p] for p in (B, A, X))
    sub = d[d.g8 == gname]
    row = {"group": gname, "papers": len(sub),
           "before %": sub[sub.period == B].mentions_llm.mean() * 100, "after %": sub[sub.period == A].mentions_llm.mean() * 100,
           "extension %": sub[sub.period == X].mentions_llm.mean() * 100,
           "LLM papers after": int(sub[sub.period == A].mentions_llm.sum()), "MW p (monthly before vs after)": mw(b, a)}
    for thr in (1, 5, 10):
        hit = lm3.loc[after_m, gname][lm3.loc[after_m, gname] >= thr]
        row[f"months to {thr}%"] = ((hit.index[0].year - 2022) * 12 + hit.index[0].month - 11) if len(hit) else np.nan
    rows.append(row)
r3 = pd.DataFrame(rows).sort_values("extension %", ascending=False).round(3)
r3.to_csv(TAB / "R3a_llm_spread_by_group.csv", index=False)

llm = d[d.mentions_llm & (d.year >= 2023)]
r3b = llm.groupby("year").agg(llm_papers=("id", "size"),
                              primary_not_cs_pct=("group", lambda s: (s != "cs").mean() * 100))
r3b["of which cross-listed to cs %"] = llm[llm.group != "cs"].groupby("year").is_cs_cross.mean() * 100
r3b = r3b.round(1).reset_index()
r3b.to_csv(TAB / "R3b_llm_papers_outside_cs.csv", index=False)
res.update(R3a=r3, R3b=r3b)

# R3 figure a: monthly LLM share, 8 groups, log scale small multiples-free: two panels
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
c8 = {"Computer science": "#257de0", "Statistics": "#6a4ce2", "Electrical eng. & systems": "#00b894", "Economics": "#ee7fac",
      "Quantitative finance": "#d28e05", "Quantitative biology": "#008a17", "Physics": "#00a888", "Mathematics": "#f47230"}
show = ["Computer science", "Statistics", "Economics", "Electrical eng. & systems", "Physics", "Mathematics"]
c6 = dict(zip(show, ["#257de0", "#6a4ce2", "#ee7fac", "#00b894", "#9a9a9a", "#f47230"]))
z = lm3[lm3.index >= "2021-01-01"]
for gname in show:
    a1.plot(z.index, z[gname].clip(lower=0.03), color=c6[gname], lw=1.8)
a1.set_yscale("log"); a1.set_ylim(0.03, 60)
a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}%"))
for thr in (1, 5):
    a1.axhline(thr, color="#cccccc", lw=0.8, ls=":")
a1.set_xlim(z.index[0], z.index[-1] + pd.Timedelta(days=500))
last = {g: z[g].iloc[-1] for g in show}
ys = sorted(((np.log10(max(v, 0.03)), g) for g, v in last.items()), reverse=True)
placed = []
for y, g in ys:
    if placed and placed[-1] - y < 0.16:
        y = placed[-1] - 0.16
    placed.append(y)
    a1.text(z.index[-1] + pd.Timedelta(days=25), 10 ** y, f"{g} {last[g]:.1f}%", fontsize=7.5, va="center", color=INK)
a1.xaxis.set_major_locator(mdates.YearLocator()); a1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
a1.set_ylabel("% of new papers mentioning LLMs\n(3-month average, log scale)")
a1.set_title("a. Share over time (dotted: 1% and 5%)", loc="left", fontsize=10)
chatgpt_line(a1, label=False)
q = r3.set_index("group").loc[[g for g in G8.values()]].sort_values("after %")
yy = np.arange(len(q))
for k, (col, lab) in enumerate([("before %", "before"), ("after %", "after"), ("extension %", "extension")]):
    a2.barh(yy + (k - 1) * 0.27, q[col], 0.26, color=PCOL[lab], label=f"{lab}")
for i, v in enumerate(q["extension %"]):
    a2.text(v + 0.4, i + 0.27, f"{v:.1f}%", va="center", fontsize=7.5, color=INK)
a2.set_yticks(yy, q.index); a2.tick_params(axis="y", labelsize=8); a2.grid(axis="y", visible=False)
a2.set_xlabel("% of papers mentioning LLMs")
a2.legend(frameon=False, fontsize=8, loc="lower right", title="period", title_fontsize=8)
a2.set_title("b. By field group and period", loc="left", fontsize=10)
fig.suptitle("R3. Spread of large language models as a research topic beyond computer science", x=0.01, ha="left", fontsize=11)
save(fig, "R3_llm_spread.png")

pd.set_option("display.width", 250, "display.max_columns", 30, "display.max_colwidth", 60)
for k, v in res.items():
    print(f"\n=== {k}\n{v.to_string(index=False)}")
