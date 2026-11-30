---
kind: build
steps: s13_sync_vs_rand_1, s13_sync_vs_rand_2, s13_sync_vs_rand_3
caption: Comparing Algorithm 1 (Synchronous) and Algorithm 2 (Randomized / Asynchronous): the hidden matrix under the hood.
---

# Synchronous vs. Randomized Muffliato (Algo 1 vs. Algo 2)

> No global clock needed: activating one random edge per step still implements a gossip matrix in expectation.

## Notes

Click 1: Synchronous gossip (Algo 1) requires every node to wake up simultaneously, which is fragile to stragglers. Randomized Muffliato (Algo 2) activates a single random edge {v_t, w_t} per step and averages their two values. Click 2: Even though nodes don't store a matrix, mathematically each step multiplies by an elementary matrix W^(t) whose expectation equals W with p_{u,v} = 2W_{u,v}/n. Click 3: Theorem 3 shows Algo 2 removes the degree factor d from utility, but loses the Chebyshev square root (sqrt(lambda_W) -> lambda_W) unless we add continuized Nesterov acceleration (Remark 1).
