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

## Report (`paper/main.pdf`, IEEE conference format, 6 pages, about 2,100 words)

| Page | Sections | What it says | Figures and tables |
|---|---|---|---|
| 1 | Abstract; I. Introduction and Related Work; II.A Data source and profiling | ChatGPT changed the wording of papers, but nobody has tracked volume, fields and team size together on arXiv. Three RQs; the study is descriptive, not causal. The arXiv Dataset and the columns used. | Table I: columns used and derived variables |
| 2 | II.B–D Preparation, exploratory analysis, technique; III.A RQ1 Volume; start of III.B RQ2 | Cleaning (3,224,635 → 1,983,132 papers) and validation (99.8–100.3% of official counts). Seasonality and skewed author counts shape the method. Four-step technique with Mann–Whitney tests and a worked example. RQ1: yearly growth fell to about 2% in 2021–22 and returned to 12.5–16.5%; the window pace is similar (+33.8% vs +30.7%). | Fig. 1 validation; Fig. 2 seasonality |
| 3 | III.B RQ2 Fields; III.C RQ3 Authors | CS share 21% → 48%, at its earlier pace; cs.AI and cs.CL grew fastest; cross-listing falls from 2024 in every field. Teams grew until 2025; CS papers with 10+ authors 2.8% → 7.8%; single-author papers rose in 2026. | Fig. 3 technique diagram; Fig. 4 papers per year; Fig. 5 monthly windows |
| 4 | III.D Synthesis; IV. Discussion | Which indicators accelerated, continued or reversed. What is new and what continues; possible readings, stated as untested; limits (not causal, arXiv only, 2026 partial). | Figs. 6–9: field mix, categories, cross-listing, team size |
| 5 | V. Conclusion; Data, code and use of AI; References | The conclusion answers the three RQs. How to reproduce; use of AI. | Fig. 10 single authors and large teams; Fig. 11 six-indicator synthesis |
| 6 | References (end) | The rest of the 15 references | — |

## Where each figure comes from

| Figure | Script | Used in |
|---|---|---|
| P1, P3 (P2 profile only) | `src/12_profiling_preparation.py` | slide 5; paper Fig. 1 |
| E2, E4 (E1, E3, E5 extra EDA) | `src/13_eda.py` | slide 6; paper Fig. 2 |
| D1 technique diagram | `src/14_technique_diagram.py` | paper Fig. 3 (slide 7 is drawn in LaTeX) |
| Q1a–Q3b, S1 | `src/17_rq_volume_fields_authors.py` | slides 8–13; paper Figs. 4–11 |
