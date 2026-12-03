---
kind: columns
---

# How do peers compute an average?

> Three communication patterns give peers different observations.

## Token · Accumulate {amber}

$$\tau^{t+1}=\tau^t+x_{v_t}$$

A token visits clients along a fixed or random walk. Visiting each client once gives the exact sum.

## Gossip · Mix {blue}

$$x^{t+1}=W_t x^t$$

Under average-preserving, convergent mixing, local estimates converge to the global mean.

$$x_i^t\to\bar{x}$$

## Reduction · Combine {teal}

A tree or ring combines partial sums. It can recover the exact sum in finitely many steps in exact arithmetic.

## Notes

This is a teaching taxonomy. Part II studies token-based methods. Parts I and III study gossip. Reduction is included for context. The token update shown is unperturbed. Privacy requires more than the communication pattern.
