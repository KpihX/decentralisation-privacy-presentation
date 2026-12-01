---
kind: video_build
movie: anim_chebyshev_race
steps: s06_vb_1, s06_vb_2, s06_vb_3
caption: Live 24-node Ring race: Chebyshev cuts stopping time from 1/λ_{W} to 1/√λ_{W}.
---

# Spectral Gap λ_{W} & Order-2 Chebyshev Acceleration

> Standard gossip decays at rate λ_{W} = 1 - |λ_{2}|: adding 1-step momentum yields a quadratic speedup.

## Notes

Watch the live race on a 24-node Ring on the left: the teal Chebyshev bars flatten rapidly while red standard gossip stays stuck. Click 1: Mixing speed is governed by the spectral gap lambda_W = 1 - |lambda_2| and relaxation time t_rel = 1/lambda_W (O(n^2) on a Ring vs O(1) on an Expander). Click 2: Algorithm 1 adds 1-step Chebyshev momentum x^{t+1} = gamma*W*x^t + (1-gamma)*x^{t-1} with critical damping gamma(lambda_W) in (1,2): deterministic post-processing, so Theorem 1's privacy still holds (Annex A2). Click 3: Theorem 2 cuts stopping time to T^stop = O_tilde(1/sqrt(lambda_W)), turning O(n^2) mixing into O(n) with zero extra communication per step.
