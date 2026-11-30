---
kind: build
steps: s18_paper_exps_1, s18_paper_exps_2, s18_paper_exps_3
caption: Section 5 Experiments: (a) Synthetic n=2048, (b) Facebook Ego communities, (c) UCI Housing Logistic Regression.
---

# Paper Experiments: Theory Holds in Practice (Section 5)

> 10⁵× gain on synthetic graphs, community barriers on Facebook, and Central DP accuracy on UCI Housing.

## Notes

Click 1: On n=2048 synthetic graphs (Exponential, Erdős-Rényi, Random Geometric, Grid), pairwise privacy loss drops exponentially with shortest path length: up to 5 orders of magnitude below LDP. Click 2: On real-world Facebook Ego social graphs, leakage stays confined inside a user's immediate friend cluster and collapses toward zero for distant communities. Click 3: On UCI Housing logistic regression (n=2000, 4000) with time-varying Erdős-Rényi graphs, Muffliato-GD matches the test accuracy of a trusted Central DP server while LDP diverges!
