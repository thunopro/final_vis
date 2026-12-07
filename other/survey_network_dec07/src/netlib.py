"""Core technique: weighted co-occurrence network with a degree-preserving null model.

Pipeline (identical for every wave / specification):
  1. binarise   X[r, i] = 1 if student r uses task i at least `threshold` (1–5 scale)
  2. co-occur   C = Xᵀ X            (C[i, j] = # students using both i and j)
  3. Jaccard    J[i, j] = C[i, j] / (n_i + n_j − C[i, j])
  4. null model shuffle X keeping every student's number of tasks AND every task's
                popularity fixed (column-pair swap randomisation) → E[J], SD[J]
  5. z-score    Z = (J − E[J]) / SD[J];  backbone edge if Z > Z_CRIT (p < .001)
  6. communities Louvain on the backbone, weight = excess Jaccard (J − E[J])
  7. centrality node strength s_i = Σ_j J[i, j] (full network) and
                affinity strength a_i = Σ_j max(J − E[J], 0) over backbone edges
"""
import numpy as np
import networkx as nx
from config import ITEMS, LABELS

Z_CRIT = 3.29          # two-sided p < .001 (≈ Bonferroni .05 / 66 edges)
SWAP_STEPS = 150       # column-pair trades per null matrix (66 pairs → >2 passes)

# community naming: a community is named after the anchor task it contains
ANCHORS = [("Proofreading", "Writing craft"),
           ("Research assistance", "Academic & research"),
           ("Calculating", "Problem-solving & study")]


def binarise(df, threshold):
    return (df[ITEMS].values >= threshold).astype(np.int32)


def jaccard(X, w=None):
    Xw = X if w is None else X * w[:, None]
    C = Xw.T @ X
    n = np.diag(C)
    J = C / (n[:, None] + n[None, :] - C)
    np.fill_diagonal(J, 0)
    return J, C


def swap_null(X, rng, steps=SWAP_STEPS):
    """Return a random matrix with the same row sums and column sums as X."""
    X = X.copy()
    m = X.shape[1]
    for _ in range(steps):
        i, j = rng.choice(m, 2, replace=False)
        rows = np.nonzero(X[:, i] != X[:, j])[0]       # students using exactly one of i, j
        k = X[rows, i].sum()                            # how many of them use i
        perm = rng.permutation(rows)
        X[rows, i] = 0; X[rows, j] = 1
        X[perm[:k], i] = 1; X[perm[:k], j] = 0
    return X


def null_model(X, n_perm, rng):
    sims = np.array([jaccard(swap_null(X, rng))[0] for _ in range(n_perm)])
    mu, sd = sims.mean(0), sims.std(0)
    np.fill_diagonal(sd, 1)
    return mu, sd


def backbone_graph(J, mu, sd):
    Z = (J - mu) / sd
    np.fill_diagonal(Z, 0)
    E = J - mu
    G = nx.Graph()
    G.add_nodes_from(LABELS[i] for i in ITEMS)
    for a in range(len(ITEMS)):
        for b in range(a + 1, len(ITEMS)):
            if Z[a, b] > Z_CRIT:
                G.add_edge(LABELS[ITEMS[a]], LABELS[ITEMS[b]], weight=E[a, b], z=Z[a, b], jac=J[a, b])
    return G, Z, E


def communities(G, seed=1):
    comms = nx.community.louvain_communities(G, weight="weight", seed=seed)
    return comms, nx.community.modularity(G, comms, weight="weight")


def name_communities(comms):
    """Map node -> community name using anchor tasks; unmatched groups -> 'Other'."""
    out = {}
    used = set()
    for c in comms:
        name = "Other"
        for anchor, nm in ANCHORS:
            if anchor in c and nm not in used:
                name = nm; used.add(nm); break
        for node in c:
            out[node] = name
    return out


def run(df, threshold, n_perm, seed):
    """Full pipeline. The null model uses its own seeded generator so that the same
    data + seed always give the same backbone (reproducible across scripts)."""
    rng = np.random.default_rng(seed)
    X = binarise(df, threshold)
    J, C = jaccard(X)
    mu, sd = null_model(X, n_perm, rng)
    G, Z, E = backbone_graph(J, mu, sd)
    comms, Q = communities(G)
    names = name_communities(comms)
    strength = J.sum(1)
    affinity = np.array([sum(d["weight"] for _, _, d in G.edges(LABELS[i], data=True)) for i in ITEMS])
    return dict(X=X, J=J, C=C, mu=mu, sd=sd, Z=Z, E=E, G=G, comms=comms, Q=Q, names=names,
                strength=strength, affinity=affinity, use=X.mean(0), n=len(X))


def membership_vector(names):
    order = [nm for _, nm in ANCHORS] + ["Other"]
    return np.array([order.index(names[LABELS[i]]) for i in ITEMS])


def name_by_reference(comms, ref_names):
    """Name each community after the reference community it overlaps most (greedy, one-to-one);
    groups left without a match are called 'Other'. Used to compare partitions fairly."""
    pairs = []
    for k, c in enumerate(comms):
        for nm in set(ref_names.values()):
            ov = sum(ref_names[n] == nm for n in c)
            pairs.append((ov, len(c), k, nm))
    out, used_c, used_n = {}, set(), set()
    for ov, _, k, nm in sorted(pairs, reverse=True):
        if ov == 0 or k in used_c or nm in used_n:
            continue
        used_c.add(k); used_n.add(nm)
        for n in comms[k]:
            out[n] = nm
    for k, c in enumerate(comms):
        if k not in used_c:
            for n in c:
                out[n] = "Other"
    return out
