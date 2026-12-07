"""Step 4 — Model checking & robustness (RQ3).

V1 Null-model check   : is raw Jaccard just task popularity? (F11)
V2 Bootstrap stability: how often do two tasks land in the same community? (F12)
V3 Robustness         : stricter threshold (≥4) and country-capped sample (≤300 per country);
                        compare communities (ARI) and strength ranks (Spearman) (F13)
V4 Louvain seed check : identical partition across 100 random seeds?
Output: tables/validation_summary.csv, figures F11–F13
"""
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import LinearSegmentedColormap
from scipy.stats import spearmanr
from sklearn.metrics import adjusted_rand_score
from config import (PROC, TAB, ITEMS, LABELS, PRIMARY_THRESHOLD, SENSITIVITY_THRESHOLD, N_PERM, SEED,
                    save, C_W1, C_W2, INK, INK2)
import netlib as nl
from s3_network import COMM_COLOR, WLABEL

CAP = 300


def load():
    with open(PROC / "results.pkl", "rb") as f:
        return pickle.load(f)


def fig_null(R):
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5), sharex=True, sharey=True)
    iu = np.triu_indices(12, 1)
    for ax, (w, r) in zip(axes, R.items()):
        J, mu, Z = r["J"][iu], r["mu"][iu], r["Z"][iu]
        sig_pos, sig_neg = Z > nl.Z_CRIT, Z < -nl.Z_CRIT
        ns = ~(sig_pos | sig_neg)
        ax.plot([0.25, 0.75], [0.25, 0.75], color=INK2, lw=1, ls="--")
        ax.scatter(mu[ns], J[ns], s=40, color="#bdbdbd", label=f"not significant ({ns.sum()})", ec="white")
        ax.scatter(mu[sig_neg], J[sig_neg], s=48, color="#c43c3d", label=f"less than chance ({sig_neg.sum()})", ec="white")
        ax.scatter(mu[sig_pos], J[sig_pos], s=48, color="#1b64be", label=f"more than chance → backbone ({sig_pos.sum()})", ec="white")
        r_ = np.corrcoef(mu, J)[0, 1]
        ax.text(0.27, 0.71, f"r(observed, null) = {r_:.2f}", fontsize=9, color=INK2)
        ax.set_title(f"{WLABEL[w]}  ·  66 task pairs", color=C_W1 if w == "W1" else C_W2, fontsize=11)
        ax.set_xlabel("Expected Jaccard under null model (popularity + breadth kept)")
        ax.grid(True); ax.set_axisbelow(True)
        ax.legend(loc="lower right", fontsize=8.5)
    axes[0].set_ylabel("Observed Jaccard")
    fig.suptitle("V1 — Most raw co-use is explained by popularity; the backbone keeps only the excess",
                 x=0.02, ha="left", weight="bold", fontsize=12.5)
    fig.text(0.02, -0.03, f"Null = {N_PERM} randomised matrices that keep each student's number of tasks and each task's "
             "number of users. Dashed line: observed = expected. Significance: |z| > 3.29 (p < .001).",
             fontsize=8, color=INK2)
    fig.tight_layout()
    save(fig, "F11_null_model_check"); plt.close(fig)


def order_by_comm(r):
    cn = list(COMM_COLOR)
    return sorted(range(12), key=lambda k: (cn.index(r["names"][LABELS[ITEMS[k]]]), -r["use"][k]))


def fig_coassign(R):
    cmap = LinearSegmentedColormap.from_list("seq", ["#ffffff", "#cce3fd", "#6aabf1", "#2370cd", "#0e3d7e"])
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.8))
    o = order_by_comm(R["W2"])
    for ax, (w, r) in zip(axes, R.items()):
        M = r["boot"]["coassign"][np.ix_(o, o)] * 100
        im = ax.imshow(M, cmap=cmap, vmin=0, vmax=100)
        for a in range(12):
            for b in range(12):
                ax.text(b, a, f"{M[a, b]:.0f}", ha="center", va="center", fontsize=6.8,
                        color="white" if M[a, b] > 60 else INK)
        labs = [LABELS[ITEMS[k]] for k in o]
        ax.set_xticks(range(12), labs, rotation=50, ha="right", fontsize=8.5)
        ax.set_yticks(range(12), labs if w == "W1" else [], fontsize=8.5)
        for t, nm in zip(ax.get_yticklabels(), labs):
            t.set_color(COMM_COLOR[R["W2"]["names"][nm]])
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_title(WLABEL[w], color=C_W1 if w == "W1" else C_W2)
    cb = fig.colorbar(im, ax=axes, shrink=0.75, pad=0.02)
    cb.set_label("% of 500 bootstrap samples in the same community")
    fig.suptitle("V2 — Bootstrap stability: clusters re-appear in most resamples; Brainstorming is the unstable member",
                 x=0.02, ha="left", weight="bold", fontsize=12)
    save(fig, "F12_bootstrap_coassignment"); plt.close(fig)


CORES = {"Writing craft": ["Proofreading", "Professional writing", "Creative writing"],
         "Academic & research": ["Academic writing", "Research assistance", "Summarizing"],
         "Problem-solving & study": ["Calculating", "Coding assistance", "Study assistance", "Personal assistance"]}


def fig_membership(R):
    """For each task: share of bootstrap resamples in which it is grouped with each core.
    p(task, core) = mean co-assignment of the task with the core's other members."""
    L = [LABELS[i] for i in ITEMS]
    rows = []
    for w, r in R.items():
        M = r["boot"]["coassign"]
        for t in L:
            rec = {"wave": w, "task": t}
            for core, mem in CORES.items():
                others = [L.index(m) for m in mem if m != t]
                rec[core] = 100 * M[L.index(t), others].mean()
            rows.append(rec)
    df = pd.DataFrame(rows)
    df.round(1).to_csv(TAB / "bootstrap_membership.csv", index=False)
    focus = ["Brainstorming", "Translating", "Academic writing", "Research assistance", "Summarizing"]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.8), sharey=True)
    for ax, w in zip(axes, ("W1", "W2")):
        d = df[df.wave == w].set_index("task").loc[focus[::-1]]
        left = np.zeros(len(d))
        for core in CORES:
            v = d[core].values
            ax.barh(range(len(d)), v, left=left, color=COMM_COLOR[core], height=0.62, edgecolor="white", lw=2,
                    label=core)
            for k, (l, x) in enumerate(zip(left, v)):
                if x >= 8:
                    ax.text(l + x / 2, k, f"{x:.0f}%", ha="center", va="center", fontsize=9, color="white", weight="bold")
            left += v
        ax.set_yticks(range(len(d)), d.index)
        ax.set_xlim(0, 100); ax.set_xlabel("% of 500 bootstrap resamples grouped with each core")
        ax.set_title(WLABEL[w], color=C_W1 if w == "W1" else C_W2, fontsize=11)
    axes[0].legend(loc="upper center", bbox_to_anchor=(1.05, -0.22), ncol=3, fontsize=9)
    fig.suptitle("V2 — Bootstrap: where do the uncertain tasks belong? (core tasks stay together in 96–100%)",
                 x=0.02, ha="left", weight="bold", fontsize=12)
    save(fig, "F12b_bootstrap_membership"); plt.close(fig)
    return df


def robustness():
    specs, rows = {}, []
    for w in ("W1", "W2"):
        df = pd.read_csv(PROC / f"analytic_{w}.csv.gz")
        capped = df.sample(frac=1, random_state=SEED).groupby("Q4", dropna=False).head(CAP)  # unknown country = own group
        specs[(w, "Primary (≥3)")] = nl.run(df, PRIMARY_THRESHOLD, N_PERM, SEED)
        specs[(w, "Strict (≥4)")] = nl.run(df, SENSITIVITY_THRESHOLD, N_PERM, SEED)
        varied = df[df[ITEMS].nunique(axis=1) > 1]          # drop straight-liners (same answer to all 12)
        specs[(w, "No straight-liners")] = nl.run(varied, PRIMARY_THRESHOLD, N_PERM, SEED)
        specs[(w, "Social Sciences only")] = nl.run(df[df.Q10 == 2], PRIMARY_THRESHOLD, N_PERM, SEED)  # field composition check
        specs[(w, f"Country-capped (≤{CAP} per country)")] = nl.run(capped, PRIMARY_THRESHOLD, N_PERM, SEED)
        base = specs[(w, "Primary (≥3)")]
        bm = nl.membership_vector(base["names"])
        for (ww, sp), r in specs.items():
            if ww != w:
                continue
            mv = nl.membership_vector(r["names"])
            rows.append({"wave": w, "spec": sp, "n": r["n"], "backbone_edges": r["G"].number_of_edges(),
                         "modularity_Q": r["Q"], "n_communities": len(r["comms"]),
                         "ARI_vs_primary": adjusted_rand_score(bm, mv),
                         "spearman_strength_vs_primary": spearmanr(base["strength"], r["strength"])[0]})
    # cross-wave agreement of the primary spec
    a, b = specs[("W1", "Primary (≥3)")], specs[("W2", "Primary (≥3)")]
    iu = np.triu_indices(12, 1)
    rows.append({"wave": "W1 vs W2", "spec": "Primary (≥3)",
                 "ARI_vs_primary": adjusted_rand_score(nl.membership_vector(a["names"]), nl.membership_vector(b["names"])),
                 "spearman_strength_vs_primary": spearmanr(a["strength"], b["strength"])[0],
                 "edge_z_correlation": np.corrcoef(a["Z"][iu], b["Z"][iu])[0, 1]})
    # Louvain seed stability on primary backbones
    for w in ("W1", "W2"):
        r = specs[(w, "Primary (≥3)")]
        parts = {frozenset(frozenset(c) for c in nl.communities(r["G"], seed=s)[0]) for s in range(100)}
        rows.append({"wave": w, "spec": "Louvain seeds 0–99", "distinct_partitions": len(parts)})
    out = pd.DataFrame(rows)
    out.round(3).to_csv(TAB / "validation_summary.csv", index=False)
    return specs, out


def fig_robust(specs, summ):
    cols = list(specs.keys())
    base = specs[("W2", "Primary (≥3)")]
    order = order_by_comm(base)
    names = list(COMM_COLOR)
    fig, ax = plt.subplots(figsize=(15, 6.6))
    for j, key in enumerate(cols):
        r = specs[key]
        ref = specs[(key[0], "Primary (≥3)")]["names"]
        names_r = nl.name_by_reference(r["comms"], ref)
        for i, k in enumerate(order):
            nm = names_r[LABELS[ITEMS[k]]]
            ax.add_patch(plt.Rectangle((j + 0.06, i + 0.08), 0.88, 0.84, color=COMM_COLOR[nm], lw=0))
    ax.set_xlim(0, len(cols)); ax.set_ylim(len(order), -0.9)
    ax.set_yticks(np.arange(12) + 0.5, [LABELS[ITEMS[k]] for k in order])
    xl = []
    for (w, sp) in cols:
        row = summ[(summ.wave == w) & (summ.spec == sp)].iloc[0]
        xl.append(f"{sp.replace(' (≤', chr(10) + '(≤').replace(' only', chr(10) + 'only').replace('No straight', 'No straight' + chr(10))}\nARI = {row.ARI_vs_primary:.2f}\nρ(strength) = {row.spearman_strength_vs_primary:.2f}")
    ax.set_xticks(np.arange(len(cols)) + 0.5, xl, fontsize=7.8)
    ax.xaxis.tick_top()
    nspec = len(cols) // 2
    for j, w in [(nspec / 2, "W1"), (nspec * 1.5, "W2")]:
        ax.text(j, -0.35, WLABEL[w], ha="center", fontsize=11, weight="bold", color=C_W1 if w == "W1" else C_W2)
    ax.axvline(nspec, color=INK, lw=1.5)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    handles = [Patch(color=c, label=n if n != "Other" else "Separate (own group)") for n, c in COMM_COLOR.items()]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=4, fontsize=9)
    fig.suptitle("V3 — Robustness: the writing-craft and problem-solving cores survive; the academic cluster is the fragile one",
                 x=0.02, y=1.02, ha="left", weight="bold", fontsize=12.5)
    fig.text(0.02, -0.06, "ARI = agreement with the primary partition of the same wave (1 = identical). "
             "ρ = Spearman rank correlation of node strength with the primary run.", fontsize=8, color=INK2)
    save(fig, "F13_robustness"); plt.close(fig)


def main():
    R = load()
    fig_null(R); fig_coassign(R); print(fig_membership(R).round(0).to_string())
    specs, summ = robustness()
    fig_robust(specs, summ)
    print(summ.round(3).to_string())


if __name__ == "__main__":
    main()
