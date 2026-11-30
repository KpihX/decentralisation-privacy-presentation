---
kind: movie
movie: anim_gossip_matrix
formula: x^{t+1} = W x^t = W^{t+1}(x + η)   |   Ring (d=2, slow)  vs.  Expander (d=4, fast)
caption: Perpetual animation: watch the ink-drop signal and matrix W^t flatten exponentially faster on an Expander than on a Ring.
---

# Live Diffusion: Ring vs. Expander in Motion

> Like a drop of ink in water: a well-connected graph dissolves the secret almost instantly.

## Notes

Watch this live comparison between a 10-node Ring (top) and a 4-regular Expander (bottom). On the Ring, the signal stays trapped near node 0 and the matrix W^t remains concentrated on the diagonal for many iterations. On the Expander, both the node values and the entire matrix W^t rapidly flatten to 1/n = 0.10. That visual difference is the entire geometric secret of privacy amplification.
