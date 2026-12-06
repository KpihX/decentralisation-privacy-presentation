---
kind: build
steps: s02c6_1, s02c6_2, s02c6_3, s02c6_4
caption: Algorithm 3 and Theorem 3 of Cyffers & Bellet (2022), random walk of length T, N_v ≈ T/n visits per user.
---

# The complete graph: a random walk with a hidden path

> The token is sent to a uniformly random user at every step.

## Notes

Click 0: every user can reach every other user. The holder adds its value with the same local noise as in Local DP, then sends the token to a user drawn uniformly at random. Nobody knows the previous sender or the next receiver. Click 1: between two visits to v, about n noisy contributions are mixed, and v does not even know whether u took part. Click 2: colluders behave like a single node visited with probability c/n: same guarantee as with n/c honest users, even if they bias their choice of the next user. Click 3: Theorem 3. With the noise unchanged, epsilon is divided by sqrt(n) compared to Local DP. Read the other way: for the same epsilon, sqrt(n) times less noise, which matches a trusted curator once T is of order n.
