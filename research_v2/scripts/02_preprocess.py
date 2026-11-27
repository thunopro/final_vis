"""Step 2 - Clean the raw corpus and build the analysis table.

Screening rules (each logged in data/screening_log.json):
  1. reconstruct abstract from OpenAlex inverted index
  2. drop abstracts < 50 words or > 1,000 words (stubs / full-text dumps)
  3. drop non-English text: share of English stop-words in abstract < 0.20
     (OpenAlex `language` metadata is imperfect; rule is transparent and reproducible)
  4. drop publisher boilerplate abstracts (e.g. 'no abstract available')
  5. drop duplicate titles (case/punctuation-normalised), keep earliest record
Era: Pre-ChatGPT = published on/before 2022-11-30, Post-ChatGPT = later.
Output: data/corpus_clean.csv
"""
import json, os, re
import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
rows = [json.loads(l) for l in open(os.path.join(DATA, "corpus_raw.jsonl"))]
log = {"downloaded": len(rows)}


def abstract(inv):
    if not inv:
        return ""
    pos = [(p, w) for w, ps in inv.items() for p in ps]
    return " ".join(w for _, w in sorted(pos))


recs = []
for w in rows:
    pt = w.get("primary_topic") or {}
    auth = w.get("authorships") or []
    first = auth[0] if auth else {}
    countries = first.get("countries") or []
    src = ((w.get("primary_location") or {}).get("source") or {})
    recs.append({
        "id": w["id"], "doi": w.get("doi"), "title": (w.get("title") or "").strip(),
        "abstract": abstract(w.get("abstract_inverted_index")),
        "publication_date": w.get("publication_date"), "publication_year": w.get("publication_year"),
        "type": w.get("type"), "matched_by": w.get("_matched_by"),
        "is_oa": (w.get("open_access") or {}).get("is_oa"),
        "cited_by_count": w.get("cited_by_count"),
        "field": ((pt.get("field") or {}).get("display_name")),
        "subfield": ((pt.get("subfield") or {}).get("display_name")),
        "openalex_topic": pt.get("display_name"),
        "venue": src.get("display_name"),
        "first_author_country": countries[0] if countries else None,
        "n_authors": len(auth),
    })
d = pd.DataFrame(recs)

d["abstract_words"] = d.abstract.str.split().str.len()
m = d.abstract_words.between(50, 1000); log["drop_length"] = int((~m).sum()); d = d[m]

SW = set(ENGLISH_STOP_WORDS)
def en_ratio(t):
    toks = re.findall(r"[a-zA-Z]+", t.lower())
    return sum(x in SW for x in toks) / max(len(re.findall(r"\S+", t)), 1)
d["en_stopword_ratio"] = d.abstract.map(en_ratio)
m = d.en_stopword_ratio >= 0.20; log["drop_non_english"] = int((~m).sum()); d = d[m]

boiler = d.abstract.str.contains(r"no abstract available|abstract not available|this article has no abstract", case=False)
log["drop_boilerplate"] = int(boiler.sum()); d = d[~boiler]

d["title_key"] = d.title.str.lower().str.replace(r"[^a-z0-9]+", " ", regex=True).str.strip()
d = d.sort_values("publication_date")
dup = d.duplicated("title_key", keep="first") & (d.title_key.str.len() > 0)
log["drop_duplicate_title"] = int(dup.sum()); d = d[~dup]

d["publication_date"] = pd.to_datetime(d.publication_date)
d["era"] = (d.publication_date > "2022-11-30").map({True: "Post-ChatGPT", False: "Pre-ChatGPT"})
d["doc"] = d.title + ". " + d.abstract
d = d.drop(columns=["title_key"]).reset_index(drop=True)
log["final"] = len(d)
log["by_year"] = d.publication_year.value_counts().sort_index().to_dict()
log["by_era"] = d.era.value_counts().to_dict()
d.to_csv(os.path.join(DATA, "corpus_clean.csv"), index=False)
json.dump(log, open(os.path.join(DATA, "screening_log.json"), "w"), indent=1, default=int)
print(json.dumps(log, indent=1, default=int))
