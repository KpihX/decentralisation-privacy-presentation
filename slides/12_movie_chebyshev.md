---
kind: movie
movie: anim_chebyshev_race
formula: x^{t+1} = γ W x^t + (1 - γ) x^{t-1}   |   Rate:  e^{-tλ_W}  →  2 e^{-t√(2λ_W)}
caption: Live race on a 24-node Ring: Chebyshev reaches consensus in a fraction of the iterations of standard gossip.
---

# Chebyshev Acceleration Race on a Ring (n = 24)

> Momentum turns quadratic O(n²) diffusion into linear O(n) mixing with zero extra communication per step.

## Notes

Here is the live race on a 24-node Ring. On the left, watch the teal Chebyshev bars flatten to the target mean 1/n while the red standard gossip bars are still stuck in a big hump around node 0. On the right, the log-scale error curve shows the dramatic square-root speedup: the network equivalent of Nesterov acceleration.
