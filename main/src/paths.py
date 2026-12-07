"""Folder layout of the main project (single place to change paths)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
INTERIM = ROOT / "data" / "interim"
PROCESSED = ROOT / "data" / "processed"
OUT = ROOT / "outputs"
for p in (INTERIM, PROCESSED, OUT / "figures", OUT / "tables"):
    p.mkdir(parents=True, exist_ok=True)
