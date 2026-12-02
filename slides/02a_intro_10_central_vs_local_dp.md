---
kind: comparison
---

# Privacy and utility in federated learning

> Same numerical privacy budget for one Gaussian average with fixed sensitivity.

## Property {grey}

Coordinator in standard FL

Privacy against the server

Averaging MSE

## Central DP {teal}

Yes

No, with a basic curator

O(n⁻²)

## Local DP {coral}

Yes

Yes, for its randomized view

O(n⁻¹)

## Notes

Both baselines use a coordinator. The local guarantee protects individual messages against the server, while the central guarantee applies to the released average. Compare the last row under the one-shot Gaussian assumptions.
