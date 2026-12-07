"""Download the raw data used in this project (about 2.7 GB).

1. arXiv Dataset metadata (Cornell University, CC0), Hugging Face mirror of the Kaggle
   "arxiv-metadata-oai-snapshot", pinned to revision c428226b (last modified 27 Oct 2026),
   11 parquet files, 3,224,635 rows. SHA-256 checksums: data/raw/arxiv_metadata/SHA256SUMS.
2. arXiv official monthly submission statistics (used only to validate yearly counts).
3. arXiv category taxonomy page (code -> full category name).
Usage:  python src/00_download_data.py
"""
import hashlib
import urllib.request
from paths import RAW

REV = "c428226b689a0e17db2cd55265133b9eca15d97f"
HF = f"https://huggingface.co/datasets/librarian-bots/arxiv-metadata-snapshot/resolve/{REV}/data/"
FILES = [f"train-{i:05d}-of-00011.parquet" for i in range(11)]
OTHER = {RAW / "arxiv_monthly_submissions" / "arxiv_monthly_submissions.csv": "https://arxiv.org/stats/get_monthly_submissions",
         RAW / "arxiv_taxonomy" / "category_taxonomy.html": "https://arxiv.org/category_taxonomy"}


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        print("exists ", dest.name)
        return
    print("get    ", url)
    req = urllib.request.Request(url, headers={"User-Agent": "research-reproduction-script"})
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


meta = RAW / "arxiv_metadata"
for fn in FILES:
    fetch(HF + fn, meta / fn)
for dest, url in OTHER.items():
    fetch(url, dest)
sums = meta / "SHA256SUMS"
if sums.exists():
    expected = dict(line.split()[::-1] for line in sums.read_text().splitlines() if line.strip())
    bad = [fn for fn in FILES if sha256(meta / fn) != expected.get(fn)]
    print("checksums OK" if not bad else f"checksum mismatch: {bad}")
