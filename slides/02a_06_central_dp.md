---
kind: story
takeaway: Can we keep individual updates private from the coordinator too?
---

# Solution 1 · Central DP protects the global release

> Start with the same server-based FedAvg round.

## The curator aggregates and adds noise {blue}

Bound sensitivity by clipping the updates. Add Gaussian noise to the aggregate before release.

$$\theta^{t+1}=\sum_i\;p_i\,\theta_i^{t,K}+\eta^t$$

$$\eta^t\sim\mathcal{N}(0,\sigma_C^2 I)$$

## Clients see the noisy model {teal}

The curator still sees the clean individual updates. Clients receive only the noisy aggregate.

## Notes

Choose noise for the privacy budget and sensitivity of the release. The equation uses bounded local updates relative to the broadcast model. The two views matter: the released model is privatized, while this implementation entrusts the clean individual contributions to the curator.
