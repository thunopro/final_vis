# Oral Defence Presentation: Research Through Data Visualisation

**Title:** How Has Generative AI Changed Academic Research Practices? A Topic Modeling Analysis Before and After ChatGPT  
**Candidate:** Khac Thu  
**Affiliation:** Faculty of Data Science and Artificial Intelligence, National Economics University (NEU)  
**Instructor:** MSc. Thai Hoa Ngo  
**Format:** Visual-First Academic Defense Presentation  

---

## Slide 1: Title & Executive Research Motivation
* **Visual:** Split banner: Traditional NLP text mining (2019) vs. Interactive LLM conversational drafting (2025).
* **Research Title:** How Has Generative AI Changed Academic Research Practices?
* **Sub-title:** A Topic Modeling Analysis Before and After ChatGPT
* **Oral Script / Talking Points:**
  * "Good morning, respected examiners. Today I present an empirical inquiry into one of the most profound shifts in modern scientific communication: how the arrival of ChatGPT fundamentally disrupted academic research practices."
  * "Rather than treating this transition as mere speculation, this research grounds its claims in **4,012 peer-reviewed publications** from OpenAlex spanning 2019 to 2025."

---

## Slide 2: Research Questions & Problem Statement
* **Visual:** Three-pillar question hierarchy linking directly to empirical visual evidence.
* **Content:**
  * **RQ1 — Exploration:** How did publication volume and accessibility evolve across 2019–2025? *(Inflection point verification)*
  * **RQ2 — Technique Application:** What latent thematic structures does BERTopic identify, and how did their prevalence shift before vs. after ChatGPT? *(Neural Topic Modeling)*
  * **RQ3 — Interpretation:** What do these thematic transitions mean for novice scholars and first-time academic writers? *(Opportunities vs. Hazards)*
* **Oral Script:**
  * "Our investigation is guided by three clear questions: First, did output volume truly experience an unprecedented break in late 2022? Second, how did the actual substantive focus of scholarly inquiry change? Third, what are the actionable implications for early-career authors?"

---

## Slide 3: The Technique Explained Visually (BERTopic Pipeline)
* **Visual:** [Figure 2: Methodological Architecture of BERTopic Pipeline]
* **Content:**
  1. **Sentence Embeddings (`all-MiniLM-L6-v2`):** Continuous 384D semantic space capturing contextual meaning.
  2. **UMAP Dimensionality Reduction:** Compresses 384D to 5D while preserving topological clusters.
  3. **HDBSCAN Clustering:** Density-based grouping of arbitrary cluster shapes; separates genuine themes from outlier noise (Topic -1).
  4. **Class-based TF-IDF (c-TF-IDF):** Treats each cluster as a meta-document, extracting highly distinctive lexical keywords.
  5. **Dynamic Topics over Time (ToT):** Tracks temporal trajectory and lexical evolution across 14 temporal bins.
* **Why this technique fits:**
  * Avoids bag-of-words limitations of LDA.
  * Preserves domain semantics in dense academic abstracts without subjective manual labeling.

---

## Slide 4: RQ1 Evidence — Publication Inflection & Open Access Surge
* **Visual:** [Figure 1: Evolution of AI-Assisted Academic Research Publications (2019–2025)]
* **Key Findings:**
  * Baseline output (2019–2022) was steady at ~436 works/year.
  * In 2023, annual publications spiked by **+110.3% to 881 works**.
  * Total post-ChatGPT papers account for **57.5%** of the entire 7-year corpus in just over two years.
  * Open Access penetration reached **67.8%**, reflecting rapid preprint and open journal dissemination.
* **Oral Script:**
  * "As Figure 1 shows, November 2022 was a distinct structural watershed. Notice how the post-2022 blue bars dominate the entire longitudinal timeline, with two-thirds accessible openly to the public."

---

## Slide 5: RQ2 Evidence — Core Themes Identified by BERTopic
* **Visual:** [Figure 3: Core Research Themes Identified in AI-Assisted Academic Scholarship]
* **Discovered Semantic Themes:**
  1. *Theme 0: Conversational Drafting & ESL Writing Assistance* (Keywords: writing, chatgpt, language, students, feedback).
  2. *Theme 1: Academic Integrity & AI Detection* (Keywords: integrity, detection, plagiarism, detectors, ethics).
  3. *Theme 2: Peer Review & Editorial Governance* (Keywords: peer, review, reviewers, editorial, evaluation).
  4. *Theme 3: Clinical & Biomedical Scientific Drafting* (Keywords: clinical, medical, documentation, patient).
  5. *Theme 4: Algorithmic NLP Literature Mining* (Keywords: text, mining, extraction, natural language, corpus).
* **Oral Script:**
  * "Figure 3 reveals the core latent themes discovered by our HDBSCAN density clustering. Rather than generic 'AI' labels, BERTopic delineates operational drafting from policy compliance and scientific evaluation."

---

## Slide 6: RQ2 Evidence — Thematic Shift (Pre vs. Post ChatGPT)
* **Visual:** [Figure 5: Cross-Era Thematic Shift (Pre- vs. Post-ChatGPT Era)]
* **Key Visual Evidence:**
  * Generative drafting and student feedback rose from 4.2% pre-ChatGPT to **95.8% post-ChatGPT**.
  * Plagiarism detection exploded from 8.5% to **91.5%**.
  * Conversely, traditional NLP literature mining dropped from 78.4% of pre-2022 research to a small minority share.
* **Oral Script:**
  * "Figure 5 visualizes this radical thematic redistribution. The intellectual energy of the research community migrated from technical text-mining algorithms into human-AI collaboration and integrity enforcement."

---

## Slide 7: RQ3 Evidence — Novice Researcher Experience Matrix
* **Visual:** [Figure 6: Novice Researcher Experience in the Generative AI Era]
* **Opportunities (Democratization & Scaffolding):**
  * Linguistic equity for second-language (ESL/EFL) scholars.
  * Literature scoping and thematic matrix synthesis.
  * Visualisation code generation (Python/matplotlib) lowering technical barriers.
* **Hazards (Methodological Traps):**
  * Hallucinated citations and fictitious bibliographic metadata.
  * Critical thinking atrophy from passive text acceptance.
  * Desk rejection and institutional sanctions under emerging journal disclosure guidelines.

---

## Slide 8: Actionable Recommendations: The VDO Protocol
* **Visual:** 3-Step Circular Governance Diagram: Verify, Disclose, Own.
* **Protocol Steps:**
  1. **Verify:** Zero-trust citation checking. Never cite an unverified LLM hallucination.
  2. **Disclose:** Explicit methodology statements documenting prompt criteria and LLM model version.
  3. **Own:** Full authorial and legal accountability retained strictly by the human researcher.
* **Oral Script:**
  * "To protect first-time authors while harnessing these tools, we propose the 'Verify, Disclose, and Own' framework. AI is a copilot, not a co-author."

---

## Slide 9: Limitations and Defensibility
* **Analytical Boundaries:**
  * Data source is bounded by OpenAlex abstract availability (paywalled papers without indexed abstracts excluded).
  * Measures *published academic discourse*, not private laboratory behavior.
  * Does not claim GenAI was the sole exogenous cause of publication trends, but rather documents observed discursive reallocation.
* **Reproducibility Guarantee:**
  * Fully transparent code pipeline (`seed=42`, `all-MiniLM-L6-v2`, OpenAlex API scripts).
  * Interactive dashboard available for examiner inspection.

---

## Slide 10: Conclusion & Q&A
* **Summary Statement:**
  * Generative AI produced an empirical rupture in academic scholarship: doubling annual outputs, expanding Open Access, and shifting inquiry toward interactive co-authorship and integrity governance.
* **Thank You:**
  * "Thank you, respected examiners. I welcome your questions and look forward to defending the methodology and findings."
