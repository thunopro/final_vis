"""Build the answers table and the number macros used on the slides from the data (no hand-typed numbers).
Run after src/run_all.py."""
from pathlib import Path
import pandas as pd

T = Path(__file__).resolve().parents[1] / "outputs" / "tables"
OUT = Path(__file__).resolve().parent / "tables"
OUT.mkdir(exist_ok=True)
AFTER = r"\cellcolor{tint}"          # light tint = after ChatGPT
HI = lambda x: rf"\slab{{{x}}}"      # yellow = the key number of the slide


def write(name, body):
    (OUT / f"{name}.tex").write_text(body)


# ---------- Answers table: before and after windows (36 months each) and January-September 2026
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

# ---------- numbers quoted on the slides (LaTeX macros)
raw_n = int(pd.read_csv(T / "P2_cleaning_steps.csv").papers.iloc[0])
mac = {"NrawM": f"{raw_n / 1e6:.1f}", "NcleanM": f"{len(dd) / 1e6:.1f}"}
(OUT / "numbers.tex").write_text("".join(rf"\newcommand{{\{k}}}{{{v}}}" + "\n" for k, v in mac.items()))
print(mac)
