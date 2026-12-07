# Data card — OpenAlex corpus

- **Source:** OpenAlex (https://openalex.org), open scholarly index (~250M works), CC0 metadata. API: https://api.openalex.org/works
- **Unit:** one scholarly work (journal article or review).
- **Frame:** English, has abstract, type article|review, published 2019–2025 (≈25.2M works in OpenAlex).
- **Selection (query_def.py, exact unstemmed phrases):**
  - A — AI term in the **title** AND research-practice term in title/abstract;
  - B — research-practice term in the **title** AND AI term in title/abstract; corpus = A ∪ B.
  - AI terms: artificial intelligence, ChatGPT, large language model(s), generative AI, natural language processing, GPT-4, LLM(s), language model(s), machine learning, AI.
  - Practice terms: academic/scientific/scholarly/research/thesis/manuscript writing, manuscript preparation, scientific/academic/scholarly publishing, scholarly/scientific communication, peer review(ers), research/academic integrity, academic dishonesty, research/scientific misconduct, publication ethics, plagiarism.
- **Size:** 5,699 works (2019: 25 · 2020: 41 · 2021: 64 · 2022: 77 · 2023: 665 · 2024: 1,467 · 2025: 3,360).
- **Retrieved:** 2026-11-26 (responses cached with timestamps in `raw/openalex/api_cache`).
- **Columns (flat CSV):** openalex_id, doi, title, abstract, publication_year, publication_date, type, language, topic, subfield, field, domain, topic_score, keywords, n_authors, first_author, countries, source, source_type, publisher, is_oa, oa_status, cited_by_count, matched_by.
- **Known caveats (to be profiled in step 2):** off-topic matches (e.g. clinical AI), few pre-ChatGPT works, abstracts stored as inverted index, missing DOI/country for some works, 2025 indexing still growing.
