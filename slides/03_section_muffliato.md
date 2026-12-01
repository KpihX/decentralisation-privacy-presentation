---
kind: section
number: III
movie: anim_muffliato_intro
tagline: Local Gaussian noise + time-varying peer exchanges: diverse secrets in [0, 1] smoothly homogenize to consensus with zero central server.
---

# Muffliato: Peer-to-Peer Privacy Amplification

> Cyffers, Even, Bellet & Massoulié · NeurIPS 2022

## Notes

Let's dive into Act III: Muffliato (Cyffers, Even, Bellet & Massoulié, NeurIPS 2022). Look at the live animation on the right: every node starts with a private value in [0, 1] shown by its color, and as the active communication graph evolves over time, pairs exchange noisy messages and their colors smoothly homogenize toward the global average 0.50 without any central server. That simple visual intuition is everything we are about to formalize: how topology and gossip amplify privacy from Local DP to Central DP.
