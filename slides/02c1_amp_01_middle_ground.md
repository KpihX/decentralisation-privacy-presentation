---
kind: columns
takeaway: Decentralization: no trusted coordinator, no all-seeing adversary.
---

# Between blind trust and paranoia

> Both DP baselines from the introduction still revolve around one coordinator.

## Central DP {teal}

Trust the curator with every clean update.

Best utility, but the trust is blind.

## Local DP {coral}

Assume a malicious observer sees every message.

Each user hides alone: √n more noise.

## Network DP {amber}

No coordinator. Each user only sees the messages it receives.

Can we keep Central DP utility?

## Notes

Click 0: Central DP gives the best utility but asks every user to trust the curator blindly. Click 1: Local DP assumes a malicious observer of every message: safe, but each user must hide alone, which costs a factor sqrt(n) in noise. Click 2: The paper looks for a middle ground: remove the coordinator and only assume that each user sees what it receives. Click 3: That middle ground is decentralization.
