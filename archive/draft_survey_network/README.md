# Which ChatGPT Uses Go Together?
**A null-model co-occurrence network of students' tasks in two global survey waves (2023–24 vs 2024–25)**

Final Individual Project — *Research Through Data Visualisation* — National Economics University.

| Deliverable | File |
|---|---|
| Research paper (IEEE, LaTeX) | `paper/main.tex` → `paper/main.pdf` |
| Defence slides (Beamer, 16:9, ~10 min) | `slides/slides.tex` → `slides/slides.pdf` |
| Speaker script (Vietnamese) | `slides/speaker_script_vi.md` |
| Reproducible code | `src/` (`python src/run_all.py`) |
| All figures (PNG + PDF) | `outputs/figures/` |
| All result tables (CSV/JSON) | `outputs/tables/` |

## Research questions
- **RQ1 (explore)** — How often do students use ChatGPT for 12 tasks, and how did it differ between 2023–24 and 2024–25?
- **RQ2 (technique)** — Which tasks are co-used *more than chance*, and which clusters do they form?
- **RQ3 (explain & validate)** — Did the structure change between waves, and is it robust?

## Technique (one method, Appendix Family F — Social & Network Analytics)
Weighted co-occurrence network with a degree-preserving null-model backbone and Louvain communities:
1. binarise Q18 (use ≥ "Sometimes") → student × task 0/1 matrix
2. co-occurrence `C = XᵀX`, Jaccard edge weights
3. null model: 1,000 random matrices keeping each student's #tasks and each task's #users (column-pair swaps)
4. backbone: keep edge if `z = (J − mean_null)/sd_null > 3.29` (p < .001)
5. Louvain communities on the backbone; node strength `s_i = Σ_j J_ij`

## Data
Global ChatGPT Student Survey, public on Mendeley Data (CC BY 4.0) — raw files are included in `data/raw/`:
- Wave 1 (2023–24): Ravšelj, Aristovnik et al., doi:[10.17632/ymg9nsn6kn.2](https://data.mendeley.com/datasets/ymg9nsn6kn/2)
- Wave 2 (2024–25): Aristovnik, Ravšelj et al., doi:[10.17632/nv2343nwsb.2](https://data.mendeley.com/datasets/nv2343nwsb/2)

Q18a–l ("How often do you use ChatGPT for the following tasks?", 1 = Never … 5 = Always) has identical wording in both
questionnaires (`data/raw/*questionnaire.pdf`). The waves are independent convenience samples (not a panel, not a census).

## Reproduce
```bash
pip install -r requirements.txt
python src/run_all.py          # ≈12 min: rebuilds data/processed, outputs/tables, outputs/figures
# paper & slides (LaTeX; any TeX Live, or the single-binary Tectonic: https://tectonic-typesetting.github.io)
cd paper  && tectonic main.tex
cd slides && tectonic slides.tex
```
All random steps are seeded (`SEED = 2025` in `src/config.py`); reruns give identical numbers.

## Pipeline ↔ the four visualisation parts required by the lecturer
| Part | What was done (course framework) | Script | Outputs |
|---|---|---|---|
| **1. Data profiling & preparation** | Dataset card; data dictionary with semantic types; profiling log for the **8 checks** (structure, meaning, completeness, uniqueness, validity, consistency, distribution, coverage/timing — Week 11); cleaning log with evidence/decision/reason/rows (Week 4); before/after validation | `s1_profile_prepare.py`, `s1b_profiling_tables.py` | F01 sample flow, F02 missingness, F03 coverage; `tables/dataset_card`, `data_dictionary`, `profiling_log`, `cleaning_log`, `before_after` (.csv + .tex) |
| **2. EDA (RQ1)** | Univariate (Likert, breadth) → bivariate (task × wave rates with 95% CI, Cohen's h) → multivariate (one justified context variable: field); each figure read **Describe → Notice → Limit → Check next** | `s2_eda.py` | F04, F05, F06, F06b; `tables/eda_usage_rates.csv`, `eda_by_field.csv` |
| **3. Technique diagram / architecture** | Five questions (problem, fit, data, how, outputs); architecture left→right coloured by role with real shapes; worked toy example | `netlib.py`, `s5_diagram.py` | F07a architecture, F07 worked example |
| **4. Results, findings & model validation (RQ2–3)** | Backbone networks, z-heatmap, strength; validation V1 null-model check, V2 bootstrap (500×), V3 robustness (≥4 threshold, ≤300/country, no straight-liners, Social Sciences only), V4 100 Louvain seeds | `s3_network.py`, `s4_validate.py` | F08–F13, F12b; `tables/network_*.csv`, `bootstrap_membership.csv`, `validation_summary.csv` |

## Key results
- Use rose for all 12 tasks (+2.5 pp coding … +14.8 pp study assistance).
- Backbone = 20 / 21 of 66 pairs; 3 communities identical in both waves (ARI = 1.00):
  **Writing craft** (proofreading, professional, creative writing) · **Academic & research** (academic writing, research,
  summarising, translating, brainstorming) · **Problem-solving & study** (calculating, coding, study, personal).
- Brainstorming is a bridge (bootstrap: 54/46 split in W1 → 75% academic in W2). Translating is co-used *less* than chance with academic tasks.
- Validation: 100/100 Louvain seeds identical; no straight-liners ARI 1.00; country-capped ARI 0.74; Social Sciences only ARI 0.84/1.00 (problem-solving cluster is not a field-mix artefact); strict threshold (≥4) keeps the writing-craft and problem-solving cores but splits the academic cluster (ARI 0.32/0.50).
- Writing craft is the tightest cluster (mean within-cluster z ≈ 13–15); academic & research the loosest (z ≈ 2).

## Repository layout
```
data/raw/            original XLSX + questionnaires (CC BY 4.0)
data/processed/      analytic samples (csv.gz) + results.pkl (generated)
src/                 config, pipeline steps s1–s5, netlib (technique), run_all
outputs/figures/     F01–F13 (.png for slides, .pdf for paper)
outputs/tables/      CSV/JSON tables behind every number in the paper
paper/  slides/      LaTeX sources and compiled PDFs
make_submission.sh   builds submission/11248480_NguyenKhacThu_AI66A/ (add --zip to compress)
```

## AI-use statement
Generative AI (Claude) assisted with code and drafting. The author checked every analysis, number, figure and reference.
