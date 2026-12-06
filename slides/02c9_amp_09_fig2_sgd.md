---
kind: build
steps: s02c9_1, s02c9_2, s02c9_3
caption: Figure 2 of Cyffers & Bellet (2022): mean and std over 20 runs. Centralized DP-SGD needs a trusted curator.
---

# Results II: private SGD, almost nothing lost

> Same privacy budget for the three methods, noise calibrated for each.

## Notes

Click 0: logistic regression on UCI Housing split across 2000 users with 8 points each, 20000 token steps. Each method gets the same budget (epsilon = 10 or 1, delta = 1e-6) and calibrates its own noise. Click 1: Network DP-SGD stays close to Centralized DP-SGD, which needs a trusted curator. At epsilon = 1, Local DP-SGD diverges and its accuracy stays near 0.5, while Network DP-SGD reaches about 0.8 against 0.85. Click 2: SGD is a separate theorem because the token is the model and each gradient depends on it, so the walk is no longer a sum. The proof uses amplification by iteration: every later noisy gradient step blurs u's contribution. Gain O(ln n / sqrt(n)), nearly the curator's utility. Hand over to Muffliato.
