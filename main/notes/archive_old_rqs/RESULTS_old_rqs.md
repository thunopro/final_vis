# Step 4 — Results, findings and statistical tests

Script: src/16_results.py (word flags: src/15_rq2_word_flags.py). Data: 1,983,132 cleaned arXiv papers.
Periods: before = Dec 2019 – Nov 2022, after = Dec 2022 – Nov 2025 (36 months each), extension = Dec 2025 – Sep 2026.
Test: two-sided Mann–Whitney U on 36 monthly values before vs 36 after (course method). Effect sizes are what we interpret.

## RQ1 — Volume and field composition (Fig. R1a, R1b, R1c; Tables R1a–R1c)
- Yearly growth: +1.9% (2021), +2.4% (2022) → +12.5% (2023), +16.5% (2024), +16.5% (2025).
- 36-month totals: 543,969 → 727,603 papers (+33.8%); baseline window grew +30.7%.
- Computer science: 178,167 → 308,944 (+73.4%), same pace as the baseline (+74.0%); share 32.8% → 42.5% (+9.7 pp).
  Physics −5.9 pp, mathematics −3.0 pp. Median monthly CS papers 4,872 → 8,531 (MW p < 0.001).
- Largest share gains: cs.CV +2.55 pp, cs.CL +2.35 pp, cs.LG +1.49 pp, cs.AI +1.10 pp; losses: hep-ph −0.54, hep-th −0.47.
- **Finding:** after ChatGPT arXiv returned to fast growth, driven by AI-related computer science; CS was already growing
  this fast, so the clearest change is in composition, not in the speed of CS growth.

## RQ2 — Writing style (Fig. R2a, R2b, R2c; Tables R2a, R2b)
- Abstracts with ≥1 of 20 LLM-style words (monthly median): 14.2% before → 32.8% after (+18.6 pp, MW p < 0.001);
  CS 21.6% → 47.7%; maths 3.5% → 7.6%. Also among papers that do NOT mention LLMs: 14.2% → 30.5%.
- Every style word rose: underscore ×22.8, delve ×8.6, meticulous ×8.3, nuanced ×6.8 ... unveil ×1.3.
  Control words: results ×1.01, paper ×0.95, show ×0.88, however ×1.29.
- Peak around Feb–Apr 2025, then decline: extension 22.1% (−10.7 pp vs after, MW p = 0.002); CS 47.7% → 28.0%.
  delve fell back below its pre-ChatGPT level (extension/after = 0.09). 2026 abstracts are otherwise normal
  (length, "we", "the" stable), so the fall is a real change in wording.
- **Finding:** ChatGPT-era vocabulary spread quickly through arXiv abstracts in every field, peaked in early 2025 and
  has been falling since — the change has not lasted in its original form.

## RQ3 — Spread of LLMs beyond computer science (Fig. R3; Tables R3a, R3b)
- Share of papers mentioning LLMs, before → after → extension:
  CS 0.43% → 19.7% → 27.2%; quantitative finance 0.08% → 5.3% → 6.1%; quantitative biology 0.03% → 3.6% → 5.0%;
  economics 0.03% → 2.3% → 4.2%; EESS 0.01% → 1.8% → 3.7%; statistics 0.01% → 1.0% → 2.6%;
  physics 0.01% → 0.18% → 0.54%; mathematics 0.00% → 0.06% → 0.35% (all MW p < 0.001).
- Months after ChatGPT to reach 1%: CS 1, q-fin/q-bio/economics 6, EESS 12, statistics 25; physics and maths not yet.
  To reach 5%: CS 6, q-fin 16, q-bio 31, economics 43 months.
- Of all LLM papers, only ~3% have a non-CS primary field (2023–2026), and 60–73% of those are cross-listed to cs.
- **Finding:** LLMs spread outward from CS in order of closeness to computing (finance, biology, economics, engineering,
  statistics), but slowly; maths and physics remain below 1%.

## Limits
Descriptive, not causal; keyword counts capture papers that name LLMs or use the listed words; arXiv only (quantitative fields).
