# Source evaluation — which ready-made dataset to build on (2026-12-07)

Scores 1 (poor) – 5 (excellent). "Consistent" = same source, same definition for every year 2019–2025.
Per-paper content (title/abstract) is required for BERTopic (RQ2); counts alone only answer RQ1.

| # | Dataset (owner) | Unit | Coverage | Years usable | Content per paper | Consistent yr→yr | Access | Downloaded? | Authority | Fit RQ1 | Fit RQ2 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **arXiv metadata snapshot** (Cornell/arXiv; HF mirror of the Kaggle set, 27 Oct 2026) | paper | physics, math, CS, stats, q-bio, q-fin, EESS, econ — preprints | 1991–2026 (2026 to 22 Oct) | title, **abstract 100%**, authors, categories, v1 date to the second, DOI, journal-ref | **5** — matches arXiv's official monthly counts 99.8–100.4% (2017–25) | CC0, 2.5 GB parquet, offline | **yes — 3,224,635 papers** | 5 | 5 | 5 | **MAIN DATASET** |
| 2 | arXiv official monthly submissions (arxiv.org/stats) | month | all arXiv | 1991-07 – 2026-11 | none | 5 | free CSV | yes | 5 | 5 | 1 | validation of #1 |
| 3 | World Bank IP.JRN.ARTC.SC (from NSF / Scopus) | country-year | S&E journals + conferences, 217 countries | 1996–**2023** | none | 5 (fractional counts) | CC BY 4.0 CSV/Excel | yes | 5 | 3 (only one post-ChatGPT year) | 1 | context only |
| 4 | NSF Science & Engineering Indicators 2026 (Scopus) | country-year | as #3 | 2002–**2024** | none | 5 | public xlsx | yes | 5 | 3 | 1 | context only |
| 5 | SCImago Country Rank (Scopus) | country-year | all Scopus fields | 2019–2025 | none | 3 — whole counting (sums exceed world total); citations & H-index not year-comparable | free Excel (manual, Cloudflare) | yes (user) | 4 | 3 | 1 | context only |
| 6 | Kobak et al. excess-vocabulary counts (Univ. Tübingen, MIT) | word-year | all PubMed abstracts (~1.4M/yr) | 2010–**2024** | word counts only | 5 | GitHub csv | yes — 362,442 words × 15 yrs | 5 (Science Advances 2025) | 4 (writing-style change) | 1 | strong evidence, cite/replicate |
| 7 | Retraction Watch (Crossref) | retraction notice | all publishers | 1927–2026 | title, reason, subject, country | 4 (retraction date ≠ publication date) | free CSV, daily | yes — 74,399 records | 5 | 3 (integrity) | 1 | side analysis |
| 8 | OpenAlex | paper | all fields ~250M | 2019–2026 | abstract (inverted index), field, country | 5 | CC0; API needs key for volume, full dump ~400 GB | sample 5,699 + counts | 5 | 5 | 4 | not feasible today (API budget / dump size) |
| 9 | Crossref (REST counts + 100-record sample) | paper (DOI) | everything with a DOI | 2019–2026 | abstract only for ~50–56%, no topic field | 3 — publisher-deposited metadata | free API; full file 208 GB | counts + sample | 4 | 4 | 2 | too heavy, patchy abstracts |
| 10 | Semantic Scholar (public bulk search sample) | paper | all fields | 2019–2025 | abstract ~47% in sample | 2 — yearly totals irregular (2019: 8.6M > 2022: 6.4M) | full dataset needs key | sample 4×1,000 | 4 | 2 | 3 | not chosen |
| 11 | PubMed (E-utilities counts + 1,854-record corpus) | paper | biomedicine only | 2019–2026 | abstract, MeSH | 5 | free; full baseline ~40 GB XML | counts + corpus | 5 | 4 | 3 | biomedical only |

## Decision
Build on **#1 arXiv metadata**: one source, one definition, every paper with its abstract, exact submission dates,
171 subject categories, 2019–2025 complete (2026 partial), verified against arXiv's own official statistics, free and offline.
Limitation to state: preprints in quantitative fields (CS ≈ 28% → 45% of submissions 2019→2025), not all of science.
Other datasets are kept in data/raw for context and are NOT merged into the arXiv analysis.
