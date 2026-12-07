"""RQ2 support: flag an extended list of 'LLM-style' words and control words in every cleaned abstract.

Style words: excess-vocabulary words reported by Kobak et al. (2025, Science Advances) and Liang et al. (2024)
for LLM-edited scientific text. Control words: frequent academic words with no known LLM association.
Output: data/interim/arxiv_word_flags.parquet (one row per paper, one boolean per word).
"""
import pandas as pd
import pyarrow.parquet as pq
from paths import RAW, INTERIM, PROCESSED

STYLE = {
    "delve": r"\bdelv(?:e|es|ed|ing)\b", "underscore": r"\bunderscor(?:e|es|ed|ing)\b",
    "showcase": r"\bshowcas(?:e|es|ed|ing)\b", "intricate": r"\bintricate(?:ly)?\b", "pivotal": r"\bpivotal\b",
    "meticulous": r"\bmeticulous(?:ly)?\b", "notably": r"\bnotably\b", "comprehensive": r"\bcomprehensive(?:ly)?\b",
    "crucial": r"\bcrucial(?:ly)?\b", "enhance": r"\benhanc(?:e|es|ed|ing)\b", "leverage": r"\bleverag(?:e|es|ed|ing)\b",
    "realm": r"\brealms?\b", "seamless": r"\bseamless(?:ly)?\b", "groundbreaking": r"\bgroundbreaking\b",
    "invaluable": r"\binvaluable\b", "noteworthy": r"\bnoteworthy\b", "garner": r"\bgarner(?:s|ed|ing)?\b",
    "unveil": r"\bunveil(?:s|ed|ing)?\b", "multifaceted": r"\bmultifaceted\b", "nuanced": r"\bnuanced\b",
}
CONTROL = {"results": r"\bresults?\b", "however": r"\bhowever\b", "paper": r"\bpaper\b", "show": r"\bshow(?:s|n|ed|ing)?\b"}

ids = set(pd.read_parquet(PROCESSED / "arxiv_clean.parquet", columns=["id"]).id)
parts = []
for f in sorted((RAW / "arxiv_metadata").glob("train-*.parquet")):
    t = pq.read_table(f, columns=["id", "abstract"]).to_pandas()
    t = t[t.id.isin(ids)].drop_duplicates("id")
    low = t.abstract.str.lower()
    out = pd.DataFrame({"id": t.id.values})
    for k, rx in {**{"s_" + k: v for k, v in STYLE.items()}, **{"c_" + k: v for k, v in CONTROL.items()}}.items():
        out[k] = low.str.contains(rx, regex=True).values
    parts.append(out)
    print(f.name, len(out), flush=True)
w = pd.concat(parts, ignore_index=True)
w.to_parquet(INTERIM / "arxiv_word_flags.parquet", index=False)
print("rows", len(w), "of", len(ids))
