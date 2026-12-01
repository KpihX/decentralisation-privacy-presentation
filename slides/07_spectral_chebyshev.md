---
kind: video_build
movie: anim_torus_3d
steps: s07_vb_1, s07_vb_2, s07_vb_3
caption: 3D C-Torus geometry (C = 1, 2, 3) & Table 1: Expanders match Central DP (1/n^{2}) at O(log n) degree.
---

# Which Graphs Win? C-Tori, Table 1 & Expanders

> Geometry interpolates from Local DP (Ring) to Central DP: Expanders hit 1/n^{2} at logarithmic degree.

## Notes

Now which graph topologies actually perform best? On the left, watch the 3D manifold geometry of the C-Torus family: C=1 (Ring, d=2), C=2 (2-Torus Donut, d=4), and C=3 (3-Torus, d=6). Click 1: Increasing dimension C steadily improves spectral gap and shrinks error as 1/n^{2-1/C}. Click 2: Table 1 compares Algorithm 1 (Sync + Chebyshev) and Algorithm 2 (Randomized, details in Annex A2) across Ring, C-Torus, Complete Clique, and Expanders. Click 3: Expanders (such as Exponential Graphs and Hypercubes) hit the sweet spot: Central DP utility (1/n^2) at only O(log n) degree per node (full scatter plot in Annex A3).
