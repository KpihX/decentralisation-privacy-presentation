---
kind: build
steps: s02bb_1_t0, s02bb_2_t1, s02bb_3_t2, s02bb_4_t3, s02bb_5_t4, s02bb_6_t5, s02bb_7_t6
caption: Six on-click synchronous gossip cycles: all edges highlight and every node updates via W.
---

# Setting, Gossip Matrix & Threat Model

## Notes

Click 0: Initial state t=0 with color-coded nodes (0..7) matching rows and columns of the gossip matrix W, plus bullet-point threat model hypotheses (honest-but-curious, shared knowledge for |A|>1 even without edges, known graph and W). Clicks 1 to 6: Each click advances one synchronous clock cycle (t=1 to 6), highlighting all active edges and updating every node's value via theta^{t+1} = W theta^t.
