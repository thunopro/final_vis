"""Copy figures for the slides with the printed chart title removed (the slide headline states the finding)."""
from pathlib import Path
import numpy as np
from PIL import Image

SRC = Path(__file__).resolve().parents[1] / "outputs" / "figures"
DST = Path(__file__).resolve().parent / "fig"
DST.mkdir(exist_ok=True)
for name in ["P1_cleaning_flow", "P3_validation", "E2_seasonality", "E4_distributions", "Q1a_yearly_papers",
             "Q1b_monthly_windows", "Q2a_field_mix", "Q2b_category_change", "Q2c_crosslisting", "Q3a_team_size",
             "Q3b_solo_and_large_teams", "S1_six_indicators"]:
    im = Image.open(SRC / f"{name}.png").convert("RGB")
    ink = (np.asarray(im).min(axis=2) < 200).any(axis=1)   # rows containing any dark pixel
    rows = np.where(ink)[0]
    top = rows[0]
    end = top
    while end < len(ink) and ink[end]:                     # the title band
        end += 1
    im.crop((0, max(end + 4, 0), im.width, im.height)).save(DST / f"{name}.png")
    print(name, "cropped", end, "px")
