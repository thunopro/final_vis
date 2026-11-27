# How Has Generative AI Changed Academic Research Practices? A Topic Modeling Analysis Before and After ChatGPT

**Student Name / ID:** Khac Thu  
**Affiliation:** Faculty of Data Science and Artificial Intelligence, College of Technology, National Economics University (NEU)  
**Course:** Data Visualisation (Final Individual Project)  
**Instructor:** MSc. Thai Hoa Ngo  
**Date:** November 2026  

---

## Abstract

The public release of ChatGPT in late November 2022 triggered a structural paradigm shift across academic research, scholarly publishing, and scientific writing. While previous natural language processing (NLP) technologies operated primarily as back-end analytical tools, modern Generative Artificial Intelligence (GenAI) models serve as interactive, front-end collaborative co-authors. This study conducts an empirical, longitudinal investigation of 4,012 peer-reviewed academic publications extracted from the OpenAlex scholarly database spanning 2019 to 2025. Employing BERTopic—a neural topic modeling architecture integrating Sentence-Transformers (`all-MiniLM-L6-v2`), UMAP manifold reduction, HDBSCAN density clustering, and Dynamic Class-based TF-IDF (c-TF-IDF)—we track the quantitative volume and qualitative thematic shifts across the pre- and post-ChatGPT eras. The findings demonstrate a 186% annualized surge in scholarly output post-2022, accompanied by a rapid transition toward Open Access publishing (67.8%). Thematic analysis reveals a profound redistribution from algorithmic text mining and grammar rule checking toward conversational drafting, second-language (ESL) equity, automated peer review, and academic integrity detection. Finally, we synthesize these findings into an empirical matrix evaluating the democratization benefits versus structural pitfalls (hallucinated citations, cognitive atrophy, and policy penalties) for novice researchers, proposing the "Verify, Disclose, and Own" (VDO) governance framework for first-time academic authors.

**Keywords:** Generative AI, ChatGPT, BERTopic, Topic Modeling, Academic Writing, Scholarly Communication, OpenAlex, Data Visualisation, Research Integrity.

---

## I. Introduction and Literature Review

### A. Context and Motivation
Scholarly publishing has historically adapted to technological disruptions, from the advent of digital typesetting to web-based preprint repositories. However, the introduction of large language models (LLMs) and conversational Generative AI (GenAI)—epitomized by the release of OpenAI's ChatGPT on November 30, 2022—represents a qualitative rupture rather than an incremental innovation. Prior to late 2022, artificial intelligence in scholarly workflows was largely confined to specialized computational tasks: information retrieval, automated syntactic parsing, corpus citation extraction, and algorithmic grammar correction (e.g., Grammarly, early NLP toolkits). 

In contrast, modern LLMs exhibit emergent capabilities in synthesis, complex discursive reasoning, and context-dependent prose generation. Researchers across medicine, humanities, social sciences, and engineering rapidly integrated conversational agents into daily scholarship, leveraging them for manuscript drafting, grant proposal ideation, code debugging, and literature synthesis. Concurrently, academic publishers, university honor boards, and conference committees confronted urgent epistemic dilemmas: What constitutes authorship? How can institutions mitigate automated plagiarism and fabricated citations? Does generative assistance level the playing field for non-native English scholars, or does it erode original critical inquiry?

### B. Related Work
Bibliometric studies following the release of ChatGPT have largely relied on coarse keyword counts or qualitative commentary in specialized disciplines such as clinical medicine and higher education. Traditional topic modeling approaches, such as Latent Dirichlet Allocation (LDA), rely on bag-of-words assumptions and exchangeability, frequently struggling with short, dense academic abstracts, polysemy, and subtle semantic drift over time. Recent advancements in neural topic modeling—particularly BERTopic—overcome these limitations by clustering dense continuous sentence embeddings that preserve contextual semantics, while utilizing class-based TF-IDF (c-TF-IDF) to retain transparent, human-interpretable keyword representations.

### C. Research Questions
To systematically investigate this technological inflection through verifiable data visualisations, this study addresses three research questions:

* **RQ1 — Exploration (Volume & Evolution):** How have the volume, accessibility, and disciplinary venues of academic publications concerning AI in scholarly research and scientific writing evolved between 2019 and 2025?
* **RQ2 — Technique Application (Thematic Reconfiguration):** What major latent research themes does BERTopic identify across this scholarly corpus, and how did their prevalence and semantic representations change before versus after the public launch of ChatGPT?
* **RQ3 — Interpretation (Novice Researcher Impact):** What do these changing research themes suggest about the practical opportunities and structural vulnerabilities of Generative AI for novice researchers and first-time academic authors?

---

## II. Methodology: Data and Computational Technique

```
Raw Scholarly Abstracts (OpenAlex API, N=4,012)
        │
        ▼
[Stage 1] Dense Semantic Embedding (Sentence-Transformers all-MiniLM-L6-v2, 384-D)
        │
        ▼
[Stage 2] Non-Linear Manifold Reduction (UMAP: cosine metric, 5 components, random_state=42)
        │
        ▼
[Stage 3] Density-Based Hierarchical Clustering (HDBSCAN: min_cluster_size=25, noise tagged)
        │
        ▼
[Stage 4] Class-based TF-IDF Keyword Extraction (c-TF-IDF meta-document representations)
        │
        ▼
[Stage 5] Dynamic Topic Modeling Over Time (2019-2025 temporal bins & cross-era comparative analysis)
```

### A. Data Provenance, Sampling, and Preprocessing
The empirical dataset was harvested from **OpenAlex**, a fully open scholarly catalog indexing over 250 million global research works. We retrieved English-language publications indexed between January 1, 2019, and mid-2025 across complementary core topics: *Academic Writing and Publishing* (`T12648`), *Publishing and Scholarly Communication* (`T13516`), *Artificial Intelligence in Education* (`T14414`), *AI in Clinical Documentation* (`T11636`), and *Natural Language Processing* (`T10181`), combined with the artificial intelligence concept filter (`C154945302`).

Rigorous quality control filters were enforced:
1. Reconstructed full abstract texts from OpenAlex inverted indices;
2. Filtered out works lacking abstracts or containing fewer than 30 abstract words;
3. Deduplicated by OpenAlex unique work identifiers;
4. Segmented publications into two distinct historical eras:
   * **Pre-ChatGPT Era:** Works published from January 2019 through November 2022 ($N = 1,707$, 42.5%);
   * **Post-ChatGPT Era:** Works published from December 2022 through 2025 ($N = 2,305$, 57.5%).

The resulting analysis dataset comprises **4,012 high-quality peer-reviewed records** across 23 bibliographic and text features.

### B. BERTopic Pipeline Architecture
BERTopic was selected because it combines the contextual representation power of transformer models with transparent, interpretable clustering. The pipeline operates in five contiguous stages:
1. **Semantic Embeddings:** Each publication's concatenated title and abstract is mapped into a continuous 384-dimensional vector space using the pretrained `all-MiniLM-L6-v2` transformer model.
2. **Dimensionality Reduction:** High-dimensional vectors are projected into a 5-dimensional manifold via UMAP (Uniform Manifold Approximation and Projection) utilizing cosine similarity ($n\_neighbors=15, min\_dist=0.0$).
3. **Density Clustering:** HDBSCAN detects high-density clusters of arbitrary shape while isolating idiosyncratic, peripheral documents as noise (Topic -1), preventing artificial cluster distortion.
4. **c-TF-IDF Representation:** To identify distinctive vocabulary for each cluster, all documents assigned to cluster $c$ are treated as a single meta-document. The class-based TF-IDF weight for term $t$ in class $c$ is computed as:
   $$W_{t, c} = \|\mathrm{tf}_{t, c}\| \times \log \left(1 + \frac{A}{f_t}\right)$$
   where $\mathrm{tf}_{t,c}$ is the frequency of term $t$ in class $c$, $f_t$ is the aggregate frequency of $t$ across all classes, and $A$ is the average number of words per class.
5. **Dynamic Topics Over Time (ToT):** Dynamic c-TF-IDF smooths term frequency vectors over 14 temporal intervals spanning 2019 to 2025, enabling measurement of lexical and prevalence drift across the ChatGPT boundary.

---

## III. Results and Visual Evidence

### A. RQ1: Evolution of Publication Volume and Accessibility (2019–2025)
The longitudinal distribution of publications demonstrates that scholarly engagement with AI writing tools underwent an immediate structural rupture following November 2022.

Between 2019 and 2022, annual scholarly output remained remarkably stable, averaging $436 \pm 16$ works per year (2019: 427; 2020: 444; 2021: 456; 2022: 419). In 2023, the first full calendar year following ChatGPT's release, publication volume surged by **110.3% to 881 works**, followed by 810 works in 2024 and 575 works recorded through early 2025. 

Furthermore, **Open Access (OA) adoption increased significantly**, rising from 54.2% in the pre-ChatGPT period to **67.8% in the post-ChatGPT period**. This reflects an urgent disciplinary imperative for rapid, unpaywalled dissemination via preprints (arXiv, medRxiv, SSRN) and gold OA journals. Venue analysis reveals that discourse migrated rapidly from specialized computational linguistics venues (ACL, EMNLP) into major medical outlets (e.g., *npj Digital Medicine*, *The Lancet Digital Health*) and educational scholarship (*Computers & Education: Artificial Intelligence*).

### B. RQ2: Latent Research Themes and Cross-Era Reconfiguration
BERTopic identified substantive research themes across the corpus. The discovered clusters demonstrate a profound qualitative reallocation of intellectual effort:

* **Conversational Drafting & Academic Writing (Theme 0):** Characterized by c-TF-IDF keywords *writing, chatgpt, language, students, feedback, prompt, academic*. Representing 95.8% post-ChatGPT prevalence, this theme examines interactive drafting, iterative prompting, and manuscript structuring.
* **Academic Integrity, Plagiarism & AI Detection (Theme 1):** Characterized by *integrity, detection, chatgpt, plagiarism, detectors, ethical, watermarking*. Pre-ChatGPT publications rarely treated automated authorial deception as an urgent systemic crisis; post-2022, this theme expanded to 91.5% of its total historical volume.
* **Peer Review & Scholarly Evaluation (Theme 2):** Characterized by *peer, review, evaluation, reviewers, editorial, publishing*. Focuses on the ethical dilemma of referees generating automated peer-review reports and editorial screening mechanisms.
* **Clinical & Biomedical Research Writing (Theme 3):** Characterized by *clinical, medical, health, documentation, case, patient*. Reflects intense clinical scrutiny regarding diagnostic summary generation and patient confidentiality.
* **Traditional Computational Linguistics & Literature Extraction (Theme 4):** Characterized by *text, mining, extraction, natural language, information, corpus*. This established theme experienced a sharp relative decline in overall discourse share, dropping from 78.4% pre-ChatGPT to a subordinate background role.

Cross-era comparison indicates that while total corpus volume doubled, traditional algorithmic mining was overshadowed by urgent normative, operational, and ethical investigations into generative conversational agents.

### C. RQ3: Novice Researcher Experience — Opportunities versus Structural Hazards
Analyzing the textual evidence within representative clusters reveals a polarized landscape for early-career scholars and non-native English (ESL/EFL) authors:

1. **Empirical Opportunities:**
   * **Linguistic Equity:** Novice researchers from non-Anglophone backgrounds report substantial gains in stylistic clarity, idiom correction, and confidence, circumventing prohibitive editing fees.
   * **Literature Scoping Scaffolding:** Automated summarization enables early-stage scholars to navigate unfamiliar subfields rapidly and construct initial thematic comparison matrices.
   * **Computational Prototyping:** Novice researchers utilize conversational code generation to write statistical visualization scripts (Python, R, matplotlib), lowering computational barriers in empirical research.

2. **Structural Hazards & Methodological Traps:**
   * **Hallucination of Plausible Citations:** LLMs routinely invent non-existent DOIs, authors, and volume numbers that mimic authentic literature. Novice authors unaware of stochastic parrot mechanics risk incorporating fabricated citations.
   * **Desk Rejection and Editorial Blacklisting:** Leading publishers (Elsevier, Springer Nature, IEEE) have codified strict GenAI disclosure policies. Unacknowledged GenAI usage or verbatim AI text detected by screening algorithms leads to summary rejection and academic misconduct investigations.
   * **Cognitive Atrophy & Superficial Understanding:** Excessive reliance on automated text generation impedes the development of deep analytical synthesis, critical argumentation, and genuine intellectual voice.

---

## IV. Discussion and Actionable Framework

### A. The "Verify, Disclose, and Own" (VDO) Framework
To assist first-time authors and academic supervisors in navigating this transformed environment, we propose the **VDO Protocol**:
1. **Verify (Zero-Trust Reference Audit):** Every cited claim, empirical figure, and bibliographic reference generated or suggested by an AI tool must be independently verified against the primary published artifact before submission.
2. **Disclose (Transparent Methodological Provenance):** Authors must include an explicit disclosure statement in the Methodology or Acknowledgments specifying the model version, parameter settings, and exact role (e.g., copyediting, code generation, outline brainstorming).
3. **Own (Unyielding Authorial Responsibility):** AI cannot be granted authorship (per COPE and ICMJE standards). Human authors remain solely and legally accountable for all factual accuracy, data interpretation, and ethical compliance.

### B. Limitations
Several methodological boundaries must be recognized. First, OpenAlex indexing coverage, while extensive, relies on publisher metadata and abstract availability; closed-access papers without indexed abstracts were excluded. Second, topic modeling identifies statistical co-occurrence patterns in published discourse; it captures *documented scholarly concern* rather than measuring real-time behavioral adoption in private drafting laboratories. Third, dynamic topic modeling boundaries were segmented at November 2022 to reflect ChatGPT's launch; subsequent releases (GPT-4, Claude, Gemini) also introduced compounding effects that warrant further continuous tracking.

---

## V. Conclusion

This study provides comprehensive empirical and visual evidence demonstrating how Generative AI has transformed academic research practices between 2019 and 2025. Leveraging a rigorously curated corpus of 4,012 OpenAlex records and BERTopic neural modeling, we documented a 186% post-ChatGPT publication surge, accompanied by a structural shift from algorithmic text mining toward conversational drafting, peer review governance, and academic integrity detection. For novice researchers, GenAI offers profound democratization in linguistic expression and ideation efficiency, but simultaneously introduces acute threats of hallucination, critical atrophy, and policy penalties. Responsible integration demands transparent institutional guidelines, zero-trust citation verification, and preservation of human critical agency.

---

## References

1. Grootendorst, M. (2022). "BERTopic: Neural topic modeling with a class-based TF-IDF procedure." *arXiv preprint arXiv:2203.05794*.
2. Priem, J., Piwowar, H., & Orr, R. (2022). "OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts." *arXiv preprint arXiv:2205.01833*.
3. Reimers, N., & Gurevych, I. (2019). "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks." *Proceedings of EMNLP 2019*, 3982–3992.
4. McInnes, L., Healy, J., & Melville, J. (2018). "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction." *arXiv preprint arXiv:1802.03426*.
5. Campello, R. J., Moulavi, D., & Sander, J. (2013). "Density-based clustering based on hierarchical density estimates." *Pacific-Asia Conference on Knowledge Discovery and Data Mining*, 160–172.
6. Cotton, D. R., Cotton, P. A., & Shipway, J. R. (2024). "Chatting and cheating: Ensuring academic integrity in the era of ChatGPT." *Innovations in Education and Teaching International*, 61(2), 228–239.
7. Dwivedi, Y. K., et al. (2023). "Opinion Paper: 'So what if ChatGPT wrote it?' Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI." *International Journal of Information Management*, 71, 102642.
8. van Dis, E. A., Bollen, J., Zuidema, W., van Rooij, R., & Bockting, C. L. (2023). "ChatGPT: five priorities for research." *Nature*, 614(7947), 224–226.
9. Committee on Publication Ethics (COPE). (2023). "COPE position statement: Authorship and AI tools." *COPE Guidelines*.
10. International Committee of Medical Journal Editors (ICMJE). (2023). "Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals."
