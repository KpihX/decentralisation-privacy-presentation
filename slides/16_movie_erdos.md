---
kind: movie
movie: anim_erdos_renyi
formula: Theorem 4 (Erdős-Rényi, q = c ln(n)/n):   Prob q → LDP   |   Prob (1-q) → Central DP!
caption: Live animation: resampling G_t ~ G(n, q) via shared seed reshuffles neighbors and smooths privacy loss uniformly.
---

# One Remaining Weakness: Direct Neighbors on Static Graphs

> Even on an Expander, static neighbors get zero amplification: resampling Erdős-Rényi graphs fixes it.

## Notes

Watch this animation carefully. On a static graph (red bars), your direct neighbors spy on you at 100% of rounds: zero amplification! Muffliato's Section 3.4 solves this without any central server: at each round, nodes draw a fresh Erdős-Rényi graph G(n, q) locally using a shared pseudo-random seed with q = c*ln(n)/n. With tiny probability q two nodes are neighbors (LDP), and with probability 1-q they are distant on an expander (Central DP). Over multiple rounds (blue bars), privacy loss smooths uniformly across the entire network!
