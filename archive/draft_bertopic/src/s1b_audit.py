"""Step 1b — V1 corpus-validity audit. Draws a seeded random sample of 60 included and 40 excluded
papers for manual relevance coding (is the paper ABOUT AI in research/scientific writing/publishing?).
The coded file data/processed/audit_coded.csv (column relevant = 1/0) is then summarised:
precision of the included set and the share of relevant papers among the excluded set."""
import pandas as pd
from config import PROC, TAB, SEED

INC, EXC = 60, 40


def draw():
    c = pd.read_pickle(PROC / "corpus.pkl")
    s = pd.read_csv(PROC / "screened_all.csv.gz")
    exc = s[~s["included"]].sample(EXC, random_state=SEED)
    inc = c.sample(INC, random_state=SEED)[["id", "title", "abstract", "year"]].assign(included=True)
    allc = pd.read_pickle(PROC / "corpus.pkl")  # noqa (kept for clarity)
    exc = exc.assign(abstract="")
    a = pd.concat([inc, exc[["id", "title", "abstract", "year", "included"]]]).sample(frac=1, random_state=SEED)
    a["abstract"] = a["abstract"].str[:300]
    a["relevant"] = ""
    a.to_csv(PROC / "audit_sample.csv", index=False)
    return a


def summarise():
    a = pd.read_csv(PROC / "audit_coded.csv")
    inc, exc = a[a["included"]], a[~a["included"]]
    r = pd.DataFrame([dict(set="Included (sample of 60)", n=len(inc), relevant=int(inc["relevant"].sum()),
                           pct=round(100 * inc["relevant"].mean(), 0)),
                      dict(set="Excluded (sample of 40)", n=len(exc), relevant=int(exc["relevant"].sum()),
                           pct=round(100 * exc["relevant"].mean(), 0))])
    r.to_csv(TAB / "validation_audit.csv", index=False)
    print(r)
    return r


if __name__ == "__main__":
    import sys
    summarise() if "--summarise" in sys.argv else print(draw()[["included", "title"]].to_string())
