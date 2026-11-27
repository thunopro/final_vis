#set page(
  paper: "presentation-16-9",
  margin: (top: 1.8cm, bottom: 1.5cm, left: 2cm, right: 2cm),
  header: context {
    let p = counter(page).get().first()
    if p > 1 [
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [#text(8pt, fill: rgb("#64748B"), weight: "bold")[NEU FDA --- Research Through Data Visualisation | Oral Defence]],
        [#text(8pt, fill: rgb("#2563EB"), weight: "bold")[BERTopic Topic Modeling Before & After ChatGPT]]
      )
      #v(2pt)
      #line(length: 100%, stroke: 0.5pt + rgb("#CBD5E1"))
    ]
  },
  footer: context {
    let p = counter(page).get().first()
    let total = counter(page).final().first()
    if p > 1 [
      #line(length: 100%, stroke: 0.5pt + rgb("#E2E8F0"))
      #v(3pt)
      #grid(
        columns: (1fr, auto),
        [#text(8pt, fill: rgb("#94A3B8"))[Candidate: Khac Thu (ID: 11215432) | Faculty of DSAI]],
        [#text(8.5pt, fill: rgb("#475569"), weight: "bold")[Slide #p of #total]]
      )
    ]
  }
)

#set text(
  font: ("Linux Libertine", "DejaVu Sans", "Arial"),
  size: 11pt,
  lang: "en"
)

// SLIDE 1: Title Slide
#align(center + horizon)[
  #rect(fill: rgb("#EFF6FF"), stroke: 1pt + rgb("#BFDBFE"), radius: 8pt, inset: 24pt)[
    #text(10pt, weight: "bold", fill: rgb("#1D4ED8"), tracking: 1.5pt)[
      FINAL INDIVIDUAL PROJECT --- ORAL DEFENCE
    ]
    #v(0.4cm)
    #text(21pt, weight: "bold", fill: rgb("#0F172A"))[
      How Has Generative AI Changed Academic Research Practices?\
      A Topic Modeling Analysis Before and After ChatGPT
    ]
    #v(0.3cm)
    #text(12pt, fill: rgb("#475569"))[
      Empirical Investigation of 4,012 Publications via OpenAlex & BERTopic Neural Modeling
    ]
    #v(0.8cm)
    #grid(
      columns: (1fr, 1fr),
      gutter: 1cm,
      align(left)[
        #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Candidate:] Khac Thu\
        #text(9.5pt, fill: rgb("#64748B"))[Student ID: 11215432]\
        #text(9.5pt, fill: rgb("#64748B"))[Faculty of Data Science & Artificial Intelligence]
      ],
      align(right)[
        #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Instructor:] Thai Hoa Ngo, MSc.\
        #text(9.5pt, fill: rgb("#64748B"))[National Economics University (NEU)]\
        #text(9.5pt, fill: rgb("#64748B"))[Technique: NLP / Text Analytics (Family G)]
      ]
    )
  ]
]

#pagebreak()

// SLIDE 2: Research Problem & Three RQs
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[1. Research Motivation & Core Questions]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Connecting verifiable scholarly data to three empirical investigations]
#v(0.5cm)

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 14pt,
  rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#CBD5E1"), radius: 6pt, inset: 12pt)[
    #text(11pt, weight: "bold", fill: rgb("#1D4ED8"))[RQ1 --- Exploration]
    #v(4pt)
    #text(9pt, fill: rgb("#334155"))[
      *Volume & Momentum:*\
      How did publication output and Open Access accessibility evolve between 2019 and 2025?
    ]
    #v(8pt)
    #text(8pt, fill: rgb("#64748B"))[
      *Target Evidence:*\
      Identify structural inflection point (Nov 2022) and shift in publishing models.
    ]
  ],
  rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#CBD5E1"), radius: 6pt, inset: 12pt)[
    #text(11pt, weight: "bold", fill: rgb("#0D9488"))[RQ2 --- Technique]
    #v(4pt)
    #text(9pt, fill: rgb("#334155"))[
      *Thematic Reconfiguration:*\
      What major latent themes does BERTopic identify, and how did prevalence shift cross-era?
    ]
    #v(8pt)
    #text(8pt, fill: rgb("#64748B"))[
      *Target Evidence:*\
      Sentence embeddings, HDBSCAN clusters, and c-TF-IDF dynamic topic drift.
    ]
  ],
  rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#CBD5E1"), radius: 6pt, inset: 12pt)[
    #text(11pt, weight: "bold", fill: rgb("#BE123C"))[RQ3 --- Interpretation]
    #v(4pt)
    #text(9pt, fill: rgb("#334155"))[
      *Novice Researcher Impact:*\
      What do these shifts mean for early-career scholars and ESL/EFL first-time authors?
    ]
    #v(8pt)
    #text(8pt, fill: rgb("#64748B"))[
      *Target Evidence:*\
      Synthesis of equity benefits vs hallucination and policy rejection hazards.
    ]
  ]
)

#v(0.6cm)
#rect(fill: rgb("#EFF6FF"), stroke: 0.5pt + rgb("#93C5FD"), radius: 4pt, inset: 10pt, width: 100%)[
  #text(9pt, fill: rgb("#1E3A8A"))[
    *Core Research Hypothesis:* Generative AI produced an empirical rupture in scholarly communication, shifting inquiry from algorithmic syntactic parsing into interactive drafting and integrity governance.
  ]
]

#pagebreak()

// SLIDE 3: Technique Architecture
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[2. Selected Technique: BERTopic Neural Architecture]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Explaining the 5-stage computational pipeline for non-specialist review]
#v(0.4cm)

#grid(
  columns: (1.3fr, 1fr),
  gutter: 16pt,
  [
    #image("../figures/fig2_methodology_pipeline.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Why BERTopic Fits This Problem:]
    #v(4pt)
    - *Overcomes LDA Weaknesses:* Preserves continuous semantic context without bag-of-words assumptions.
    - *HDBSCAN Density Clustering:* Identifies clusters of arbitrary shapes; automatically filters noise as Topic -1.
    - *Dynamic c-TF-IDF:* Treats clusters as meta-documents to extract transparent, interpretable keywords across 14 temporal intervals.
    #v(8pt)
    #rect(fill: rgb("#F1F5F9"), radius: 4pt, inset: 8pt)[
      #text(8pt, fill: rgb("#475569"))[
        *Reproducibility Standard:*\
        Embedding: `all-MiniLM-L6-v2`\
        UMAP: `n_neighbors=15, n_components=5`\
        HDBSCAN: `min_cluster_size=25`\
        Random State: `seed=42`
      ]
    ]
  ]
)

#pagebreak()

// SLIDE 4: RQ1 Evidence - Publication Volume Surge
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[3. RQ1 Evidence: Publication Momentum & OA Transition]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Empirical verification of the November 2022 structural inflection point]
#v(0.3cm)

#grid(
  columns: (1.4fr, 1fr),
  gutter: 16pt,
  [
    #image("../figures/fig1_rq1_publication_evolution.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Key Empirical Findings:]
    #v(4pt)
    - *Baseline Stability (2019--2022):* Steady output averaging $436 plus.minus 16$ works/year.
    - *The Inflection Rupture (2023):* Publications jumped by *+110.3% to 881 works*, followed by 810 in 2024.
    - *Post-ChatGPT Dominance:* Post-2022 works represent *57.5% ($N = 2,305$)* of the total 7-year sample.
    - *Open Access Transition:* OA reached *67.8%*, driven by rapid preprint dissemination (arXiv, medRxiv).
    #v(6pt)
    #text(8.5pt, fill: rgb("#0369A1"), style: "italic")[
      "Nov 2022 was not an incremental bump; it was an unprecedented structural break in scholarly discourse."
    ]
  ]
)

#pagebreak()

// SLIDE 5: RQ2 Evidence - Discovered Themes
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[4. RQ2 Evidence: Discovered BERTopic Semantic Themes]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Substantive topic extraction via HDBSCAN and class-based TF-IDF]
#v(0.3cm)

#grid(
  columns: (1.3fr, 1.1fr),
  gutter: 14pt,
  [
    #image("../figures/fig3_rq2_top_topics.png", width: 100%)
  ],
  [
    #text(10pt, weight: "bold", fill: rgb("#1E293B"))[Top Discovered Clusters:]
    #v(4pt)
    - *T0: Journals & Peer Review ($N = 1,692$):*\
      _Keywords:_ journals, peer review, editors, publishing. Core governance discourse.
    - *T1: Educational GenAI & Teaching ($N = 1,199$):*\
      _Keywords:_ education, students, teaching, genai. Focuses on student drafting and literacy.
    - *T2: Machine Translation & Syntax ($N = 472$):*\
      _Keywords:_ machine translation, multilingual, sentence. Traditional NLP toolkits.
    - *T4: Answers & RAG Retrieval ($N = 124$):*\
      _Keywords:_ answers, rag, retrieval, accuracy, bard. Focuses on factual generation.
  ]
)

#pagebreak()

// SLIDE 6: RQ2 Evidence - Dynamic Topics Over Time
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[5. RQ2 Evidence: Longitudinal Thematic Trajectories]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Tracking keyword frequency and cluster prevalence across 14 temporal intervals]
#v(0.3cm)

#grid(
  columns: (1.4fr, 1fr),
  gutter: 14pt,
  [
    #image("../figures/fig4_rq2_topics_over_time.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Temporal Drift Dynamics:]
    #v(4pt)
    - *Pre-2022 Era:* Dominated by computational linguistics, syntax extraction, and algorithmic grammar checks.
    - *Post-2022 Explosion:* Interactive writing, educational GenAI, and detection tools exhibited vertical growth.
    - *Lexical Drift:* Even within peer review, the primary vocabulary migrated from "algorithmic evaluation" to "ChatGPT referee bias".
  ]
)

#pagebreak()

// SLIDE 7: RQ2 Evidence - Cross-Era Thematic Shift
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[6. RQ2 Evidence: Cross-Era Shift (Pre vs Post ChatGPT)]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Proportional redistribution of intellectual effort across historical boundary]
#v(0.3cm)

#grid(
  columns: (1.35fr, 1.05fr),
  gutter: 14pt,
  [
    #image("../figures/fig5_rq2_thematic_shift.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Quantifying the Shift:]
    #v(4pt)
    - *T1 (GenAI Education):* Grew from 16.7% ($N = 200$) pre-ChatGPT to *83.3% ($N = 999$)* post-ChatGPT (*4.97x surge*).
    - *T4 (RAG Answering):* Exploded from 7.3% to *92.7% post-ChatGPT* (*11.5x shift ratio*).
    - *T2 (Traditional NLP):* Shrunk from *74.8% pre-ChatGPT* down to *25.2% post-ChatGPT*.
    #v(6pt)
    #rect(fill: rgb("#FEF2F2"), stroke: 0.5pt + rgb("#FECACA"), radius: 4pt, inset: 6pt)[
      #text(8pt, fill: rgb("#991B1B"))[
        *Takeaway:* Traditional computational NLP was rapidly displaced by normative and conversational LLM scholarship.
      ]
    ]
  ]
)

#pagebreak()

// SLIDE 8: RQ3 Evidence - Novice Researcher Matrix
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[7. RQ3 Evidence: Opportunities vs. Hazards for Novice Authors]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Synthesizing benefits against acute methodological risks]
#v(0.3cm)

#grid(
  columns: (1.35fr, 1.05fr),
  gutter: 14pt,
  [
    #image("../figures/fig6_rq3_opportunities_vs_challenges.png", width: 100%)
  ],
  [
    #text(10pt, weight: "bold", fill: rgb("#065F46"))[Democratization Benefits:]
    #text(8.5pt)[
      - *Linguistic Equity:* ESL/EFL authors level the playing field, bypassing costly editing services.
      - *Literature Scoping:* Accelerates synthesis across broad multidisciplinary domains.
      - *Analysis Code Generation:* Lowers barriers to visualization and statistical scripting.
    ]
    #v(4pt)
    #text(10pt, weight: "bold", fill: rgb("#991B1B"))[Acute Vulnerabilities:]
    #text(8.5pt)[
      - *Hallucinated Citations:* Non-existent papers mimicking authentic DOIs and journals.
      - *Policy Sanctions:* Desk-rejections from undisclosed GenAI text under IEEE/COPE rules.
      - *Cognitive Atrophy:* Erosion of deep critical thinking and individual authorial voice.
    ]
  ]
)

#pagebreak()

// SLIDE 9: Actionable Recommendations: The VDO Protocol
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[8. Actionable Protocol: Verify, Disclose, and Own (VDO)]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Practical governance framework for early-career researchers and supervisors]
#v(0.5cm)

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 14pt,
  rect(fill: rgb("#EFF6FF"), stroke: 1pt + rgb("#93C5FD"), radius: 6pt, inset: 14pt)[
    #text(13pt, weight: "bold", fill: rgb("#1D4ED8"))[1. VERIFY]
    #v(6pt)
    #text(9pt, fill: rgb("#1E293B"))[
      *Zero-Trust Reference Audit*\
      Never cite any reference or empirical claim suggested by an AI without retrieving and personally reading the original published article.
    ]
  ],
  rect(fill: rgb("#F0FDF4"), stroke: 1pt + rgb("#86EFAC"), radius: 6pt, inset: 14pt)[
    #text(13pt, weight: "bold", fill: rgb("#15803D"))[2. DISCLOSE]
    #v(6pt)
    #text(9pt, fill: rgb("#1E293B"))[
      *Transparent Provenance*\
      Explicitly document prompt parameters, model name, and version in the Methodology or Acknowledgments. Comply with publisher guidelines.
    ]
  ],
  rect(fill: rgb("#FFFBEB"), stroke: 1pt + rgb("#FDE68A"), radius: 6pt, inset: 14pt)[
    #text(13pt, weight: "bold", fill: rgb("#B45309"))[3. OWN]
    #v(6pt)
    #text(9pt, fill: rgb("#1E293B"))[
      *Human Responsibility*\
      AI cannot be an author (COPE/ICMJE). The human researcher retains sole legal, scientific, and ethical accountability for the text.
    ]
  ]
)

#v(0.6cm)
#text(9.5pt, fill: rgb("#475569"))[
  *Reproducible Deliverables Summary:*\
  - Dataset: OpenAlex API ($N = 4,012$ records, 2019--2025)\
  - Visualisations: 6 publication-ready figures (300 DPI)\
  - Interactive Dashboard: `dashboard/index.html` (Plotly.js)\
  - Research Paper: `paper/research_paper.pdf` (IEEE 2-column format)
]

#pagebreak()

// SLIDE 10: Conclusion & Q&A
#align(center + horizon)[
  #text(22pt, weight: "bold", fill: rgb("#0F172A"))[Conclusion & Oral Defence Q&A]
  #v(0.4cm)
  #text(12pt, fill: rgb("#475569"))[
    "Generative AI produced an empirical rupture in academic scholarship: doubling annual outputs, expanding Open Access, and shifting inquiry toward interactive co-authorship and integrity governance."
  ]
  #v(0.8cm)
  #rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#E2E8F0"), radius: 6pt, inset: 14pt)[
    #text(11pt, weight: "bold", fill: rgb("#1E293B"))[
      Thank you for your attention, respected examiners.\
      I welcome your questions and look forward to defending the findings.
    ]
  ]
]
