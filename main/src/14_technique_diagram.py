"""Step 3 - Technique diagram (Family D, temporal analytics): descriptive time-series analysis with a
before/after-ChatGPT window comparison.

Course conventions (week 9): one reading direction, colour by role (data / processing / output),
dashed = checks and tests, data sizes on arrows, legend, overview on top and zoom-in panels below.
All numbers are computed from data/processed/arxiv_clean.parquet.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from paths import PROCESSED, OUT

INK, INK2 = "#191919", "#666666"
ROLE = {"data": ("#eef1f5", "#7a8699"), "proc": ("#e3eefc", "#257de0"), "out": ("#fdeadf", "#f47230"), "check": ("#ffffff", "#666666")}
E, B, A, X = "earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)", "extension (Dec25-Sep26)"
EX = "2511.14688"  # example paper: categories "cs.CL cs.AI", 3 authors (from the raw file)

d = pd.read_parquet(PROCESSED / "arxiv_clean.parquet", columns=["id", "v1", "month", "period", "field", "n_cats", "n_authors"])
N, NM = len(d), d.month.nunique()
per = d.period.value_counts()
ex = d[d.id == EX].iloc[0]
cs = d[d.field == "Computer science"]
big = {p: int(((cs.period == p) & (cs.n_authors >= 10)).sum()) for p in (B, A)}
ncs = {p: int((cs.period == p).sum()) for p in (B, A)}
nov = d[d.month == ex.month]
nov_cs = int((nov.field == "Computer science").sum())

fig = plt.figure(figsize=(15, 8.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 150); ax.set_ylim(0, 84); ax.axis("off")


def box(x, y, w, h, title, body, role, fs=9):
    fc, ec = ROLE[role]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.2", fc=fc, ec=ec,
                                lw=1.2, ls="--" if role == "check" else "-"))
    ax.text(x + w / 2, y + h - 0.9, title, ha="center", va="top", fontsize=fs + 1, weight="bold", color=INK)
    ax.text(x + w / 2, y + h - 3.4, body, ha="center", va="top", fontsize=fs, color=INK, linespacing=1.3)


def arrow(x0, y0, x1, y1, label="", dashed=False):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops={"arrowstyle": "-|>", "color": INK2, "lw": 1.2, "ls": "--" if dashed else "-"})
    if label:
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 - 1.2, label, ha="center", va="top", fontsize=7.5, color=INK2, linespacing=1.2)


# ---------------- (a) overview ----------------
ax.text(1, 83, "a. Overview: descriptive time-series analysis (Family D), read left to right", fontsize=12, weight="bold", color=INK, va="top")
Y, H = 58.5, 20.5
box(1, Y, 16, H, "arXiv Dataset", "Cornell, CC0\nsnapshot Oct 2026\n\none row = one paper", "data")
box(23, Y, 19, H, "1. Prepare", "remove 93 duplicates\nremove 6,093 withdrawn\nkeep Dec 2016 - Sep 2026", "proc")
box(48, Y, 21, H, "2. Measure each paper", "month of first version\nfield (4 groups, 150 codes)\nno. of categories\nno. of authors", "proc")
box(75, Y, 18, H, "3. Monthly series", f"{NM} months x 4 fields\ncounts and shares\n12-month moving avg.", "proc")
box(99, Y, 15, H, "4. Compare", "36 months before\nvs 36 after\n+ 2026 extension", "proc")
MY = Y + H / 2
arrow(17.7, MY, 22.3, MY, f"{3224635:,}\npapers")
arrow(42.7, MY, 47.3, MY, f"{N:,}\npapers")
arrow(69.7, MY, 74.3, MY, f"{N:,}\nrows")
arrow(93.7, MY, 98.3, MY, f"{NM} x 4\nvalues")
outs = [("RQ1  Volume", "papers per month / year\ngrowth %, window averages"),
        ("RQ2  Fields", "field and category shares (pp)\n% cross-listed papers"),
        ("RQ3  Authors", "team-size groups, % solo, % 10+\nmedian [IQR] authors")]
OH, GAP = 6.3, 0.8
for i, (t, b_) in enumerate(outs):
    yy = Y + H - (i + 1) * OH - i * GAP
    box(119, yy, 29, OH, t, b_, "out", fs=7.8)
    arrow(114.7, MY, 118.3, yy + OH / 2)
CY, CH = 45.5, 8
box(23, CY, 19, CH, "Check: official counts", "yearly totals match arXiv\nstatistics 99.8-100.3%", "check", fs=8)
box(66, CY, 30, CH, "Check: seasonality", "Jan low, Oct high (EDA)\n-> compare equal Dec-Nov windows", "check", fs=8)
box(119, CY, 29, CH, "Test: Mann-Whitney U", "36 monthly values before\nvs 36 after (two-sided)", "check", fs=8)
arrow(32.5, CY + CH + 0.4, 32.5, Y - 0.5, dashed=True)
arrow(96.5, CY + CH / 2, 106.5, Y - 0.5, dashed=True)
arrow(133.5, CY + CH + 0.4, 133.5, Y - 0.5, dashed=True)
lx, ly = 1, 54
for i, (r, lab) in enumerate([("data", "data"), ("proc", "processing step"), ("out", "output (answer to an RQ)"), ("check", "check / statistical test (dashed)")]):
    fc, ec = ROLE[r]
    ax.add_patch(FancyBboxPatch((lx, ly - i * 2.6), 2.4, 1.6, boxstyle="round,pad=0.1", fc=fc, ec=ec, ls="--" if r == "check" else "-"))
    ax.text(lx + 3.4, ly - i * 2.6 + 0.8, lab, va="center", fontsize=8, color=INK)

# ---------------- (b) study windows ----------------
ax.text(1, 39, "b. Zoom-in: study windows (36 months each, same calendar months)", fontsize=11, weight="bold", color=INK, va="top")
wins = [("earlier\nbaseline", "Dec 2016 - Nov 2019", per[E], 16, "#eef1f5", "#7a8699"),
        ("BEFORE\nChatGPT", "Dec 2019 - Nov 2022", per[B], 16, "#e3eefc", "#257de0"),
        ("AFTER\nChatGPT", "Dec 2022 - Nov 2025", per[A], 16, "#fdeadf", "#f47230"),
        ("extension", "Dec 2025 -\nSep 2026\n(10 months)", per[X], 10, "#f6f6f6", "#9a9a9a")]
x0 = 2
for lab, rng, n, w, fc, ec in wins:
    ax.add_patch(FancyBboxPatch((x0, 19.5), w - 0.8, 12, boxstyle="round,pad=0.1,rounding_size=0.6", fc=fc, ec=ec, lw=1.2))
    ax.text(x0 + w / 2 - 0.4, 30.4, lab, ha="center", va="top", fontsize=8.5, weight="bold", color=INK, linespacing=1.1)
    ax.text(x0 + w / 2 - 0.4, 20.6, f"{rng}\n{n:,} papers", ha="center", va="bottom", fontsize=7.5, color=INK, linespacing=1.2)
    x0 += w
cx = 2 + 32 - 0.4
ax.plot([cx, cx], [18.5, 33], color=INK, lw=1.2, ls="--")
ax.text(cx, 33.3, "ChatGPT released 30 Nov 2022", ha="center", va="bottom", fontsize=8, color=INK)
ax.text(2, 16.5, "Main comparison: AFTER vs BEFORE.  Baseline: BEFORE vs earlier (was the trend already there?).\n"
        "Extension: does the change continue?  Equal Dec-Nov windows remove the seasonal pattern.",
        fontsize=8, color=INK2, va="top", linespacing=1.4)

# ---------------- (c) worked example ----------------
ax.text(76, 39, "c. Zoom-in: worked example on one real paper", fontsize=11, weight="bold", color=INK, va="top")
ax.add_patch(FancyBboxPatch((76, 19.5), 25, 14.5, boxstyle="round,pad=0.3,rounding_size=1", fc=ROLE["data"][0], ec=ROLE["data"][1]))
ax.text(77, 33, f"arXiv {EX}\nsubmitted: {ex.v1:%d %b %Y}\ncategories: cs.CL cs.AI\nauthors: 3 names",
        fontsize=8, va="top", color=INK, linespacing=1.5, family="monospace")
ax.add_patch(FancyBboxPatch((104, 19.5), 19, 14.5, boxstyle="round,pad=0.3,rounding_size=1", fc=ROLE["proc"][0], ec=ROLE["proc"][1]))
ax.text(113.5, 33.1, "Step 2 output", ha="center", va="top", fontsize=8.5, weight="bold", color=INK)
ax.text(104.8, 29.9, f"month   = {ex.month:%Y-%m}\nperiod  = after\nfield   = CS\ncross   = yes ({ex.n_cats} codes)\nauthors = {ex.n_authors} (2-3)",
        fontsize=7.8, va="top", family="monospace", color=INK, linespacing=1.45)
arrow(101.6, 26.5, 103.4, 26.5)
ax.add_patch(FancyBboxPatch((126, 17.5), 22, 16.5, boxstyle="round,pad=0.3,rounding_size=1", fc=ROLE["out"][0], ec=ROLE["out"][1]))
ax.text(137, 33.1, "Steps 3-4: aggregate", ha="center", va="top", fontsize=8.5, weight="bold", color=INK)
ax.text(126.8, 29.9,
        f"{ex.month:%b %Y}: 1 of {nov_cs:,} CS\n papers ({len(nov):,} in total)\n"
        f"CS papers with 10+ authors\n before {big[B]:,}/{ncs[B]:,} = {big[B]/ncs[B]*100:.2f}%\n"
        f" after {big[A]:,}/{ncs[A]:,} = {big[A]/ncs[A]*100:.2f}%\n change {(big[A]/ncs[A]-big[B]/ncs[B])*100:+.2f} pp",
        fontsize=7.4, va="top", family="monospace", color=INK, linespacing=1.4)
arrow(123.6, 26.5, 125.4, 26.5)
ax.text(76, 14.5, "Each paper becomes one row; each month becomes one value per field.\n"
        "Answers are counts and shares with their denominators, compared across windows.",
        fontsize=8, color=INK2, va="top", linespacing=1.4)

ax.text(1, 2.5, "Technique: descriptive time-series analysis (course Family D - temporal analytics): monthly series, 12-month moving average, seasonality, "
        "before/after window comparison.\nStatistics: counts, % with denominators, percentage points (pp), median [IQR], Mann-Whitney U. "
        "No causal claim. Source: arXiv Dataset (Cornell University, CC0).", fontsize=7.5, color=INK2, linespacing=1.4)
fig.savefig(OUT / "figures" / "D1_technique_diagram.png", dpi=200)
fig.savefig(OUT / "figures" / "D1_technique_diagram.pdf")
print("example", EX, ex.month, ex.n_cats, ex.n_authors, "| CS 10+", big, ncs)
