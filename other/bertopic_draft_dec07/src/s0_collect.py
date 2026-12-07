"""Step 0 — Identification: download candidate works from the OpenAlex API (public, no key).
One query per scholarly-practice phrase, each AND-ed with the AI-term query; basic page paging (no API key needed),
1 request/second (OpenAlex limit for boolean queries). Also stores the per-year population
counts of the raw query for the volume analysis. Output: data/raw/openalex_raw.jsonl.gz
"""
import gzip, json, time
import os
import requests
from config import RAW, AI_QUERY, SCHOLARLY_PHRASES, BASE_FILTER

API = "https://api.openalex.org/works"
SELECT = ("id,doi,title,publication_date,publication_year,type,language,abstract_inverted_index,"
          "cited_by_count,is_retracted,primary_location,keywords,primary_topic,authorships")
KEY = {"api_key": os.environ["OPENALEX_API_KEY"]} if os.environ.get("OPENALEX_API_KEY") else {}
HEAD = {"User-Agent": "course-project-topic-model/1.0"}


def get(params, tries=6):
    for k in range(tries):
        try:
            r = requests.get(API, params={**params, **KEY}, headers=HEAD, timeout=120)
            if r.status_code == 200:
                return r.json()
        except (requests.RequestException, ValueError):   # truncated / malformed response
            pass
        time.sleep(2 + 3 * k)
    r.raise_for_status()


def slim(w):
    loc = w.get("primary_location") or {}
    src = loc.get("source") or {}
    pt = w.get("primary_topic") or {}
    return dict(id=w["id"], doi=w.get("doi"), title=w.get("title"), date=w.get("publication_date"),
                year=w.get("publication_year"), type=w.get("type"), language=w.get("language"),
                aii=w.get("abstract_inverted_index"), cited=w.get("cited_by_count"),
                retracted=w.get("is_retracted"), source=src.get("display_name"),
                keywords=[k.get("display_name") for k in (w.get("keywords") or [])],
                field=((pt.get("field") or {}).get("display_name")),
                n_authors=len(w.get("authorships") or []))


def slug(p):
    return p.replace(" ", "_")


def main():
    counts = json.loads((RAW / "query_counts.json").read_text()) if (RAW / "query_counts.json").exists() else {}
    for p in SCHOLARLY_PHRASES:
        part = RAW / "parts" / f"{slug(p)}.jsonl.gz"
        if part.exists():                      # resumable: phrase already downloaded
            continue
        part.parent.mkdir(exist_ok=True)
        tmp = part.with_suffix(".tmp")
        out = gzip.open(tmp, "wt")
        flt = f'title_and_abstract.search:"{p}" AND {AI_QUERY},{BASE_FILTER}'
        time.sleep(1.1)
        g = get({"filter": flt, "group_by": "publication_year"})
        counts[p] = {x["key"]: x["count"] for x in g["group_by"]}
        page, n = 1, 0
        while page <= 50:                      # basic paging (no API key): max 10,000 per query
            time.sleep(1.1)
            d = get({"filter": flt, "select": SELECT, "per-page": 200, "page": page})
            for w in d["results"]:
                rec = slim(w); rec["query_phrase"] = p
                out.write(json.dumps(rec) + "\n"); n += 1
            if len(d["results"]) < 200:
                break
            page += 1
        out.close(); tmp.rename(part)
        (RAW / "query_counts.json").write_text(json.dumps(counts, indent=1))
        print(f"{p:28s} {n:6d}", flush=True)
    with gzip.open(RAW / "openalex_raw.jsonl.gz", "wt") as allf:
        for p in SCHOLARLY_PHRASES:
            with gzip.open(RAW / "parts" / f"{slug(p)}.jsonl.gz", "rt") as f:
                allf.write(f.read())
    (RAW / "query_definition.json").write_text(json.dumps(
        dict(api=API, ai_query=AI_QUERY, phrases=SCHOLARLY_PHRASES, filter=BASE_FILTER,
             retrieved=time.strftime("%Y-%m-%d")), indent=1))


if __name__ == "__main__":
    main()
