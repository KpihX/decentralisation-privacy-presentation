---
kind: story
---

# Proof idea for the complete graph

> Fix an observer v and a target u, then count what v learns.

## 1 · Count the visits to v {grey}

Visits follow B(T, 1/n), bounded by Chernoff.

$$N_v\leq\frac{T}{n}+\sqrt{\frac{3T}{n}\ln\frac{1}{\hat{\delta}}}$$

## 2 · Cut the walk into cycles between two visits {blue}

Only the first visit after u's step matters. Cycles capped at n steps: at most N_v + T/n of them.

## 3 · One cycle of length m leaks little {teal}

Sum of m noisy terms; u is in it w.p. about m/n.

$$\varepsilon_{\mathrm{cycle}}\leq\frac{3\sqrt{m}\,\varepsilon}{n}\leq\frac{3\,\varepsilon}{\sqrt{n}}$$

## 4 · Compose over all cycles {amber}

Advanced composition gives Theorem 3.

$$\varepsilon'=O\left(\sqrt{N_v\ln(1/\delta')}\,\varepsilon/\sqrt{n}\right)$$

## Notes

Click 0: fix v and u. The number of visits to v follows a binomial B(T, 1/n), bounded with high probability by Chernoff. Click 1: cut the walk into cycles between two visits of v; by post-processing only the first visit after u's contribution matters. A fictive free observation every n steps caps cycles at length n, so there are at most N_v + T/n cycles. Click 2: in a cycle of length m, v sees a sum of m noisy contributions (aggregation: epsilon/sqrt(m)) and u is in it only with probability about m/n (amplification by subsampling): 3 epsilon/sqrt(n) per cycle. Click 3: advanced composition over all cycles gives epsilon' = O(sqrt(N_v ln(1/delta')) epsilon / sqrt(n)). Full proof in Appendix D of the paper.
