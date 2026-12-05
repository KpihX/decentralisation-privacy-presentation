---
kind: build
steps: s02bc_1, s02bc_2, s02bc_3
caption: Turning gossip iterations into K_{T} X = Y_{T} and solving via RREF (El Mrini et al., 2024).
---

# Reconstructing Data in the Gossip Experiment

## Notes

Click 0: Gossip recurrence theta^{t+1} = W theta^t yields theta^t = W^t X, linear in private inputs X. Click 1: Attackers stack own inputs and neighbor messages into K_T X = Y_T; note K_T depends only on W. Click 2: Gauss-Jordan RREF (K_T = L^{-1} U) isolates leaked nodes as unit rows and leaves protected nodes coupled.
