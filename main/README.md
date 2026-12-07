# Research on arXiv Before and After ChatGPT: Volume, Fields and Authorship

Final Individual Project, Data Visualisation (Research Through Data Visualisation), National Economics University.
Author: Nguyễn Khắc Thụ, student ID 11248480, class AI 66A.
Code repository: https://github.com/thunopro/final_vis

**Research questions** (before vs after ChatGPT, released 30 Nov 2022):

- **RQ1, Volume:** How did the number of new arXiv papers change?
- **RQ2, Fields:** How did the mix of research fields and categories change, including cross-listing?
- **RQ3, Authors:** How did the number of authors per paper change?

**Technique:** descriptive time-series analysis (course *Family D: Temporal, Sequence & Process Analytics*). It uses
monthly series, a 12-month moving average and seasonality, and compares equal 36-month windows
(Dec 2019 – Nov 2022 vs Dec 2022 – Nov 2025, with Dec 2016 – Nov 2019 as a baseline and Dec 2025 – Sep 2026 as an extension).
The statistics are counts, % with denominators, percentage points, median [IQR] and the two-sided Mann–Whitney U test.
The analysis is descriptive and makes no causal claim.

## 1. Data

| Data | Source | Licence | Use |
|---|---|---|---|
| arXiv Dataset metadata (3,224,635 papers, 14 columns) | Cornell University, Kaggle `Cornell-University/arxiv` (`arxiv-metadata-oai-snapshot`); Hugging Face mirror `librarian-bots/arxiv-metadata-snapshot`, revision `c428226b` (27 Oct 2026) | CC0 | all analyses |
| arXiv monthly submission statistics | https://arxiv.org/stats/get_monthly_submissions | public | validation of yearly counts only |
| arXiv category taxonomy | https://arxiv.org/category_taxonomy | public | code → category name |

The raw parquet files (2.6 GB) are not included in the submission. `src/00_download_data.py` downloads the pinned
revision and checks the SHA-256 sums in `data/raw/arxiv_metadata/SHA256SUMS`.
Other sources that were evaluated but not used (see `notes/SOURCE_EVALUATION.md`) are kept in `../archive/`.

## 2. How to reproduce

```bash
pip install -r requirements.txt
cd src
python 00_download_data.py   # ~2.7 GB download, checksum check
python run_all.py            # ~25-30 min, peak RAM ~4 GB; rewrites every table and figure
```

Paper: `cd paper && tectonic main.tex`. Slides: `cd slides && python make_slide_figs.py && python make_tables.py && tectonic slides.tex`
(XeLaTeX; fonts Liberation Serif and DejaVu Math TeX Gyre for the paper, Lato for the slides).
`OUTLINE.md` lists what each slide and each page of the paper says.

## 3. Pipeline: which step makes which output

| Part | Script | Main outputs (`outputs/figures`, `outputs/tables`) |
|---|---|---|
| Build | `src/10_arxiv_build.py` | `data/interim/arxiv_meta.parquet`: one slim row per paper (submission date, primary category, counts) |
| 1 Profiling & preparation | `src/12_profiling_preparation.py` | P1 cleaning flow, P2 missing values, P3 validation vs official counts; tables P1–P4; `data/processed/arxiv_clean.parquet` (1,983,132 papers) |
| 2 EDA | `src/13_eda.py` | E1 monthly total, E2 seasonality, E3 field composition, E4 distributions, E5 by field; tables E1–E3 |
| 3 Technique | `src/14_technique_diagram.py` | D1 technique diagram (overview, study windows, worked example) |
| 4 Results | `src/17_rq_volume_fields_authors.py` | Q1a–Q1b (RQ1), Q2a–Q2c (RQ2), Q3a–Q3b (RQ3), S1 six-indicator synthesis; tables Q1a–Q3b, Q1c (window growth by field), Q2e (all categories ranked by growth), S1 |

Written notes: `notes/EDA_NOTES.md` (Describe → Notice → Limit → Check), `notes/00_PROJECT_LOG.md` (decisions by date).

## 4. Key assumptions and checks

- **Submission date** is the date of the first version (`versions[0]`). Later revisions are not counted again.
- **Field** is the primary category, which is the first code in `categories`. The 150 codes are grouped into
  computer science, physics, mathematics and other fields (statistics, EESS, economics, q-bio, q-fin).
  A paper is *cross-listed* if it has two or more codes.
- **Authors** is the length of `authors_parsed`. Counts are right-skewed (maximum 3,435), so the analysis reports medians and shares.
- **Cleaning:** 93 duplicate ids and 6,093 withdrawn papers were removed. The study window is Dec 2016 – Sep 2026;
  Oct 2026 is excluded because it is an incomplete month.
- **Validation:** yearly counts match arXiv's official statistics within 99.8–100.3% for 2017–2025 (table P4, figure P3).
- **Seasonality** (January low, October high; figure E2) is handled by comparing windows that cover the same calendar months.
- **Limits:** the analysis is descriptive and not causal. arXiv holds preprints in quantitative fields only (about 6–7% of world
  S&E articles), so the conclusions are about arXiv, not all science. The 2026 data cover January–September only.

## 5. Folder structure

```
main/
  README.md            this file
  OUTLINE.md           what each slide and each paper page says
  requirements.txt
  src/                 00_download_data.py, 10-17 analysis scripts, run_all.py, paths.py
  data/raw/            arxiv_metadata/ (parquet, not in git; SHA256SUMS), arxiv_monthly_submissions/, arxiv_taxonomy/
  data/processed/      arxiv_clean.parquet (not in git), arxiv_taxonomy.csv
  outputs/figures/     P*, E*, D1, Q*, S1 (PNG)
  outputs/tables/      the same codes (CSV)
  paper/               main.tex, main.pdf
  slides/              slides.tex, slides.pdf, speaker_script_vi.md,
                       make_slide_figs.py -> fig/, make_tables.py -> tables/
  notes/               TECHNIQUE.md, RESULTS.md, EDA_NOTES.md, SOURCE_EVALUATION.md,
                       00_PROJECT_LOG.md, CONTEXT_for_chatgpt.md
../archive/            earlier drafts, old research questions and unused data sources (not part of the submission)
```

## 6. Use of generative AI

Claude (Anthropic) helped write code and draft text. The author checked the analyses, numbers, figures and references
and takes responsibility for them.
