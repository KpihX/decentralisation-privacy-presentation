---
kind: build
steps: s02bg_1, s02bg_2, s02bg_3
caption: Adding local DP noise to initial values protects raw data (4.8324 vs. 4.6250 consensus after 100 iterations).
---

# How to protect us from an attack?

## Notes

Click 0: Baseline without noise: after 100 iterations, consensus is 4.6250 and attackers recover exact private values (5.00, 4.00, 6.00, 9.00; 6 and 7 non-reconstructible). Click 1: With Local DP noise added to initial values (and attacker noise removed since known): attackers only reconstruct noisy values (5.45, 4.38, 6.15, 8.65), and consensus becomes 4.8324. Click 2: Exact initial values are protected by noise, at the cost of a shifted consensus mean (4.8324 vs 4.6250).
