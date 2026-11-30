---
kind: build
steps: s18_exp_syn_1, s18_exp_syn_2
caption: Experiment 1 (Section 5, Fig. 1a): the 4 benchmark graph families and privacy loss reproduced from the authors' muffliato.py code.
---

# Experiments I: Synthetic Graphs (Authors' Code)

> Seeing each benchmark graph family alongside the privacy loss reproduced live from muffliato.py.

## Notes

Let's move to Section 5: Experiments, reproduced directly by running the authors' official code. Click 1: Here are visual examples of the four synthetic topologies benchmarked in Experiment 1: Exponential Graph (generalized hypercube), Erdős-Rényi random graph G(n, c*ln(n)/n), Random Geometric Graph (nodes in a unit square connected within radius r, modeling Bluetooth proximity), and 2D Grid. Click 2: Running muffliato.py on these topologies reproduces Figure 1(a): Exponential and Erdős-Rényi achieve massive amplification in just a few hops, Random Geometric drops steeply with distance, while the slow-mixing 2D Grid lags behind.
