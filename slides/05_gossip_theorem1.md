---
kind: build
steps: s05_thm1_1, s05_thm1_2, s05_thm1_3
caption: Matrix diffusion W^t, Theorem 1 (Eq. 6) signal-to-noise ratio at relay w, and Mean Privacy Loss (Eq. 7).
---

# Gossip Diffusion & Theorem 1: Spectral Signal-to-Noise

> Every relay message carries u's diluted signal buried inside the accumulated noise of all nodes.

## Notes

Click 1: Muffliato initializes x^0 = x + eta with local Gaussian noise and iterates x^{t+1} = W x^t. On a 6-node path, matrix W^t flattens from the identity at t=0 toward uniform 1/n at t=18, diluting u's secret while piling up noise from every relay. Click 2: Theorem 1 (Eq. 6) gives the exact pairwise privacy loss as a sum of signal-to-noise ratios: u's squared weight (blue) divided by the total accumulated noise variance at relay w (amber). Click 3: Averaging over all u != v yields Eq. 7: mean privacy loss eps_bar_v = alpha*Delta^2*T_v / (2*n*sigma^2), giving a factor n/T_v amplification over Local DP whenever T_v = o(n)!
