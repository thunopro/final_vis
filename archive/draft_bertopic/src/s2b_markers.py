"""Step 2b — RQ1 (writing style): did the language of research abstracts change after ChatGPT?
Following the excess-vocabulary idea of Kobak et al. (2024): count, for ALL English OpenAlex articles
with abstracts, the share of abstracts containing LLM-associated 'marker' words and neutral 'control'
words, per year. Excess = observed rate minus the rate expected from the 2019–2022 linear trend.
Counts only (OpenAlex group_by); no text is downloaded. Outputs: tables markers_by_year.csv,
figure F05b. This is a population-level signal of style change, not proof that a given paper used AI."""
import json, time
import numpy as np
import pandas as pd
import os
import requests
import matplotlib.pyplot as plt
from config import RAW, TAB, PRE, POST, INK, INK2, save

MARKERS = ["delve", "intricate", "underscore", "showcasing", "pivotal", "meticulous", "commendable", "realm"]
CONTROLS = ["methodology", "significant", "patients", "however"]
BASE = "publication_year:2019-2025,language:en,has_abstract:true,type:article"
KEY = {"api_key": os.environ["OPENALEX_API_KEY"]} if os.environ.get("OPENALEX_API_KEY") else {}
HEAD = {"User-Agent": "course-project-topic-model/1.0"}


def counts(extra):
    for k in range(5):
        try:
            time.sleep(1.2)
            r = requests.get("https://api.openalex.org/works", headers=HEAD, timeout=120,
                             params={**KEY, "filter": (extra + "," if extra else "") + BASE, "group_by": "publication_year"})
            return {int(x["key"]): x["count"] for x in r.json()["group_by"]}
        except Exception:
            time.sleep(3 + 3 * k)
    raise RuntimeError(extra)


def collect():
    path = RAW / "marker_counts.json"
    if path.exists():
        return json.loads(path.read_text())
    d = {"_total": counts("")}
    for w in MARKERS + CONTROLS:
        d[w] = counts(f"abstract.search:{w}")
    d["_retrieved"] = time.strftime("%Y-%m-%d")
    path.write_text(json.dumps(d, indent=1)); return d


def rates():
    """Full counts if the API is reachable; otherwise the rates retrieved on 2026-12-07."""
    try:
        d = collect(); tot = {int(k): v for k, v in d["_total"].items()}
        return {w: {y: 1e4 * d[w].get(str(y), d[w].get(y, 0)) / tot[y] for y in range(2019, 2026)}
                for w in MARKERS + CONTROLS}
    except Exception as e:
        print("API unavailable, using cached rates:", e)
        d = json.loads((RAW / "marker_rates_2026-12-07.json").read_text())
        return {w: {int(y): v for y, v in d[w].items()} for w in d if not w.startswith("_")}


def main():
    R = rates()
    MARKERS[:] = [w for w in MARKERS if w in R]; CONTROLS[:] = [w for w in CONTROLS if w in R]
    yrs = list(range(2019, 2026))
    rows = []
    for w in MARKERS + CONTROLS:
        rate = np.array([R[w][y] for y in yrs])
        b = np.polyfit(yrs[:4], rate[:4], 1)                 # 2019–2022 trend
        exp = np.polyval(b, yrs)
        for y, r, e in zip(yrs, rate, exp):
            rows.append(dict(word=w, kind="marker" if w in MARKERS else "control", year=y,
                             per_10k=round(r, 2), expected=round(e, 2), ratio_to_2022=round(r / rate[3], 2),
                             excess=round(r - e, 2)))
    m = pd.DataFrame(rows); m.to_csv(TAB / "markers_by_year.csv", index=False)
    tab = m.pivot(index="word", columns="year", values="ratio_to_2022")
    tab["kind"] = m.groupby("word")["kind"].first()
    tab.round(2).to_csv(TAB / "markers_ratio_table.csv")
    print(tab.round(2))

    fig, axes = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw=dict(width_ratios=[1.35, 1]))
    ax = axes[0]
    for w in MARKERS:
        s = m[m.word == w]; ax.plot(s.year, s.ratio_to_2022, color=POST, lw=1.6, alpha=0.85)
        ax.text(2025.1, s.ratio_to_2022.iloc[-1], w, fontsize=7.5, va="center", color=INK)
    for w in CONTROLS:
        s = m[m.word == w]; ax.plot(s.year, s.ratio_to_2022, color=PRE, lw=1.6, alpha=0.85)
    ax.axvline(2022.9, color=INK2, ls="--", lw=0.8); ax.axhline(1, color=INK2, lw=0.6)
    ax.set_yscale("log"); ax.set_xlim(2018.8, 2026.2); ax.set_ylabel("Rate relative to 2022 (log scale)")
    ax.set_title("Marker words (orange) vs control words (blue)", fontsize=10.5)
    ax = axes[1]
    s = m[m.word == "delve"]
    ax.bar(s.year, s.per_10k, color=[PRE if y <= 2022 else POST for y in s.year], width=0.62)
    ax.plot(s.year, s.expected, color=INK, ls=":", lw=1.4, label="expected from 2019–22 trend")
    for y, v in zip(s.year, s.per_10k): ax.text(y, v, f"{v:.0f}", ha="center", va="bottom", fontsize=8.5)
    ax.set_title('"delve": abstracts per 10,000', fontsize=10.5); ax.legend(fontsize=8.5, loc="upper left")
    ax.set_xticks(yrs); ax.grid(axis="x", visible=False)
    fig.suptitle("Writing style changed: ChatGPT-associated words surged in all research abstracts after 2022",
                 x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.03)
    save(fig, "F05b_marker_words")


if __name__ == "__main__":
    main()
