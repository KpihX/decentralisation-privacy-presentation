---
kind: build
steps: s02c2_1, s02c2_2, s02c2_3
caption: Decentralized computation model of Cyffers & Bellet (2022), Section 2, Eq. 4.
---

# The model: one token walks through the users

> Everything else in this part follows from this mechanism.

## Notes

Click 0: n users, each with a private dataset D_u. Click 1: they communicate by passing a single token tau along the edges of the graph; only the current holder sees its value. Click 2: when user u receives the token for the k-th time, it adds a contribution x_u^k = g^k(tau; D_u), which depends on its data, on the current token and on k. This contribution is randomized on purpose, so that the next users learn little. For a sum, x is the user's value plus noise; for SGD, x is a noisy gradient step and tau is the model.
