---
kind: build
steps: s08_theorem1_1, s08_theorem1_2, s08_theorem1_3
caption: Theorem 1 (Eq. 6) and Mean Privacy Loss (Eq. 7): signal from u at relay w vs. total noise variance piled up at w.
---

# Theorem 1: Signal-to-Noise Ratio Across the Graph

> Every message received from relay w carries u's signal drowned in the total noise variance accumulated at w.

## Notes

Click 1: Here is Theorem 1 (Equation 6) for arbitrary time-varying gossip matrices W_{0:t}. Click 2: Look inside one term of the sum for a fixed relay w and round t: column w of W_{0:t} tells us how much of every node's initial value has reached w. The blue bar is u's signal, while the amber bars are the noise variances of all nodes piled up at w. The ratio is simply signal over total noise. Click 3: Averaging over all u != v yields Equation 7: mean privacy loss eps_bar_v = alpha*Delta^2*T_v / (2*n*sigma^2): a factor n/T_v improvement over LDP as long as v communicates o(n) times!
