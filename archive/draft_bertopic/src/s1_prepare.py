"""Step 1 — Data profiling & preparation (course Week 11 eight checks; Week 4 cleaning log).
raw OpenAlex records -> unique works -> valid records -> screened corpus.
Outputs: data/processed/corpus.pkl, tables/{screening_flow.json, profiling_log, cleaning_log,
dataset_card, data_dictionary}.{csv,tex}, figures F01 (screening flow), F02 (completeness/validity).
"""
import gzip, json, re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from config import RAW, PROC, TAB, AI_RE, SCHOL_RE, MIN_ABSTRACT_WORDS, CHATGPT_DATE, PRE, POST, INK, INK2, save

AI = re.compile(AI_RE, re.I)
SCHOL = re.compile(SCHOL_RE, re.I)


def abstract(aii):
    if not aii:
        return ""
    pos = [(i, w) for w, idx in aii.items() for i in idx]
    return " ".join(w for _, w in sorted(pos))


def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def tex_escape(s):
    return (str(s).replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
            .replace("≥", r"$\geq$").replace("≤", r"$\leq$").replace("→", r"$\rightarrow$")
            .replace("×", r"$\times$").replace("≠", r"$\neq$").replace("<", r"$<$").replace(">", r"$>$"))


def to_tex(df, name, colspec, size=r"\scriptsize"):
    L = [size, r"\begin{tabular}{" + colspec + "}", r"\toprule",
         " & ".join(rf"\textbf{{{tex_escape(c)}}}" for c in df.columns) + r" \\", r"\midrule"]
    L += [" & ".join(tex_escape(v) for v in r.values) + r" \\" for _, r in df.iterrows()]
    L += [r"\bottomrule", r"\end{tabular}"]
    (TAB / f"{name}.tex").write_text("\n".join(L) + "\n")
    df.to_csv(TAB / f"{name}.csv", index=False)


def load_raw():
    with gzip.open(RAW / "openalex_raw.jsonl.gz", "rt") as f:
        return pd.DataFrame([json.loads(l) for l in f])


def main():
    raw = load_raw()
    F, E = {}, {}
    F["retrieved"] = len(raw)
    # phrase overlap: how many queries returned each work
    hits = raw.groupby("id")["query_phrase"].agg(list)
    E["multi_query_share"] = round(100 * (hits.str.len() > 1).mean(), 1)
    df = raw.drop_duplicates("id").copy()
    df["query_phrases"] = df["id"].map(lambda i: "|".join(sorted(set(hits[i]))))
    F["unique_id"] = len(df)

    df["abstract"] = df["aii"].map(abstract)
    df = df.drop(columns="aii")
    df["title"] = df["title"].fillna("")
    df["abs_words"] = df["abstract"].str.split().str.len().fillna(0).astype(int)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # ---- profiling evidence on unique works (before cleaning) ----
    E["n_unique"] = len(df)
    E["missing_title"] = int((df["title"].str.len() == 0).sum())
    E["missing_doi_pct"] = round(100 * df["doi"].isna().mean(), 1)
    E["missing_field_pct"] = round(100 * df["field"].isna().mean(), 1)
    E["missing_keywords_pct"] = round(100 * (df["keywords"].str.len() == 0).mean(), 1)
    E["missing_source_pct"] = round(100 * df["source"].isna().mean(), 1)
    E["bad_date"] = int(df["date"].isna().sum())
    E["year_date_mismatch"] = int((df["date"].dt.year != df["year"]).sum())
    E["future_dates"] = int((df["date"] > pd.Timestamp("2025-12-31")).sum())
    E["retracted"] = int(df["retracted"].fillna(False).sum())
    E["short_abs"] = int((df["abs_words"] < MIN_ABSTRACT_WORDS).sum())
    E["abs_words_median"] = int(df["abs_words"].median())
    E["abs_words_p99"] = int(df["abs_words"].quantile(0.99))
    boiler = df["abstract"].str.contains(r"^(?:no abstract|abstract not available|this article has no abstract)", case=False, regex=True)
    E["boilerplate_abs"] = int(boiler.sum())
    df["ntitle"] = df["title"].map(norm_title)
    df["doi_l"] = df["doi"].str.lower()
    E["dup_doi"] = int(df["doi_l"].dropna().duplicated().sum())
    E["dup_title"] = int(df.loc[df["ntitle"].str.len() > 20, "ntitle"].duplicated().sum())
    E["cited_median"] = int(df["cited"].median()); E["cited_max"] = int(df["cited"].max())
    E["types"] = df["type"].value_counts().to_dict()

    # ---- cleaning (documented decisions) ----
    d = df[df["doi_l"].isna() | ~df["doi_l"].duplicated()]
    d = d[(d["ntitle"].str.len() <= 20) | ~d["ntitle"].duplicated()]
    F["deduplicated"] = len(d)
    d = d[~d["retracted"].fillna(False)]
    F["not_retracted"] = len(d)
    d = d[d["date"].notna() & d["year"].between(2019, 2025)]
    d = d[(d["abs_words"] >= MIN_ABSTRACT_WORDS) & (d["title"].str.len() > 0)]
    d = d[~d["abstract"].str.contains(r"^(?:no abstract|abstract not available)", case=False, regex=True)]
    F["valid_text"] = len(d)

    # ---- screening rule: both concepts present, at least one in the title ----
    text = d["title"] + " " + d["abstract"]
    ai_any = text.str.contains(AI); sc_any = text.str.contains(SCHOL)
    ai_t = d["title"].str.contains(AI); sc_t = d["title"].str.contains(SCHOL)
    keep = ai_any & sc_any & (ai_t | sc_t)
    F["screen_fail_ai"] = int((~ai_any).sum())
    F["screen_fail_scholarly"] = int((ai_any & ~sc_any).sum())
    F["screen_fail_focus"] = int((ai_any & sc_any & ~(ai_t | sc_t)).sum())
    corpus = d[keep].copy()
    F["included"] = len(corpus)
    corpus["period"] = np.where(corpus["date"] > pd.Timestamp(CHATGPT_DATE), "Post", "Pre")
    corpus["text"] = corpus["title"] + ". " + corpus["abstract"]
    corpus = corpus.sort_values("date").reset_index(drop=True)
    F["pre"] = int((corpus["period"] == "Pre").sum()); F["post"] = int((corpus["period"] == "Post").sum())
    F["by_year"] = corpus["year"].value_counts().sort_index().to_dict()
    E["field_top"] = corpus["field"].value_counts(normalize=True).head(5).round(3).to_dict()
    E["source_top10_share"] = round(100 * corpus["source"].value_counts().head(10).sum() / len(corpus), 1)
    E["n_sources"] = int(corpus["source"].nunique())
    E["corpus_missing_field_pct"] = round(100 * corpus["field"].isna().mean(), 1)
    E["dec_share_2025"] = round(100 * (corpus["date"].dt.month[corpus["year"] == 2025] == 12).mean(), 1)
    E["jan1_share"] = round(100 * ((corpus["date"].dt.month == 1) & (corpus["date"].dt.day == 1)).mean(), 1)

    corpus.drop(columns=["ntitle", "doi_l"]).to_pickle(PROC / "corpus.pkl")
    d.assign(included=keep.values)[["id", "title", "year", "included"]].to_csv(PROC / "screened_all.csv.gz", index=False)
    (TAB / "screening_flow.json").write_text(json.dumps(F, indent=1, default=int))
    (TAB / "profiling_evidence.json").write_text(json.dumps(E, indent=1, default=str))
    tables(F, E)
    fig_flow(F)
    fig_quality(df, corpus)
    print(json.dumps(F, indent=1, default=int)); print(json.dumps(E, indent=1, default=str))


def tables(F, E):
    q = json.loads((RAW / "query_definition.json").read_text())
    to_tex(pd.DataFrame([
        ["Source", "OpenAlex scholarly index (api.openalex.org/works), open CC0 metadata"],
        ["Unit", "One scholarly work (journal article or review) with title + abstract"],
        ["Query", f"{len(q['phrases'])} scholarly-practice phrases × AI terms, title/abstract search"],
        ["Filters", "2019–2025, English, has abstract, type article/review"],
        ["Retrieved", f"{q['retrieved']}; {F['retrieved']:,} records → {F['included']:,} included works"],
        ["Variables", "title, abstract, publication date, source, OpenAlex field, keywords, citations"],
    ], columns=["Item", "Description"]), "dataset_card", r"p{1.6cm}p{6.4cm}")

    to_tex(pd.DataFrame([
        ["title / abstract", "text", "Unstructured text", "Model input (title. abstract)"],
        ["publication_date", "string", "Temporal (day)", "Pre/Post split at 30 Nov 2022"],
        ["publication_year", "int", "Temporal (ordinal)", "Topics over time (yearly)"],
        ["field", "string", "Nominal (26 fields)", "EDA context variable"],
        ["source", "string", "Nominal (high card.)", "Coverage check"],
        ["cited_by_count", "int", "Count (ratio)", "Profile only (not used)"],
        ["is_retracted", "bool", "Binary", "Exclusion filter"],
    ], columns=["Variable", "dtype", "Semantic type", "Role"]), "data_dictionary", r"llll")

    to_tex(pd.DataFrame([
        ["Structure", f"Nested JSON; abstract stored as inverted index; {F['retrieved']:,} rows from {len(q['phrases'])} queries",
         "Rebuild abstracts; flatten"],
        ["Variable meaning", f"publication_date = first online date; year ≠ date-year in {E['year_date_mismatch']} works",
         "Split Pre/Post on date"],
        ["Completeness", f"No DOI {E['missing_doi_pct']}%; no field {E['missing_field_pct']}%; no keywords {E['missing_keywords_pct']}%; short/empty abstract {E['short_abs']:,}",
         f"Require ≥{MIN_ABSTRACT_WORDS}-word abstract"],
        ["Uniqueness", f"{E['multi_query_share']}% of works hit >1 query; {E['dup_doi']} DOI and {E['dup_title']} title duplicates",
         "Dedupe by id, DOI, title"],
        ["Validity", f"{E['retracted']} retracted; {E['boilerplate_abs']} boiler-plate abstracts; {E['bad_date']} unparsable dates",
         "Exclude"],
        ["Consistency", "Keyword search also matches off-topic uses (e.g. 'peer-reviewed literature')",
         "Screening rule + manual audit"],
        ["Distribution", f"Abstract length median {E['abs_words_median']} words (p99 {E['abs_words_p99']}); citations median {E['cited_median']}, max {E['cited_max']:,}",
         "Not used as weights"],
        ["Coverage/timing", f"Volume rises steeply; {E['jan1_share']}% of dates are 1 Jan (year-only dates); top-10 sources {E['source_top10_share']}%",
         "Normalise by all works; yearly bins"],
    ], columns=["Check", "Evidence", "Action"]), "profiling_log", r"p{1.6cm}p{4.6cm}p{1.8cm}")

    to_tex(pd.DataFrame([
        ["Same work from several queries", "Keep one per OpenAlex id", f"{F['retrieved'] - F['unique_id']:,}"],
        ["Duplicate DOI / title", "Keep first record", f"{F['unique_id'] - F['deduplicated']:,}"],
        ["Retracted work", "Exclude", f"{F['deduplicated'] - F['not_retracted']:,}"],
        [f"Abstract <{MIN_ABSTRACT_WORDS} words / no date", "Exclude (no imputation of text)", f"{F['not_retracted'] - F['valid_text']:,}"],
        ["No AI term", "Exclude (screening)", f"{F['screen_fail_ai']:,}"],
        ["No scholarly-practice term", "Exclude (screening)", f"{F['screen_fail_scholarly']:,}"],
        ["Neither concept in title", "Exclude (off-focus)", f"{F['screen_fail_focus']:,}"],
    ], columns=["Issue", "Decision", "Rows removed"]), "cleaning_log", r"p{3.2cm}p{3.2cm}r")


def fig_flow(F):
    steps = [("Retrieved from OpenAlex\n(15 phrase queries)", F["retrieved"]),
             ("Unique works", F["unique_id"]),
             ("After DOI / title dedup", F["deduplicated"]),
             ("Valid: not retracted,\nabstract ≥50 words", F["valid_text"]),
             ("Included corpus", F["included"])]
    excl = [f"{F['retrieved'] - F['unique_id']:,} same work, several queries",
            f"{F['unique_id'] - F['deduplicated']:,} duplicate DOI/title",
            f"{F['deduplicated'] - F['valid_text']:,} retracted / short or no abstract",
            f"{F['valid_text'] - F['included']:,} failed screening rule\n(no AI term {F['screen_fail_ai']:,}; no scholarly term {F['screen_fail_scholarly']:,};\n neither in title {F['screen_fail_focus']:,})"]
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ys = [9.1, 7.2, 5.3, 3.4, 1.2]
    for i, ((t, n), y) in enumerate(zip(steps, ys)):
        last = i == len(steps) - 1
        ax.add_patch(FancyBboxPatch((0.6, y - 0.6), 4.0, 1.2, boxstyle="round,pad=0.02,rounding_size=0.15",
                                    fc=PRE if last else "white", ec=PRE, lw=1.4))
        ax.text(2.6, y, f"{t}\nn = {n:,}", ha="center", va="center", fontsize=10.5,
                color="white" if last else INK, fontweight="bold" if last else "normal")
        if i < len(steps) - 1:
            ax.annotate("", (2.6, ys[i + 1] + 0.62), (2.6, y - 0.62), arrowprops=dict(arrowstyle="-|>", color=INK2))
            ym = (y + ys[i + 1]) / 2
            ax.plot([2.6, 5.0], [ym, ym], color=INK2, lw=0.8, ls=":")
            ax.text(5.1, ym, excl[i], fontsize=9.5, color=INK2, va="center")
    ax.text(5.1, 1.2, f"Pre-ChatGPT (≤30 Nov 2022): {F['pre']:,}\nPost-ChatGPT: {F['post']:,}", fontsize=10.5, va="center")
    ax.set_title("Data preparation: from API records to the analysed corpus")
    save(fig, "F01_screening_flow")


def fig_quality(df, corpus):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6))
    m = pd.Series({"DOI": df["doi"].isna().mean(), "OpenAlex field": df["field"].isna().mean(),
                   "Keywords": (df["keywords"].str.len() == 0).mean(), "Source": df["source"].isna().mean(),
                   f"Abstract <{MIN_ABSTRACT_WORDS} words": (df["abs_words"] < MIN_ABSTRACT_WORDS).mean()}) * 100
    m = m.sort_values()
    ax = axes[0]; ax.barh(m.index, m.values, color=PRE, height=0.55)
    for i, v in enumerate(m.values):
        ax.text(v + 0.5, i, f"{v:.1f}%", va="center", fontsize=9)
    ax.set_xlabel("% of unique works missing"); ax.set_title("Completeness: abstracts are the main gap")
    ax.grid(axis="y", visible=False)
    ax = axes[1]
    w = corpus["abs_words"].clip(upper=600)
    ax.hist(w, bins=40, color=PRE, edgecolor="white")
    ax.axvline(corpus["abs_words"].median(), color=INK, lw=1, ls="--")
    ax.text(corpus["abs_words"].median() + 8, ax.get_ylim()[1] * 0.9, f"median {int(corpus['abs_words'].median())} words", fontsize=9)
    ax.set_xlabel("Abstract length, words (capped at 600)"); ax.set_ylabel("Works")
    ax.set_title("Distribution: typical abstract length")
    save(fig, "F02_completeness_length")


if __name__ == "__main__":
    main()
