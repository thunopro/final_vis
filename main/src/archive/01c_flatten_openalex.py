"""Step 1c — Flatten the raw OpenAlex JSON (one object per work) into ONE readable table, without
dropping or changing any record: data/raw/openalex/openalex_corpus_flat.csv. Cleaning happens in step 2."""
import json
import pandas as pd
from paths import OPENALEX


def abstract(aii):
    if not aii:
        return ""
    return " ".join(w for _, w in sorted((i, w) for w, idx in aii.items() for i in idx))


def row(w):
    pt = w.get("primary_topic") or {}
    loc = w.get("primary_location") or {}; src = loc.get("source") or {}
    oa = w.get("open_access") or {}
    au = w.get("authorships") or []
    countries = sorted({c for a in au for c in (a.get("countries") or [])} |
                       {i.get("country_code") for a in au for i in (a.get("institutions") or []) if i.get("country_code")})
    return dict(
        openalex_id=w["id"].rsplit("/", 1)[-1], doi=w.get("doi"), title=w.get("title"),
        abstract=abstract(w.get("abstract_inverted_index")),
        publication_year=w.get("publication_year"), publication_date=w.get("publication_date"),
        type=w.get("type"), language=w.get("language"),
        topic=pt.get("display_name"), subfield=(pt.get("subfield") or {}).get("display_name"),
        field=(pt.get("field") or {}).get("display_name"), domain=(pt.get("domain") or {}).get("display_name"),
        topic_score=pt.get("score"),
        keywords="; ".join(k.get("display_name", "") for k in (w.get("keywords") or [])),
        n_authors=len(au), first_author=((au[0].get("author") or {}).get("display_name") if au else None),
        countries="; ".join(countries),
        source=src.get("display_name"), source_type=src.get("type"), publisher=src.get("host_organization_name"),
        is_oa=oa.get("is_oa"), oa_status=oa.get("oa_status"), cited_by_count=w.get("cited_by_count"),
        matched_by=w.get("_matched_by"))


def main():
    rows = [row(json.loads(l)) for l in open(OPENALEX / "openalex_corpus_raw.jsonl")]
    df = pd.DataFrame(rows)
    df.to_csv(OPENALEX / "openalex_corpus_flat.csv", index=False)
    print(df.shape); print(df.dtypes)


if __name__ == "__main__":
    main()
