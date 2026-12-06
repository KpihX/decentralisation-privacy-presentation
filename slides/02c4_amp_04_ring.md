---
kind: build
steps: s02c4_1, s02c4_2, s02c4_3, s02c4_4
caption: Algorithm 1 and Theorem 1 of Cyffers & Bellet (2022), real summation over a directed ring, K turns.
---

# The ring: noise only every n-1 hops

> Each user receives the token, adds its value and passes it to the next one.

## Notes

Click 0: the token starts at 0, so without noise user 2 reads exactly what user 1 added. Click 1: user 1 adds Gaussian noise of standard deviation sigma; the first contribution is now hidden. Click 2: noise is added again before user 1 gets the token back, i.e. once every n-1 hops. Between two of its visits, every user sees at least one fresh noise. Click 3: after K turns the total noise has std sqrt(floor(Kn/(n-1))) sigma, about sqrt(K) sigma, versus sqrt(Kn) sigma in Local DP for the same guarantee: a sqrt(n) reduction, the utility of a trusted curator without any coordinator.
