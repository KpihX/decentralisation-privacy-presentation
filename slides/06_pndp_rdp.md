---
kind: build
steps: s06_pndp_rdp_1, s06_pndp_rdp_2, s06_pndp_rdp_3
caption: Formalizing what we just discovered: Rényi DP, Pairwise Network DP (Def. 5), and optimal α conversion to (ε, δ)-DP.
---

# Naming the Discovery: Pairwise Network Rényi DP

> Privacy leakage becomes a pairwise function ε_{u→v} depending on relative graph position.

## Notes

Now that we see the intuition, let's name it formally. Click 1: Muffliato uses Rényi DP (D_alpha), which generalizes Kullback-Leibler divergence (alpha -> 1), composes linearly, and gives an exact formula for Gaussian noise. Click 2: Definition 5 introduces Pairwise Network DP (PNDP): the Rényi divergence between observer v's views on neighboring datasets differing only at user u is bounded by f(u,v) = eps_{u->v}. Click 3: We summarize pairwise losses via node-mean eps_bar_v and global max eps_bar, and convert to standard (eps, delta)-DP by minimizing over alpha > 1 (balancing the linear RDP growth against the Markov tail penalty ln(1/delta)/(alpha-1); full proof in Annex A1).
