---
kind: video_build
movie: anim_gossip_matrix
steps: s05_vb_1, s05_vb_2, s05_vb_3
left_note: "**Expander intuition:** Sparse (small d) with no bottlenecks -> mixes as fast as a Clique."
caption: Live diffusion (Ring vs. Expander) paired with Theorem 1 (Eq. 6) and Mean Loss (Eq. 7).
---

# Live Gossip Diffusion & Theorem 1: Spectral SNR

> Watch W^{t} dissolve u's secret in real time: every relay carries signal buried in everyone's noise.

## Notes

Watch the live animation on the left: on a 10-node Ring (top), the secret stays trapped near node 0 and W^t remains diagonal; on a 4-regular Expander (bottom), both values and W^t flatten almost instantly to 1/n = 0.10. Click 1: Muffliato starts from x^0 = x + eta and iterates x^{t+1} = W x^t. Click 2: Theorem 1 (Eq. 6) captures each relay message as a Signal-to-Noise Ratio: u's squared weight divided by the total accumulated noise variance at relay w. Click 3: Averaging over all u != v yields Eq. 7: mean privacy loss eps_bar_v = alpha*Delta^2*T_v / (2*n*sigma^2), giving a factor n/T_v amplification over LDP!
