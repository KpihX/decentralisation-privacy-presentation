---
kind: build
steps: s14_topos_1, s14_topos_2, s14_topos_3, s14_topos_4
caption: Comparing the paper's four graph families: geometry, degree d, spectral gap λ_W, and Algo 1 / Algo 2 utility.
---

# Which Graphs Perform Best? Comparing Topologies

> Performance depends on degree d and spectral gap λ_W: click through each graph family and its properties.

## Notes

Now that we have both Algorithm 1 (Synchronous + Chebyshev) and Algorithm 2 (Randomized), a natural question arises: on which graph topologies do they actually perform best, and why? Click 1: Ring (1-Torus, C=1): degree d=2, tiny spectral gap lambda_W = Theta(1/n^2), so mixing is too slow and both algorithms stay stuck at the 1/n Local DP floor. Click 2: 2D Torus (C=2, donut surface): periodic grid in 2D gives degree d=4 and spectral gap Theta(1/n), improving Algo 1 to 1/n^{1.5} (interpolating toward Central DP). Click 3: Complete Graph (Clique): instant mixing (lambda_W = 1), so Algo 2 reaches 1/n^2, but degree d = n-1 penalizes Algo 1 and breaks scalability. Click 4: Expanders (such as Exponential Graphs with edges i +/- 2^k and Hypercubes): low degree d = O(log n) yet huge spectral gap, allowing BOTH Algo 1 and Algo 2 to match Central DP (1/n^2)!
