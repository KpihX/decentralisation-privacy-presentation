---
kind: build
steps: s04_pndp_1, s04_pndp_2, s04_pndp_3
caption: Act III (Muffliato, NeurIPS 2022): closing the factor-n chasm via local view O_{v} and Pairwise Network Rényi DP.
---

# Act III · From the Factor-n Chasm to Pairwise Network DP

> Local DP assumes an omniscient spy: in reality, each node only observes its direct neighbors O_{v}.

## Notes

Welcome to Act III: Muffliato (Cyffers, Even, Bellet & Massoulié, NeurIPS 2022). Click 1: Without a trusted server, Local DP degrades squared error by a factor of n (1/n vs 1/n^2) because it assumes an omniscient spy watching every wire. Click 2: In a real decentralized graph, an honest-but-curious node v only observes its direct neighborhood O_v, so messages from distant node u are diluted through relays. Click 3: Definition 5 formalizes this as Pairwise Network Rényi DP (PNDP): bounding the Rényi divergence of v's view by eps_{u->v}(alpha), summarized by node-mean eps_bar_v and converted to (eps, delta)-DP via optimal alpha > 1 (Annex A5).
