---
kind: build
steps: s10_exp_real_1, s10_exp_real_2
caption: Experiments 2 & 3 (Fig. 1b & 1c) + Muffliato-SGD (Algo 3): SNAP Facebook Ego (figb.py) and UCI Housing (gd.py, live reproduction).
---

# Experiments II & Muffliato-SGD: Real Graphs & Our Investigation

> Community-level privacy on Facebook Ego and Central-DP accuracy on UCI Housing (reproduced from code).

## Notes

Click 1: Running figb.py on the real SNAP Facebook Ego graph (744 users) reproduces Figure 1(b): high privacy loss (red) remains confined to the source's immediate friend cluster, while distant communities (blue) enjoy near-zero leakage. Click 2: Extending averaging to optimization, Muffliato-SGD (Algorithm 3, Theorems 5-6) alternates 1 local noisy SGD step with K Chebyshev gossip rounds, yielding a 1/n^2 privacy cost plus 1/n SGD noise (proof in Annex A4). By shimming deprecated scikit-learn internals in the authors' gd.py/private.py, we reproduced Figure 1(c) on UCI Housing live: pairwise loss concentrates tightly around 0.16-0.30 (far below LDP=1.0) while matching Central-DP test accuracy!
