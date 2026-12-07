"""Folder layout of the main project (single place to change paths)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OPENALEX = RAW / "openalex"
REF = ROOT / "data" / "reference_only_not_merged"
NSF, PUBMED, WB, AIINDEX = (REF / d for d in ("B_nsf_scopus", "C_pubmed", "D_worldbank_unesco", "E_ai_index"))
INTERIM = ROOT / "data" / "interim"
PROCESSED = ROOT / "data" / "processed"
OUT = ROOT / "outputs"
for p in (OPENALEX, INTERIM, PROCESSED, OUT / "figures", OUT / "tables"):
    p.mkdir(parents=True, exist_ok=True)
