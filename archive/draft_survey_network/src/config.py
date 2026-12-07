"""Shared settings: paths, item labels, palette, plotting style."""
from pathlib import Path
import matplotlib as mpl

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
FIG = ROOT / "outputs" / "figures"
TAB = ROOT / "outputs" / "tables"
for p in (PROC, FIG, TAB):
    p.mkdir(parents=True, exist_ok=True)

WAVES = {
    "W1": {"file": RAW / "wave1_2023_24.xlsx", "label": "Wave 1 (2023–24)"},
    "W2": {"file": RAW / "wave2_2024_25.xlsx", "label": "Wave 2 (2024–25)"},
}

# Q18a–l: "How often do you use ChatGPT for the following tasks?" 1=Never … 5=Always
# Identical wording in both questionnaires (verified in data/raw/*questionnaire.pdf).
ITEMS = [f"Q18{c}" for c in "abcdefghijkl"]
LABELS = {
    "Q18a": "Academic writing",
    "Q18b": "Professional writing",
    "Q18c": "Creative writing",
    "Q18d": "Proofreading",
    "Q18e": "Brainstorming",
    "Q18f": "Translating",
    "Q18g": "Summarizing",
    "Q18h": "Calculating",
    "Q18i": "Study assistance",
    "Q18j": "Personal assistance",
    "Q18k": "Research assistance",
    "Q18l": "Coding assistance",
}
LIKERT = {1: "Never", 2: "Rarely", 3: "Sometimes", 4: "Often", 5: "Always"}
LEVEL = {1: "Bachelor", 2: "Master", 3: "Doctoral"}
FIELD = {1: "Arts & Humanities", 2: "Social Sciences", 3: "Applied Sciences",
         4: "Natural & Life Sciences"}

# Pre-specified analysis choices (fixed BEFORE looking at network results)
PRIMARY_THRESHOLD = 3      # "uses the task" = Sometimes / Often / Always
SENSITIVITY_THRESHOLD = 4  # stricter: Often / Always
N_BOOT = 500
N_PERM = 1000
SEED = 2025
MIN_COUNTRY_N = 30         # countries kept for country-balanced weighting

# Palette (validated reference palette: categorical slots 1–3)
C_W1 = "#257de0"   # blue
C_W2 = "#f47230"   # orange
C_COMM = ["#257de0", "#f47230", "#00b894"]
INK = "#191919"
INK2 = "#666666"
GRID = "#e6e6e6"
SEQ = ["#ffffff", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
DIV_LIKERT = ["#c43c3d", "#f08a8a", "#d9d9d9", "#84b9f3", "#1b64be"]  # Never … Always

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": "#bbbbbb",
    "axes.labelcolor": INK,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "text.color": INK,
    "axes.grid": False,
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "legend.frameon": False,
    "savefig.dpi": 200,
    "pdf.fonttype": 42,   # embed TrueType, not Type 3 (IEEE PDF eXpress requirement)
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "figure.facecolor": "white",
})


def save(fig, name):
    fig.savefig(FIG / f"{name}.png")
    fig.savefig(FIG / f"{name}.pdf")
