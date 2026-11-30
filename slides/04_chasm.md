---
kind: build
steps: s04_chasm_1, s04_chasm_2, s04_chasm_3
caption: Mean squared error vs. number of users n (log-log). Click to reveal the factor-n chasm and Muffliato's goal.
---

# Why Care? The Factor-n Privacy-Utility Chasm

> Local DP pays an enormous utility price: can peer-to-peer reach Central DP without a server?

## Notes

Click 1: With a trusted central server (Central DP), the curator averages all n values first, so sensitivity is Delta/n and squared error scales as 1/n^2. Click 2: Without a server, standard Local DP forces every user to perturb their own data with sensitivity Delta, degrading error to 1/n: a factor of n worse! At n=1000, that is 1000 times more error. Click 3: This is our central question: can peer-to-peer decentralization alone close this factor-n gap without ever trusting a central server?
