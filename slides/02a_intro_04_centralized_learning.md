---
kind: architecture
lanes: first
takeaway: Problem · Clients must fully trust the central curator with their data.
---

# 1 · Centralized learning

> Clients send their raw datasets. The server trains the model.

## Clients {blue}

**Client 1**
Private dataset D₁

**Client 2**
Private dataset D₂

**Client n**
Private dataset Dₙ

## Central server {coral}

Collects datasets and computes all client losses.

## Server trains the model {teal}

$$\theta^\star\in\mathrm{arg\,min}_{\theta}\,\mathcal{L}(\theta)$$

$$\mathcal{L}(\theta)=\frac{1}{n}\sum_i\;\phi_i(\theta)$$

## Notes

Point out what crosses the boundary: the datasets themselves. The server has the input needed to evaluate each local objective and solves the optimization centrally. Every client must trust that server with its personal data.
