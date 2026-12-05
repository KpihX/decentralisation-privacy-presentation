---
kind: build
steps: s02be_1, s02be_2, s02be_3
caption: D-GD gradient reconstruction via GLS + black-box gradient inversion (El Mrini et al., 2024).
---

# Reconstructing Data in Decentralized Gradient Descent

## Notes

Click 0: D-GD alternates local gradient steps g_v^t = -eta grad L(theta_v^t, x_v) (Eq. 2-3) and gossip averaging (Eq. 4), approximated by slowly varying gradients g_v^t = g_v + N_v^t. Click 1: Modified knowledge matrix K_T and attacker-removed observations Y_hat_T yield the noisy linear system K_T g + eps_T = Y_hat_T. Click 2: GLS recovers g_hat, and black-box gradient inversion reconstructs private training data from g_hat even many hops away.
