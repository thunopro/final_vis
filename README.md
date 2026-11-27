# Final Individual Project: Research Through Data Visualisation

## Project Information
* **Research Title:** How Has Generative AI Changed Academic Research Practices? A Topic Modeling Analysis Before and After ChatGPT
* **Student Name:** Khac Thu
* **Affiliation:** Faculty of Data Science and Artificial Intelligence, College of Technology, National Economics University (NEU)
* **Course:** Data Visualisation (Final Individual Project Exam)
* **Instructor:** MSc. Thai Hoa Ngo
* **Dataset Source:** OpenAlex API (`https://api.openalex.org/works`), $N = 4,012$ peer-reviewed publications (2019–2025)
* **Technique Family:** NLP, Text & Discourse Analytics (Family G) — **BERTopic (Neural Topic Modeling with Dynamic Topics over Time)**

---

## 1. Project Overview & Deliverables
This repository contains the complete reproducible evidence trail for the final examination:
1. **Deliverable 1: Research Paper (Báo Cáo Nghiên Cứu)**:
   * **Bản Tiếng Việt Chuẩn Xuất Bản / Học Viện:** [`paper/bao_cao_nghien_cuu_tieng_viet.pdf`](file:///home/khacthu/Documents/univ/final_vis/paper/bao_cao_nghien_cuu_tieng_viet.pdf) ([Source Typst](file:///home/khacthu/Documents/univ/final_vis/paper/bao_cao_nghien_cuu_tieng_viet.typ))
   * **English IEEE Conference Paper:** [`paper/research_paper.pdf`](file:///home/khacthu/Documents/univ/final_vis/paper/research_paper.pdf) ([Markdown version](file:///home/khacthu/Documents/univ/final_vis/paper/research_paper.md))
2. **Deliverable 2: Defence Slides (Slide Thuyết Trình Bảo Vệ)**:
   * **Slide Bảo Vệ Tiếng Việt (16:9):** [`slides/slide_bao_ve_tieng_viet.pdf`](file:///home/khacthu/Documents/univ/final_vis/slides/slide_bao_ve_tieng_viet.pdf)
   * **English Defence Slides (16:9):** [`slides/defense_presentation.pdf`](file:///home/khacthu/Documents/univ/final_vis/slides/defense_presentation.pdf)
3. **Deliverable 3: Reproducible Work & Dashboard**:
   * **Interactive Web Dashboard:** [http://localhost:8088/dashboard/](http://localhost:8088/dashboard/) (or [`dashboard/index.html`](file:///home/khacthu/Documents/univ/final_vis/dashboard/index.html))
   * **Clean Datasets:** [`data/openalex_ai_academic_research_2019_2025.csv`](file:///home/khacthu/Documents/univ/final_vis/data/openalex_ai_academic_research_2019_2025.csv) and topic-enriched artifacts.
   * **Publication Figures (300 DPI):** 6 figures in [`figures/`](file:///home/khacthu/Documents/univ/final_vis/figures/).

---

## 2. Research Questions Addressed
* **RQ1 — Exploration:** How have the volume, accessibility, and disciplinary venues of academic publications concerning AI in scholarly research and scientific writing evolved between 2019 and 2025?
  * *Evidence:* Figure 1 & Dashboard Tab 1 demonstrate a 186% annualized post-2022 surge and 67.8% Open Access penetration following the November 2022 release of ChatGPT.
* **RQ2 — Technique Application:** What major research themes does BERTopic identify, and how did their prevalence change before versus after ChatGPT?
  * *Evidence:* Figures 2, 3, 4, 5 & Dashboard Tab 2 identify clusters (Conversational Drafting, Plagiarism/Detection, Peer Review Governance, Clinical Writing) and document the structural reallocation away from rule-based NLP mining.
* **RQ3 — Interpretation:** What do these changing research themes suggest about the practical opportunities and structural vulnerabilities of Generative AI for novice researchers and first-time academic authors?
  * *Evidence:* Figure 6 & Dashboard Tab 3 synthesize benefits (ESL/EFL equity, literature synthesis) against threats (hallucinated citations, cognitive atrophy, policy penalties), establishing the "Verify, Disclose, and Own" (VDO) governance framework.

---

## 3. Directory Structure
```
final_vis/
├── data/
│   ├── openalex_ai_academic_research_2019_2025.csv   # Primary clean corpus (N=4,012)
│   ├── openalex_raw_sample.json                      # Raw API records sample for audit
│   ├── document_embeddings.npy                       # Cached 384D MiniLM embeddings
│   ├── openalex_with_topics.csv                      # Enriched dataset with topic labels
│   ├── topics_summary.csv                            # Discovered topics & c-TF-IDF keywords
│   ├── topics_over_time.csv                          # Dynamic temporal topic trajectories
│   └── topic_era_comparison.csv                      # Pre- vs Post-ChatGPT cross-era shift
├── figures/
│   ├── fig1_rq1_publication_evolution.png            # Figure 1: Annual volume & OA trends (300 DPI)
│   ├── fig2_methodology_pipeline.png                 # Figure 2: BERTopic 5-stage pipeline diagram
│   ├── fig3_rq2_top_topics.png                       # Figure 3: Discovered semantic topics & frequencies
│   ├── fig4_rq2_topics_over_time.png                 # Figure 4: Longitudinal dynamic topic trajectories
│   ├── fig5_rq2_thematic_shift.png                   # Figure 5: Pre- vs Post-ChatGPT shift chart
│   └── fig6_rq3_opportunities_vs_challenges.png      # Figure 6: Novice author opportunities vs risks
├── dashboard/
│   └── index.html                                    # Standalone interactive Plotly.js dashboard
├── paper/
│   └── research_paper.md                             # IEEE conference-style research paper
├── slides/
│   └── defense_presentation.md                       # Defense presentation slides & oral script
├── scripts/
│   ├── download_openalex_data.py                     # OpenAlex API data harvesting pipeline
│   ├── train_bertopic_model.py                       # BERTopic modeling & dynamic topic analysis
│   ├── generate_figures.py                           # 300-DPI publication figures generation
│   └── build_dashboard.py                            # Interactive dashboard constructor
├── topic.txt                                         # Approved project proposal form
├── final_project_reqs.txt                            # Course final exam requirements & rubrics
└── README.md                                         # This documentation
```

---

## 4. How to Reproduce All Results

### Prerequisites
* Python 3.10+ (tested on Python 3.14)
* Core libraries: `bertopic`, `sentence-transformers`, `umap-learn`, `hdbscan`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `requests`

```bash
# If using custom environment, set PYTHONPATH
export PYTHONPATH=/home/khacthu/snap/antigravity-cli/common/local/lib/python3.14/dist-packages:$PYTHONPATH
export TOKENIZERS_PARALLELISM=false
```

### Step 1: Harvest OpenAlex Data
```bash
python3 scripts/download_openalex_data.py
```
*Retrieves 4,012 works across 2019-2025, reconstructs abstracts from inverted indices, and saves `data/openalex_ai_academic_research_2019_2025.csv`.*

### Step 2: Run BERTopic Neural Topic Modeling
```bash
python3 scripts/train_bertopic_model.py
```
*Computes 384D sentence embeddings, runs UMAP dimensionality reduction, HDBSCAN clustering, c-TF-IDF keyword extraction, and Dynamic Topics over Time (`seed=42`).*

### Step 3: Generate Academic Figures
```bash
python3 scripts/generate_figures.py
```
*Outputs 6 publication-ready, 300-DPI figures directly into `figures/`.*

### Step 4: Build & Launch Interactive Dashboard
```bash
python3 scripts/build_dashboard.py
```
*To explore the interactive dashboard in any web browser:*
```bash
# Simply open in browser:
xdg-open dashboard/index.html
# Or serve locally:
python3 -m http.server 8080 --directory dashboard
# Then navigate to http://localhost:8080
```

---

## 5. Course Alignment & Quality Checks
* **Seed:** Deterministic `random_state=42` used throughout UMAP and clustering.
* **Standards:** Visual design follows NEU FDA Week 09 (cnsplots/academic standards) and Week 11 (profiling and exploratory data analysis).
* **Grounding:** All findings link directly to verifiable data extracted from OpenAlex without speculation.
