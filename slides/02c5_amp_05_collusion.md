---
kind: build
steps: s02c5_1, s02c5_2, s02c5_3
caption: Ring limits (Section 3.3, Remark 1) and Definition 2 of Cyffers & Bellet (2022).
---

# Limit of the ring: collusions

> Several users pool their views to learn about a third one.

## Notes

Click 0: the two neighbours of u see the token just before and just after u. If no noise is added at u, the difference is exactly x_u. Click 1: spreading the noise, with std sigma/sqrt(n) per user, keeps the same total noise, but u is then hidden by sigma/sqrt(n) only, far too little. Click 2: to be safe we would need sigma at every user, which is Local DP again: all the gain is lost. Hence the target (c, epsilon, delta)-network DP: privacy against the joint view of any coalition of at most c users.
