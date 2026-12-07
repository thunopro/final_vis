# Step 3 — Technique: descriptive time-series analysis (course Family D, temporal analytics)

Figure: outputs/figures/D1_technique_diagram.png (+ .pdf), script src/14_technique_diagram.py.
Structure follows the course brief "Explain your selected technique" (5 questions).

1. **What problem does it solve?**
   We want to know how arXiv research changed after ChatGPT (30 Nov 2022) in volume (RQ1), fields (RQ2) and number of
   authors (RQ3). A single after-vs-before number cannot tell a new change from a trend that was already under way;
   monthly series with a baseline window show both the level and the earlier trend.

2. **Why does it fit the RQs?**
   All three RQs are about change over time. Each answer is a count or a share of papers per month, so time series,
   a 12-month moving average and a comparison of equal windows answer them directly and are easy to read on a chart.
   The data are the full population of arXiv papers, so the task is describing, not estimating.

3. **What data does it need?**
   One row per paper: date of first version (month, window), primary category (field), number of categories
   (cross-listed), number of authors. Source: arXiv Dataset (Cornell, CC0), 1,983,132 papers after preparation.

4. **How does it work, in principle?**
   - Step 1 Prepare: remove 93 duplicates and 6,093 withdrawn papers, keep full months Dec 2016 – Sep 2026.
   - Step 2 Measure: each paper -> month, field, cross-listed yes/no, number of authors
     (example: arXiv 2511.14688 -> 2025-11, after, CS, cross-listed (2 codes), 3 authors).
   - Step 3 Monthly series: 118 months x 4 fields; counts, shares, 12-month moving average.
   - Step 4 Compare: AFTER (Dec 2022 – Nov 2025) vs BEFORE (Dec 2019 – Nov 2022), 36 months each, same calendar months
     (removes the seasonal pattern found in EDA: January low, October high). Baseline window Dec 2016 – Nov 2019:
     was the trend already there? Extension Dec 2025 – Sep 2026: does the change continue?

5. **What do its outputs mean?**
   - RQ1: papers per month/year, growth %, window averages.
   - RQ2: field and category shares and their change in percentage points (pp); % cross-listed papers.
   - RQ3: team-size groups (1, 2-3, 4-9, 10+), % solo, % 10+, median [IQR].
     Example: CS papers with 10+ authors 4,239/178,167 = 2.38% -> 17,335/308,944 = 5.61% (+3.23 pp).
   - Mann–Whitney U (two-sided) on 36 monthly values before vs 36 after; with >500,000 papers per window almost every
     p-value is tiny, so the size of the change is what is interpreted.

**Limits:** descriptive, not causal (other events in the same period are not separated out); arXiv covers quantitative
fields only (~6–7% of world S&E articles); 2026 covers January–September only.
