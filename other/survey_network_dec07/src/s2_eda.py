"""Step 2 — Exploratory data analysis (RQ1).

Output: F04 Likert profile, F05 usage-rate dumbbell (with 95% CI), F06 breadth of use,
        tables/eda_usage_rates.csv
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from config import (PROC, TAB, ITEMS, LABELS, LIKERT, PRIMARY_THRESHOLD, save,
                    C_W1, C_W2, INK, INK2, DIV_LIKERT)


def load():
    return {w: pd.read_csv(PROC / f"analytic_{w}.csv.gz") for w in ("W1", "W2")}


def usage_rates(d):
    rows = []
    for it in ITEMS:
        r = {"item": it, "label": LABELS[it]}
        for w, df in d.items():
            x = (df[it] >= PRIMARY_THRESHOLD)
            p, n = x.mean(), len(x)
            se = np.sqrt(p * (1 - p) / n)
            r.update({f"{w}_pct": 100 * p, f"{w}_lo": 100 * (p - 1.96 * se),
                      f"{w}_hi": 100 * (p + 1.96 * se), f"{w}_n": n,
                      f"{w}_mean": df[it].mean()})
        # two-proportion z-test W2 vs W1
        p1, p2 = r["W1_pct"] / 100, r["W2_pct"] / 100
        n1, n2 = r["W1_n"], r["W2_n"]
        pp = (p1 * n1 + p2 * n2) / (n1 + n2)
        r["diff_pp"] = 100 * (p2 - p1)
        r["z"] = (p2 - p1) / np.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
        # Cohen's h effect size
        r["cohen_h"] = 2 * np.arcsin(np.sqrt(p2)) - 2 * np.arcsin(np.sqrt(p1))
        rows.append(r)
    out = pd.DataFrame(rows).sort_values("W2_pct", ascending=False)
    out.round(3).to_csv(TAB / "eda_usage_rates.csv", index=False)
    return out


def fig_likert(d, order):
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.6), sharey=True)
    for ax, (w, df) in zip(axes, d.items()):
        dist = pd.DataFrame({it: df[it].value_counts(normalize=True).reindex(range(1, 6), fill_value=0) * 100
                             for it in order}).T
        # diverging: Never+Rarely left of 0, half of Sometimes straddles, Often+Always right
        left = -(dist[1] + dist[2] + dist[3] / 2)
        y = np.arange(len(order))[::-1]
        start = left.values.copy()
        for k in range(1, 6):
            ax.barh(y, dist[k].values, left=start, color=DIV_LIKERT[k - 1], height=0.72,
                    edgecolor="white", linewidth=1)
            start = start + dist[k].values
        ax.axvline(0, color=INK2, lw=0.8)
        ax.set_xlim(-80, 80)
        ax.set_xticks([-75, -50, -25, 0, 25, 50, 75], ["75%", "50%", "25%", "0", "25%", "50%", "75%"])
        ax.set_yticks(y, [LABELS[i] for i in order])
        ax.set_title(f"{'Wave 1 (2023–24)' if w == 'W1' else 'Wave 2 (2024–25)'}   n = {len(df):,}",
                     color=C_W1 if w == "W1" else C_W2)
        ax.text(-78, len(order) - 0.35, "← less frequent", fontsize=8, color=INK2)
        ax.text(78, len(order) - 0.35, "more frequent →", fontsize=8, color=INK2, ha="right")
    handles = [Patch(color=DIV_LIKERT[k - 1], label=LIKERT[k]) for k in range(1, 6)]
    fig.legend(handles=handles, ncol=5, loc="upper center", bbox_to_anchor=(0.55, 0.93), fontsize=9)
    fig.suptitle("How often students use ChatGPT for 12 tasks (Q18, 5-point frequency scale)",
                 x=0.02, ha="left", weight="bold", fontsize=13)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    save(fig, "F04_likert_profile"); plt.close(fig)


def fig_dumbbell(rates):
    r = rates.sort_values("W2_pct")
    y = np.arange(len(r))
    fig, ax = plt.subplots(figsize=(8.5, 5.6))
    for yi, (_, row) in enumerate(r.iterrows()):
        ax.plot([row.W1_pct, row.W2_pct], [yi, yi], color="#c8c8c8", lw=2.5, zorder=1)
    ax.errorbar(r.W1_pct, y, xerr=[r.W1_pct - r.W1_lo, r.W1_hi - r.W1_pct], fmt="o", color=C_W1,
                ms=8, mec="white", mew=1.5, capsize=0, label="Wave 1 (2023–24)", zorder=3)
    ax.errorbar(r.W2_pct, y, xerr=[r.W2_pct - r.W2_lo, r.W2_hi - r.W2_pct], fmt="o", color=C_W2,
                ms=8, mec="white", mew=1.5, capsize=0, label="Wave 2 (2024–25)", zorder=3)
    for yi, (_, row) in enumerate(r.iterrows()):
        ax.text(max(row.W1_pct, row.W2_pct) + 1.8, yi, f"{row.diff_pp:+.1f} pp", va="center",
                fontsize=8.5, color=INK2)
    ax.set_yticks(y, r.label)
    ax.set_xlim(0, 100)
    ax.set_xlabel("% of ChatGPT users who use it for the task at least 'Sometimes' (≥3)")
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.legend(loc="lower right")
    ax.set_title("Use rose for every task between waves")
    fig.text(0.01, -0.03, "Dots = share; bars = 95% CI (Wald, mostly narrower than the dot). Labels = Wave 2 − Wave 1 in "
             "percentage points.\nIndependent cross-sections, not the same students.", fontsize=8, color=INK2)
    save(fig, "F05_usage_dumbbell"); plt.close(fig)


def fig_breadth(d):
    fig, ax = plt.subplots(figsize=(8, 4))
    k = np.arange(13); h = 0.4
    for off, w, col in [(-h / 2, "W1", C_W1), (h / 2, "W2", C_W2)]:
        df = d[w]
        b = (df[ITEMS] >= PRIMARY_THRESHOLD).sum(axis=1)
        dist = b.value_counts(normalize=True).reindex(k, fill_value=0) * 100
        ax.bar(k + off, dist, h, color=col,
               label=f"{'Wave 1' if w == 'W1' else 'Wave 2'} (median = {b.median():.0f} tasks)")
    ax.set_xticks(k)
    ax.set_xlabel("Number of the 12 tasks a student uses ChatGPT for (≥ 'Sometimes')")
    ax.set_ylabel("% of students")
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    ax.set_ylim(0, 13)
    ax.set_title("Breadth of use: students combine several tasks → motivates a network view")
    save(fig, "F06_breadth"); plt.close(fig)


def fig_field(d):
    """Multivariate step (W11 p75): add ONE justified contextual variable — field of study —
    because coding/calculating use may simply reflect who studies STEM."""
    from matplotlib.colors import LinearSegmentedColormap
    from config import FIELD
    cmap = LinearSegmentedColormap.from_list("seq", ["#f4f8fe", "#9dc8f7", "#338ced", "#1757ac", "#0e3d7e"])
    order = [it for it in ITEMS]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.6), sharey=True)
    rows = []
    for ax, (w, df) in zip(axes, d.items()):
        M = np.zeros((12, 4)); ns = []
        for j, f in enumerate(FIELD):
            g = df[df.Q10 == f]; ns.append(len(g))
            M[:, j] = 100 * (g[order] >= PRIMARY_THRESHOLD).mean().values
            for k, it in enumerate(order):
                rows.append({"wave": w, "field": FIELD[f], "task": LABELS[it], "pct": M[k, j], "n": len(g)})
        im = ax.imshow(M, cmap=cmap, vmin=0, vmax=100, aspect="auto")
        for a in range(12):
            for b in range(4):
                ax.text(b, a, f"{M[a, b]:.0f}", ha="center", va="center", fontsize=8.5,
                        color="white" if M[a, b] > 55 else INK)
        ax.set_xticks(range(4), [f"{FIELD[f].replace(' & ', ' &\n').replace(' Sciences', '\nSciences')}\nn={n:,}"
                                 for f, n in zip(FIELD, ns)], fontsize=8)
        ax.set_yticks(range(12), [LABELS[i] for i in order])
        ax.set_title(f"{'Wave 1 (2023–24)' if w == 'W1' else 'Wave 2 (2024–25)'}",
                     color=C_W1 if w == "W1" else C_W2)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=axes, shrink=0.8, pad=0.02)
    cb.set_label("% of field's users using the task ≥ 'Sometimes'")
    fig.suptitle("Multivariate EDA: field of study shifts coding & calculating, writing tasks vary little",
                 x=0.02, ha="left", weight="bold", fontsize=12.5)
    save(fig, "F06b_field_heatmap"); plt.close(fig)
    pd.DataFrame(rows).round(1).to_csv(TAB / "eda_by_field.csv", index=False)


if __name__ == "__main__":
    d = load()
    rates = usage_rates(d)
    fig_likert(d, list(rates["item"]))
    fig_dumbbell(rates)
    fig_breadth(d)
    fig_field(d)
    print(rates[["label", "W1_pct", "W2_pct", "diff_pp", "z", "cohen_h"]].round(2).to_string(index=False))
