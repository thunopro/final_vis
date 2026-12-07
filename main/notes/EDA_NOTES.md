# Step 2 — EDA notes (Describe → Notice → Limit → Check)

Data: data/processed/arxiv_clean.parquet — 1,983,132 papers, Dec 2016 – Sep 2026 (script: src/13_eda.py).
EDA is descriptive only; the before/after-ChatGPT comparison is in the Results step.

| Fig | Describe | Notice | Limit | Check next |
|---|---|---|---|---|
| E1 Monthly total | Submissions rose from ~10k/month (2017) to ~30k (2026); Sep 2026 = 39,258 (official arXiv count 40,363). | Growth flattens 2020–2022 (~15k/month), then steepens from 2023. | Counts include every arXiv field; a rising curve can reflect more preprint posting, not more research. | Split by field (Results F1); compare equal 36-month windows. |
| E2 Seasonality | Each month as % of its year's monthly average, 2017–2025. | January ≈ 87% and August ≈ 93% (holidays); October ≈ 113% (conference deadlines). | Nine values per month only; pattern is descriptive. | Compare like-for-like periods (same calendar months) — done: 36-month windows Dec–Nov. |
| E3 Composition | CS 36.7%, physics 35.9%, maths 18.5%, other 9.0%; top categories cs.CV 7.8%, cs.LG 7.1%, cs.CL 4.3%. | Three of the four largest categories are AI-related CS. | Pooled 2016–2026, so composition mixes before and after ChatGPT. | Composition by period (RQ1). |
| E4 Distributions | Authors per paper: median 3 [IQR 2–5], mean 5.3, max 3,435, skewness 36. Abstract: median 159 words [119–200], skewness 0.02. | Author counts are heavily right-skewed (large physics collaborations); abstract length is near-symmetric. | Mean is misleading for authors. | Report median [IQR]; use Mann–Whitney rather than t-test for authors. |
| E5 By field | Median authors: CS 4, physics 4, other 3, maths 2. Median abstract: CS 174, other 168, physics 162, maths 104 words. | Maths abstracts are much shorter and use LaTeX heavily. | Field mix changes over time, so pooled trends can be driven by composition. | Report RQ2/RQ3 markers by field, not only overall. |
| E6 Text markers | Share of abstracts containing each marker, all years pooled: "results" 30.2%, LLM terms 5.2%, AI-style words 0.11–3.3%. | Most AI-style words are rare (delve 0.20%, 3,889 papers). | Rare markers are noisy in small samples → use the full dataset, not a sample. | Trend of each marker by month (RQ2), LLM share by field (RQ3); manual check of 50 LLM-flagged papers. |

Tables: outputs/tables/E1_numeric_summary.csv, E2_fields.csv, E3_top15_categories.csv, E4_marker_frequencies.csv.
