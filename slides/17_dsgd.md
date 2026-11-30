---
kind: build
steps: s17_dsgd_1, s17_dsgd_2, s17_dsgd_3
caption: Algorithm 3 (Muffliato-SGD / GD) & Theorems 5-6: alternating local SGD with K Chebyshev gossip rounds.
---

# From Averaging to Learning: Muffliato-SGD (Algorithm 3)

> Alternating 1 cheap local gradient step with K accelerated gossip rounds limits leaked gradients.

## Notes

Click 1: Now we move from averaging to decentralized empirical risk minimization under mu-strong convexity, L-smoothness, client heterogeneity zeta_v^2 (client drift from Activity A3), and SGD sampling variance rho_v^2 (from Activity A2). Click 2: Inspired by MSDA (Scaman et al.), Algorithm 3 alternates 1 local noisy SGD step with K Chebyshev-accelerated gossip rounds, dramatically reducing the number of gradients leaked. Click 3: Theorems 5 & 6 decompose excess risk into two crisp terms: the Privacy Cost scaling as 1/n^2 (matching Central DP on expanders, scaled by dimension D, sensitivity Delta_phi^2, and 1/mu), plus the privacy-independent SGD noise rho_bar^2/(nL) which vanishes for Muffliato-GD!
