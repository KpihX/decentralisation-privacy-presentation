---
kind: story
takeaway: Protecting individual messages takes more noise and can reduce utility.
---

# Solution 2 · Local DP protects each message

> Keep the coordinator and move randomization to the clients.

## Privatize before sending {teal}

Each client bounds its contribution and adds its own calibrated noise.

$$\widetilde{\theta}_i^{t,K}=\theta_i^{t,K}+\eta_i^t$$

$$\eta_i^t\sim\mathcal{N}(0,\sigma_L^2I)$$

## The coordinator averages the noisy models {blue}

It receives privatized individual models and aggregates them.

$$\theta^{t+1}=\sum_i\;p_i\,\widetilde{\theta}_i^{t,K}$$

$$=\sum_i\;p_i\,\theta_i^{t,K}+\sum_i\;p_i\,\eta_i^t$$

## Notes

The coordinator still runs the round, now without seeing clean contributions. Each local release calibrates noise to one client's contribution. The next slide summarizes how the two approaches compare on privacy and utility.
