---
kind: build
steps: s05_ldp_vs_view_1, s05_ldp_vs_view_2, s05_ldp_vs_view_3
caption: Why Local DP is overly pessimistic in a decentralized network. Click to contrast the omniscient spy with local view O_v.
---

# The Local DP Illusion vs. Network Reality

> Nobody in a decentralized graph sees all messages: every node only sees its direct neighbors.

## Notes

Click 1: Consider a simple peer-to-peer graph. Click 2: Why was Local DP so expensive? Because LDP assumes an omniscient adversary watching every single wire simultaneously. Click 3: In reality, an honest-but-curious node v only observes its direct neighborhood: its local view O_v. Messages from a distant node u must travel through relays, getting mixed with everyone else's noise along the way!
