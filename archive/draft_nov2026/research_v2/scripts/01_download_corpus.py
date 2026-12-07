"""Step 1 - Download the complete corpus (census, not a sample) from OpenAlex.

Corpus = union of two exact-phrase definitions (see query_def.py):
  A: AI term in title  AND research-practice term in title/abstract
  B: practice term in title AND AI term in title/abstract
Also stores yearly reference counts used to normalise growth (RQ1).
Outputs: data/corpus_raw.jsonl, data/reference_counts.json
"""
import json, os
from openalex_client import get, group_by
from query_def import CORPUS_FILTER, CORPUS_FILTER_B, ALL_WORKS_FILTER, AI_TITLE_FILTER, SELECT

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def fetch_all(filter_str, tag):
    """Basic page paging (no API key needed, max 10,000 results); stable sort by id
    then de-duplicated and checked against meta.count."""
    page, out = 1, {}
    while True:
        d = get({"filter": filter_str, "per_page": 200, "page": page,
                 "sort": "publication_date:asc", "select": SELECT})
        for w in d["results"]:
            w["_matched_by"] = tag
            out[w["id"]] = w
        total = d["meta"]["count"]
        print(tag, "page", page, len(out), "/", total)
        if page * 200 >= total or not d["results"]:
            break
        page += 1
    if len(out) != total:
        print(f"WARNING {tag}: {len(out)} unique vs meta.count {total}")
    return list(out.values())


works = {}
for filt, tag in [(CORPUS_FILTER, "A"), (CORPUS_FILTER_B, "B")]:
    for w in fetch_all(filt, tag):
        if w["id"] in works:
            works[w["id"]]["_matched_by"] = "A+B"
        else:
            works[w["id"]] = w
with open(os.path.join(DATA, "corpus_raw.jsonl"), "w") as f:
    for w in works.values():
        f.write(json.dumps(w) + "\n")
print("unique works:", len(works))

ref = {
    "all_en_articles_with_abstract": group_by(ALL_WORKS_FILTER, "publication_year"),
    "ai_in_title": group_by(AI_TITLE_FILTER, "publication_year"),
    "definition_A": group_by(CORPUS_FILTER, "publication_year"),
    "definition_B": group_by(CORPUS_FILTER_B, "publication_year"),
}
json.dump(ref, open(os.path.join(DATA, "reference_counts.json"), "w"), indent=1)
print(json.dumps(ref, indent=1))
