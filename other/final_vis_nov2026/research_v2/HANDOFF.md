# research_v2 – status (2026-11-26)

## Re-posed research questions
- **RQ1 (Exploration):** How did the volume, the intensity (per million English articles/reviews indexed in OpenAlex) and the disciplinary composition of publications on AI in academic research and writing change between 2019 and 2025?
- **RQ2 (Technique – BERTopic, Family G):** Which research themes does dynamic BERTopic identify, and how did their prevalence change from the pre-ChatGPT period (≤30 Nov 2022) to 2023, 2024 and 2025?
- **RQ3 (Interpretation):** What do the emerging and declining themes suggest about the opportunities and risks of GenAI for novice researchers and first-time academic authors?

## Data (DONE) – full census, not a sample
- `scripts/query_def.py`: corpus = union of two exact-phrase definitions.
  - A: AI term in title AND practice term in title/abstract (5,292).
  - B: practice term in title AND AI term anywhere (1,711).
  - Union: 5,699 unique works. Types article|review, English, has abstract, 2019–2025.
- Manual precision audit:
  - A (100 random titles): ≈56% core scope (research/academic writing, publishing, peer review, integrity, AI-text detection); ≈94% incl. AI in higher education; ≈6% off-topic.
  - B (40 random titles): ≈85% core scope.
- Screening (`data/screening_log.json`): −172 length, −45 non-English, −49 duplicate titles → **5,433 works**. Pre-ChatGPT period 167 works, post-ChatGPT period 5,266.
- Works per year: 2019: 24; 2020: 34; 2021: 59; 2022: 70; 2023: 605; 2024: 1,412; 2025: 3,229.
- Normalisation (`data/reference_counts.json`): ≈8.5 → ≈698 per million works (×80), vs AI-titled works ×14 and all works ×1.6.

## Model (DONE)
- Sensitivity (`data/sensitivity.csv`): HDBSCAN `eom` was unstable (ARI as low as 0.006). Chosen setting: **leaf, min_cluster_size=60 → 21–22 topics, ARI = 0.986 over 5 seeds**.
- `scripts/03_topic_model.py` → `data/doc_topics.csv`, `topic_info.csv`, `topics_over_time.csv`, `topic_hierarchy.csv`.
- Raw outlier share is 41.8%; outliers were reassigned by embedding similarity (`topic_raw` column keeps the raw assignment).

### Proposed topic labels and macro-themes
- **M1 Writing & language support:** T0 AI writing tools/feedback; T2 ChatGPT for EFL academic writing; T12 AI in English language teaching.
- **M2 GenAI in teaching & learning:** T1 ChatGPT in HE perceptions; T4 AI in teaching/learning; T5 GenAI adoption in HE; T17 medical/nursing education.
- **M3 Integrity, detection & governance:** T8 academic integrity; T11 plagiarism-detection methods; T13 institutional governance/policy; T15 assessment redesign; T16 AI-text detection; T20 plagiarism behaviour.
- **M4 Scholarly publishing & research workflow:** T3 publishing ethics/authorship; T6 peer review; T7 ChatGPT in scientific writing (peaks 2023); T14 medical writing/journal policy; T19 bibliometrics.
- **M5 Adjacent / off-scope:** T9 clinical ML (off-scope noise, mostly pre-era); T10 ChatGPT in healthcare; T18 copyright/IP.

## RQ3 markers
- Defined in `scripts/markers.py`.
- Precision audit (10 snippets per marker): `data/marker_audit.csv`.
- Weak markers to tighten before use: "critical thinking" (0.6) and "plagiarism" as *risk framing* (0.6).

## STATUS: DONE (paper/main.pdf). Former TODO list kept for reference
1. `04_analysis.py`:
   - RQ1: counts + normalised index; field mix by year.
   - RQ2: topic × period (Pre/2023/2024/2025) shares with χ² and Cramér's V; macro-theme shares with Wilson 95% CIs; robustness check with raw (core-only) assignments.
   - RQ3: markers by period; markers within the novice subset (`NOVICE` regex).
2. Figures (IEEE, vector):
   - TikZ PRISMA flow + pipeline.
   - RQ1 counts + index.
   - Field mix.
   - 2-D topic map (UMAP, coloured by macro-theme).
   - Topic × period heatmap.
   - Markers by period.
3. Rewrite `paper/main.tex` (reuse IEEEtran setup from `../paper_ieee`).
   - Tables: topic table; sensitivity table.
   - Limitations: query precision, 167-work pre-era, outlier reassignment, regex markers.
4. Note: OpenAlex without an API key allows ≈100 requests/day and no cursor paging. All responses are cached in `data/cache/`, so re-runs cost nothing.
