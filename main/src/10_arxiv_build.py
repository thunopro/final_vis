"""Stream the 11 arXiv parquet files -> slim per-paper table + 10% text sample (2019-2025).

Outputs
  data/interim/arxiv_meta.parquet        one row per paper, no text (RQ1, RQ3)
  data/interim/arxiv_text_sample.parquet 10% random sample 2019-01..2025-12 with title+abstract (RQ2)
"""
import re
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import pyarrow.compute as pc
from paths import RAW, INTERIM

SRC = sorted((RAW / "arxiv_metadata").glob("train-*.parquet"))
SAMPLE_RATE = 0.10
PHYS = ("astro-ph", "cond-mat", "gr-qc", "hep-", "math-ph", "nlin", "nucl-", "physics", "quant-ph")

# words flagged by Kobak et al. (2025) as LLM-style excess vocabulary + a stable control word
STYLE = {
    "delve": r"\bdelv(?:e|es|ed|ing)\b",
    "intricate": r"\bintricate\b",
    "showcase": r"\bshowcas(?:e|es|ed|ing)\b",
    "underscore": r"\bunderscor(?:e|es|ed|ing)\b",
    "pivotal": r"\bpivotal\b",
    "meticulous": r"\bmeticulous(?:ly)?\b",
    "notably": r"\bnotably\b",
    "comprehensive": r"\bcomprehensive\b",
    "CONTROL_results": r"\bresults\b",
}
LLM = r"\blarge language models?\b|\bLLMs?\b|\bChatGPT\b|\bGPT-?[34]"


def group(primary: pd.Series) -> pd.Series:
    arch = primary.str.split(".").str[0]
    g = arch.where(arch.isin(["cs", "math", "stat", "q-bio", "q-fin", "eess", "econ"]), "other")
    return g.mask(primary.str.startswith(PHYS), "physics")


meta_parts, sample_parts = [], []
rng = np.random.default_rng(2026)
for f in SRC:
    t = pq.read_table(f, columns=["id", "categories", "title", "abstract", "versions", "authors_parsed"])
    created = pc.struct_field(pc.list_element(t["versions"], 0), "created")
    d = pd.DataFrame({
        "id": t["id"].to_pandas(),
        "categories": t["categories"].to_pandas(),
        "v1": pd.to_datetime(created.to_pandas(), format="%a, %d %b %Y %H:%M:%S %Z", utc=True).dt.tz_localize(None),
        "n_authors": pc.list_value_length(t["authors_parsed"]).to_pandas(),
    })
    d["primary"] = d["categories"].str.split(" ").str[0]
    d["group"] = group(d["primary"])
    d["n_cats"] = d["categories"].str.count(" ") + 1
    d["is_cs_cross"] = d["categories"].str.contains(r"(?:^| )cs\.") & ~d["primary"].str.startswith("cs.")
    abstract = t["abstract"].to_pandas().str.strip()
    d["abs_words"] = abstract.str.count(r"\S+")
    text = t["title"].to_pandas() + " " + abstract
    d["mentions_llm"] = text.str.contains(LLM, flags=re.I, regex=True)
    low = abstract.str.lower()
    for k, rx in STYLE.items():
        d["w_" + k] = low.str.contains(rx, regex=True)
    meta_parts.append(d.drop(columns=["categories"]))

    keep = d["v1"].between("2019-01-01", "2025-12-31 23:59:59") & (rng.random(len(d)) < SAMPLE_RATE)
    s = d.loc[keep, ["id", "v1", "primary", "group", "mentions_llm"]].copy()
    s["title"] = t["title"].to_pandas()[keep.values].str.replace(r"\s+", " ", regex=True).str.strip()
    s["abstract"] = abstract[keep.values].str.replace(r"\s+", " ", regex=True)
    sample_parts.append(s)
    print(f.name, len(d), "sample", len(s), flush=True)
    del t, text, low, abstract

meta = pd.concat(meta_parts, ignore_index=True)
n0 = len(meta)
meta = meta.drop_duplicates("id").reset_index(drop=True)
meta.to_parquet(INTERIM / "arxiv_meta.parquet", index=False)
sample = pd.concat(sample_parts, ignore_index=True).drop_duplicates("id")
sample.to_parquet(INTERIM / "arxiv_text_sample.parquet", index=False)
print(f"meta rows {n0} -> {len(meta)} after dedup; v1 range {meta.v1.min()} .. {meta.v1.max()}")
print("sample rows", len(sample))
