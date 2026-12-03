---
kind: story
takeaway: Where should noise enter: at the server or at each client?
---

# Problem · Model updates can reveal training data

> In plain FedAvg, privacy depends on who sees which output.

## What the server sees {coral}

The server receives individual model updates, which can carry traces of the local records.

## What other clients see {blue}

Other clients receive the aggregated model. Its releases can also carry information about training data.

## Why add a privacy mechanism? {teal}

An observer can use these outputs for inference or reconstruction under suitable conditions.

## Notes

Keeping a dataset local changes the attack surface. The next two slides keep the same coordinator and change the point at which the model is randomized, which changes the view that gets a DP guarantee.
