---
kind: architecture
lanes: middle
takeaway: The coordinator broadcasts the updated model to start the next round.
---

# FedAvg · An example of federated learning

> One round broadcasts the model, trains in parallel, and averages the returned models.

## Broadcast {blue}

Server sends the current model.

$$\theta_i^{t,0}=\theta^t$$

## Train in parallel {teal}

**Client 1**
K SGD steps on D₁

**Client 2**
K SGD steps on D₂

**Client n**
K SGD steps on Dₙ

$$\theta_i^{t,k+1}=\theta_i^{t,k}-\gamma g_i^{t,k}$$

## Aggregate at the server {blue}

$$\theta^{t+1}=\sum_i\;p_i\,\theta_i^{t,K}$$

$$p_i=\frac{|D_i|}{\sum_j|D_j|}$$

## Notes

Trace the broadcast arrows, then follow each independent local training lane before returning to the server. The diagram shows full participation. Sample weighting gives more weight to larger datasets. Equal client weighting gives p_i = 1/n and corresponds to the client-average objective introduced at the start.

Sources
McMahan et al., AISTATS 2017. https://proceedings.mlr.press/v54/mcmahan17a.html
