---
kind: build
steps: s02c8_1, s02c8_2, s02c8_3
caption: Figure 1 of Cyffers & Bellet (2022): average privacy loss over all pairs of users, 10 random walks, error bars give best and worst cases.
---

# Results I: real summation

> Network DP vs Local DP with the same local noise ε₀.

## Notes

Click 0: real summation on the complete graph with T = 100n, i.e. about 100 contributions per user. Both settings add the same local noise; we compare the resulting privacy loss. Click 1: (a) the analytical bound beats Local DP as soon as n >= 20 and the gap widens with n. The dashed curves assume exactly T/n contributions per user: a tighter control of N_v would make the bound much better. Click 2: (b) computing the loss on actual sampled walks gives much stronger privacy than the bound, about 60 times below Local DP at n = 400 for epsilon_0 = 0.1, and already significant for small n.
