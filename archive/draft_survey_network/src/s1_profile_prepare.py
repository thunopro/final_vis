"""Step 1 — Data profiling & preparation.

Input : data/raw/wave*.xlsx (public Mendeley datasets, CC BY 4.0)
Output: data/processed/analytic_W*.csv.gz, outputs/tables/profile_*.csv,
        figures F01 (sample flow), F02 (data quality), F03 (sample composition)
"""
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from config import (WAVES, ITEMS, LABELS, LEVEL, FIELD, PROC, TAB, save,
                    C_W1, C_W2, INK, INK2, GRID)

KEEP = ["Q2", "Q3", "Q4", "Q8", "Q10", "Q15"] + ITEMS


def load(wave):
    df = pd.read_excel(WAVES[wave]["file"])
    # ChatGPT user filter: W1 Q13 (1=Yes); W2 Q13a (ticked ChatGPT among chatbots)
    user = (df["Q13"] == 1) if wave == "W1" else (df["Q13a"] == 1)
    return df, user


def profile():
    flow, quality, comp, prof = {}, [], [], []
    for w in WAVES:
        df, user = load(w)
        raw_n = len(df)
        dup = int(df.duplicated().sum())
        user = user[~df.duplicated()]          # drop exact duplicate rows
        df = df[~df.duplicated()]
        users = df[user].copy()
        q = users[ITEMS]
        out_range = int(((q < 1) | (q > 5)).sum().sum())
        complete = users[q.notna().all(axis=1)].copy()
        any_missing = int((q.isna().any(axis=1) & q.notna().any(axis=1)).sum())
        flow[w] = {
            "raw": raw_n,
            "after_dedup": len(df),
            "users": int(user.sum()),
            "non_users_or_missing": len(df) - int(user.sum()),
            "partial_q18": any_missing,
            "all_q18_missing": int(q.isna().all(axis=1).sum()),
            "analytic": len(complete),
            "countries_raw": int(df["Q4"].nunique()),
            "countries_analytic": int(complete["Q4"].nunique()),
            "duplicate_rows": dup,
            "out_of_range_q18": out_range,
        }
        for it in ITEMS:
            quality.append({"wave": w, "item": it, "label": LABELS[it],
                            "missing_pct_among_users": 100 * q[it].isna().mean()})
        # profile table of all kept variables (raw wave)
        for c in KEEP:
            s = df[c]
            prof.append({"wave": w, "var": c, "dtype": str(s.dtype),
                         "missing_pct": round(100 * s.isna().mean(), 2),
                         "n_unique": int(s.nunique()),
                         "min": s.min() if s.dtype != object else "",
                         "max": s.max() if s.dtype != object else ""})
        complete["wave"] = w
        complete[["wave"] + KEEP].to_csv(PROC / f"analytic_{w}.csv.gz", index=False)
        comp.append(complete)
    (TAB / "sample_flow.json").write_text(json.dumps(flow, indent=2))
    pd.DataFrame(prof).to_csv(TAB / "profile_variables.csv", index=False)
    pd.DataFrame(quality).to_csv(TAB / "profile_q18_missing.csv", index=False)
    return flow, pd.DataFrame(quality), pd.concat(comp)


def fig_flow(flow):
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.0))
    for ax, (w, col) in zip(axes, [("W1", C_W1), ("W2", C_W2)]):
        f = flow[w]
        ax.set_xlim(0, 10.5); ax.set_ylim(1.4, 9.7); ax.axis("off")
        steps = [
            (f"Raw responses\nn = {f['raw']:,}  ·  {f['countries_raw']} countries", 8.6),
            (f"ChatGPT users\nn = {f['users']:,}", 5.6),
            (f"Analytic sample\n(all 12 Q18 items answered)\nn = {f['analytic']:,}  ·  {f['countries_analytic']} countries", 2.6),
        ]
        excl = [
            f"Excluded: {f['raw']-f['after_dedup']} duplicate rows +\n{f['non_users_or_missing']:,} non-users / no answer",
            f"Excluded: Q18 incomplete\n(−{f['users'] - f['analytic']:,})",
        ]
        for i, (t, y) in enumerate(steps):
            last = i == 2
            ax.add_patch(FancyBboxPatch((0.3, y - 0.9), 6.0, 1.8, boxstyle="round,pad=0.02,rounding_size=0.25",
                                        fc=col if last else "white", ec=col, lw=1.6))
            ax.text(3.3, y, t, ha="center", va="center", fontsize=12,
                    color="white" if last else INK, weight="bold" if last else "normal")
            if i < 2:
                ax.annotate("", xy=(3.3, steps[i + 1][1] + 0.95), xytext=(3.3, y - 0.95),
                            arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2))
                ax.text(6.6, (y + steps[i + 1][1]) / 2, excl[i], fontsize=10.5, color=INK2, va="center")
        ax.set_title(f"{'Wave 1 (2023–24)' if w == 'W1' else 'Wave 2 (2024–25)'}", color=col)
    fig.suptitle("Sample flow: from raw survey responses to the analytic sample",
                 x=0.02, ha="left", weight="bold", fontsize=13)
    fig.text(0.02, -0.02, f"Checks: duplicate rows W1={flow['W1']['duplicate_rows']}, W2={flow['W2']['duplicate_rows']}; "
             f"out-of-range Q18 codes W1={flow['W1']['out_of_range_q18']}, W2={flow['W2']['out_of_range_q18']}. "
             "Source: Global ChatGPT Student Survey (Mendeley Data, CC BY 4.0).", fontsize=8, color=INK2)
    save(fig, "F01_sample_flow"); plt.close(fig)


def fig_quality(quality):
    piv = quality.pivot(index="label", columns="wave", values="missing_pct_among_users")
    piv = piv.loc[piv.mean(axis=1).sort_values().index]
    y = np.arange(len(piv))
    fig, ax = plt.subplots(figsize=(7.5, 5))
    h = 0.38
    ax.barh(y + h / 2, piv["W1"], h, color=C_W1, label="Wave 1 (2023–24)")
    ax.barh(y - h / 2, piv["W2"], h, color=C_W2, label="Wave 2 (2024–25)")
    for yi, (a, b) in enumerate(zip(piv["W1"], piv["W2"])):
        ax.text(a + 0.05, yi + h / 2, f"{a:.1f}%", va="center", fontsize=7.5, color=INK2)
        ax.text(b + 0.05, yi - h / 2, f"{b:.1f}%", va="center", fontsize=7.5, color=INK2)
    ax.set_yticks(y, piv.index)
    ax.set_xlabel("Missing answers among ChatGPT users (%)")
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
    ax.set_title("Data quality: item missingness in the 12 usage items (Q18)")
    save(fig, "F02_missingness"); plt.close(fig)


def fig_composition(df):
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [1, 1, 1.3]})
    for ax, var, mp, title in [(axes[0], "Q8", LEVEL, "Level of study"),
                               (axes[1], "Q10", FIELD, "Field of study")]:
        tab = (df.groupby("wave")[var].value_counts(normalize=True).unstack().fillna(0) * 100)
        cats = [k for k in mp if k in tab.columns]
        x = np.arange(len(cats)); h = 0.38
        ax.bar(x - h / 2, tab.loc["W1", cats], h, color=C_W1, label="Wave 1")
        ax.bar(x + h / 2, tab.loc["W2", cats], h, color=C_W2, label="Wave 2")
        ax.set_xticks(x, [mp[c].replace(" & ", " &\n").replace(" Sciences", "\nSciences") for c in cats], fontsize=8)
        ax.set_ylabel("% of analytic sample"); ax.yaxis.grid(True); ax.set_axisbelow(True)
        ax.set_title(title, fontsize=11)
    axes[0].legend()
    top = df.groupby("wave")["Q4"].value_counts(normalize=True).mul(100)
    top10 = df["Q4"].value_counts().head(10).index
    ax = axes[2]
    y = np.arange(len(top10)); h = 0.38
    ax.barh(y - h / 2, [top.get(("W1", c), 0) for c in top10], h, color=C_W1)
    ax.barh(y + h / 2, [top.get(("W2", c), 0) for c in top10], h, color=C_W2)
    ax.set_yticks(y, top10); ax.invert_yaxis()
    ax.set_xlabel("% of wave's analytic sample"); ax.xaxis.grid(True); ax.set_axisbelow(True)
    share = df[df["Q4"].isin(top10)].groupby("wave").size() / df.groupby("wave").size() * 100
    ax.set_title(f"Top-10 countries of study (= {share['W1']:.0f}% of W1, {share['W2']:.0f}% of W2)", fontsize=11)
    fig.suptitle("Who answered? Composition of the analytic samples (convenience samples, not a census)",
                 x=0.02, ha="left", weight="bold", fontsize=13)
    fig.tight_layout()
    save(fig, "F03_composition"); plt.close(fig)


if __name__ == "__main__":
    flow, quality, df = profile()
    fig_flow(flow); fig_quality(quality); fig_composition(df)
    print(json.dumps(flow, indent=1))
