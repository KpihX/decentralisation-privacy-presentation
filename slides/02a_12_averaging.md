---
kind: story
---

# Why start with averaging?

> Computing a gradient for the shared objective already requires a mean.

## Recall the shared model update {blue}

A gradient descent step uses the gradient of the global loss.

$$\theta^{t+1}=\theta^t-\gamma\nabla\mathcal{L}(\theta^t)$$

## Expand the global gradient {teal}

At the same model, each client can compute its contribution locally.

$$\nabla\mathcal{L}(\theta^t)=\frac{1}{n}\sum_i\nabla\phi_i(\theta^t)$$

## Treat each contribution as a private vector {blue}

The standalone task is to recover the mean without a coordinator.

$$x_i=\nabla\phi_i(\theta^t)\in\mathbb{R}^{d}$$

$$\bar{x}=\frac{1}{n}\sum_i x_i$$

## Notes

This algebra motivates averaging as a building block. It does not assert that every decentralized gradient method exactly averages at a shared iterate. Extending an averaging guarantee to iterative learning calls for convergence analysis and privacy composition.
