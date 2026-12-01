---
kind: build
steps: s07_cheb_1, s07_cheb_2, s07_cheb_3
caption: Spectral gap λ_W = 1 - |λ₂|, Order-2 Chebyshev acceleration (Algo 1), and 24-node Ring convergence speedup.
---

# Spectral Gap λ_W & Order-2 Chebyshev Acceleration

> Mixing speed is governed by λ_W = 1 - |λ₂|: 1-step momentum cuts stopping time from 1/λ_W to 1/√λ_W.

## Notes

Click 1: Corollary 1 links pairwise leakage to random walks, whose mixing error decays as (1 - lambda_W)^t with relaxation time t_rel = 1/lambda_W (O(n^2) on a Ring vs O(1) on an Expander). Click 2: To stop sooner and leak fewer messages, Algorithm 1 adds 1-step Chebyshev momentum x^{t+1} = gamma*W*x^t + (1-gamma)*x^{t-1} with critical damping gamma(lambda_W) in (1,2). Because Chebyshev is deterministic post-processing of standard gossip, Theorem 1's privacy still holds (derivation in Annex A2). Click 3: On a 24-node Ring, Theorem 2 cuts stopping time to T^stop = O_tilde(1/sqrt(lambda_W)), turning quadratic O(n^2) mixing into linear O(n) with zero extra communication per step.
