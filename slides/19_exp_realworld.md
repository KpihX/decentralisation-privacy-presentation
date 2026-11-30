---
kind: build
steps: s19_exp_real_1, s19_exp_real_2
caption: Experiments 2 & 3 (Section 5, Fig. 1b & 1c): Facebook Ego social graph (figb.py) and UCI Housing Logistic Regression (gd.py).
---

# Experiments II: Real Social Graphs & UCI Housing

> Community-level privacy on Facebook Ego and Central-DP accuracy on UCI Housing (reproduced from code).

## Notes

Click 1: Running figb.py on the real SNAP Facebook Ego graph (744 users, multiple friend communities) reproduces Figure 1(b): high privacy loss (red) stays confined inside the source user's immediate friend cluster, while distant communities (blue) enjoy near-zero leakage. Click 2: Running gd.py on the UCI Housing dataset (n=2000 and n=4000) with time-varying Erdős-Rényi graphs reproduces Figure 1(c): pairwise privacy loss concentrates tightly around 0.16-0.30 (far below LDP = 1.0) while test accuracy matches a trusted Central DP server!
