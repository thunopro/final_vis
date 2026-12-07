"""Step 3 — Apply the technique (RQ2) + bootstrap uncertainty (RQ3).

Output: data/processed/results.pkl, tables/network_*.csv,
        F08 networks, F09 z-score heatmaps, F10 strength with bootstrap CI
"""
import pickle
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from config import (PROC, TAB, ITEMS, LABELS, PRIMARY_THRESHOLD, N_PERM, N_BOOT, SEED, save,
                    C_W1, C_W2, C_COMM, INK, INK2)
import netlib as nl

COMM_COLOR = {"Writing craft": C_COMM[0], "Academic & research": C_COMM[1],
              "Problem-solving & study": C_COMM[2], "Other": "#9c9c9c"}
WLABEL = {"W1": "Wave 1 (2023–24)", "W2": "Wave 2 (2024–25)"}


def bootstrap(df, res, rng, n_boot=N_BOOT):
    """Resample students; recompute strength and community co-assignment.
    Null moments (mu, sd) are reused from the full sample (margins change little)."""
    X = res["X"]
    S = np.zeros((n_boot, 12)); A = np.zeros((n_boot, 12)); co = np.zeros((12, 12))
    nlabels = [LABELS[i] for i in ITEMS]
    for b in range(n_boot):
        Xb = X[rng.integers(0, len(X), len(X))]
        Jb, _ = nl.jaccard(Xb)
        Gb, _, _ = nl.backbone_graph(Jb, res["mu"], res["sd"])
        comms, _ = nl.communities(Gb, seed=b)
        S[b] = Jb.sum(1)
        A[b] = [sum(d["weight"] for _, _, d in Gb.edges(LABELS[i], data=True)) for i in ITEMS]
        lab = {n: k for k, c in enumerate(comms) for n in c}
        v = np.array([lab[n] for n in nlabels])
        co += (v[:, None] == v[None, :])
    return dict(S=S, A=A, coassign=co / n_boot)


def tables(R):
    rows = []
    for w, r in R.items():
        for k, it in enumerate(ITEMS):
            rows.append({"wave": w, "task": LABELS[it], "use_rate": r["use"][k],
                         "strength": r["strength"][k],
                         "strength_lo": np.percentile(r["boot"]["S"][:, k], 2.5),
                         "strength_hi": np.percentile(r["boot"]["S"][:, k], 97.5),
                         "affinity": r["affinity"][k],
                         "community": r["names"][LABELS[it]]})
    pd.DataFrame(rows).round(4).to_csv(TAB / "network_nodes.csv", index=False)
    rows = []
    for w, r in R.items():
        for a in range(12):
            for b in range(a + 1, 12):
                rows.append({"wave": w, "task_i": LABELS[ITEMS[a]], "task_j": LABELS[ITEMS[b]],
                             "co_count": int(r["C"][a, b]), "jaccard": r["J"][a, b],
                             "null_mean": r["mu"][a, b], "null_sd": r["sd"][a, b],
                             "excess": r["E"][a, b], "z": r["Z"][a, b],
                             "backbone": r["Z"][a, b] > nl.Z_CRIT})
    pd.DataFrame(rows).round(4).to_csv(TAB / "network_edges.csv", index=False)


def shared_layout(R):
    """Fixed, hand-placed coordinates (same in both panels) so waves are comparable.
    Tasks are grouped by the clusters found in BOTH waves; Brainstorming, which changes
    cluster, sits between the two clusters it alternates between."""
    return {
        "Calculating": (-1.0, 0.85), "Coding assistance": (-1.2, 0.35),
        "Study assistance": (-0.55, 0.55), "Personal assistance": (-0.1, 0.95),
        "Research assistance": (0.0, 0.2), "Academic writing": (-0.45, -0.3),
        "Summarizing": (0.45, -0.05), "Translating": (1.05, 0.3),
        "Brainstorming": (0.95, -0.55),
        "Proofreading": (0.3, -0.85), "Professional writing": (-0.3, -1.0),
        "Creative writing": (0.85, -1.15),
    }


def fig_networks(R, pos):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6.6))
    emax = max(d["weight"] for r in R.values() for *_, d in r["G"].edges(data=True))
    for ax, (w, r) in zip(axes, R.items()):
        G = r["G"]
        for u, v, d in G.edges(data=True):
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color="#8a8a8a",
                    lw=0.6 + 6 * d["weight"] / emax, alpha=0.75, zorder=1, solid_capstyle="round")
        for k, it in enumerate(ITEMS):
            nd = LABELS[it]
            size = 250 + 1800 * r["use"][k] ** 2
            ax.scatter(*pos[nd], s=size, color=COMM_COLOR[r["names"][nd]],
                       edgecolor="white", linewidth=2, zorder=3)
            ax.annotate(f"{nd}  {100 * r['use'][k]:.0f}%", pos[nd], xytext=(0, -(size ** 0.5) / 2 - 3),
                        textcoords="offset points", ha="center", va="top", fontsize=8.5, color=INK, zorder=4,
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
        ax.set_title(f"{WLABEL[w]}  ·  n = {r['n']:,}  ·  {G.number_of_edges()} backbone edges  ·  Q = {r['Q']:.2f}",
                     color=C_W1 if w == "W1" else C_W2, fontsize=11)
        ax.set_xlim(-1.5, 1.4); ax.set_ylim(-1.4, 1.15); ax.axis("off")
    handles = [Line2D([], [], marker="o", ls="", ms=11, color=c, label=n) for n, c in COMM_COLOR.items() if n != "Other"]
    handles += [Line2D([], [], color="#8a8a8a", lw=4, label="Edge width = excess co-use over null")]
    fig.legend(handles=handles, loc="lower center", ncol=4, fontsize=9.5, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle("Task co-use backbone: three clusters in both waves; Brainstorming bridges writing and research",
                 x=0.02, ha="left", weight="bold", fontsize=13)
    fig.text(0.02, 0.92, "Edges shown only where students co-use two tasks more than expected by chance (z > 3.29). "
             "Node size and % = share of users (≥ 'Sometimes'). Colour = Louvain community. Same layout in both panels.",
             fontsize=8.5, color=INK2)
    fig.tight_layout(rect=(0, 0.04, 1, 0.92))
    save(fig, "F08_networks"); plt.close(fig)


def fig_zheat(R):
    # order tasks by community of wave 2, then by use rate
    r2 = R["W2"]
    cname = list(COMM_COLOR)
    order = sorted(range(12), key=lambda k: (cname.index(r2["names"][LABELS[ITEMS[k]]]), -r2["use"][k]))
    labs = [LABELS[ITEMS[k]] for k in order]
    cmap = LinearSegmentedColormap.from_list("div", ["#c43c3d", "#f08a8a", "#efefef", "#84b9f3", "#1b64be"])
    vmax = max(np.abs(r["Z"]).max() for r in R.values())
    norm = TwoSlopeNorm(0, -vmax, vmax)
    fig, axes = plt.subplots(1, 2, figsize=(13, 6.3))
    for ax, (w, r) in zip(axes, R.items()):
        Z = r["Z"][np.ix_(order, order)].copy()
        np.fill_diagonal(Z, np.nan)
        im = ax.imshow(Z, cmap=cmap, norm=norm)
        for a in range(12):
            for b in range(12):
                if a != b:
                    ax.text(b, a, f"{Z[a, b]:.0f}", ha="center", va="center", fontsize=6.8,
                            color="white" if abs(Z[a, b]) > vmax * 0.6 else INK)
        ax.set_xticks(range(12), labs, rotation=50, ha="right", fontsize=8.5)
        ax.set_yticks(range(12), labs if w == "W1" else [], fontsize=8.5)
        for t, nm in zip(ax.get_yticklabels(), labs):
            t.set_color(COMM_COLOR[r2["names"][nm]])
        ax.set_title(WLABEL[w], color=C_W1 if w == "W1" else C_W2)
        for s in ax.spines.values():
            s.set_visible(False)
    cb = fig.colorbar(im, ax=axes, shrink=0.75, pad=0.02)
    cb.set_label("z = (observed Jaccard − null mean) / null SD")
    fig.suptitle("Edge z-scores vs the null model: blocks along the diagonal = clusters "
                 "(blue = co-used more than chance, red = less)", x=0.02, ha="left", weight="bold", fontsize=12.5)
    save(fig, "F09_zscore_heatmap"); plt.close(fig)


def fig_strength(R):
    r1, r2 = R["W1"], R["W2"]
    order = np.argsort(r2["strength"])
    y = np.arange(12)
    fig, ax = plt.subplots(figsize=(8.5, 5.6))
    for w, r, col, off in [("W1", r1, C_W1, -0.15), ("W2", r2, C_W2, 0.15)]:
        S = r["boot"]["S"][:, order]
        lo, hi = np.percentile(S, 2.5, 0), np.percentile(S, 97.5, 0)
        ax.hlines(y + off, lo, hi, color=col, lw=2.2)
        ax.plot(r["strength"][order], y + off, "o", color=col, ms=7.5, mec="white", mew=1.3, label=WLABEL[w])
    ax.set_yticks(y, [LABELS[ITEMS[k]] for k in order])
    ax.set_xlabel("Node strength  s = Σ Jaccard with the other 11 tasks")
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.legend(loc="lower right")
    ax.set_title("Centrality: the network got denser; academic tasks stay at the core")
    fig.text(0.01, -0.03, f"Lines = 95% bootstrap CI ({N_BOOT} resamples of students). Strength rises with how often a task "
             "is used, so read it together with the usage rates.", fontsize=8, color=INK2)
    save(fig, "F10_strength"); plt.close(fig)


def main():
    rng = np.random.default_rng(SEED)
    R = {}
    for w in ("W1", "W2"):
        df = pd.read_csv(PROC / f"analytic_{w}.csv.gz")
        r = nl.run(df, PRIMARY_THRESHOLD, N_PERM, SEED)
        r["boot"] = bootstrap(df, r, rng)
        R[w] = r
        print(w, "Q=%.3f" % r["Q"], [sorted(c) for c in r["comms"]])
    tables(R)
    with open(PROC / "results.pkl", "wb") as f:
        pickle.dump({w: {k: v for k, v in r.items() if k != "G"} | {"edges": list(r["G"].edges(data=True))}
                     for w, r in R.items()}, f)
    pos = shared_layout(R)
    fig_networks(R, pos); fig_zheat(R); fig_strength(R)
    return R


if __name__ == "__main__":
    main()
