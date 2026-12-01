---
kind: build
steps: s08_topo_1, s08_topo_2, s08_topo_3
caption: The 4 graph families, Table 1 & Sweet Spot (Expanders = Central DP at O(log n) degree), and Theorem 4 dynamic Erdős-Rényi fix.
---

# Which Graphs Win? Topologies, Table 1 & Dynamic Expanders

> Expanders match the trusted central curator (1/n²) at O(log n) degree, and resampling protects direct neighbors.

## Notes

Click 1: Comparing the four key graph families: Ring (d=2, stuck at 1/n LDP floor), 2D Torus (d=4, interpolates to 1/n^{1.5}), Complete Clique (lambda_W=1 but d=n-1 breaks scalability), and Expanders (Hypercube/Exponential: d=O(log n) yet lambda_W=Theta(1)). Click 2: Table 1 and the Sweet Spot plot show that Expanders achieve Central DP utility (1/n^2) with logarithmic communication per node under both Sync (Algo 1) and Randomized (Algo 2, details in Annex A2). Click 3: One remaining flaw on static graphs is that direct neighbors spy at every round. Theorem 4 fixes this without a server by resampling G_t ~ G(n, c*ln(n)/n) via a shared seed: prob q gives LDP, prob 1-q gives Central DP (live animation in Annex A3).
