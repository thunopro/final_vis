"""Reproduce everything after data collection: python src/run_all.py  (add --collect to re-download)."""
import subprocess, sys, time
steps = (["s0_collect"] if "--collect" in sys.argv else []) + \
        ["s1_prepare", "s2_eda", "s2b_markers", "s3_topics", "s5_diagram", "s4_validate"]
for s in steps:
    t = time.time(); subprocess.run([sys.executable, f"{s}.py"], check=True, cwd=__file__.rsplit("/", 1)[0])
    print(f"--- {s} done in {time.time() - t:.0f}s", flush=True)
subprocess.run([sys.executable, "s1b_audit.py", "--summarise"], cwd=__file__.rsplit("/", 1)[0])
