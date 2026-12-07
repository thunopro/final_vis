# Project log — final_visual/main

Topic (approved proposal): *How Has Generative AI Changed Academic Research Practices? A Topic Modeling Analysis Before and After ChatGPT* — BERTopic on OpenAlex.

## Folder rules
- `main/` = the one version we build and submit. `../other/` = earlier attempts, kept untouched:
  - `other/final_vis_nov2026/` — the original final_vis folder (Nov 2026: OpenAlex + BERTopic v1/v2, IEEE paper drafts, slides).
  - `other/survey_network_dec07/` — Global ChatGPT Student Survey network project (built 7 Dec from a stale context note; not the approved topic).
  - `other/bertopic_draft_dec07/` — 7 Dec draft (broad OpenAlex pull 18,784 records, PubMed counts, official statistics).
- One data source for the analysis: **OpenAlex**. Other sources are kept in `data/reference_only_not_merged/` and are never merged into the analysis tables.

## Step 1 — Data (status: DONE, 2026-12-07)
| What | File | How |
|---|---|---|
| Corpus: 5,699 works, raw JSON as returned by the API | `data/raw/openalex/openalex_corpus_raw.jsonl` | `src/01a_download_openalex.py` (query in `src/query_def.py`, collected 2026-11-26) |
| Same corpus as a readable table (24 columns, no record removed) | `data/raw/openalex/openalex_corpus_flat.csv` | `src/01c_flatten_openalex.py` |
| Yearly counts, same base filter (all works, AI-in-title, definitions A/B) | `data/raw/openalex/openalex_counts_by_year.json` | step 1a |
| Field×year and word×year counts (optional context) | `openalex_counts_field_year.json`, `openalex_counts_words_year.json` | `src/01b_openalex_counts.py` — **pending: keyless API budget used up (HTTP 429)**; re-run with `OPENALEX_API_KEY` or after 00:00 UTC |
| Raw API responses (audit trail, makes re-runs offline) | `data/raw/openalex/api_cache/*.json` | automatic |

Base filter used everywhere: `publication_year:2019-2025, language:en, has_abstract:true, type:article|review`.

## Next steps (not started — wait for user go-ahead)
2. Data profiling & preparation (8 checks, cleaning log, before/after).
3. EDA (univariate → bivariate → multivariate; Describe→Notice→Limit→Check next).
4. BERTopic + diagram. 5. Results & validation. 6. Paper, slides, repo.

## 2026-12-07 (afternoon) — user decision
- OpenAlex 5,699-work corpus rejected by the user (too small, off-target). Kept in data/raw/openalex for the record only.
- Downloaded the official World Bank indicator **IP.JRN.ARTC.SC — Scientific and technical journal articles**
  (source: NSF Science & Engineering Indicators, Scopus, S&E fields, fractional counts by country), 1996–2023,
  217 countries + 49 aggregates: `data/raw/worldbank_IP.JRN.ARTC.SC/` (official CSV zip, official Excel,
  World Bank metadata files, and a tidy long copy `wb_articles_long.csv` — values unchanged).

## 2026-12-07 — Source search & evaluation
Downloaded ready-made datasets into data/raw/: arxiv_metadata (3.22M papers), arxiv_monthly_submissions, scimago_country_rank (user-downloaded),
worldbank_IP.JRN.ARTC.SC, kobak_excess_vocab, retraction_watch, crossref_sample, semantic_scholar_sample, openalex (sample).
Evaluation table: notes/SOURCE_EVALUATION.md. **Decision: arXiv metadata = main dataset.**

## 2026-12-07 — Feasibility run on arXiv (basic statistics only)
- User instruction: only basic statistics from the course (counts, %, pp, median [IQR], Mann–Whitney); no BERTopic / ITS.
- src/10_arxiv_build.py -> data/interim/arxiv_meta.parquet (3,224,542 papers after removing 93 duplicate ids; no text) + arxiv_text_sample.parquet (10% of 2019–2025, 143,469; not used yet).
- src/11_arxiv_basic_stats.py -> outputs/tables/T1–T6, outputs/figures/F1–F5. Windows: earlier 2016-12..2019-11, pre 2019-12..2022-11, post 2022-12..2025-11.
- Key numbers: total papers +34% after vs +31% before; CS +73% vs +74% (no acceleration over 36-month windows), CS share 32.8% -> 42.5%;
  LLM mentions in CS 1.1% (2022) -> 26.7% (2025); 'underscore' x23, 'delve' peak 2024 then decline (also in 2026).

## 2026-12-07 — FINAL research questions (user asked to lock them)
Title (proposed): "Early Signals of ChatGPT's Impact on Research: Evidence from 3.2 Million arXiv Preprints".
Scope: conclusions are about arXiv (quantitative fields), NOT world science (arXiv ≈ 6–7% of world output; NSF/Scopus only cited as context).
- RQ1 Volume: How did the number and field composition of arXiv submissions change after ChatGPT (Nov 2022)?
- RQ2 Writing style: Has the language of arXiv abstracts changed since ChatGPT, and has the change lasted?
- RQ3 Spread: Did large language models spread as a research topic beyond computer science, and how fast?
Methods: basic statistics only (counts, %, pp, median [IQR], Mann–Whitney). Periods: before Dec19–Nov22, after Dec22–Nov25 (36 months each), extension Dec25–Sep26.
Step 1 done: src/12_profiling_preparation.py -> data/processed/arxiv_clean.parquet (1,983,132 papers), tables P1–P4, figures P1–P3.

## 2026-12-07 — Step 2 EDA done
src/13_eda.py -> outputs/figures/E1–E6, outputs/tables/E1–E4, notes/EDA_NOTES.md (Describe/Notice/Limit/Check).
Sep 2026 spike (39,258) confirmed by official arXiv stats (40,363).

## 2026-12-07 — Step 3 technique diagram done
src/14_technique_diagram.py -> outputs/figures/D1_technique_diagram.png/.pdf (overview + study windows + worked example arXiv 2511.14688).
notes/TECHNIQUE.md answers the course's 5 questions (problem, fit, data, how it works, outputs).

## 2026-12-07 — Step 4 results done
src/15_rq2_word_flags.py (20 style + 4 control words) and src/16_results.py -> figures R1a–R1c, R2a–R2c, R3; tables R1a–R3b; notes/RESULTS.md.
User asked to keep focus on analysis + visualisation (no manual validation). 2026 drop in style words checked: abstracts otherwise normal → real change.

## 2026-12-07 — RQs REVISED by user (supersedes earlier RQ2/RQ3 on wording & LLM spread)
- RQ1 volume (papers per year/month), RQ2 fields (field mix, category shares, cross-listing), RQ3 number of authors.
- Technique = Family D (Temporal analytics): descriptive time-series — monthly series, 12-month moving average,
  seasonality, before/after comparison around Nov 2022 (not Family K: no causal claim, no untreated control group).
- src/17_rq_volume_fields_authors.py -> figures Q1a,Q1b,Q2a–Q2c,Q3a,Q3b; tables Q1a–Q3b.

## 2026-12-07 — Deliverables
- Technique diagram D1 redrawn for RQ1 volume / RQ2 fields / RQ3 authors (Family D); notes/TECHNIQUE.md, RESULTS.md rewritten (old versions in notes/archive_old_rqs/).
- S1 six-indicator synthesis figure added to 17_rq_volume_fields_authors.py (2026 shown as monthly average to avoid partial-year drop).
- Reproducibility: src/00_download_data.py (pinned HF revision c428226b + SHA256SUMS), src/run_all.py, requirements.txt, README.md.
- Paper paper/main.tex (IEEEtran, 6 pages, ~2,000 words main text) and slides/slides.tex (14 slides) + speaker_script_vi.md.
- Numbers in the paper re-checked by script (seasonality Jan 85%, maths solo 29.0%).
