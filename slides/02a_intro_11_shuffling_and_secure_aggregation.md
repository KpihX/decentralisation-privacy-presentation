---
kind: columns
takeaway: These approaches can retain a coordinator or add communication between clients.
---

# Other ways to change what the server sees

> Shuffling hides the sender. Cryptographic masking hides the individual contribution.

## Shuffling {blue}

Shuffle randomized messages before they reach the server. Hiding sender links can amplify privacy.

## Cryptographic masking {teal}

Clients add opposite random masks. The masks cancel when the server sums the messages.

$$(x_1+r)+(x_2-r)=x_1+x_2$$

## Notes

The toy example shows the cancellation that underlies pairwise masking in secure aggregation. In a real protocol, clients exchange or derive masks privately and the server recovers only the aggregate under the protocol's assumptions. Shuffling and secure aggregation may still rely on a coordinator and can incur communication overhead. Neither alone automatically implies differential privacy.

Sources
Bonawitz et al., Practical Secure Aggregation for Privacy-Preserving Machine Learning, CCS 2017, Section 4. https://acmccs.github.io/papers/p1175-bonawitzA.pdf
