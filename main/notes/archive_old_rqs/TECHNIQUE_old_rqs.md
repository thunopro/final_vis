# Step 3 — Technique: descriptive before/after comparison with a baseline window and a control word

Figure: outputs/figures/D1_technique_diagram.png (+ .pdf), script src/14_technique_diagram.py.
Structure follows the course brief "Explain your selected technique" (5 questions).

1. **What problem does it solve?**
   We want to know whether arXiv research changed after ChatGPT (30 Nov 2022) in volume (RQ1), writing style (RQ2)
   and topic spread (RQ3). A plain "after vs before" number cannot tell a real change from growth that was already
   happening; the technique adds two reference points so the change can be judged against them.

2. **Why does it fit the RQs?**
   All three RQs ask "how much did X change, and where?". Each answer is a count or a share of papers, so a comparison of
   shares between equal periods answers them directly, is easy to read on a chart, and needs no model assumptions.
   The data are the full population of arXiv papers (not a sample), so the main task is describing, not estimating.

3. **What data does it need?**
   One row per paper with: date of first version (period), primary category (field), number of authors, and the
   abstract/title text (yes/no flags for LLM terms and AI-style words). Source: arXiv Dataset (Cornell, CC0),
   1,983,132 papers after preparation (Step 1).

4. **How does it work, in principle?**
   - Step 1 Prepare: remove duplicates and withdrawn papers, keep full months Dec 2016 – Sep 2026.
   - Step 2 Measure: turn each paper into yes/no flags and numbers (worked example: arXiv 2511.14688 → field = CS,
     period = after, LLM = 1, underscore = 1, results = 1).
   - Step 3 Aggregate: share = papers with the flag / all papers, per field and period.
   - Compare: AFTER (Dec 2022 – Nov 2025) vs BEFORE (Dec 2019 – Nov 2022), 36 months each, same calendar months
     (removes the seasonal pattern found in EDA).
   - Two references: (a) baseline window Dec 2016 – Nov 2019 — was the BEFORE period already growing this fast?
     (b) control word "results" — does ordinary wording stay stable? A change counts only if it clearly exceeds both.
   - Extension Dec 2025 – Sep 2026: does the change last?

5. **What do its outputs mean?**
   - Growth % and percentage-point (pp) change in field shares (RQ1).
   - % of abstracts using each word, and the after/before ratio next to the control word (RQ2).
     Example (CS): "underscore" 150/178,167 = 0.08% → 7,440/308,944 = 2.41% (+2.32 pp, ×29);
     "results" 34.5% → 33.7% (−0.8 pp).
   - % of papers mentioning LLMs per field, and months after ChatGPT until each field reaches 1% and 5% (RQ3).
   - Median [IQR] with Mann–Whitney U for skewed numbers (authors per paper). With >500,000 papers per period almost
     every p-value is ~0, so the size of the difference is what is interpreted.

**Limits (stated in the paper):** descriptive, not causal — other events in the same period (more preprint posting,
growth of AI research before ChatGPT) are not separated out; keyword counts only capture papers that name LLMs explicitly;
arXiv covers quantitative fields only (~6–7% of world output), so conclusions are about arXiv.
