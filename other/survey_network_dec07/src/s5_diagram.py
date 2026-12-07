"""Technique diagram (F7): how the co-occurrence network is built, on a 5-student TOY example.
The toy numbers are illustrative only and are labelled as such in the figure."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
from config import save, INK, INK2, C_COMM, DIV_LIKERT

TASKS = ["Write", "Proof", "Calc", "Code"]
LIK = np.array([[5, 4, 1, 2],
                [4, 2, 2, 1],
                [1, 2, 5, 4],
                [2, 1, 4, 2],
                [4, 3, 4, 3]])
B = (LIK >= 3).astype(int)


def grid(ax, x0, y0, M, cell, colors, fmt=str, head=True, rows=True):
    n, m = M.shape
    if head:
        for j, t in enumerate(TASKS):
            ax.text(x0 + (j + .5) * cell, y0 + .25 * cell, t, ha="center", va="bottom", fontsize=7.5, color=INK2)
    for i in range(n):
        if rows:
            ax.text(x0 - .15 * cell, y0 - (i + .5) * cell, f"S{i + 1}", ha="right", va="center", fontsize=7.5, color=INK2)
        for j in range(m):
            ax.add_patch(plt.Rectangle((x0 + j * cell + .03, y0 - (i + 1) * cell + .03), cell - .06, cell - .06,
                                       color=colors(M[i, j]), lw=0))
            ax.text(x0 + (j + .5) * cell, y0 - (i + .5) * cell, fmt(M[i, j]), ha="center", va="center", fontsize=8.5)


def panel(ax, x, w, num, title, sub):
    ax.add_patch(FancyBboxPatch((x, 0.2), w, 9.3, boxstyle="round,pad=0.02,rounding_size=0.3",
                                fc="#fafafa", ec="#d0d0d0", lw=1))
    ax.text(x + .25, 9.05, f"{num}", fontsize=15, weight="bold", color=C_COMM[0], va="center")
    ax.text(x + .85, 9.05, title, fontsize=10.5, weight="bold", va="center")
    ax.text(x + w / 2, 0.55, sub, fontsize=8, color=INK2, ha="center", va="bottom", wrap=True)


def arrow(ax, x0, x1, y=5):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=INK2))


def main():
    fig = plt.figure(figsize=(17, 5.4))
    ax = fig.add_axes([0, 0, 1, 0.92])
    ax.set_xlim(0, 34); ax.set_ylim(0, 10); ax.set_aspect("equal"); ax.axis("off")
    W = 6.2; xs = [0.1 + k * (W + 0.65) for k in range(5)]

    # 1 survey answers
    panel(ax, xs[0], W, "1", "Survey answers (Q18)", "1 = Never … 5 = Always\n12 tasks × ~35k students in the real data")
    grid(ax, xs[0] + 1.0, 7.6, LIK, 1.1, lambda v: DIV_LIKERT[v - 1] + "88")
    # 2 binarise
    panel(ax, xs[1], W, "2", "Binarise (≥ Sometimes)", "1 = student uses the task\n(stricter ≥4 tested as robustness)")
    grid(ax, xs[1] + 1.0, 7.6, B, 1.1, lambda v: "#9dc8f7" if v else "#f1f1f1")
    for j, s in enumerate(B.sum(0)):
        ax.text(xs[1] + 1.0 + (j + .5) * 1.1, 7.6 - 5 * 1.1 - .35, f"n={s}", ha="center", fontsize=7.5, color=INK2)
    # 3 jaccard
    panel(ax, xs[2], W, "3", "Co-use → Jaccard", "Jaccard = share of students using\neither task who use both (0–1)")
    c = xs[2] + W / 2
    ax.text(c, 7.6, "Write & Proof", ha="center", fontsize=9, weight="bold")
    ax.add_patch(Circle((c - .55, 5.9), 1.15, fc=C_COMM[0], alpha=.25, ec=C_COMM[0]))
    ax.add_patch(Circle((c + .55, 5.9), 1.15, fc=C_COMM[1], alpha=.25, ec=C_COMM[1]))
    ax.text(c - 1.15, 5.9, "S2", ha="center", va="center", fontsize=8)
    ax.text(c, 5.9, "S1\nS5", ha="center", va="center", fontsize=8, weight="bold")
    ax.text(c - .55, 4.45, "Write", ha="center", fontsize=7.5, color=C_COMM[0])
    ax.text(c + .75, 4.45, "Proof", ha="center", fontsize=7.5, color=C_COMM[1])
    ax.text(c, 3.35, r"$J=\frac{|both|}{|either|}=\frac{2}{3}=0.67$", ha="center", fontsize=12)
    ax.text(c, 2.2, "Write & Calc:  J = 1/5 = 0.20", ha="center", fontsize=8.5, color=INK2)
    # 4 null model
    panel(ax, xs[3], W, "4", "Compare with chance", "Shuffle answers 1000× keeping each\nstudent's #tasks and each task's #users")
    rng = np.random.default_rng(3)
    Bs = B.copy()
    for _ in range(30):
        i, j = rng.choice(4, 2, replace=False)
        rows = np.nonzero(Bs[:, i] != Bs[:, j])[0]
        k = Bs[rows, i].sum(); p = rng.permutation(rows)
        Bs[rows, i] = 0; Bs[rows, j] = 1; Bs[p[:k], i] = 1; Bs[p[:k], j] = 0
    grid(ax, xs[3] + 0.9, 7.6, Bs, 0.8, lambda v: "#d9d9d9" if v else "#f6f6f6", rows=False)
    for i, s in enumerate(Bs.sum(1)):
        ax.text(xs[3] + 0.9 + 4 * .8 + .15, 7.6 - (i + .5) * .8, f"Σ{s}", fontsize=7, va="center", color=INK2)
    ax.text(xs[3] + 0.9 + 4 * .8 + .15, 7.6 + .2, "same\ntotals", fontsize=6.5, va="bottom", color=INK2)
    ax.text(xs[3] + W / 2, 2.85, r"$z=\frac{J_{obs}-\overline{J}_{null}}{SD_{null}}$", ha="center", fontsize=12)
    ax.text(xs[3] + W / 2, 1.85, "keep edge only if z > 3.29 (p < .001)", ha="center", fontsize=8.5, weight="bold")
    # 5 backbone + communities
    panel(ax, xs[4], W, "5", "Backbone network", "Louvain groups tasks that are co-used\nmore than chance; strength = Σ J")
    P = {"Write": (xs[4] + 1.6, 6.6), "Proof": (xs[4] + 1.6, 3.6), "Calc": (xs[4] + 4.6, 6.6), "Code": (xs[4] + 4.6, 3.6)}
    for a, b, lw in [("Write", "Proof", 5), ("Calc", "Code", 5)]:
        ax.plot(*zip(P[a], P[b]), color="#8a8a8a", lw=lw, zorder=1)
    ax.plot(*zip(P["Write"], P["Calc"]), color="#cccccc", lw=1, ls=":", zorder=1)
    ax.text((P["Write"][0] + P["Calc"][0]) / 2, 7.55, "z < 3.29 → dropped", fontsize=7, ha="center", color=INK2)
    for nm, (x, y) in P.items():
        col = C_COMM[0] if nm in ("Write", "Proof") else C_COMM[2]
        ax.add_patch(Circle((x, y), .62, fc=col, ec="white", lw=2, zorder=2))
        ax.text(x, y, nm, ha="center", va="center", fontsize=8, color="white", weight="bold", zorder=3)
    ax.text(xs[4] + 1.6, 2.35, "community A", ha="center", fontsize=8, color=C_COMM[0])
    ax.text(xs[4] + 4.6, 2.35, "community B", ha="center", fontsize=8, color=C_COMM[2])
    for k in range(4):
        arrow(ax, xs[k] + W + .05, xs[k + 1] - .05)
    fig.suptitle("The technique in five steps — weighted co-occurrence network with a null-model backbone "
                 "(toy example: 5 students × 4 tasks, illustrative numbers)",
                 x=0.01, ha="left", weight="bold", fontsize=12.5)
    save(fig, "F07_technique_diagram"); plt.close(fig)


def architecture():
    """Pipeline architecture with the real inputs/outputs (W9 p36–41: left→right,
    colour by role, shapes on arrows, dashed = checks only, legend)."""
    import json
    from config import TAB
    fl = json.loads((TAB / "sample_flow.json").read_text())
    ROLE = {"data": ("#eef1f5", "#8a96a8"), "method": ("#e3effd", "#257de0"),
            "output": ("#fdeadf", "#f47230"), "check": ("#e0f6f0", "#00a888")}
    fig = plt.figure(figsize=(16, 6.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 32); ax.set_ylim(1.0, 13.0); ax.axis("off")

    def box(x, y, w, h, role, title, body, dashed=False):
        fc, ec = ROLE[role]
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.25", fc=fc, ec=ec,
                                    lw=1.8, ls="--" if dashed else "-"))
        ax.text(x + w / 2, y + h - 0.45, title, ha="center", va="top", fontsize=10.5, weight="bold", color=INK)
        ax.text(x + w / 2, y + h - 1.25, body, ha="center", va="top", fontsize=8.6, color=INK, linespacing=1.35)

    def arr(x0, y0, x1, y1, label="", dashed=False, col=INK2):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", lw=1.5, color=col, ls="--" if dashed else "-"))
        if label:
            ax.text((x0 + x1) / 2, (y0 + y1) / 2 - 0.3, label, ha="center", va="top", fontsize=7.6, color=INK2,
                    rotation=90 if len(label) > 5 else 0)

    y, h = 6.9, 3.9
    box(0.2, y, 4.4, h, "data", "Survey data", f"Q18a–l, 1–5 scale\nW1 n = {fl['W1']['analytic']:,}\nW2 n = {fl['W2']['analytic']:,}\n(after profiling\n& cleaning)")
    box(5.6, y, 4.0, h, "method", "① Binarise", "X = 1 if\nanswer ≥ 3\n('Sometimes')\n\nsensitivity: ≥ 4")
    box(10.6, y, 4.0, h, "method", "② Co-use", "C = XᵀX\nJaccard\nJ = both / either\n\n66 task pairs")
    box(15.6, y, 4.4, h, "method", "③ Null model", "1,000 shuffles\nkeep: #tasks per\nstudent & #users\nper task\n→ E[J], SD[J]")
    box(21.0, y, 4.0, h, "method", "④ Test & keep", "z = (J − E[J]) / SD\nkeep if\nz > 3.29\n(p < .001)")
    box(26.0, y, 5.8, h, "output", "⑤ Outputs", "Backbone: 20 / 21 edges\nLouvain: 3 communities\n(Q = 0.44 / 0.40)\nStrength sᵢ = Σⱼ Jᵢⱼ\n→ RQ2 & RQ3")
    mid = y + h / 2
    arr(4.6, mid, 5.6, mid, "N×12")
    arr(9.6, mid, 10.6, mid, "N×12 (0/1)")
    arr(14.6, mid, 15.6, mid, "12×12")
    arr(20.0, mid, 21.0, mid, "12×12")
    arr(25.0, mid, 26.0, mid, "z > 3.29")

    vy, vh = 1.6, 3.2
    box(5.6, vy, 5.6, vh, "check", "V1 Null-model check", "Is raw Jaccard just\npopularity?\nobserved vs expected", dashed=True)
    box(12.0, vy, 5.6, vh, "check", "V2 Bootstrap (500×)", "resample students →\nCI of strength,\ncluster stability", dashed=True)
    box(18.4, vy, 6.4, vh, "check", "V3 Robustness", "≥4 threshold · ≤300/country\nno straight-liners\nSocial Sciences only", dashed=True)
    box(25.6, vy, 6.2, vh, "check", "V4 Algorithm", "Louvain with\n100 random seeds\n+ W1 vs W2 ARI", dashed=True)
    for x in (8.4, 14.8, 21.6, 28.7):
        arr(x, y - 0.05, x, vy + vh + 0.05, dashed=True, col=ROLE["check"][1])
    from matplotlib.patches import Patch
    hd = [Patch(fc=ROLE[k][0], ec=ROLE[k][1], label=l) for k, l in
          [("data", "Data (input)"), ("method", "Method step"), ("output", "Output"), ("check", "Validation (checks only)")]]
    ax.legend(handles=hd, loc="lower left", bbox_to_anchor=(0.005, 0.06), fontsize=8.5, frameon=False)
    ax.text(0.2, 12.45, "Technique architecture — input → method → output, with validation checks (real numbers from this study)",
            fontsize=13, weight="bold", va="top")
    save(fig, "F07a_architecture"); plt.close(fig)


if __name__ == "__main__":
    main()
    architecture()
