"""Single source of truth for the corpus definition (used by every script)."""
YEARS = "2019-2025"
BASE = f"publication_year:{YEARS},language:en,has_abstract:true,type:article|review"
AI_TERMS = ["artificial intelligence", "ChatGPT", "large language model", "large language models",
            "generative AI", "natural language processing", "GPT-4", "LLM", "LLMs",
            "language model", "language models", "machine learning", "AI"]
PRACTICE_TERMS = ["academic writing", "scientific writing", "scholarly writing", "research writing",
                  "thesis writing", "manuscript writing", "manuscript preparation",
                  "scientific publishing", "academic publishing", "scholarly publishing",
                  "scholarly communication", "scientific communication", "peer review",
                  "peer reviewers", "research integrity", "academic integrity",
                  "academic dishonesty", "research misconduct", "scientific misconduct",
                  "publication ethics", "plagiarism"]

def _or(terms):
    return "(" + " OR ".join(f'"{t}"' for t in terms) + ")"

# AI term must appear in the TITLE (exact, unstemmed); research-practice term in title OR abstract.
CORPUS_FILTER = f"{BASE},title.search.exact:{_or(AI_TERMS)},title_and_abstract.search.exact:{_or(PRACTICE_TERMS)}"
# Denominator for normalisation: all English article/review works with abstracts.
ALL_WORKS_FILTER = BASE
# Same practice terms, any AI-related title (for robustness of RQ1 trend).

# Definition B: practice term in the TITLE, AI term anywhere in title/abstract.
CORPUS_FILTER_B = f"{BASE},title_and_abstract.search.exact:{_or(AI_TERMS)},title.search.exact:{_or(PRACTICE_TERMS)}"
# Reference series for normalising growth in RQ1.
AI_TITLE_FILTER = f"{BASE},title.search.exact:{_or(AI_TERMS)}"

SELECT = ("id,doi,title,publication_year,publication_date,type,language,abstract_inverted_index,"
          "primary_topic,open_access,cited_by_count,authorships,primary_location,keywords")
