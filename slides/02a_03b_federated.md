---
kind: architecture
lanes: first
---

# 2 · Server-based federated learning

> Raw datasets stay with the clients. The server receives training contributions.

## Clients compute locally {blue}

**Client 1** · private dataset D₁
Sends a local update

**Client 2** · private dataset D₂
Sends a local update

**Client n** · private dataset Dₙ
Sends a local update

## Receive local updates {coral}

Each contribution is a gradient or a locally trained model.

## Aggregate at the server {teal}

Combines the contributions to update the shared model.

## Notes

The examples are different ways to exchange the result of a local computation. With gradients the server can average them and step the global model. With local model parameters it can average the models, as in FedAvg. Each contribution is visible to the coordinator in this basic architecture.
