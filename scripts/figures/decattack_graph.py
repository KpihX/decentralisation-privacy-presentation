"""Canonical 8-node network graph & exact gossip math shared across Act I (decAttack) slides.

Topology (8 nodes, 2 colluding honest-but-curious attackers):
  - Attackers A = {0, 1} (no direct edge between them, observations shared)
  - Direct neighbors N(A) = {2, 3}
  - Asymmetric branch 2 - 4 - 5: distant target node 5 (3 hops from 0, 4 from 1)
    -> Reconstructible in both Gossip Averaging (T >= 3) and D-GD!
  - Symmetric triangle 3 - 6 - 7: nodes {6, 7} are structurally twin nodes
    -> Non-reconstructible (protected) for all T: only x_6 + x_7 is observable.
"""
from __future__ import annotations

import networkx as nx
import numpy as np

N_NODES = 8
ATTACKERS = (0, 1)
NEIGHBORS = (2, 3)
FAR_NODE = 5
PROTECTED = (6, 7)

EDGES = [
    (0, 2),
    (1, 3),
    (2, 3),
    (2, 4),
    (4, 5),
    (3, 6),
    (3, 7),
    (6, 7),
]

# Clean, edge-crossing-free coordinates inside a [0, 6.2] x [0, 2.5] relative frame
LAYOUT_REL = {
    0: (0.65, 1.80),   # Attacker 0 (top-left)
    1: (0.65, 0.56),   # Attacker 1 (bottom-left)
    2: (1.98, 1.68),   # Direct neighbor of 0
    3: (1.98, 0.72),   # Direct neighbor of 1
    4: (3.55, 1.78),   # Intermediate node
    5: (5.12, 1.78),   # Distant node (3-4 hops from attackers)
    6: (3.35, 0.98),   # Protected symmetric twin 1
    7: (3.35, 0.34),   # Protected symmetric twin 2
}

# Distinct per-node colors (0 & 1 in red/coral attacker tones; 2..7 distinct)
NODE_COLORS = {
    0: "#D64550",  # Coral Red (Attacker 0)
    1: "#A82431",  # Deep Crimson (Attacker 1)
    2: "#0055B8",  # Primary Blue
    3: "#0E9384",  # Teal
    4: "#E8A33D",  # Amber
    5: "#7A5EA8",  # Violet
    6: "#2B8CBE",  # Cerulean
    7: "#5C6B73",  # Slate
}

# Concrete private values x_0..x_7 used in step-by-step demonstrations
X_TRUE = np.array([1.0, 2.0, 5.0, 4.0, 6.0, 9.0, 3.0, 7.0], dtype=float)


def build_graph() -> nx.Graph:
    G = nx.Graph()
    G.add_nodes_from(range(N_NODES))
    G.add_edges_from(EDGES)
    return G


def gossip_matrix(G: nx.Graph | None = None) -> np.ndarray:
    """Doubly stochastic lazy max-degree gossip matrix W (entries in {0, 0.2, 0.4, 0.6, 0.8})."""
    if G is None:
        G = build_graph()
    dmax = max(dict(G.degree()).values())
    W = np.zeros((N_NODES, N_NODES), dtype=float)
    for u, v in G.edges():
        w = 1.0 / (dmax + 1.0)
        W[u, v] = w
        W[v, u] = w
    for u in range(N_NODES):
        W[u, u] = 1.0 - G.degree(u) / (dmax + 1.0)
    return W


def simulate_gossip(steps: int = 3) -> list[np.ndarray]:
    """Return [theta^(0), theta^(1), ..., theta^(steps)]."""
    W = gossip_matrix()
    states = [X_TRUE.copy()]
    cur = X_TRUE.copy()
    for _ in range(steps):
        cur = W @ cur
        states.append(cur.copy())
    return states


def build_knowledge_rows(T: int) -> tuple[np.ndarray, np.ndarray]:
    """Build (K_T, Y_T) after T iterations of gossip (t = 0 .. T-1)."""
    W = gossip_matrix()
    rows = []
    ys = []
    for a in ATTACKERS:
        r = np.zeros(N_NODES, dtype=float)
        r[a] = 1.0
        rows.append(r)
        ys.append(X_TRUE[a])

    Wt = np.eye(N_NODES, dtype=float)
    for _ in range(T):
        theta_t = Wt @ X_TRUE
        for v in NEIGHBORS:
            rows.append(Wt[v, :].copy())
            ys.append(theta_t[v])
        Wt = Wt @ W
    return np.array(rows), np.array(ys)
