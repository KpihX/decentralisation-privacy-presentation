---
kind: columns
lead: Private learning trades off utility and privacy.
---

# Learning well while protecting data

> Privacy mechanisms can distort what the learning algorithm receives.

## Utility · How good is the model? {teal}

Measure how far the released model is from the optimum in expected loss.

$$\mathbb{E}\!\left[\mathcal{L}(\theta^{\mathrm{out}})-\mathcal{L}(\theta^\star)\right]$$

## Privacy · What can others infer? {coral}

Limit what an observer can infer about a client.

Different notions: DP, Network DP, Pairwise Network DP.

## Notes

The expectation is over the algorithm’s randomness. More perturbation can hide sensitive information but may increase excess loss. A guarantee needs to specify what an observer sees. That is why the architecture comes next.
