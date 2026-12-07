"""Step 1 - Data profiling & preparation (arXiv Dataset, Cornell, CC0).

Inputs : data/raw/arxiv_metadata/*.parquet, data/raw/arxiv_taxonomy/category_taxonomy.html,
         data/raw/arxiv_monthly_submissions/arxiv_monthly_submissions.csv,
         data/interim/arxiv_meta.parquet (from 10_arxiv_build.py)
Outputs: data/processed/arxiv_taxonomy.csv, data/processed/arxiv_clean.parquet,
         outputs/tables/P1..P4, outputs/figures/P1..P3
"""
import re
import html
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import pyarrow.compute as pc
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from paths import RAW, INTERIM, PROCESSED, OUT

TAB, FIG = OUT / "tables", OUT / "figures"
INK, INK2, BLUE, GREY = "#191919", "#666666", "#257de0", "#bdbdbd"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "xtick.color": INK2, "ytick.color": INK2})
START, END_MAIN, END_EXT = pd.Period("2016-12"), pd.Period("2025-11"), pd.Period("2026-09")

# ---------- 1. taxonomy: code -> full name ----------
page = (RAW / "arxiv_taxonomy" / "category_taxonomy.html").read_text(encoding="utf-8")
tax = pd.DataFrame(re.findall(r"<h4>([\w.\-]+) <span>\(([^)]*)\)</span>", page), columns=["code", "name"])
tax["name"] = tax["name"].map(html.unescape)
tax = tax.drop_duplicates("code")
tax.to_csv(PROCESSED / "arxiv_taxonomy.csv", index=False)
print("taxonomy codes:", len(tax))

# ---------- 2. raw profile: missingness per column + withdrawn papers ----------
files = sorted((RAW / "arxiv_metadata").glob("train-*.parquet"))
cols = pq.read_schema(files[0]).names
miss = {c: 0 for c in cols}
examples, n_raw, withdrawn = {}, 0, []
WD = r"(?i)\b(?:this|the) (?:paper|article|manuscript|submission|preprint|work) (?:has been|is|was) withdrawn|\bwithdrawn by (?:the )?(?:author|arxiv)"
for f in files:
    t = pq.read_table(f)
    n_raw += t.num_rows
    for c in cols:
        col = t[c]
        nulls = col.null_count
        if pa_str := (str(col.type) == "string"):
            nulls += pc.sum(pc.equal(pc.utf8_trim_whitespace(col.fill_null("x")), "")).as_py() or 0
        miss[c] += nulls
        if c not in examples:
            examples[c] = str(col[0].as_py())[:60].replace("\n", " ")
    ab = t["abstract"].to_pandas()
    cm = t["comments"].to_pandas().fillna("")
    wd = ab.str.contains(WD, regex=True) | cm.str.contains(WD, regex=True)
    withdrawn.append(t["id"].to_pandas()[wd.values])
    del t, ab, cm
withdrawn = pd.concat(withdrawn).drop_duplicates()
p1 = pd.DataFrame({"column": cols, "type": [str(pq.read_schema(files[0]).field(c).type)[:30] for c in cols],
                   "missing_or_empty": [miss[c] for c in cols]})
p1["missing_%"] = (p1.missing_or_empty / n_raw * 100).round(2)
p1["example"] = p1.column.map(examples)
p1["used_for"] = p1.column.map({
    "id": "key, duplicate check", "categories": "field (RQ1-RQ3)", "versions": "submission date v1 (all RQs)",
    "authors_parsed": "authors per paper", "abstract": "LLM mentions, style words, length", "title": "LLM mentions",
    "comments": "withdrawn check"}).fillna("not used")
p1.to_csv(TAB / "P1_raw_column_profile.csv", index=False)
print(p1.to_string(index=False))

# ---------- 3. cleaning steps with row counts ----------
m = pd.read_parquet(INTERIM / "arxiv_meta.parquet")
steps = [("Raw snapshot (27 Oct 2026)", n_raw)]
steps.append(("Remove duplicate ids", len(m)))
m = m[~m.id.isin(withdrawn)]
steps.append(("Remove withdrawn papers", len(m)))
m["month"] = m.v1.dt.to_period("M")
m = m[(m.month >= START) & (m.month <= END_EXT)]
steps.append(("Keep Dec 2016 - Sep 2026 (full months)", len(m)))
p2 = pd.DataFrame(steps, columns=["step", "papers"])
p2["removed"] = (-p2.papers.diff()).fillna(0).astype(int)
p2.to_csv(TAB / "P2_cleaning_steps.csv", index=False)
print("\n", p2.to_string(index=False))

# ---------- 4. derived columns ----------
FIELD = {"cs": "Computer science", "math": "Mathematics", "physics": "Physics"}
m["field"] = m.group.map(FIELD).fillna("Other fields")
m = m.merge(tax.rename(columns={"code": "primary", "name": "primary_name"}), on="primary", how="left")
m["is_cross"] = m.n_cats > 1
m["year"] = m.v1.dt.year
m["period"] = np.select([m.month <= pd.Period("2019-11"), m.month <= pd.Period("2022-11"), m.month <= END_MAIN],
                        ["earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)"], "extension (Dec25-Sep26)")
m["month"] = m.month.dt.to_timestamp()
keep = ["id", "v1", "month", "year", "period", "primary", "primary_name", "group", "field", "n_cats", "is_cross",
        "is_cs_cross", "n_authors", "abs_words", "mentions_llm"] + [c for c in m.columns if c.startswith("w_")]
m[keep].to_parquet(PROCESSED / "arxiv_clean.parquet", index=False)

p3 = pd.DataFrame({
    "check": ["primary codes with full name", "papers whose primary code has a name",
              "papers with >1 category (cross-listed)", "papers with 0 parsed authors",
              "papers with >100 authors (kept, use median)", "abstracts <20 words (kept)",
              "papers per period: earlier / before / after / extension"],
    "result": [f"{m.primary_name.notna().groupby(m.primary).first().sum()} of {m.primary.nunique()}",
               f"{m.primary_name.notna().mean()*100:.2f}%",
               f"{m.is_cross.mean()*100:.1f}%", f"{(m.n_authors == 0).sum()}",
               f"{(m.n_authors > 100).sum()} (max {m.n_authors.max()})", f"{(m.abs_words < 20).sum()}",
               " / ".join(f"{m.period.value_counts()[k]:,}" for k in
                          ["earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)", "extension (Dec25-Sep26)"])]})
p3.to_csv(TAB / "P3_prepared_data_checks.csv", index=False)
print("\n", p3.to_string(index=False))
print("unnamed primary codes:", m.loc[m.primary_name.isna(), "primary"].value_counts().head(8).to_dict())

# ---------- 5. validation vs arXiv official monthly statistics ----------
off = pd.read_csv(RAW / "arxiv_monthly_submissions" / "arxiv_monthly_submissions.csv", parse_dates=["month"])
off = off[off.month.dt.year.between(2017, 2025)].groupby(off.month.dt.year).submissions.sum()
ours = m[m.year.between(2017, 2025)].groupby("year").size()
p4 = pd.DataFrame({"official_arxiv_stats": off, "this_dataset_clean": ours})
p4["match_%"] = (p4.this_dataset_clean / p4.official_arxiv_stats * 100).round(1)
p4 = p4.rename_axis("year").reset_index()
p4.to_csv(TAB / "P4_validation_vs_official.csv", index=False)
print("\n", p4.to_string(index=False))

# ---------- figures ----------
# P1 cleaning flow
fig, ax = plt.subplots(figsize=(9, 2.6)); ax.axis("off")
n = len(p2)
for i, r in p2.iterrows():
    x = i / n
    ax.add_patch(plt.Rectangle((x + 0.01, 0.25), 1 / n - 0.05, 0.6, color="#eef4fc" if i < n - 1 else "#d4e5fa", ec=BLUE, lw=1))
    ax.text(x + 0.5 / n - 0.015, 0.68, r.step.replace(" (", "\n("), ha="center", va="center", fontsize=8, color=INK, wrap=True)
    ax.text(x + 0.5 / n - 0.015, 0.45, f"{r.papers:,}", ha="center", va="center", fontsize=12, weight="bold", color=INK)
    if i:
        ax.annotate("", xy=(x + 0.01, 0.55), xytext=(x - 0.04, 0.55), arrowprops={"arrowstyle": "->", "color": INK2})
        ax.text(x - 0.015, 0.12, f"-{r.removed:,}", ha="center", fontsize=8, color=INK2)
ax.set_title("P1. Data preparation: from raw snapshot to analysis set", loc="left", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "P1_cleaning_flow.png", dpi=200); plt.close(fig)

# P2 missingness
q = p1.sort_values("missing_%")
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(q.column, q["missing_%"], color=[BLUE if u != "not used" else GREY for u in q.used_for], height=0.6)
for y, v in enumerate(q["missing_%"]):
    ax.text(v + 1, y, f"{v:.1f}%", va="center", fontsize=8, color=INK)
ax.set_xlim(0, 105); ax.set_xlabel("Missing or empty values (% of 3,224,635 papers)")
ax.set_title("P2. Missing values per column (blue = used in analysis)", loc="left", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "P2_missing_values.png", dpi=200); plt.close(fig)

# P3 validation
fig, ax = plt.subplots(figsize=(7, 3.6))
x = np.arange(len(p4))
ax.bar(x - 0.2, p4.official_arxiv_stats / 1000, 0.38, color=GREY, label="arXiv official statistics")
ax.bar(x + 0.2, p4.this_dataset_clean / 1000, 0.38, color=BLUE, label="This dataset after cleaning")
for i, r in p4.iterrows():
    ax.text(i, max(r.official_arxiv_stats, r.this_dataset_clean) / 1000 + 4, f"{r['match_%']:.1f}%", ha="center", fontsize=8, color=INK)
ax.set_xticks(x, p4.year); ax.set_ylabel("Papers per year (thousands)")
ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.set_title("P3. Validation: dataset vs arXiv's official yearly counts", loc="left", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "P3_validation.png", dpi=200); plt.close(fig)
print("done")
