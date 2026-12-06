---
kind: story
takeaway: Same goal as DP, measured on what each user actually sees.
---

# Network DP: privacy from each user's point of view

> Recall the restricted view of each user from the introduction.

## User v only sees the token when it holds it {blue}

All other messages travel on secure channels.

$$O_v(\mathcal{A}(D))=\left(\tau\ \mathrm{at\ each\ visit\ to}\ v\right)$$

## v learns almost nothing about u {teal}

For all u ≠ v, and D, D' differing on u only:

$$P\left(O_v(\mathcal{A}(D))\right)\leq e^{\varepsilon}\,P\left(O_v(\mathcal{A}(D'))\right)+\delta$$

## Weaker than Local DP, so there is room to gain {amber}

If v saw every message, this would be exactly Local DP.

## Notes

Click 0: Network DP looks at the restricted view O_v of each user: the values of the token it receives. Click 1: the definition asks that this view depends very little on the data of any other user u. It is not about what v can determine; it guarantees that v cannot infer much about u. Click 2: if O_v were the whole transcript, we would recover Local DP. Since each user sees much less, we can hope for much less noise.
