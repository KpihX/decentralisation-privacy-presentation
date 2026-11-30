---
kind: build
steps: s08_theorem1_1, s08_theorem1_2, s08_theorem1_3
caption: Theorem 1 (Eq. 6) and Mean Privacy Loss (Eq. 7): why the double sum over matrix products yields a scalar SNR.
---

# Theorem 1: Anatomy of a Scalar Signal-to-Noise Ratio

> Every term in the double sum is a scalar ratio: signal from u at relay w divided by total noise at w.

## Notes

Click 1: Here is Theorem 1 (Equation 6) for arbitrary time-varying gossip matrices W_{0:t}. Click 2: A key notation subtlety: why is f(u,v) a scalar and not a matrix? Because the numerator extracts the single scalar entry (row u, col w) squared, while the denominator takes the squared Euclidean norm of column w (total accumulated noise variance at w). Click 3: Averaging over all u != v yields Equation 7: mean privacy loss eps_bar_v = alpha*Delta^2*T_v / (2*n*sigma^2): a factor n/T_v improvement over LDP as long as v communicates o(n) times!
