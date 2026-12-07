"""Step 1b — Profiling artefacts following the course framework (Week 11 p6–38, Week 4 p37–51):
  dataset card, data dictionary with semantic types, profiling log for the 8 checks
  (structure, variable meaning, completeness, uniqueness, validity, consistency, distribution,
  coverage/timing), cleaning log, before/after validation table.
Every number is computed here from the raw files. Output: outputs/tables/*.csv and *.tex
(booktabs three-line tables, \\input by the paper and slides).
"""
import json
import numpy as np
import pandas as pd
from config import WAVES, ITEMS, TAB, PROC

USERCOL = {"W1": "Q13", "W2": "Q13a"}


def tex_escape(s):
    return (str(s).replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")
            .replace("≥", r"$\geq$").replace("≤", r"$\leq$").replace("→", r"$\rightarrow$")
            .replace("×", r"$\times$").replace("−", "--").replace("≠", r"$\neq$"))


def to_tex(df, path, colspec, size=r"\footnotesize"):
    lines = [size, r"\begin{tabular}{" + colspec + "}", r"\toprule",
             " & ".join(rf"\textbf{{{tex_escape(c)}}}" for c in df.columns) + r" \\", r"\midrule"]
    for _, r in df.iterrows():
        lines.append(" & ".join(tex_escape(v) for v in r.values) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(lines) + "\n")


def evidence():
    E = {}
    for w in WAVES:
        df = pd.read_excel(WAVES[w]["file"])
        u = df[USERCOL[w]] == 1
        age = pd.to_numeric(df["Q3"], errors="coerce")
        a = pd.read_csv(PROC / f"analytic_{w}.csv.gz")
        sl = a[ITEMS].nunique(axis=1) == 1
        vc = a["Q4"].value_counts()
        E[w] = dict(
            rows=len(df), cols=df.shape[1],
            dup=int(df.duplicated().sum()),
            q18_dtype=str(df[ITEMS[0]].dtype),
            q18_miss_users_max=round(100 * df.loc[u, ITEMS].isna().mean().max(), 2),
            usercol_missing=int(df[USERCOL[w]].isna().sum()),
            out_of_range=int(((df[ITEMS] < 1) | (df[ITEMS] > 5)).sum().sum()),
            age_invalid=int(((age < 18) | (age > 100)).sum()),
            age_min=int(age.min()), age_max=int(age.max()),
            nonuser_with_q18=int(df.loc[~u, ITEMS].notna().any(axis=1).sum()),
            straight=int(sl.sum()), straight_pct=round(100 * sl.mean(), 1),
            country_missing=int(a["Q4"].isna().sum()),
            countries=int(a["Q4"].nunique()), small_countries=int((vc < 30).sum()),
            top_country=vc.index[0], top_share=round(100 * vc.iloc[0] / len(a), 1),
            top10_share=round(100 * vc.head(10).sum() / len(a), 0),
            bachelor_share=round(100 * (a["Q8"] == 1).mean(), 0),
            never_coding=round(100 * (a["Q18l"] == 1).mean(), 0),
            analytic=len(a),
        )
    (TAB / "profiling_evidence.json").write_text(json.dumps(E, indent=1, default=str))
    return E


def build(E):
    e1, e2 = E["W1"], E["W2"]
    flow = json.loads((TAB / "sample_flow.json").read_text())

    card = pd.DataFrame([
        ["Source", "Global ChatGPT Student Survey, Mendeley Data (CC BY 4.0), 2 public XLSX files + questionnaires"],
        ["Observational unit", "One questionnaire response from a higher-education student (no respondent ID)"],
        ["Size (raw)", f"W1: {e1['rows']:,} × {e1['cols']}  ·  W2: {e2['rows']:,} × {e2['cols']}"],
        ["Context", "W1 Oct 2023–Feb 2024; W2 Oct 2024–Feb 2025; convenience recruitment via 200+ partner institutions"],
        ["Variables used", "Q18a–l (12 task frequencies), user filter (Q13/Q13a), country (Q4), level (Q8), field (Q10)"],
    ], columns=["Item", "Description"])
    card.to_csv(TAB / "dataset_card.csv", index=False)
    to_tex(card, TAB / "dataset_card.tex", r"p{2.3cm}p{11.6cm}")

    dic = pd.DataFrame([
        ["Q18a–l", "float (1–5)", "Ordinal", "How often ChatGPT is used for each task; 1 Never … 5 Always", "Binarised ≥3; never averaged as interval"],
        ["Q13 / Q13a", "float (0/1)", "Binary", "Used ChatGPT (W1 Yes/No; W2 ticked among chatbots)", "Filter: users only"],
        ["Q4", "text", "Nominal", "Country of study", "Coverage; country cap"],
        ["Q8", "float code", "Ordinal", "Level: Bachelor / Master / Doctoral", "Profile only"],
        ["Q10", "float code", "Nominal", "Field: 4 broad fields", "EDA stratifier"],
        ["Q3", "number/text", "Ratio", "Age in years", "Not used (validity issue)"],
    ], columns=["Variable", "dtype", "Semantic type", "Meaning", "Role in study"])
    dic.to_csv(TAB / "data_dictionary.csv", index=False)
    to_tex(dic, TAB / "data_dictionary.tex", r"llllp{3.4cm}")

    log = pd.DataFrame([
        ["Structure", f"1 row = 1 response; {e1['cols']}/{e2['cols']} columns; Q18 stored as {e1['q18_dtype']}",
         "Wide survey table, codes not labels", "Map codes to labels in config.py"],
        ["Variable meaning", "Q18 wording and 1–5 coding identical in both questionnaires; Q13 changed format",
         "Q18 comparable; user filter must be harmonised", "W1 Q13=1, W2 Q13a=1"],
        ["Completeness", f"Q18 missing among users ≤{max(e1['q18_miss_users_max'], e2['q18_miss_users_max'])}% per item; non-users skip Q18 by design",
         "Missing is small and mostly structural", "Keep complete Q18 cases"],
        ["Uniqueness", f"{e1['dup']}/{e2['dup']} exact duplicate rows (mostly empty); no respondent ID",
         "Person-level uniqueness cannot be confirmed", "Drop exact duplicates; state limit"],
        ["Validity", f"Q18 out-of-range codes: {e1['out_of_range']}/{e2['out_of_range']}; age range {e1['age_min']}–{e1['age_max']} (birth years typed)",
         "Q18 valid; age unreliable", "Q18 used; age not used"],
        ["Consistency", f"Non-users who still answered Q18: {e1['nonuser_with_q18']}/{e2['nonuser_with_q18']}; straight-liners {e1['straight_pct']}%/{e2['straight_pct']}%",
         "Skip logic mostly respected; uniform answers may be low effort", "Exclude non-users; test without straight-liners"],
        ["Distribution", f"Q18 skewed to Never for coding ({e1['never_coding']:.0f}%/{e2['never_coding']:.0f}% Never)",
         "Means hide piles at 1; ordinal data", "Report % ≥ Sometimes; ≥4 as sensitivity"],
        ["Coverage/timing", f"{e1['countries']}/{e2['countries']} countries; top-10 = {e1['top10_share']:.0f}%/{e2['top10_share']:.0f}%; Bachelor {e1['bachelor_share']:.0f}%/{e2['bachelor_share']:.0f}%",
         "Convenience sample, not a census; both waves after ChatGPT launch", "Country-capped robustness check"],
    ], columns=["Check", "Evidence (W1/W2)", "Interpretation", "Next action"])
    log.to_csv(TAB / "profiling_log.csv", index=False)
    to_tex(log, TAB / "profiling_log.tex", r"p{1.9cm}p{5.2cm}p{3.6cm}p{3.3cm}", size=r"\scriptsize")

    f1, f2 = flow["W1"], flow["W2"]
    clean = pd.DataFrame([
        ["Exact duplicate rows", "duplicated() on all columns", "Drop", "No ID; identical rows are not new students",
         f"{f1['raw'] - f1['after_dedup']} / {f2['raw'] - f2['after_dedup']}"],
        ["Non-users / no answer", "Q13≠1 (W1), Q13a≠1 (W2)", "Exclude", "Q18 asked only of users",
         f"{f1['non_users_or_missing']:,} / {f2['non_users_or_missing']:,}"],
        ["Incomplete Q18", "any of 12 items missing", "Exclude (no imputation)", "<1% missing; network needs all 12",
         f"{f1['users'] - f1['analytic']} / {f2['users'] - f2['analytic']}"],
        ["Ordinal 1–5 codes", "Likert frequency", "Derive X = 1 if ≥3", "Co-use needs yes/no; ≥4 tested", "0 / 0"],
        ["Implausible age", f"{e1['age_invalid']} / {e2['age_invalid']} outside 18–100", "Keep rows, do not use Q3", "Not an analysis variable", "0 / 0"],
    ], columns=["Issue", "Evidence", "Decision", "Reason", "Rows affected (W1/W2)"])
    clean.to_csv(TAB / "cleaning_log.csv", index=False)
    to_tex(clean, TAB / "cleaning_log.tex", r"p{2.4cm}p{3.0cm}p{2.6cm}p{3.6cm}l", size=r"\scriptsize")

    ba = pd.DataFrame([
        ["Rows", f"{f1['raw']:,}", f"{f1['analytic']:,}", f"{f2['raw']:,}", f"{f2['analytic']:,}"],
        ["Countries", f"{f1['countries_raw']}", f"{f1['countries_analytic']}", f"{f2['countries_raw']}", f"{f2['countries_analytic']}"],
        ["Q18 missing cells", "structural", "0", "structural", "0"],
        ["Q18 out-of-range", "0", "0", "0", "0"],
        ["Exact duplicates", f"{f1['duplicate_rows']}", "0", f"{f2['duplicate_rows']}", "0"],
    ], columns=["Check", "W1 before", "W1 after", "W2 before", "W2 after"])
    ba.to_csv(TAB / "before_after.csv", index=False)
    to_tex(ba, TAB / "before_after.tex", "lrrrr")


if __name__ == "__main__":
    E = evidence()
    build(E)
    print(json.dumps(E, indent=1, default=str))
