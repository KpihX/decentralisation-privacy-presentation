---
kind: story
takeaway: Can we learn together without exposing anyone’s private data?
---

# What are we trying to learn?

> n clients want to train one shared model with parameters θ.

## Start with the shared objective {blue}

Minimize the average loss across clients.

$$\theta^\star\in\mathrm{arg\,min}_{\theta}\mathcal{L}(\theta),\qquad \mathcal{L}(\theta)=\frac{1}{n}\sum_i\phi_i(\theta)$$

## Where does a client’s loss come from? {teal}

Client i averages the example loss ℓ over its own dataset Dᵢ.

$$\phi_i(\theta)=\frac{1}{|D_i|}\sum_{d\in D_i}\ell(\theta,d)$$

## This is where privacy enters {coral}

Every local loss depends on personal data. The protocol should limit what other participants can learn about those data.

## Notes

Start with the model everyone wants. Its objective averages the local objectives. To evaluate one local objective you need that client’s dataset. This dependence creates our privacy problem: information about the records can travel through the learning protocol.
