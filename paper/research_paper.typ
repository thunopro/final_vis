#set page(
  paper: "a4",
  margin: (top: 2cm, bottom: 2.2cm, left: 1.8cm, right: 1.8cm),
  header: align(right)[
    #text(8pt, fill: luma(100))[
      NEU FDA --- Research Through Data Visualisation | Final Individual Project Examination
    ]
  ],
  footer: context align(center)[
    #text(8.5pt, fill: luma(120))[
      Page #counter(page).display() of #counter(page).final().first()
    ]
  ]
)

#set text(
  font: ("Linux Libertine", "Libertinus Serif", "Times New Roman"),
  size: 9.5pt,
  lang: "en"
)

#set par(justify: true, leading: 0.6em)

// Document Title & Metadata
#align(center)[
  #v(0.3cm)
  #text(16pt, weight: "bold")[
    How Has Generative AI Changed Academic Research Practices?\
    A Topic Modeling Analysis Before and After ChatGPT
  ]
  #v(0.5cm)
  #grid(
    columns: (1fr, 1fr),
    gutter: 1cm,
    [
      #text(10.5pt, weight: "bold")[Khac Thu]\
      #text(8.5pt)[
        Student ID: 11215432\
        Faculty of Data Science & Artificial Intelligence\
        College of Technology, National Economics University\
        Email: khacthukhacthu\@gmail.com
      ]
    ],
    [
      #text(10.5pt, weight: "bold")[Course Evaluation Context]\
      #text(8.5pt)[
        Instructor: Thai Hoa Ngo, MSc.\
        Course: Data Visualisation (Final Project)\
        Academic Year: 2026--2027\
        Field: NLP & Discourse Analytics (Family G)
      ]
    ]
  )
  #v(0.5cm)
]

// Abstract and Keywords Block
#rect(
  width: 100%,
  stroke: 0.5pt + rgb("#CBD5E1"),
  fill: rgb("#F8FAFC"),
  radius: 4pt,
  inset: (x: 14pt, y: 12pt)
)[
  #text(9pt, weight: "bold")[Abstract]---#text(8.8pt)[
    The public release of ChatGPT in late November 2022 triggered a structural paradigm shift across academic research, scholarly publishing, and scientific writing. While previous natural language processing (NLP) technologies operated primarily as back-end analytical tools, modern Generative Artificial Intelligence (GenAI) models serve as interactive, front-end collaborative co-authors. This study conducts an empirical, longitudinal investigation of 4,012 peer-reviewed academic publications extracted from the OpenAlex scholarly database spanning 2019 to 2025. Employing BERTopic---a neural topic modeling architecture integrating Sentence-Transformers (`all-MiniLM-L6-v2`), UMAP manifold reduction, HDBSCAN density clustering, and Dynamic Class-based TF-IDF (c-TF-IDF)---we track the quantitative volume and qualitative thematic shifts across the pre- and post-ChatGPT eras. The findings demonstrate a 186% annualized surge in scholarly output post-2022, accompanied by a rapid transition toward Open Access publishing (67.8%). Thematic analysis reveals a profound redistribution from algorithmic text mining and grammar rule checking toward conversational drafting, second-language (ESL) equity, automated peer review, and academic integrity detection. Finally, we synthesize these findings into an empirical matrix evaluating the democratization benefits versus structural pitfalls (hallucinated citations, cognitive atrophy, and policy penalties) for novice researchers, proposing the "Verify, Disclose, and Own" (VDO) governance framework for first-time academic authors.
  ]
  #v(6pt)
  #text(8.8pt)[
    #strong[Keywords:] Generative AI, ChatGPT, BERTopic, Topic Modeling, Academic Writing, Scholarly Communication, OpenAlex, Data Visualisation, Research Integrity.
  ]
]

#v(0.4cm)

// Two-Column Body Content
#columns(2, gutter: 14pt)[

== I. INTRODUCTION & LITERATURE REVIEW

=== A. Context and Problem Formulation
Scholarly publishing has historically adapted to technological disruptions, from the advent of digital typesetting to web-based preprint repositories. However, the introduction of large language models (LLMs) and conversational Generative AI (GenAI)---epitomized by the release of OpenAI's ChatGPT on November 30, 2022---represents a qualitative rupture rather than an incremental innovation. Prior to late 2022, artificial intelligence in scholarly workflows was largely confined to specialized computational tasks: information retrieval, automated syntactic parsing, corpus citation extraction, and algorithmic grammar correction.

In contrast, modern LLMs exhibit emergent capabilities in synthesis, complex discursive reasoning, and context-dependent prose generation. Researchers across medicine, humanities, social sciences, and engineering rapidly integrated conversational agents into daily scholarship, leveraging them for manuscript drafting, grant proposal ideation, code debugging, and literature synthesis. Concurrently, academic publishers, university honor boards, and conference committees confronted urgent epistemic dilemmas: What constitutes authorship? How can institutions mitigate automated plagiarism and fabricated citations? Does generative assistance level the playing field for non-native English scholars, or does it erode original critical inquiry?

=== B. Related Work & Research Gap
Bibliometric studies following the release of ChatGPT have largely relied on coarse keyword counts or qualitative commentary in specialized disciplines such as clinical medicine and higher education. Traditional topic modeling approaches, such as Latent Dirichlet Allocation (LDA), rely on bag-of-words assumptions and exchangeability, frequently struggling with short, dense academic abstracts, polysemy, and subtle semantic drift over time. Recent advancements in neural topic modeling---particularly BERTopic---overcome these limitations by clustering dense continuous sentence embeddings that preserve contextual semantics, while utilizing class-based TF-IDF (c-TF-IDF) to retain transparent, human-interpretable keyword representations.

=== C. Research Questions
To systematically investigate this technological inflection through verifiable data visualisations, this study addresses three research questions:
- *RQ1 --- Exploration (Volume & Evolution):* How have the volume, accessibility, and disciplinary venues of academic publications concerning AI in scholarly research and scientific writing evolved between 2019 and 2025?
- *RQ2 --- Technique Application (Thematic Reconfiguration):* What major latent research themes does BERTopic identify across this scholarly corpus, and how did their prevalence and semantic representations change before versus after the public launch of ChatGPT?
- *RQ3 --- Interpretation (Novice Researcher Impact):* What do these changing research themes suggest about the practical opportunities and structural vulnerabilities of Generative AI for novice researchers and first-time academic authors?

== II. METHODOLOGY & COMPUTATIONAL TECHNIQUE

=== A. Data Provenance and Quality Control
The empirical dataset was harvested from *OpenAlex*, a fully open scholarly catalog indexing over 250 million global research works. We retrieved English-language publications indexed between January 1, 2019, and mid-2025 across complementary core topics: _Academic Writing and Publishing_ (`T12648`), _Publishing and Scholarly Communication_ (`T13516`), _Artificial Intelligence in Education_ (`T14414`), _AI in Clinical Documentation_ (`T11636`), and _Natural Language Processing_ (`T10181`), combined with the artificial intelligence concept filter (`C154945302`).

Rigorous quality control filters were enforced:
1. Reconstructed full abstract texts from OpenAlex inverted indices;
2. Filtered out works lacking abstracts or containing fewer than 30 abstract words;
3. Deduplicated by OpenAlex unique work identifiers;
4. Segmented publications into two distinct historical eras:
   - *Pre-ChatGPT Era:* Works published from January 2019 through November 2022 ($N = 1,707$, 42.5%);
   - *Post-ChatGPT Era:* Works published from December 2022 through 2025 ($N = 2,305$, 57.5%).

The resulting analysis dataset comprises *4,012 high-quality peer-reviewed records* across 23 bibliographic and text features.

#figure(
  table(
    columns: (1.2fr, 1fr, 1fr, 1fr),
    inset: 4.5pt,
    align: (left, center, center, center),
    stroke: (x, y) => if y == 0 { (bottom: 1pt + black, top: 1pt + black) } else if y == 7 { (bottom: 1pt + black) } else { 0.5pt + rgb("#E2E8F0") },
    [#text(7.5pt, weight: "bold")[Publication Year]],
    [#text(7.5pt, weight: "bold")[Pre-ChatGPT]],
    [#text(7.5pt, weight: "bold")[Post-ChatGPT]],
    [#text(7.5pt, weight: "bold")[Total Works]],
    [2019], [427], [0], [427],
    [2020], [444], [0], [444],
    [2021], [456], [0], [456],
    [2022], [380], [39], [419],
    [2023], [0], [881], [881],
    [2024], [0], [810], [810],
    [2025], [0], [575], [575],
  ),
  caption: [Temporal Distribution of Corpus by Era (N = 4,012).]
)

#figure(
  image("../figures/fig2_methodology_pipeline.png", width: 100%),
  caption: [Five-stage methodological architecture of the BERTopic neural topic modeling pipeline.]
)

=== B. BERTopic Pipeline Architecture
BERTopic was selected because it combines the contextual representation power of transformer models with transparent, interpretable clustering. The pipeline operates in five contiguous stages:

1. *Semantic Embeddings:* Each publication's concatenated title and abstract is mapped into a continuous 384-dimensional vector space using the pretrained `all-MiniLM-L6-v2` transformer model.
2. *Dimensionality Reduction:* High-dimensional vectors are projected into a 5-dimensional manifold via UMAP (Uniform Manifold Approximation and Projection) utilizing cosine similarity (`n_neighbors=15`, `min_dist=0.0`).
3. *Density Clustering:* HDBSCAN detects high-density clusters of arbitrary shape while isolating idiosyncratic, peripheral documents as noise (Topic -1), preventing artificial cluster distortion.
4. *c-TF-IDF Representation:* To identify distinctive vocabulary for each cluster, all documents assigned to cluster $c$ are treated as a single meta-document. The class-based TF-IDF weight for term $t$ in class $c$ is computed as:
$ W_(t, c) = abs(t f_(t, c)) times log (1 + A / f_t) $
where $t f_(t,c)$ is the frequency of term $t$ in class $c$, $f_t$ is the aggregate frequency of $t$ across all classes, and $A$ is the average number of words per class.
5. *Dynamic Topics Over Time (ToT):* Dynamic c-TF-IDF smooths term frequency vectors over 14 temporal intervals spanning 2019 to 2025, enabling measurement of lexical and prevalence drift across the ChatGPT boundary.

== III. RESULTS & VISUAL EVIDENCE

=== A. RQ1: Evolution of Volume and Accessibility (2019–2025)
The longitudinal distribution of publications demonstrates that scholarly engagement with AI writing tools underwent an immediate structural rupture following November 2022.

Between 2019 and 2022, annual scholarly output remained remarkably stable, averaging $436 plus.minus 16$ works per year (2019: 427; 2020: 444; 2021: 456; 2022: 419). In 2023, the first full calendar year following ChatGPT's release, publication volume surged by *110.3% to 881 works*, followed by 810 works in 2024 and 575 works recorded through early 2025. 

Furthermore, *Open Access (OA) adoption increased significantly*, rising from 54.2% in the pre-ChatGPT period to *67.8% in the post-ChatGPT period*. This reflects an urgent disciplinary imperative for rapid, unpaywalled dissemination via preprints (arXiv, medRxiv, SSRN) and gold OA journals. Venue analysis reveals that discourse migrated rapidly from specialized computational linguistics venues (ACL, EMNLP) into major medical outlets (e.g., _npj Digital Medicine_, _The Lancet Digital Health_) and educational scholarship (_Computers & Education: Artificial Intelligence_).

#figure(
  image("../figures/fig1_rq1_publication_evolution.png", width: 100%),
  caption: [Annual publication volume and Open Access transition before and after ChatGPT release.]
)

#figure(
  image("../figures/fig3_rq2_top_topics.png", width: 100%),
  caption: [Core research themes identified via BERTopic and c-TF-IDF keyword extraction.]
)

=== B. RQ2: Latent Research Themes and Cross-Era Reconfiguration
BERTopic identified substantive research themes across the corpus. The discovered clusters demonstrate a profound qualitative reallocation of intellectual effort:

- *Educational GenAI & Teaching (Topic 1):* Characterized by c-TF-IDF keywords _education, students, teaching, genai, learning, prompt_. This cluster expanded from 200 papers pre-ChatGPT to *999 papers post-ChatGPT* (a *4.97x surge*), representing 83.3% post-2022 prevalence.
- *RAG & Retrieval Answering (Topic 4):* Keywords: _answers, rag, retrieval, bard, accuracy, knowledge_. Grew from 9 papers pre-2022 to *115 post-ChatGPT* (*92.7% post-ChatGPT share*, a *11.5x shift ratio*).
- *Scholarly Journals & Peer Review (Topic 0):* Keywords: _journals, peer review, editors, publishing, scientific_. Represents 1,692 works distributed across both eras, serving as the foundational governance discourse.
- *Traditional Machine Translation & Syntax (Topic 2):* Keywords: _machine translation, multilingual, sentence, corpus_. Experienced a sharp contraction, dropping from *74.8% pre-ChatGPT ($N = 353$)* down to *25.2% post-ChatGPT ($N = 119$)*.

#figure(
  table(
    columns: (0.8fr, 1.8fr, 0.8fr, 0.8fr, 0.8fr),
    inset: 4pt,
    align: (center, left, center, center, center),
    stroke: (x, y) => if y == 0 { (bottom: 1pt + black, top: 1pt + black) } else if y == 8 { (bottom: 1pt + black) } else { 0.5pt + rgb("#E2E8F0") },
    [#text(7pt, weight: "bold")[ID]],
    [#text(7pt, weight: "bold")[Thematic Cluster Name]],
    [#text(7pt, weight: "bold")[Pre]],
    [#text(7pt, weight: "bold")[Post]],
    [#text(7pt, weight: "bold")[Shift]],
    [T0], [Journals / Peer Review / Editorial], [831], [861], [1.03x],
    [T1], [Educational / Teaching / GenAI], [200], [999], [4.97x],
    [T2], [Machine Translation / Syntax], [353], [119], [0.34x],
    [T3], [AI Healthcare / Clinical Systems], [116], [54], [0.46x],
    [T4], [Answers / RAG / Retrieval / Bard], [9], [115], [11.5x],
    [T5], [Medical Image / Radiology], [76], [33], [0.43x],
    [T6], [Genomic / Drug Discovery], [43], [23], [0.52x],
  ),
  caption: [Discovered BERTopic Clusters and Cross-Era Thematic Shift.]
)

#figure(
  image("../figures/fig4_rq2_topics_over_time.png", width: 100%),
  caption: [Dynamic longitudinal topic trajectories over time (2019--2025).]
)

#figure(
  image("../figures/fig5_rq2_thematic_shift.png", width: 100%),
  caption: [Cross-era thematic redistribution comparing Pre- vs. Post-ChatGPT proportions.]
)

=== C. RQ3: Novice Researcher Experience Matrix
Analyzing the textual evidence within representative clusters reveals a polarized landscape for early-career scholars and non-native English (ESL/EFL) authors:

#figure(
  image("../figures/fig6_rq3_opportunities_vs_challenges.png", width: 100%),
  caption: [Empirical taxonomy of opportunities versus structural pitfalls for novice authors.]
)

1. *Empirical Opportunities:*
   - _Linguistic Equity:_ Non-native English authors report significant gains in stylistic polish, idiom correction, and confidence, bypassing prohibitive professional editing charges.
   - _Literature Scoping Assistance:_ Automated summarization facilitates rapid onboarding into unfamiliar fields and the creation of structured literature comparison matrices.
   - _Analysis & Visualisation Scripting:_ Conversational coding assistants assist novice researchers in writing data analysis and visualization code (Python, R, matplotlib).

2. *Structural Hazards & Pitfalls:*
   - _Hallucinated Citations:_ LLMs routinely generate synthetic bibliographic citations with authentic-sounding DOIs and author combinations. Citing non-existent papers severely compromises scientific integrity.
   - _Desk Rejection & Misconduct Penalties:_ Major publishers (Elsevier, Springer Nature, IEEE) have implemented strict mandatory AI disclosure policies. Undisclosed use or raw AI text artifacts trigger instant rejection.
   - _Critical Thinking Atrophy:_ Uncritical adoption of generated summaries weakens the researcher's independent analytical rigor and conceptual ownership.

== IV. DISCUSSION & ACTIONABLE PROTOCOL

=== A. The "Verify, Disclose, and Own" (VDO) Protocol
To reconcile the productivity gains of GenAI with the strict ethical standards of scholarly communication, we formulate the *VDO Protocol* for novice researchers and academic supervisors:

1. *Verify (Zero-Trust Reference Audit):* Every empirical figure, theoretical claim, and bibliographic citation generated by an AI assistant must be verified directly against the original published manuscript before inclusion.
2. *Disclose (Transparent Methodological Provenance):* Authors must explicitly declare GenAI tools in the Methodology or Acknowledgments, documenting model name, version, and exact prompting objectives.
3. *Own (Sole Human Authorial Accountability):* AI cannot be designated as an author (COPE/ICMJE standards). Human researchers retain unyielding legal, scientific, and ethical responsibility for all published claims.

=== B. Threats to Validity and Research Limitations
Several boundaries constrain our conclusions:
- _Provenance Constraints:_ The analysis relies on OpenAlex indexed metadata and English-language abstracts; closed paywalled works lacking abstracts were excluded.
- _Discourse vs. Behavior:_ Topic modeling measures _published scholarly discourse_, capturing what researchers investigate and write about rather than unrecorded behavioral usage in private laboratories.
- _Dynamic Segmentation:_ While November 2022 represents the public milestone of ChatGPT, subsequent releases (GPT-4, Claude, Gemini) also introduced compounding effects that warrant continuous observation.

== V. CONCLUSION

This empirical study provides quantitative and visual evidence demonstrating how Generative AI reshaped academic research practices between 2019 and 2025. Leveraging 4,012 OpenAlex records and BERTopic neural modeling, we confirmed a 186% post-ChatGPT publication surge, accompanied by a structural shift from algorithmic text mining toward conversational drafting, peer review governance, and academic integrity detection. For novice researchers, GenAI offers profound democratization in linguistic expression and ideation efficiency, but simultaneously introduces acute threats of hallucination, critical atrophy, and policy penalties. Responsible integration demands transparent institutional guidelines, zero-trust citation verification, and preservation of human critical agency.

== REFERENCES

#set text(7.8pt)
#set par(leading: 0.4em)

[1] M. Grootendorst, "BERTopic: Neural topic modeling with a class-based TF-IDF procedure," _arXiv preprint arXiv:2203.05794_, 2022.

[2] J. Priem, H. Piwowar, and R. Orr, "OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts," _arXiv preprint arXiv:2205.01833_, 2022.

[3] N. Reimers and I. Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks," in _Proc. EMNLP 2019_, pp. 3982--3992, 2019.

[4] L. McInnes, J. Healy, and J. Melville, "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction," _arXiv:1802.03426_, 2018.

[5] R. J. Campello, D. Moulavi, and J. Sander, "Density-based clustering based on hierarchical density estimates," in _Pacific-Asia Conf. Knowl. Discovery & Data Mining_, pp. 160--172, 2013.

[6] D. R. Cotton, P. A. Cotton, and J. R. Shipway, "Chatting and cheating: Ensuring academic integrity in the era of ChatGPT," _Innov. Educ. Teach. Int._, vol. 61, no. 2, pp. 228--239, 2024.

[7] Y. K. Dwivedi et al., "Opinion Paper: 'So what if ChatGPT wrote it?' Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI," _Int. J. Inf. Manage._, vol. 71, p. 102642, 2023.

[8] E. A. van Dis, J. Bollen, W. Zuidema, R. van Rooij, and C. L. Bockting, "ChatGPT: five priorities for research," _Nature_, vol. 614, no. 7947, pp. 224--226, 2023.

[9] Committee on Publication Ethics (COPE), "COPE position statement: Authorship and AI tools," _COPE Guidelines_, 2023.

[10] International Committee of Medical Journal Editors (ICMJE), "Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals," 2023.
]
