---
kind: build
steps: s15_table1_topos_1, s15_table1_topos_2, s15_table1_topos_3
caption: Table 1 summary, Exponential Graphs & Hypercubes, and solving the Privacy × Utility × Scalability trilemma.
---

# Table 1 & The Sweet Spot: Exponential Graphs & Hypercubes

> Topologies with large √λ_W / d achieve Central DP utility at only O(log n) degree per node.

## Notes

Click 1: Here is the complete Table 1 from Muffliato. Notice a subtle mathematical gem: for Algo 2 on C-Torus, n^{2-2/C} collapses to n^0 at C=1 because unaccelerated random gossip is too slow on a Ring, so the Ring column falls back to the physical LDP safety floor 1/n (full analysis in Annex A3). Click 2: Exponential graphs (edges at powers of 2) and Hypercubes Q_D give degree d = log_2(n) and fast mixing. Click 3: They sit right in the Sweet Spot: Central Curator privacy-utility (1/n^2) with logarithmic scalability!
