"""Final RQs (simple, column-based):
RQ1 volume - how many papers, before vs after ChatGPT?
RQ2 fields - how did the field/category mix and cross-listing change?
RQ3 authors - how did the number of authors per paper change?
Methods: counts, %, pp, mean/median [IQR], two-sided Mann-Whitney U. Outputs: outputs/figures/Q*, outputs/tables/Q*
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy.stats import mannwhitneyu
from paths import PROCESSED, OUT

TAB, FIG = OUT / "tables", OUT / "figures"
INK, INK2 = "#191919", "#666666"
COL = {"Computer science": "#257de0", "Physics": "#00b894", "Mathematics": "#f47230", "Other fields": "#d28e05"}
BEF, AFT = "#b9b9b9", "#191919"
CHATGPT = pd.Timestamp("2022-11-30")
E, B, A, X = "earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)", "extension (Dec25-Sep26)"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#bbbbbb",
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": "#ebebeb",
                     "grid.linewidth": 0.6, "lines.linewidth": 2})

d = pd.read_parquet(PROCESSED / "arxiv_clean.parquet",
                    columns=["id", "month", "year", "period", "primary", "primary_name", "field", "n_cats", "is_cross", "n_authors"])
N = len(d)
SRC = f"Source: arXiv Dataset (Cornell, CC0), cleaned, n = {N:,} papers (Dec 2016 - Sep 2026)."
pm = d.groupby("month").period.first()
yrs = list(range(2017, 2027))
out = {}


def save(fig, name):
    fig.text(0.01, 0.005, SRC, fontsize=7, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / name, dpi=200)
    plt.close(fig)


def mw(a, b):
    return mannwhitneyu(a, b, alternative="two-sided").pvalue


def by_period(s):
    return [s[pm.reindex(s.index) == p] for p in (E, B, A, X)]


def year_ticks(ax):
    ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def chatgpt(ax, text=True):
    ax.axvline(CHATGPT, color=INK2, lw=1, ls="--")
    if text:
        ax.text(CHATGPT, ax.get_ylim()[1], " ChatGPT (30 Nov 2022)", va="top", fontsize=8, color=INK2)


# ============================================================ RQ1 volume
yr = d.groupby("year").size().reindex(yrs)
q1 = pd.DataFrame({"year": yrs, "papers": yr.values, "growth vs previous year %": (yr.pct_change() * 100).round(1).values})
q1.loc[q1.year.isin([2017, 2026]), "growth vs previous year %"] = np.nan
q1["note"] = np.where(q1.year == 2026, "Jan-Sep only", np.where(q1.year == 2017, "2016 has Dec only", ""))
q1.to_csv(TAB / "Q1a_yearly_papers.csv", index=False)

mon = d.groupby("month").size()
e, b, a, x = by_period(mon)
q1b = pd.DataFrame([{"period": p, "months": len(s), "papers": int(s.sum()), "mean per month": round(s.mean()),
                     "median per month": s.median(), "min": s.min(), "max": s.max()} for p, s in zip((E, B, A, X), (e, b, a, x))])
q1b["growth vs previous window %"] = (q1b.papers / q1b.papers.shift() - 1).mul(100).round(1)
q1b.loc[3, "growth vs previous window %"] = np.nan
q1b["MW p vs previous window (monthly counts)"] = [np.nan, mw(e, b), mw(b, a), np.nan]
q1b.to_csv(TAB / "Q1b_monthly_by_period.csv", index=False)
out.update(Q1a=q1, Q1b=q1b)

# Q1a: yearly bars
fig, ax = plt.subplots(figsize=(8, 4.2))
colors = [BEF if y <= 2022 else AFT for y in yrs]
bars = ax.bar(yrs, yr.values / 1000, color=colors, width=0.7)
bars[-1].set_facecolor("white"); bars[-1].set_edgecolor(AFT); bars[-1].set_hatch("///")
for y_, v, g in zip(yrs, yr.values, q1["growth vs previous year %"]):
    ax.text(y_, v / 1000 + 4, f"{v/1000:.0f}k" + (f"\n{g:+.1f}%" if pd.notna(g) else ""), ha="center", fontsize=8, color=INK)
ax.text(2026, yr[2026] / 1000 / 2, "Jan-Sep\nonly", ha="center", fontsize=7.5, color=INK, bbox={"fc": "white", "ec": "none", "pad": 1})
ax.axvline(2022.5, color=INK2, lw=1, ls="--"); ax.text(2022.55, 330, "ChatGPT\n(Nov 2022)", fontsize=8, color=INK2, va="top")
ax.set_ylim(0, 340); ax.set_xticks(yrs); ax.grid(axis="x", visible=False)
ax.set_ylabel("Papers per year (thousands)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=BEF), plt.Rectangle((0, 0), 1, 1, color=AFT)], ["2017-2022 (before)", "2023-2026 (after)"],
          frameon=False, fontsize=8, loc="upper left")
ax.set_title("Papers per year and growth vs previous year", loc="left", fontsize=11)
save(fig, "Q1a_yearly_papers.png")

# Q1b: monthly counts with period means
fig, ax = plt.subplots(figsize=(8.5, 4))
ax.plot(mon.index, mon / 1000, color="#9a9a9a", lw=1.3)
for s, lab in [(e, "earlier"), (b, "before"), (a, "after"), (x, "2026")]:
    ax.hlines(s.mean() / 1000, s.index[0], s.index[-1], color=AFT if lab in ("after", "2026") else INK, lw=2.4)
    ax.text(s.index[len(s) // 2], s.mean() / 1000 + 1.3, f"{lab}: {s.mean()/1000:.1f}k", ha="center", va="bottom", fontsize=10, color=INK, bbox={"fc": "white", "ec": "none", "pad": 1})
ax.set_ylim(0); year_ticks(ax)
ax.set_ylabel("New papers per month (thousands)")
ax.set_title("Monthly papers with the average of each 36-month window", loc="left", fontsize=11)
chatgpt(ax)
save(fig, "Q1b_monthly_windows.png")

# ============================================================ RQ2 fields
fs = (pd.crosstab(d.year, d.field, normalize="index") * 100).reindex(yrs)[list(COL)]
fs.round(2).reset_index().to_csv(TAB / "Q2a_field_share_by_year.csv", index=False)
fm = d.groupby(["month", "field"]).size().unstack()
fm = fm.div(fm.sum(axis=1), axis=0) * 100
rows = []
for f in COL:
    _, b_, a_, x_ = by_period(fm[f])
    rows.append({"field": f, "share before %": b_.mean(), "share after %": a_.mean(), "share 2026 %": x_.mean(),
                 "change pp (after-before)": a_.mean() - b_.mean(), "MW p (monthly shares)": mw(b_, a_)})
q2b = pd.DataFrame(rows).round(3)
q2b.to_csv(TAB / "Q2b_field_share_change.csv", index=False)

pp_ = d[d.period.isin([B, A])]
ct = pd.crosstab([pp_.primary, pp_.primary_name, pp_.field], pp_.period)
sh = ct / ct.sum() * 100
q2c = pd.DataFrame({"papers before": ct[B], "papers after": ct[A], "share before %": sh[B], "share after %": sh[A]})
q2c["change pp"] = q2c["share after %"] - q2c["share before %"]
q2c["growth %"] = (q2c["papers after"] / q2c["papers before"] - 1) * 100
q2c = pd.concat([q2c.nlargest(8, "change pp"), q2c.nsmallest(6, "change pp")]).round(2).reset_index()
q2c.to_csv(TAB / "Q2c_category_change.csv", index=False)

cr = (d.groupby(["year", "field"]).is_cross.mean().unstack() * 100).reindex(yrs)[list(COL)]
cr["All"] = d.groupby("year").is_cross.mean().reindex(yrs) * 100
cr.round(2).reset_index().to_csv(TAB / "Q2d_crosslisted_share_by_year.csv", index=False)
cm = d.groupby("month").is_cross.mean() * 100
_, b_, a_, x_ = by_period(cm)
q2d = pd.DataFrame([{"measure": "% papers with 2+ categories (monthly)", "before": b_.mean(), "after": a_.mean(), "2026": x_.mean(),
                     "change pp": a_.mean() - b_.mean(), "MW p": mw(b_, a_)}]).round(4)
out.update(Q2a=fs.round(1).reset_index(), Q2b=q2b, Q2c=q2c, Q2d_year=cr.round(1).reset_index(), Q2d=q2d)

# Q2a: 100% stacked bars of field share by year
fig, ax = plt.subplots(figsize=(8.5, 4.3))
bottom = np.zeros(len(yrs))
for f, c in COL.items():
    ax.bar(yrs, fs[f], bottom=bottom, color=c, width=0.72, edgecolor="white", linewidth=1)
    for i, (y_, v) in enumerate(zip(yrs, fs[f])):
        if y_ in (2017, 2022, 2025, 2026):
            ax.text(y_, bottom[i] + v / 2, f"{v:.0f}%", ha="center", va="center", fontsize=7.5, color="white", weight="bold")
    bottom += fs[f].values
ax.axvline(2022.5, color=INK, lw=1, ls="--")
ax.set_xticks(yrs); ax.set_ylim(0, 100); ax.grid(visible=False)
ax.set_ylabel("Share of papers in the year (%)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in COL.values()], list(COL), frameon=False, fontsize=8,
          loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=4)
ax.set_title("Field mix by year (dashed: ChatGPT, Nov 2022; 2026 = Jan-Sep)", loc="left", fontsize=11)
save(fig, "Q2a_field_mix.png")

# Q2b: categories with largest share change
q = q2c.sort_values("change pp")
fig, ax = plt.subplots(figsize=(8.5, 4.8))
ax.barh([f"{p} - {n}" for p, n in zip(q.primary, q.primary_name)], q["change pp"], color=[COL[f] for f in q.field], height=0.62)
for i, (v, g) in enumerate(zip(q["change pp"], q["growth %"])):
    ax.text(v + (0.05 if v >= 0 else -0.05), i, f"{v:+.2f} pp", va="center", ha="left" if v >= 0 else "right", fontsize=7.5, color=INK)
ax.axvline(0, color=INK2, lw=0.8); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", labelsize=8)
ax.set_xlim(q["change pp"].min() - 1.3, q["change pp"].max() + 1.3)
ax.set_xlabel("Change in share of all papers, after vs before ChatGPT (percentage points)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=COL[f]) for f in COL if f in set(q.field)], [f for f in COL if f in set(q.field)], frameon=False, fontsize=9, loc="lower right")
ax.set_title("Categories with the largest share changes", loc="left", fontsize=11)
save(fig, "Q2b_category_change.png")

# Q2c: cross-listing by year
fig, ax = plt.subplots(figsize=(8, 4))
for f, c in COL.items():
    ax.plot(yrs, cr[f], color=c, marker="o", ms=4)
ax.plot(yrs, cr["All"], color=INK, lw=1.4, ls=":", marker="o", ms=3)
ends = sorted([*COL, "All"], key=lambda f: cr.loc[2026, f])
ypos, last = {}, -1e9
for f in ends:                      # spread end labels at least 2.4 points apart
    ypos[f] = max(cr.loc[2026, f], last + 2.4); last = ypos[f]
for f in ends:
    ax.text(2026.15, ypos[f], f"{'All papers' if f == 'All' else f} {cr.loc[2026, f]:.0f}%", fontsize=9, va="center", color=INK)
ax.axvline(2022.5, color=INK2, lw=1, ls="--")
ax.set_xticks(yrs); ax.set_xlim(2016.6, 2028.3); ax.set_ylim(35, 80)
ax.set_ylabel("% of papers listed in 2+ categories")
ax.set_title("Cross-listing (multi-category papers) by year and field", loc="left", fontsize=11)
save(fig, "Q2c_crosslisting.png")

# ============================================================ RQ3 authors
bins = pd.cut(d.n_authors, [0, 1, 3, 9, np.inf], labels=["1 author", "2-3", "4-9", "10+"])
ts = (pd.crosstab(d.year, bins, normalize="index") * 100).reindex(yrs)
ts.round(2).reset_index().to_csv(TAB / "Q3a_team_size_by_year.csv", index=False)

rows = []
for f in ["All", *COL]:
    g = d if f == "All" else d[d.field == f]
    bb, aa, xx = (g.loc[g.period == p, "n_authors"] for p in (B, A, X))
    q_ = lambda s: f"{s.median():.0f} [{s.quantile(.25):.0f}-{s.quantile(.75):.0f}]"
    rows.append({"field": f, "before median [IQR]": q_(bb), "after median [IQR]": q_(aa), "2026 median [IQR]": q_(xx),
                 "before mean": bb.mean(), "after mean": aa.mean(), "2026 mean": xx.mean(),
                 "solo % before": (bb == 1).mean() * 100, "solo % after": (aa == 1).mean() * 100, "solo % 2026": (xx == 1).mean() * 100,
                 "10+ % before": (bb >= 10).mean() * 100, "10+ % after": (aa >= 10).mean() * 100, "10+ % 2026": (xx >= 10).mean() * 100,
                 "MW p before vs after (papers)": mw(bb, aa)})
q3b = pd.DataFrame(rows).round(3)
q3b.to_csv(TAB / "Q3b_authors_by_field.csv", index=False)
out.update(Q3a=ts.round(1).reset_index(), Q3b=q3b)

# Q3a: team size distribution by year (100% stacked)
TC = {"1 author": "#e5dbff", "2-3": "#b197fc", "4-9": "#7048e8", "10+": "#3b1f8f"}
fig, ax = plt.subplots(figsize=(8.5, 4.3))
bottom = np.zeros(len(yrs))
for k, c in TC.items():
    ax.bar(yrs, ts[k], bottom=bottom, color=c, width=0.72, edgecolor="white", linewidth=1)
    for i, (y_, v) in enumerate(zip(yrs, ts[k])):
        ax.text(y_, bottom[i] + v / 2, f"{v:.0f}", ha="center", va="center", fontsize=7, color="white" if k in ("4-9", "10+") else INK)
    bottom += ts[k].values
ax.axvline(2022.5, color=INK, lw=1, ls="--")
ax.set_xticks(yrs); ax.set_ylim(0, 100); ax.grid(visible=False)
ax.set_ylabel("Share of papers in the year (%)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in TC.values()], ["Single author" if k == "1 author" else f"{k} authors" for k in TC],
          frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=4)
ax.set_title("Team size: share of papers by number of authors (dashed: ChatGPT)", loc="left", fontsize=11)
save(fig, "Q3a_team_size.png")

# Q3b: solo-author share and 10+ share by field and year (two panels)
solo = (d.groupby(["year", "field"]).n_authors.apply(lambda s: (s == 1).mean() * 100).unstack()).reindex(yrs)[list(COL)]
big = (d.groupby(["year", "field"]).n_authors.apply(lambda s: (s >= 10).mean() * 100).unstack()).reindex(yrs)[list(COL)]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2))
for ax, tb, ttl in [(a1, solo, "Single-author papers (%)"), (a2, big, "Papers with 10+ authors (%)")]:
    for f, c in COL.items():
        ax.plot(yrs, tb[f], color=c, marker="o", ms=4)
        nud = {"Other fields": 0.8, "Physics": -0.8} if tb is solo else {}
        ax.text(2026.15, tb.loc[2026, f] + nud.get(f, 0), f"{f} {tb.loc[2026, f]:.1f}", fontsize=7.5, va="center", color=INK)
    ax.axvline(2022.5, color=INK2, lw=1, ls="--")
    ax.set_xticks(yrs[::2]); ax.set_xlim(2016.6, 2029.3); ax.set_ylim(0)
    ax.set_title(ttl, loc="left", fontsize=10)
fig.suptitle("Small and large teams by field (dashed: ChatGPT; 2026 = Jan-Sep)", x=0.01, ha="left", fontsize=11)
save(fig, "Q3b_solo_and_large_teams.png")

pd.set_option("display.width", 250, "display.max_columns", 30)
for k, v in out.items():
    print(f"\n=== {k}\n{v.to_string(index=False)}")

# Q2e: all categories with >= 2,000 papers before, ranked by growth (checks "fastest growing")
cc = d[d.period.isin([B, A])].groupby(["primary", "period"]).size().unstack(fill_value=0)
cc = cc[cc[B] >= 2000].rename(columns={B: "papers before", A: "papers after"})[["papers before", "papers after"]]
cc["growth %"] = ((cc["papers after"] / cc["papers before"] - 1) * 100).round(1)
cc = cc.sort_values("growth %", ascending=False).reset_index()
cc.insert(0, "rank", range(1, len(cc) + 1))
cc.to_csv(TAB / "Q2e_category_growth_rank.csv", index=False)
print("Q2e top 5:", cc.head(5).primary.tolist(), "of", len(cc))
fw = d.groupby(["field", "period"]).size().unstack()
fg = pd.DataFrame({"earlier->before %": ((fw[B] / fw[E] - 1) * 100).round(1), "before->after %": ((fw[A] / fw[B] - 1) * 100).round(1)})
per_n = d.period.value_counts()
fg.loc["All"] = [round((per_n[B] / per_n[E] - 1) * 100, 1), round((per_n[A] / per_n[B] - 1) * 100, 1)]
fg.rename_axis("field").reset_index().to_csv(TAB / "Q1c_window_growth_by_field.csv", index=False)
print(fg)

# ============================================================ synthesis: six indicators by year
cs_big = big["Computer science"]
ppm = d.groupby("year").size().reindex(yrs) / d.groupby("year").month.nunique().reindex(yrs) / 1000
ind = [("New papers per month, yearly average (thousands)", ppm, "accelerated", ".1f"),
       ("Computer science share (%)", fs["Computer science"], "trend continued", ".0f"),
       ("Cross-listed papers (%)", cr["All"], "reversed", ".1f"),
       ("Single-author papers (%)", ts["1 author"], "reversed (2026)", ".1f"),
       ("Papers with 4-9 authors (%)", ts["4-9"], "reversed (2026)", ".1f"),
       ("CS papers with 10+ authors (%)", cs_big, "accelerated", ".1f")]
TAG = {"accelerated": "#191919", "reversed": "#c2255c", "reversed (2026)": "#c2255c", "trend continued": "#9a9a9a"}
fig, axs = plt.subplots(2, 3, figsize=(12, 6.2))
for ax, (ttl, s, tag, fmt) in zip(axs.flat, ind):
    s = s.reindex(yrs)
    ax.plot(yrs[:-1], s.values[:-1], color=INK2, lw=1.6, marker="o", ms=3.5)
    post = [y_ for y_ in yrs if y_ >= 2023]
    ax.plot(post, s.reindex(post).values, color=TAG[tag], lw=2.4, marker="o", ms=4.5)
    ax.axvline(2022.5, color=INK2, lw=0.9, ls="--")
    for y_ in (2017, 2022, 2026):
        ax.annotate(format(s[y_], fmt), (y_, s[y_]), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=10, color=INK)
    lo, hi = s.min(), s.max()
    ax.set_ylim(lo - (hi - lo) * 0.25, hi + (hi - lo) * 0.3)
    ax.set_xticks([2017, 2019, 2021, 2023, 2025]); ax.tick_params(labelsize=10)
    ax.set_title(ttl, loc="left", fontsize=11.5)
    ax.text(0.02, 0.05, tag, transform=ax.transAxes, fontsize=10.5, weight="bold", color=TAG[tag])
fig.suptitle("Six indicators before and after ChatGPT (dashed: ChatGPT, Nov 2022; coloured: after; 2026 = Jan-Sep)",
             x=0.01, ha="left", fontsize=11)
save(fig, "S1_six_indicators.png")
s1 = pd.DataFrame({t: s.reindex(yrs).round(2).values for t, s, _, _ in ind}, index=yrs).rename_axis("year").reset_index()
s1.to_csv(TAB / "S1_six_indicators.csv", index=False)
print(s1.to_string(index=False))
