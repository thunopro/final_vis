# Research v2 – How Generative AI Reshaped Scholarship on Academic Research and Writing

**Paper:** `paper/main.pdf` (IEEE conference format, about 2,500 words, 6 pages).
**Technique:** Family G (NLP / text analytics). Dynamic BERTopic: MiniLM, UMAP, HDBSCAN, c-TF-IDF.

## Research questions
- **RQ1:** How did volume, intensity (per million indexed works) and disciplinary mix change, 2019–2025?
- **RQ2:** Which themes does BERTopic find, and how did their prevalence change (Pre-ChatGPT, 2023, 2024, 2025)?
- **RQ3:** What do these shifts imply about the opportunities and risks of GenAI for novice researchers and first-time authors?

## Reproduce
Run from `research_v2/scripts/`, with BERTopic, sentence-transformers, umap-learn, hdbscan, scipy and matplotlib installed.
```bash
python3 01_download_corpus.py   # OpenAlex census (API responses cached in data/cache/, so re-runs are free)
python3 02_preprocess.py        # screening  -> data/corpus_clean.csv, data/screening_log.json
python3 02b_embed.py            # MiniLM embeddings
python3 03a_sensitivity.py      # 12 settings x 5 seeds -> data/sensitivity.csv
python3 03_topic_model.py       # final BERTopic -> data/doc_topics.csv, topic_info.csv, ...
python3 04_analysis.py          # all statistics + figures -> data/stats.json, figures/*.pdf
cd ../paper && tectonic main.tex
```
The corpus definition is in `scripts/query_def.py`. Markers are in `scripts/markers.py`; their manual precision audit is in `data/marker_audit.csv`.


An OpenAlex API key is optional. Set it in the `OPENALEX_API_KEY` environment variable.

## Key numbers
- **Corpus:** 5,433 works (census of the query): Pre 167, 2023 625, 2024 1,412, 2025 3,229.
- **Intensity:** ×82 per million works between 2019 and 2025, compared with ×14 for AI-titled works.
- **Model stability:** leaf selection, minimum cluster size 60 → 21 topics, ARI = 0.986 across 5 seeds.
- **Topic change:** topic × period χ²(60) = 1215, Cramér's V = 0.27.
- **Novice gap:**

  | Marker | Writing-support literature (M1) | Publishing literature (M4) |
  |---|---|---|
  | Hallucination | 1.5% | 11.0% |
  | Disclosure | 4.6% | 23.4% |
