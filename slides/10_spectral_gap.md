---
kind: build
steps: s10_spectral_gap_1, s10_spectral_gap_2, s10_spectral_gap_3
caption: Corollary 1 links privacy to random walks; spectral gap λ_W = 1 - |λ₂| and relaxation time t_rel = 1/λ_W govern mixing speed.
---

# From Matrix to Geometry: Spectral Gap & Relaxation Time

> Privacy leakage becomes a geometric quantity governed by random walks and the spectral gap λ_W.

## Notes

Click 1: For a fixed graph, Corollary 1 bounds pairwise leakage directly by the squared transition probabilities of a random walk from u to v. Click 2: Decomposing W^t spectrally separates the consensus mode (lambda_1 = 1) from error modes decaying as |lambda_2|^t = (1 - lambda_W)^t. Click 3: The inverse of the spectral gap, t_rel = 1/lambda_W, is the relaxation time: the characteristic time constant tau for the random walk to forget its starting node. On a Ring, t_rel = O(n^2); on an Expander, t_rel = O(1)!
