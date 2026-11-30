---
kind: build
steps: s19_our_exp_1, s19_our_exp_2, s19_our_exp_3
caption: Our own numerical simulation (n=36): validating Theorem 1 across topologies and measuring Dynamic Erdős-Rényi smoothing.
---

# Our Empirical Investigation: Validating Theorem 1

> Re-implementing Muffliato from scratch confirms the spectral gap hierarchy and the static-vs-dynamic neighbor gap.

## Notes

To go beyond summarizing the paper, we built our own numerical simulator (n=36) evaluating exact Theorem 1 pairwise leakage across Ring, 2D Torus, and 4-Regular Expander topologies. Click 1: Distant-node leakage confirms the spectral gap ordering predicted by Corollary 1. Click 2: Comparing direct neighbors vs. distant nodes on a static expander exposes the massive direct-neighbor spike. Click 3: Overlaying Dynamic Erdős-Rényi resampling immediately crushes and smooths that vulnerability: bridging directly to our group's unifying question against Act I's RREF reconstruction attack!
