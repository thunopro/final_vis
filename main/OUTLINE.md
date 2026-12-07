# Outline: what each slide and each page says

## Slides (`slides/slides.pdf`, 15 slides, about 10 minutes)

Each slide makes one point. The title states the point; the chart is the evidence; a yellow **Answer** line closes each research question.

| # | Section | Title (the point) | Evidence |
|---|---|---|---|
| 1 | — | Research on arXiv before and after ChatGPT | Name, student ID, class |
| 2 | Why this question | Papers read differently after ChatGPT. Did the research itself change? | What we know (wording changed) vs what we do not know (volume, fields, teams) |
| 3 | Questions | We ask three questions about arXiv | RQ1 Volume, RQ2 Fields, RQ3 Authors |
| 4 | The data | Our data: the full arXiv archive of 3.2 million papers | Source and licence; one sample record |
| 5 | The data | We keep the two million papers from December 2016 to September 2026 | Cleaning flow (P1); counts match arXiv's official figures within 0.3% |
| 6 | Exploring the data | Two patterns in the data shaped our method | Seasonality (E2): compare the same months. Author counts (E4): use shares, not averages |
| 7 | Method | We compare three years before ChatGPT with three after | 5-step pipeline (Family D) and the timeline of the windows |
| 8 | RQ1 Volume | Growth stalled in 2021 and 2022, then returned at 12–17% a year | Papers per year (Q1a). **Answer RQ1** |
| 9 | RQ2 Fields | Computer science has grown steadily towards half of arXiv | Field mix by year (Q2a); the rise began before ChatGPT |
| 10 | RQ2 Fields | Inside computer science, vision and language gained the most share | Category share change (Q2b) |
| 11 | RQ2 Fields | Fewer papers now list a second category | Cross-listing by field (Q2c). **Answer RQ2** |
| 12 | RQ3 Authors | Teams of four to nine authors became the most common by 2023 | Team-size mix by year (Q3a) |
| 13 | RQ3 Authors | Large CS teams rose from 3% to 8% of papers, and single authors came back | Single authors and 10+ author teams by field (Q3b). **Answer RQ3** |
| 14 | Putting it together | The three answers in one table | Before / after / January–September 2026, rounded numbers |
| 15 | Limits | What this study cannot tell us | Not causal; arXiv only (about 7% of world science); 2026 incomplete. Thank you |

The speaker script (Vietnamese) with timings and likely questions is `slides/speaker_script_vi.md`.

## Report (`paper/main.pdf`, IEEE conference format, 5 pages)

Written like the slides: plain sentences and a few rounded numbers; exact values are in the figures and `outputs/tables/`.

| Page | Sections | What it says | Figures and tables |
|---|---|---|---|
| 1 | Abstract; I. Introduction and Related Work; II.A Data source; II.B Preparation | Wording of papers changed after ChatGPT; nobody has tracked volume, fields and team size together. Three RQs; descriptive, not causal. The arXiv Dataset, the columns used, and cleaning to about two million papers. | Table I: columns used |
| 2 | II.C Exploratory analysis; II.D Technique; III.A RQ1; III.B RQ2 | Seasonality and skewed author counts shape the method; four-step technique with a worked example. RQ1: two flat years, then fast growth; about a third more papers a month. RQ2: CS towards half of arXiv (an old trend), AI and language topics grow fastest, fewer papers list a second category. | Fig. 1 validation; Fig. 2 seasonality |
| 3 | III.C RQ3; III.D Synthesis; IV. Discussion | Teams of 4–9 most common; large CS teams from about 3% to 8%; single authors back in 2026. Which trends sped up, continued or reversed. Possible readings (untested) and limits. | Fig. 3 technique diagram; Figs. 4–5 RQ1 |
| 4 | V. Conclusion; Data, code and use of AI | The answer to each RQ in one sentence; how to reproduce; use of AI. | Figs. 6–9: field mix, categories, cross-listing, team size |
| 5 | References | 15 references | Fig. 10 single authors and large teams; Fig. 11 synthesis |

## Where each figure comes from

| Figure | Script | Used in |
|---|---|---|
| P1, P3 (P2 profile only) | `src/12_profiling_preparation.py` | slide 5; paper Fig. 1 |
| E2, E4 (E1, E3, E5 extra EDA) | `src/13_eda.py` | slide 6; paper Fig. 2 |
| D1 technique diagram | `src/14_technique_diagram.py` | paper Fig. 3 (slide 7 is drawn in LaTeX) |
| Q1a–Q3b, S1 | `src/17_rq_volume_fields_authors.py` | slides 8–13; paper Figs. 4–11 |
