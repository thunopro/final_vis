"""Step 1b — Year-by-year COUNT tables from OpenAlex, all with the SAME base filter as the corpus
(query_def.BASE: 2019–2025, English, has abstract, article|review). Nothing is downloaded except counts
(OpenAlex group_by). Every response is cached in data/raw/openalex/api_cache.

Outputs (data/raw/openalex/):
  openalex_counts_by_year.json        all works / AI-in-title / corpus definitions A, B   (from step 1a)
  openalex_counts_field_year.json     works per OpenAlex field per year: all works and AI-in-title works
  openalex_counts_words_year.json     works whose abstract contains each LLM-marker / control word, per year
Needs OPENALEX_API_KEY in the environment if the keyless daily budget is used up."""
import json
from openalex_client import group_by
from query_def import BASE, AI_TITLE_FILTER
from paths import OPENALEX

YEARS = range(2019, 2026)
MARKERS = ["delve", "intricate", "underscore", "showcasing", "pivotal", "meticulous", "commendable", "realm"]
CONTROLS = ["methodology", "significant", "participants"]


def per_year_field(base_filter):
    out = {}
    for y in YEARS:
        f = base_filter.replace("publication_year:2019-2025", f"publication_year:{y}")
        out[y] = group_by(f, "primary_topic.field.id")
    return out


def main():
    fields = {"all_works": per_year_field(BASE), "ai_in_title": per_year_field(AI_TITLE_FILTER)}
    (OPENALEX / "openalex_counts_field_year.json").write_text(json.dumps(fields, indent=1))
    words = {"_all_works": group_by(BASE, "publication_year")}
    for w in MARKERS + CONTROLS:
        words[w] = group_by(f"{BASE},abstract.search:{w}", "publication_year")
    words["_markers"], words["_controls"] = MARKERS, CONTROLS
    (OPENALEX / "openalex_counts_words_year.json").write_text(json.dumps(words, indent=1))
    print("done")


if __name__ == "__main__":
    main()
