---
kind: story
---

# Conclusion · Privacy takeaways for decentralization

## Decentralization alone gives no privacy guarantee {coral}

The reconstruction attacks show that a peer can infer private information about distant nodes from the messages it sees.

## Privacy depends on who is watching and where {blue}

Topology and distance between nodes shape which messages a peer sees, what it can reconstruct, and how much privacy amplification is possible.

## Calibrated noise can amplify differential privacy {teal}

Under suitable network and protocol conditions, peer-to-peer learning can approach the privacy–utility trade-off of Central DP without a trusted server.

## Future research · Design networks for collusion resistance {blue}

Which links and noise levels preserve model accuracy and protect private data when several peers pool their observations?

## Notes

To conclude, the three papers highlight a fundamental duality of decentralization.

On the one hand, decentralization alone does not guarantee privacy, since even distant nodes can reconstruct private information.

On the other hand, when combined with appropriate noise injection, decentralization can amplify differential privacy guarantees and, under certain conditions, approach the privacy–utility trade-off of Central Differential Privacy, without requiring a trusted server.

The key takeaway is that network topology is both a source of vulnerability and an opportunity for privacy amplification. Both depend on how the network is connected and how far apart the nodes are: those factors shape which messages reach an observer.

An interesting direction for future research is therefore to jointly optimize network topology, privacy guarantees and learning performance, while remaining robust to colluding adversaries.
