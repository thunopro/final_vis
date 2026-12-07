"""Step 2 — Exploratory data analysis (RQ1: volume and thematic focus, 2019–2025).
Univariate: volume per year (absolute and per 100k OpenAlex works).
Bivariate: term-family prevalence by year; distinctive words pre vs post (weighted log-odds).
Multivariate: one justified context variable — OpenAlex field — by period.
Outputs: figures F03–F06, tables eda_*.csv
"""
import json, re, time
import numpy as np
import pandas as pd
import os
import requests
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from config import PROC, TAB, RAW, BASE_FILTER, PRE, POST, INK, INK2, save

TERMS = {
    "ChatGPT / LLM / generative AI": r"\b(chatgpt|gpt-?[34o]|large language models?|llms?|generative ai|gen-?ai|chatbots?)\b",
    "Machine / deep learning": r"\b(machine learning|deep learning|neural networks?)\b",
    "NLP / text mining": r"\b(natural language processing|nlp|text mining)\b",
    "Writing & editing": r"\b(writing|writers?|editing|grammar|language polishing)\b",
    "Peer review & editors": r"\b(peer[- ]review(?!ed)|reviewers?|editors?|editorial)\b",
    "Integrity & plagiarism": r"\b(integrity|plagiari[sz]m|misconduct|cheating|fraud|paper mills?)\b",
    "Authorship & disclosure": r"\b(authorship|co-?authors?|disclos\w+|accountab\w+|transparen\w+)\b",
    "AI-text detection": r"\b(detect\w*|detectors?)\b[^.]{0,60}\b(ai|generated|chatgpt|text)\b",
    "Hallucination & citations": r"\b(hallucinat\w+|fabricat\w+|fake references?|citations?)\b",
    "Literature review / screening": r"\b(systematic reviews?|literature reviews?|screening|evidence synthesis)\b",
}
DOMAIN_STOP = {"study", "studies", "paper", "papers", "article", "research", "results", "using", "used", "use",
               "based", "also", "however", "approach", "method", "methods", "findings", "analysis", "data",
               "new", "different", "including", "related", "provide", "present", "proposed", "aim", "2019",
               "2020", "2021", "2022", "2023", "2024", "2025", "et", "al", "et al"}


KEY = {"api_key": os.environ["OPENALEX_API_KEY"]} if os.environ.get("OPENALEX_API_KEY") else {}


def denominator():
    """All English articles/reviews with abstracts in OpenAlex per year (for normalisation)."""
    path = RAW / "openalex_denominator.json"
    if path.exists():
        return {int(k): v for k, v in json.loads(path.read_text()).items()}
    r = requests.get("https://api.openalex.org/works", params={"filter": BASE_FILTER, "group_by": "publication_year", **KEY},
                     headers={"User-Agent": "course-project-topic-model/1.0"}, timeout=90).json()
    d = {int(g["key"]): g["count"] for g in r["group_by"]}
    path.write_text(json.dumps(d, indent=1)); return d


def fig_volume(c):
    try:
        den = denominator()
    except Exception as e:                       # keyless daily budget exhausted
        print("denominator unavailable:", e); den = {}
    y = c["year"].value_counts().sort_index()
    v = pd.DataFrame({"papers": y, "all_openalex": pd.Series(den, dtype=float)}).loc[2019:2025]
    v["per_100k"] = 1e5 * v["papers"] / v["all_openalex"]
    v["growth_vs_prev"] = v["papers"].pct_change().mul(100).round(1)
    v["index_2019"] = v["papers"] / v["papers"].iloc[0]
    v["period"] = np.where(v.index <= 2022, "Pre", "Post")
    v.to_csv(TAB / "eda_volume.csv")
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    cols = [PRE if yr <= 2022 else POST for yr in v.index]
    second = ("per_100k", "Per 100,000 English OpenAlex works", "{:.1f}") if v["per_100k"].notna().all() \
        else ("growth_vs_prev", "Growth vs previous year (%)", "{:+.0f}%")
    for ax, col, ttl, fmt in [(axes[0], "papers", "Papers per year (included corpus)", "{:,.0f}"), (axes[1], *second)]:
        if v[col].isna().all(): continue
        ax.bar(v.index, v[col], color=cols, width=0.62)
        for x, val in zip(v.index, v[col]):
            if pd.isna(val): continue
            ax.text(x, val, fmt.format(val), ha="center", va="bottom", fontsize=8.5)
        ax.axvline(2022.5, color=INK2, ls="--", lw=1)
        ax.text(2022.55, ax.get_ylim()[1] * 0.93, "ChatGPT\n(Nov 2022)", fontsize=8.5, color=INK2)
        ax.set_title(ttl); ax.set_xticks(v.index); ax.grid(axis="x", visible=False)
    fig.suptitle("Volume rose before ChatGPT, then accelerated — also relative to all publishing",
                 x=0.01, ha="left", fontsize=12.5, fontweight="bold", y=1.04)
    save(fig, "F03_volume")
    return v


def fig_terms(c):
    txt = (c["title"] + " " + c["abstract"]).str.lower()
    rows = {name: c.assign(h=txt.str.contains(rx, regex=True)).groupby("year")["h"].mean() * 100
            for name, rx in TERMS.items()}
    t = pd.DataFrame(rows).T
    t.to_csv(TAB / "eda_terms_by_year.csv")
    fig, ax = plt.subplots(figsize=(9.5, 5))
    im = ax.imshow(t.values, cmap="Blues", aspect="auto", vmin=0, vmax=max(60, t.values.max()))
    ax.set_xticks(range(t.shape[1]), t.columns); ax.set_yticks(range(t.shape[0]), t.index)
    for i in range(t.shape[0]):
        for j in range(t.shape[1]):
            v = t.values[i, j]
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=8.5, color="white" if v > 35 else INK)
    ax.axvline(3.5, color=POST, lw=2)
    ax.grid(False); ax.set_title("Thematic focus by year: % of papers mentioning each term family")
    cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02); cb.set_label("% of papers that year")
    save(fig, "F04_term_heatmap")
    return t


def fig_logodds(c):
    stop = list(ENGLISH_STOP_WORDS | DOMAIN_STOP)
    cv = CountVectorizer(stop_words=stop, min_df=10, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z-]{2,}\b")
    X = cv.fit_transform(c["title"] + " " + c["abstract"])
    w = np.array(cv.get_feature_names_out())
    pre = np.asarray(X[(c["period"] == "Pre").values].sum(0)).ravel()
    post = np.asarray(X[(c["period"] == "Post").values].sum(0)).ravel()
    a = pre + post; a0 = a.sum()                      # informative Dirichlet prior (Monroe et al. 2008)
    n1, n2 = pre.sum(), post.sum()
    d = (np.log((post + a) / (n2 + a0 - post - a)) - np.log((pre + a) / (n1 + a0 - pre - a)))
    var = 1 / (post + a) + 1 / (pre + a)
    z = d / np.sqrt(var)
    res = pd.DataFrame({"word": w, "pre": pre, "post": post, "z": z}).sort_values("z")
    res.to_csv(TAB / "eda_logodds.csv", index=False)
    top_pre, top_post = res.head(12), res.tail(12)[::-1]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharex=False)
    for ax, d_, col, ttl in [(axes[0], top_pre, PRE, "More typical BEFORE ChatGPT"),
                             (axes[1], top_post, POST, "More typical AFTER ChatGPT")]:
        ax.barh(d_["word"][::-1], d_["z"].abs()[::-1], color=col, height=0.6)
        ax.set_title(ttl, color=INK); ax.set_xlabel("|z| weighted log-odds"); ax.grid(axis="y", visible=False)
    fig.suptitle("Distinctive words: vocabulary shifted from ML methods to ChatGPT, writing and integrity",
                 x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.03)
    save(fig, "F05_distinctive_words")
    return res


def fig_field(c):
    top = c["field"].value_counts().head(8).index
    f = c.assign(field=c["field"].where(c["field"].isin(top), "Other / missing"))
    tab = pd.crosstab(f["field"], f["period"], normalize="columns") * 100
    tab = tab.reindex(columns=["Pre", "Post"]).sort_values("Post")
    tab.to_csv(TAB / "eda_field_by_period.csv")
    fig, ax = plt.subplots(figsize=(8.5, 4.3))
    yy = np.arange(len(tab))
    ax.hlines(yy, tab["Pre"], tab["Post"], color="#c9ced6", lw=2.5)
    ax.scatter(tab["Pre"], yy, color=PRE, s=55, zorder=3, label="Pre-ChatGPT")
    ax.scatter(tab["Post"], yy, color=POST, s=55, zorder=3, label="Post-ChatGPT")
    for i, (p, q) in enumerate(zip(tab["Pre"], tab["Post"])):
        ax.text(max(p, q) + 0.8, i, f"{p:.0f}% → {q:.0f}%", va="center", fontsize=8.5, color=INK2)
    ax.set_yticks(yy, tab.index); ax.set_xlabel("% of papers in the period"); ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right")
    ax.set_title("Field mix shifted: the topic spread from computer science to social sciences & medicine")
    save(fig, "F06_field_by_period")
    return tab


def main():
    c = pd.read_pickle(PROC / "corpus.pkl")
    v = fig_volume(c); t = fig_terms(c); lo = fig_logodds(c); f = fig_field(c)
    print(v); print(t.round(1)); print(lo.head(8)); print(lo.tail(8)); print(f.round(1))


if __name__ == "__main__":
    main()
