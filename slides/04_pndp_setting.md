---
kind: build
steps: s04_pndp_1, s04_pndp_2, s04_pndp_3
caption: Bridging Act II (Uniform Network DP) to Act III (Pairwise Network Rényi DP, Def. 5) on arbitrary graphs.
---

# From Uniform Network DP (Act II) to Pairwise Network DP

> Act II introduced local view O_{v} on Ring/Clique: on arbitrary graphs, privacy depends on distance.

## Notes

Click 1: On the left, we still want to close the factor-n chasm between Local DP (1/n) and Central DP (1/n^2). Act II introduced local view O_v, but enforced a single uniform epsilon across all pairs using 1 sequential token on a Ring or Clique, which breaks on sparse arbitrary graphs. Click 2: On a general graph, observer v's direct neighbors w_1, w_2 see messages immediately (high risk), while distant source u is diluted through relays (strong amplification). Click 3: Definition 5 relaxes Act II's uniform bound to Pairwise Network Rényi DP (PNDP): bounding D_alpha of O_v by eps_{u->v}(alpha), summarized by node-mean eps_bar_v (Markov conversion in Annex A5).
