"""Step 2c — RQ1 statistics on the WHOLE literature (PubMed, ~1.4–1.7M papers/year; free E-utilities,
counts only). Monthly counts 2019-01..2025-12 for: all papers, AI papers, generative-AI/LLM papers,
papers about AI in research & scientific writing; yearly counts of LLM 'marker' words and controls.
Outputs: tables pubmed_monthly.csv, pubmed_yearly.csv (the RQ1 statistics table), pubmed_markers.csv;
figures F03b, F05c."""
import json, time
import numpy as np
import pandas as pd
import requests
import matplotlib.pyplot as plt
from config import RAW, TAB, PRE, POST, INK, INK2, save

URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
SERIES = {
    "all": "",
    "ai": '("artificial intelligence"[tiab] OR "machine learning"[tiab] OR "deep learning"[tiab] OR "neural network"[tiab] OR "natural language processing"[tiab])',
    "genai": '(chatgpt[tiab] OR "large language model"[tiab] OR "large language models"[tiab] OR "generative AI"[tiab] OR "generative artificial intelligence"[tiab] OR GPT-4[tiab])',
    "ai_research": '(("artificial intelligence"[tiab] OR chatgpt[tiab] OR "large language model*"[tiab] OR "generative AI"[tiab] OR "machine learning"[tiab] OR "natural language processing"[tiab]) AND '
                   '("scientific writing"[tiab] OR "academic writing"[tiab] OR "medical writing"[tiab] OR "peer review"[tiab] OR "scientific publishing"[tiab] OR "scholarly publishing"[tiab] '
                   'OR "research integrity"[tiab] OR plagiarism[tiab] OR authorship[tiab] OR "systematic review automation"[tiab] OR "literature screening"[tiab] OR "manuscript writing"[tiab]))',
}
LABEL = {"all": "All PubMed papers", "ai": "AI / machine-learning papers", "genai": "Generative-AI / LLM papers",
         "ai_research": "Papers on AI in research & scientific writing"}
MARKERS = ["delve", "intricate", "underscore", "showcasing", "pivotal", "meticulous", "commendable", "realm"]
CONTROLS = ["methodology", "however", "patients", "significant"]


def count(term, tries=6):
    for k in range(tries):
        try:
            time.sleep(0.36)                                     # <3 requests/second without key
            r = requests.get(URL, params=dict(db="pubmed", term=term, rettype="count", retmode="json"), timeout=60)
            return int(r.json()["esearchresult"]["count"])
        except Exception:
            time.sleep(2 + 2 * k)
    raise RuntimeError(term)


def collect():
    path = RAW / "pubmed_counts.json"
    if path.exists():
        return json.loads(path.read_text())
    d = {"retrieved": time.strftime("%Y-%m-%d"), "monthly": {}, "markers": {}}
    for key, q in SERIES.items():
        for y in range(2019, 2026):
            for m in range(1, 13):
                dp = f"{y}/{m:02d}[dp]"
                d["monthly"][f"{key}|{y}-{m:02d}"] = count(f"{q} AND {dp}" if q else dp)
        print("done", key, flush=True)
    for w in MARKERS + CONTROLS:
        for y in range(2019, 2026):
            d["markers"][f"{w}|{y}"] = count(f"{w}[tiab] AND {y}[dp]")
    for y in range(2019, 2026):
        d["markers"][f"_all_abstract|{y}"] = count(f"hasabstract AND {y}[dp]")
    path.write_text(json.dumps(d, indent=1)); return d


def main():
    d = collect()
    mon = pd.Series(d["monthly"]).rename("n").reset_index()
    mon[["series", "month"]] = mon["index"].str.split("|", expand=True)
    mon = mon.pivot(index="month", columns="series", values="n")[list(SERIES)]
    mon.index = pd.PeriodIndex(mon.index, freq="M")
    mon.to_csv(TAB / "pubmed_monthly.csv")
    yr = mon.groupby(mon.index.year).sum()
    for k in ["ai", "genai", "ai_research"]:
        yr[f"{k}_per_10k"] = 1e4 * yr[k] / yr["all"]
    yr["ai_research_growth_%"] = yr["ai_research"].pct_change() * 100
    pre, post = yr.loc[2019:2022], yr.loc[2023:2025]
    yr.round(2).to_csv(TAB / "pubmed_yearly.csv")
    summ = {k: dict(pre_mean_per_year=round(pre[k].mean()), post_mean_per_year=round(post[k].mean()),
                    ratio=round(post[k].mean() / pre[k].mean(), 2)) for k in SERIES}
    (TAB / "pubmed_summary.json").write_text(json.dumps(summ, indent=1))
    print(yr.round(1).to_string()); print(summ)

    mk = pd.Series(d["markers"]).rename("n").reset_index()
    mk[["word", "year"]] = mk["index"].str.split("|", expand=True); mk["year"] = mk["year"].astype(int)
    tot = mk[mk.word == "_all_abstract"].set_index("year")["n"]
    mk = mk[mk.word != "_all_abstract"].copy()
    mk["per_10k"] = 1e4 * mk["n"] / mk["year"].map(tot)
    base = mk[mk.year == 2022].set_index("word")["per_10k"]
    mk["ratio_to_2022"] = mk["per_10k"] / mk["word"].map(base)
    mk["kind"] = np.where(mk.word.isin(MARKERS), "marker", "control")
    mk[["word", "kind", "year", "n", "per_10k", "ratio_to_2022"]].round(3).to_csv(TAB / "pubmed_markers.csv", index=False)

    # F03b — monthly volume per 10k papers, three series (small multiples; no dual axis)
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.6), sharex=True)
    x = mon.index.to_timestamp()
    for ax, k in zip(axes, ["ai", "genai", "ai_research"]):
        r = 1e4 * mon[k] / mon["all"]
        ax.plot(x, r, color=INK2, lw=0.8, alpha=0.6)
        ax.plot(x, r.rolling(3, center=True).mean(), color=POST, lw=2)
        ax.axvline(pd.Timestamp("2022-11-30"), color=INK2, ls="--", lw=0.9)
        ax.set_title(LABEL[k], fontsize=10); ax.set_ylim(0, None)
    axes[0].set_ylabel("per 10,000 PubMed papers\n(monthly; line = 3-month mean)")
    axes[1].text(pd.Timestamp("2022-12-15"), axes[1].get_ylim()[1] * 0.9, "ChatGPT\n30 Nov 2022", fontsize=8.5, color=INK2)
    fig.suptitle("RQ1 — Volume: AI-in-research papers rose sharply after ChatGPT, faster than AI research overall",
                 x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.04)
    save(fig, "F03b_pubmed_monthly")

    # F05c — marker words vs controls (relative to 2022)
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    for w in MARKERS + CONTROLS:
        s = mk[mk.word == w].sort_values("year")
        col = POST if w in MARKERS else PRE
        ax.plot(s.year, s.ratio_to_2022, color=col, lw=1.8, marker="o", ms=3)
        ax.text(2025.1, s.ratio_to_2022.iloc[-1], w, fontsize=7.5, va="center")
    ax.set_yscale("log"); ax.axhline(1, color=INK2, lw=0.6); ax.axvline(2022.9, color=INK2, ls="--", lw=0.8)
    ax.set_xlim(2018.8, 2026.1); ax.set_ylabel("Share of abstracts, relative to 2022 (log)")
    ax.set_title("Writing style: ChatGPT-associated words (orange) surged; control words (blue) did not")
    save(fig, "F05c_pubmed_markers")


if __name__ == "__main__":
    main()
