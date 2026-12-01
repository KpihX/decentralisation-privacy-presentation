---
kind: video_build
movie: anim_torus_3d
steps: s07_vb_1, s07_vb_2, s07_vb_3
caption: All 4 topologies in motion (Ring, 2-Torus, Clique & Expanders Q_{3} / Exp. Graph): Expanders match Central DP (1/n^{2}).
---

# Which Graphs Win? Topologies, Table 1 & Expanders

> Ring, 2-Torus, Clique vs. Expanders (3D Cube Q_{3} & Exponential Graph): hitting 1/n^{2} at O(log n) degree.

## Notes

Now which graph topologies actually perform best? On the left, watch all four topology families in motion: top row shows Ring (C=1, d=2, stuck at 1/n LDP floor), 2-Torus Donut (C=2, d=4, interpolating to 1/n^{1.5}), and Complete Clique (d=n-1, lambda_W=1, unscalable). Bottom box highlights the Expander sweet spot with two concrete examples in motion: the 3D Hypercube (Cube Q_3) and the Exponential Graph (i +/- 2^k). Click 1: Comparing degree d and spectral gap lambda_W across the four families. Click 2: Table 1 compares Algorithm 1 (Sync + Chebyshev) and Algorithm 2 (Randomized, details in Annex A2). Click 3: Expanders achieve Central DP utility (1/n^2) at only O(log n) degree per node (full scatter plot in Annex A3).
