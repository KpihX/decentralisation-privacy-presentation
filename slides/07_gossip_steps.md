---
kind: build
steps: s07_gossip_steps_1, s07_gossip_steps_2, s07_gossip_steps_3, s07_gossip_steps_4
caption: Inside the black box: watching node values and matrix product W^t evolve step-by-step on a 6-node path.
---

# Inside the Black Box: How Gossip Dilutes a Secret

> Click step-by-step to watch node values and matrix W^t update from t=0 to consensus.

## Notes

Let's open the black box and watch Muffliato run: x^0 = x + eta, then x^{t+1} = W x^t = W^{t+1}(x + eta). Click 1 (t=0): Source u holds 1.00 of its own signal plus local Gaussian noise; W^0 = I. Click 2 (t=1): Direct neighbor updates to 0.25, matrix W^1 spreads one hop, while distant observer v still sees STRICTLY ZERO! Click 3 (t=3): Signal diffuses across relays while noise from every intermediate node accumulates. Click 4 (t=18): Matrix W^t flattens toward (1/n)11^T: u's signal is uniformly diluted to 1/n, buried inside everyone else's noise!
