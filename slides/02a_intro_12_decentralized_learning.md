---
kind: story
lead: No central coordinator is needed.
---

# 3 · Fully decentralized learning

> Clients compute locally and exchange messages directly with neighbors.

## Represent the network as a graph {blue}

Vertices are clients. Edges are communication links.

$$G=(V,E),\qquad n=|V|$$

## Exchange messages with neighbors {teal}

Each client keeps its dataset and computes locally. Individual contributions do not have to pass through one hub.

## Peers still see the messages they receive {coral}

Removing the hub reduces reliance on a single point of failure. Privacy depends on what the exchanged messages reveal.

## Notes

Distinguish architecture from privacy. No central coordinator is required. Each peer can still observe messages on its links, which motivates studying the information revealed by a basic collaborative operation.
