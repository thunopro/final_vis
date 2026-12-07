"""Reproduce every table and figure:  python src/run_all.py   (≈6 minutes on a laptop)"""
import runpy, time
from pathlib import Path

HERE = Path(__file__).parent
for step in ["s1_profile_prepare", "s1b_profiling_tables", "s2_eda", "s3_network", "s4_validate", "s5_diagram"]:
    t = time.time()
    print(f"\n=== {step} ===")
    runpy.run_path(str(HERE / f"{step}.py"), run_name="__main__")
    print(f"--- {step} done in {time.time() - t:.0f}s")
