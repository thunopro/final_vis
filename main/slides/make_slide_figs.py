"""Copy figures for the slides with the printed chart title removed (the slide headline states the finding)."""
from pathlib import Path
import numpy as np
from PIL import Image

SRC = Path(__file__).resolve().parents[1] / "outputs" / "figures"
DST = Path(__file__).resolve().parent / "fig"
DST.mkdir(exist_ok=True)
for name in ["P1_cleaning_flow", "P2_missing_values", "P3_validation", "E1_monthly_total", "E2_seasonality", "E3_composition", "E4_distributions", "E5_by_field", "Q1a_yearly_papers",
             "Q1b_monthly_windows", "Q2a_field_mix", "Q2b_category_change", "Q2c_crosslisting", "Q3a_team_size",
             "Q3b_solo_and_large_teams", "S1_six_indicators"]:
    im = Image.open(SRC / f"{name}.png").convert("RGB")
    ink = (np.asarray(im).min(axis=2) < 200).any(axis=1)   # rows containing any dark pixel
    rows = np.where(ink)[0]
    top = rows[0]
    end = top
    while end < len(ink) and ink[end]:                     # the title band
        end += 1
    bot = rows[-1]                                          # the small "Source:" line at the bottom
    while bot > 0 and ink[bot]:
        bot -= 1
    im.crop((0, max(end + 4, 0), im.width, bot)).save(DST / f"{name}.png")
    print(name, "cropped", end, "px")

# technique diagram: one crop per panel so text stays readable on a slide (figure units 150 x 84)
d1 = Image.open(SRC / "D1_technique_diagram.png").convert("RGB")
W, H = d1.size
box = lambda x0, y0, x1, y1: (int(x0 / 150 * W), int((84 - y1) / 84 * H), int(x1 / 150 * W), int((84 - y0) / 84 * H))
d1.crop(box(0, 42, 150, 84)).save(DST / "D1a_pipeline.png")
d1.crop(box(0, 13, 75, 40)).save(DST / "D1b_windows.png")
d1.crop(box(75, 12, 150, 40)).save(DST / "D1c_example.png")
print("D1 split into 3 panels")

# E4: left panel only (author counts) for the slide
from PIL import Image as _I
e4 = _I.open(DST / "E4_distributions.png")
e4.crop((0, 0, e4.width // 2, e4.height)).save(DST / "E4a_authors.png")
