"""Run the whole pipeline in order (after src/00_download_data.py). Total time ~25-30 minutes, peak RAM ~4 GB.

10  build slim per-paper table from the 11 raw parquet files      -> data/interim/
12  Part 1 data profiling & preparation                            -> P1-P4 tables, P1-P3 figures, data/processed/
13  Part 2 exploratory data analysis                               -> E1-E3 tables, E1-E5 figures
14  Part 3 technique diagram                                       -> D1 figure
17  Part 4 results for RQ1-RQ3 + synthesis                         -> Q1a-Q3b, S1 tables and figures
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for script in ["10_arxiv_build.py", "12_profiling_preparation.py", "13_eda.py", "14_technique_diagram.py",
               "17_rq_volume_fields_authors.py"]:
    print(f"\n===== {script}", flush=True)
    subprocess.run([sys.executable, script], cwd=HERE, check=True)
print("\nAll outputs written to outputs/figures and outputs/tables.")
