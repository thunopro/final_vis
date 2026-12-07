"""Quick profile of the arXiv metadata snapshot for the source evaluation (no rows changed)."""
import glob, json
import pandas as pd, pyarrow.parquet as pq
from pathlib import Path
RAW = Path(__file__).resolve().parents[2] / "data" / "raw"
cols = ["id", "categories", "abstract", "versions", "doi", "journal-ref", "title"]
parts = []
for f in sorted(glob.glob(str(RAW / "arxiv_metadata" / "train-*.parquet"))):
    t = pq.read_table(f, columns=cols).to_pandas()
    t["v1"] = pd.to_datetime(t["versions"].map(lambda v: v[0]["created"] if len(v) else None), format="%a, %d %b %Y %H:%M:%S %Z", errors="coerce")
    t["primary"] = t["categories"].str.split().str[0]
    t["group"] = t["primary"].str.split(".").str[0].str.replace(r"-.*", "", regex=True)
    t["abs_words"] = t["abstract"].fillna("").str.split().str.len()
    parts.append(t.drop(columns=["versions", "abstract"]))
a = pd.concat(parts, ignore_index=True)
a["year"] = a["v1"].dt.year
off = pd.read_csv(RAW / "arxiv_monthly_submissions" / "arxiv_monthly_submissions.csv", parse_dates=["month"])
off_y = off.groupby(off.month.dt.year)["submissions"].sum()
y = a.groupby("year").agg(papers=("id", "size"), with_doi=("doi", lambda s: s.notna().mean() * 100),
                          with_journal_ref=("journal-ref", lambda s: s.notna().mean() * 100),
                          median_abs_words=("abs_words", "median"))
y["official_submissions"] = off_y
y["match_%"] = 100 * y["papers"] / y["official_submissions"]
print(y.loc[2017:2026].round(1).to_string())
g = pd.crosstab(a.loc[a.year.between(2019, 2026), "year"], a.loc[a.year.between(2019, 2026), "group"], normalize="index").mul(100)
top = g.mean().sort_values(ascending=False).head(10).index
print(g[top].round(1).to_string())
summary = dict(rows=len(a), first=str(a.v1.min()), last=str(a.v1.max()), missing_v1=int(a.v1.isna().sum()),
               missing_abstract=int((a.abs_words == 0).sum()), dup_id=int(a.id.duplicated().sum()),
               n_primary_categories=int(a.primary.nunique()))
print(summary)
out = RAW.parents[1] / "notes" / "eval"; out.mkdir(parents=True, exist_ok=True)
y.loc[2015:2026].round(2).to_csv(out / "arxiv_by_year_vs_official.csv"); g.round(2).to_csv(out / "arxiv_group_share_by_year.csv")
(out / "arxiv_summary.json").write_text(json.dumps(summary, indent=1))
