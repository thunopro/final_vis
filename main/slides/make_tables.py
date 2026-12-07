"""Build the LaTeX tables shown on the slides directly from outputs/tables/*.csv (no hand-typed numbers)."""
from pathlib import Path
import pandas as pd

T = Path(__file__).resolve().parents[1] / "outputs" / "tables"
OUT = Path(__file__).resolve().parent / "tables"
OUT.mkdir(exist_ok=True)
AFTER = r"\cellcolor{tint}"          # light tint = after ChatGPT
HI = lambda x: rf"\slab{{{x}}}"      # yellow = the key number of the slide


def n(x):
    return f"{int(round(x)):,}"


def pp(x):
    return f"{x:+.1f}".replace("-", "−")


def pct(x, d=1):
    return f"{x:.{d}f}"


def write(name, body):
    (OUT / f"{name}.tex").write_text(body)


# ---------- RQ1 a: papers per year (one row per year)
y = pd.read_csv(T / "Q1a_yearly_papers.csv")
rows = []
for _, r in y.iterrows():
    yr, g = int(r.year), r["growth vs previous year %"]
    cell = "" if pd.isna(g) else (pp(g) + "\\%")
    if yr in (2021, 2022) and cell:
        cell = r"\textcolor{corange}{\bfseries " + cell + "}"
    if yr in (2024, 2025) and cell:
        cell = HI(cell)
    t_ = AFTER if yr >= 2023 else ""
    rows.append(f"{t_}{yr}{'*' if yr == 2026 else ''} & {t_}{n(r.papers)} & {t_}{cell}\\\\")
write("rq1_years", r"""\begin{tabular}{@{}lrr@{}}
\toprule
Year & Papers & Growth vs previous year\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")

# ---------- RQ1 b: windows
w = pd.read_csv(T / "Q1b_monthly_by_period.csv")
lab = {"earlier": "Earlier baseline", "before": "Before ChatGPT", "after": "After ChatGPT", "extension": "Extension (2026)"}
rows = []
for _, r in w.iterrows():
    k = r.period.split()[0]
    rng = r.period.split("(")[1].rstrip(")").replace("Dec", "Dec ").replace("-Nov", " – Nov ").replace("-Sep", " – Sep ")
    tint = AFTER if k == "after" else ""
    mean = HI(n(r["mean per month"])) if k == "after" else n(r["mean per month"])
    g = "" if pd.isna(r["growth vs previous window %"]) else pp(r["growth vs previous window %"]) + "\\%"
    p = r["MW p vs previous window (monthly counts)"]
    p = "" if pd.isna(p) else ("$<0.001$" if p < 0.001 else f"{p:.3f}")
    rows.append(f"{tint}{lab[k]} & {tint}{rng} & {tint}{int(r.months)} & {tint}{n(r.papers)} & {tint}{mean} & {tint}{g} & {tint}{p}\\\\")
write("rq1_windows", r"""\begin{tabular}{@{}llrrrrr@{}}
\toprule
Window & Period & Months & Papers & Papers per month & Growth & Mann--Whitney $p$\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")

# ---------- RQ2 a: field shares
a = pd.read_csv(T / "Q2a_field_share_by_year.csv").set_index("year")
b = pd.read_csv(T / "Q2b_field_share_change.csv").set_index("field")
YS = [2017, 2019, 2022, 2023, 2025, 2026]
rows = []
for f, short in [("Computer science", "Computer science"), ("Physics", "Physics"), ("Mathematics", "Mathematics"), ("Other fields", "Other fields")]:
    cells = []
    for yr in YS:
        v = pct(a.loc[yr, f])
        if f == "Computer science" and yr == 2026:
            v = HI(v)
        cells.append((AFTER if yr >= 2023 else "") + v)
    ch = pp(b.loc[f, "change pp (after-before)"])
    rows.append(f"{short} & " + " & ".join(cells) + f" & \\bfseries {ch}\\\\")
write("rq2_fields", r"""\begin{tabular}{@{}l*{%d}{r}r@{}}
\toprule
Share of new papers (\%%) & %s & Change (pp)\\
 & & & & & & & {\scriptsize after vs before}\\
\midrule
""" % (len(YS), " & ".join((AFTER if yr >= 2023 else "") + str(yr) + ("*" if yr == 2026 else "") for yr in YS)) + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")

# ---------- RQ2 b: categories
c = pd.read_csv(T / "Q2c_category_change.csv")
gain = c[c["change pp"] > 0].head(6)
loss = c[c["change pp"] < 0].sort_values("change pp").head(3)
def catrow(r, hi=False):
    g = pp(r["growth %"]) + "\\%"
    if hi:
        g = HI(g)
    name = r.primary_name.replace("&", r"\&")
    return f"\\texttt{{{r.primary}}} & {name} & {n(r['papers before'])} & {AFTER}{n(r['papers after'])} & {g} & {pp(r['change pp'])}\\\\"
rows = [catrow(r, r.primary in ("cs.CL", "cs.AI")) for _, r in gain.iterrows()]
rows += [r"\midrule"] + [catrow(r) for _, r in loss.iterrows()]
write("rq2_categories", r"""\begin{tabular}{@{}llrrrr@{}}
\toprule
Code & Category & Before & \cellcolor{tint}After & Growth & Share (pp)\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")

# ---------- RQ2 c: cross-listing
d = pd.read_csv(T / "Q2d_crosslisted_share_by_year.csv").set_index("year")
YS2 = [2017, 2020, 2022, 2024, 2025, 2026]
rows = []
for f in ["All", "Computer science", "Physics", "Mathematics", "Other fields"]:
    cells = []
    for yr in YS2:
        v = pct(d.loc[yr, f])
        if f == "All" and yr == 2026:
            v = HI(v)
        cells.append((AFTER if yr >= 2023 else "") + v)
    ch = pp(d.loc[2026, f] - d.loc[2022, f])
    lab_ = r"\bfseries All papers" if f == "All" else f
    rows.append(f"{lab_} & " + " & ".join(cells) + f" & \\bfseries {ch}\\\\")
write("rq2_cross", r"""\begin{tabular}{@{}l*{%d}{r}r@{}}
\toprule
Cross-listed papers (\%%) & %s & 2022$\rightarrow$2026 (pp)\\
\midrule
""" % (len(YS2), " & ".join((AFTER if yr >= 2023 else "") + str(yr) + ("*" if yr == 2026 else "") for yr in YS2)) + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")

# ---------- RQ3 a: team size by year
t = pd.read_csv(T / "Q3a_team_size_by_year.csv").set_index("year")
YS3 = [2017, 2019, 2022, 2023, 2024, 2025, 2026]
rows = []
for col, lab_ in [("1 author", "1 author"), ("2-3", "2--3 authors"), ("4-9", "4--9 authors"), ("10+", "10+ authors")]:
    cells = []
    for yr in YS3:
        v = pct(t.loc[yr, col])
        if (col == "1 author" and yr == 2026) or (col == "4-9" and yr == 2025):
            v = HI(v)
        cells.append((AFTER if yr >= 2023 else "") + v)
    rows.append(f"{lab_} & " + " & ".join(cells) + "\\\\")
write("rq3_teams", r"""\begin{tabular}{@{}l*{%d}{r}@{}}
\toprule
Share of papers (\%%) & %s\\
\midrule
""" % (len(YS3), " & ".join((AFTER if yr >= 2023 else "") + str(yr) + ("*" if yr == 2026 else "") for yr in YS3)) + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")

# ---------- RQ3 b: by field
q = pd.read_csv(T / "Q3b_authors_by_field.csv").set_index("field")
rows = []
for f in ["All", "Computer science", "Physics", "Mathematics", "Other fields"]:
    r = q.loc[f]
    lab_ = r"\bfseries All papers" if f == "All" else f
    med = f"{r['before median [IQR]'].split()[0]} $\\rightarrow$ {AFTER}" if False else None
    big_cs = HI(pct(r["10+ % after"])) if f == "Computer science" else pct(r["10+ % after"])
    rows.append(f"{lab_} & {r['before median [IQR]'].split()[0]} & {AFTER}{r['after median [IQR]'].split()[0]}"
                f" & {pct(r['solo % before'])} & {AFTER}{pct(r['solo % after'])} & {pct(r['solo % 2026'])}"
                f" & {pct(r['10+ % before'])} & {AFTER}{big_cs} & {pct(r['10+ % 2026'])}\\\\")
write("rq3_fields", r"""\begin{tabular}{@{}lrrrrrrrr@{}}
\toprule
 & \multicolumn{2}{c}{Median authors} & \multicolumn{3}{c}{Single author (\%)} & \multicolumn{3}{c}{10+ authors (\%)}\\
\cmidrule(lr){2-3}\cmidrule(lr){4-6}\cmidrule(l){7-9}
Field & Before & \cellcolor{tint}After & Before & \cellcolor{tint}After & 2026* & Before & \cellcolor{tint}After & 2026*\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")
print("tables:", sorted(p.name for p in OUT.glob("*.tex")))

# ---------- Answers: one basis for every row (36-month window before, after, and Dec 2025 - Sep 2026)
P = Path(__file__).resolve().parents[1] / "data" / "processed" / "arxiv_clean.parquet"
dd = pd.read_parquet(P, columns=["period", "month", "field", "primary", "is_cross", "n_authors"])
G = {Bp_: dd[dd.period == Bp_] for Bp_ in ("before (Dec19-Nov22)", "after (Dec22-Nov25)")}
G["y2026"] = dd[pd.to_datetime(dd.month).dt.year == 2026]
MON = {"before (Dec19-Nov22)": 36, "after (Dec22-Nov25)": 36, "y2026": 9}
Bp, Ap, Xp = "before (Dec19-Nov22)", "after (Dec22-Nov25)", "y2026"
w = pd.read_csv(T / "Q1b_monthly_by_period.csv").set_index("period")
r0 = lambda x: f"{x:.0f}\\%"          # whole percent on slides
h100 = lambda x: f"{round(x, -2):,.0f}"  # nearest hundred
def by(fn):
    return [fn(G[p_]) for p_ in (Bp, Ap, Xp)]
cs = lambda g: g[g.field == "Computer science"]
ind = [
    ("RQ1", "New papers a month", [h100(len(G[p_]) / MON[p_]) for p_ in (Bp, Ap, Xp)], None),
    ("RQ2", "Computer science share", by(lambda g: r0((g.field == "Computer science").mean() * 100)), None),
    ("RQ2", "AI and language papers a month", [h100(G[p_].primary.isin(["cs.AI", "cs.CL"]).sum() / MON[p_]) for p_ in (Bp, Ap, Xp)], None),
    ("RQ2", "Papers with two or more categories", by(lambda g: r0(g.is_cross.mean() * 100)), None),
    ("RQ3", "Average authors per paper", by(lambda g: f"{g.n_authors.mean():.1f}"), None),
    ("RQ3", "Single-author papers", by(lambda g: r0((g.n_authors == 1).mean() * 100)), None),
    ("RQ3", "CS papers with 10+ authors", by(lambda g: r0((cs(g).n_authors >= 10).mean() * 100)), None),
]
rows, last = [], None
for rq, lab_, v, k in ind:
    if last and rq != last:
        rows.append(r"\midrule")
    v = list(v)
    if k is not None:
        v[k] = HI(v[k])
    rq_cell = rf"\textcolor{{cblue}}{{\bfseries {rq}}}" if rq != last else ""
    rows.append(f"{rq_cell} & {lab_} & {v[0]} & {AFTER}{v[1]} & {v[2]}\\\\")
    last = rq
write("answers", r"""\begin{tabular}{@{}llrrr@{}}
\toprule
 & Indicator & Before & \cellcolor{tint}After & 2026\\
 & & {\footnotesize Dec 2019 -- Nov 2022} & \cellcolor{tint}{\footnotesize Dec 2022 -- Nov 2025} & {\footnotesize Jan -- Sep 2026}\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")
print("answers table written")

# ---------- numbers used by the TikZ technique diagrams (macros)
raw_n = int(pd.read_csv(T / "P2_cleaning_steps.csv").papers.iloc[0])
full = pd.read_parquet(P, columns=["id", "month", "period", "field", "n_cats", "n_authors"])
e = full[full.id == "2511.14688"].iloc[0]
csd = full[full.field == "Computer science"]
big = {p_: int(((csd.period == p_) & (csd.n_authors >= 10)).sum()) for p_ in (Bp, Ap)}
ncs = {p_: int((csd.period == p_).sum()) for p_ in (Bp, Ap)}
per = full.period.value_counts()
mac = {
    "Nraw": f"{raw_n:,}", "Nclean": f"{len(full):,}", "Nmonths": str(full.month.nunique()),
    "Nearlier": f"{per['earlier (Dec16-Nov19)']:,}", "Nbefore": f"{per[Bp]:,}", "Nafter": f"{per[Ap]:,}", "Next": f"{per["extension (Dec25-Sep26)"]:,}",
    "ExMonth": f"{e.month:%Y-%m}", "ExCats": str(int(e.n_cats)), "ExAuthors": str(int(e.n_authors)),
    "ExNovCS": f"{int(((full.month == e.month) & (full.field == 'Computer science')).sum()):,}",
    "BigB": f"{big[Bp]:,}", "CsB": f"{ncs[Bp]:,}", "PctB": f"{big[Bp]/ncs[Bp]*100:.2f}",
    "BigA": f"{big[Ap]:,}", "CsA": f"{ncs[Ap]:,}", "PctA": f"{big[Ap]/ncs[Ap]*100:.2f}",
    "PctBr": f"{big[Bp]/ncs[Bp]*100:.0f}", "PctAr": f"{big[Ap]/ncs[Ap]*100:.0f}", "NcleanM": f"{len(full)/1e6:.1f}", "NrawM": f"{raw_n/1e6:.1f}",
}
(OUT / "numbers.tex").write_text("".join(rf"\newcommand{{\{k}}}{{{v}}}" + "\n" for k, v in mac.items()))
print(mac)
