---
kind: video_build
movie: anim_erdos_renyi
steps: s08_vb_1, s08_vb_2
caption: Live Erdős-Rényi resampling G_{t} ~ G(n, q) via shared seed smooths neighbor leakage uniformly.
---

# Fixing Static Direct Neighbors: Dynamic Erdős-Rényi

> Even on an Expander, static neighbors get zero amplification: resampling G_{t} per round fixes it.

## Notes

Watch this live animation on the left. Click 1: On ANY static graph, even an Expander, your direct neighbors observe your messages at 100% of rounds (red bars at the LDP floor 1.0). Click 2: Theorem 4 solves this with zero central server: at each round, nodes locally sample a fresh sparse Erdős-Rényi graph G_t ~ G(n, q) using a shared seed with q = c*ln(n)/n. With tiny probability q two nodes are direct neighbors (LDP), and with probability 1-q they are distant on an expander (Central DP), smoothing privacy loss uniformly across the network (blue bars)!
