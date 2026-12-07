"""Shared configuration: paths, query definition, screening rules, periods, palette, figure style."""
from pathlib import Path
import matplotlib as mpl

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
FIG = ROOT / "outputs" / "figures"
TAB = ROOT / "outputs" / "tables"
for p in (RAW, PROC, FIG, TAB):
    p.mkdir(parents=True, exist_ok=True)

SEED = 2025
YEARS = (2019, 2025)
CHATGPT_DATE = "2022-11-30"          # public release of ChatGPT
EMBED_MODEL = "all-MiniLM-L6-v2"     # sentence-transformers encoder

# ---- Identification (OpenAlex query) --------------------------------------
AI_QUERY = ('("artificial intelligence" OR "generative AI" OR "large language model" OR ChatGPT '
            'OR "natural language processing" OR "machine learning" OR chatbot)')
SCHOLARLY_PHRASES = [
    "academic writing", "scientific writing", "research writing", "peer review",
    "scholarly publishing", "academic publishing", "scientific publishing", "scholarly communication",
    "research integrity", "academic integrity", "research ethics", "authorship", "plagiarism",
    "scientific literature", "literature screening",
]
BASE_FILTER = "publication_year:2019-2025,language:en,has_abstract:true,type:article|review"

# ---- Screening rules (applied locally to title + abstract) -----------------
AI_RE = (r"\b(?:artificial intelligence|generative ai|gen-?ai|large language models?|llms?|chatgpt|"
         r"gpt-?[345o]?|natural language processing|nlp|machine learning|deep learning|chatbots?|"
         r"ai-generated|ai)\b")
SCHOL_RE = (r"\b(?:academic writing|scientific writing|research writing|scholarly writing|writing research papers?|"
            r"peer[- ]review(?!ed)|peer reviewers?|reviewers? of manuscripts|"
            r"scholarly publishing|academic publishing|scientific publishing|scholarly communication|"
            r"scientific publications?|journal editors?|editorial polic(?:y|ies)|"
            r"research integrity|academic integrity|research ethics|research misconduct|"
            r"authorship|co-?authors?hip|plagiari[sz]m|paper mills?|"
            r"scientific literature|literature screening|citation screening|"
            r"(?:automat\w*|ai-assisted|machine learning)[^.]{0,40}(?:systematic|literature) reviews?|"
            r"(?:systematic|literature) reviews?[^.]{0,40}(?:automat\w*|screening))\b")
MIN_ABSTRACT_WORDS = 50

# ---- Palette (validated categorical order, dataviz reference instance) -----
PRE, POST = "#257de0", "#f47230"     # pre-ChatGPT blue, post-ChatGPT orange
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
CAT = ["#257de0", "#f47230", "#00b894", "#a55eea", "#e84393", "#8d6e63", "#fdcb6e", "#636e72"]

mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": INK2, "axes.labelcolor": INK, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "xtick.color": INK2, "ytick.color": INK2, "text.color": INK, "legend.frameon": False,
    "savefig.dpi": 200, "savefig.bbox": "tight", "pdf.fonttype": 42, "ps.fonttype": 42,
})


def save(fig, name):
    fig.savefig(FIG / f"{name}.png")
    fig.savefig(FIG / f"{name}.pdf")
    import matplotlib.pyplot as plt
    plt.close(fig)
