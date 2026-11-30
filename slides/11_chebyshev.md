---
kind: build
steps: s11_chebyshev_1, s11_chebyshev_2, s11_chebyshev_3
caption: Order-2 Chebyshev acceleration (Algo 1) replaces λ_W with √λ_W via critical damping γ(λ_W) ∈ (1, 2).
---

# Accelerating Mixing: Order-2 Chebyshev Gossip

> Standard gossip mixes at rate λ_W: adding 1-step momentum cuts stopping time to 1/√λ_W and reduces leakage.

## Notes

Click 1: Standard Order-1 gossip x^{t+1} = W x^t is memoryless and converges slowly at rate e^{-t*lambda_W}. Click 2: By remembering just one previous state x^{t-1} (Order-2 Chebyshev polynomial recursion with scale parameter gamma in (1,2)), we act like a critically damped shock absorber: slow graphs use gamma -> 2 for strong momentum, expanders use gamma -> 1 (exact derivation in Annex A2). Click 3: Theorem 2 proves stopping time drops to T^stop = O_tilde(1/sqrt(lambda_W)), and since Chebyshev is deterministic post-processing of non-accelerated gossip, Theorem 1's privacy still holds!
