---
kind: story
takeaway: Does seeing only part of the traffic naturally protect private data?
---

# From exchanging messages to what each peer sees

> A participant follows the protocol and tries to learn from the messages it observes.

## Start from the full transcript {grey}

Each entry records a sender, a message and a recipient.

$$\mathcal{A}(D):\quad(u,m,v)$$

## Restrict it to participant v’s view {blue}

Peer v sees messages it sends or receives. Assume other links are private.

$$O_v\!\left(\mathcal{A}(D)\right)$$

## The view depends on the communication pattern {coral}

The observer’s location, the graph, the protocol and the number of rounds all affect what it sees.

## Notes

Define the honest-but-curious observer. The local view may omit most of the global transcript, but messages reaching that view may encode information from farther away. Leave the final question open for the research agenda.

Sources
Cyffers and Bellet, Privacy Amplification by Decentralization, AISTATS 2022, Section 2. https://proceedings.mlr.press/v151/cyffers22a/cyffers22a.pdf
