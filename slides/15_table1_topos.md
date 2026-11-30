---
kind: build
steps: s15_table1_topos_1, s15_table1_topos_2
caption: Table 1 summary (Muffliato, NeurIPS 2022) and the Privacy × Utility × Scalability sweet spot.
---

# Table 1 & The Privacy-Utility-Scalability Sweet Spot

> Putting all topologies side by side: graphs with large √λ_W / d match Central DP at O(log n) degree.

## Notes

Click 1: Here is the complete Table 1 from Muffliato summarizing every topology we just inspected. Notice a subtle mathematical gem: for Algo 2 on C-Torus, n^{2-2/C} collapses to n^0 at C=1 because unaccelerated random gossip is too slow on a Ring, so the Ring column falls back to the physical LDP safety floor 1/n (full analysis in Annex A3). Click 2: Plotting degree d against amplification exponent beta reveals the sweet spot: Expanders (Exponential Graphs and Hypercubes) achieve Central Curator utility (1/n^2) with only logarithmic communication per node!
