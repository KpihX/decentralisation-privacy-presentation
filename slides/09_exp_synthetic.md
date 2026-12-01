---
kind: build
steps: s09_exp_syn_1, s09_exp_syn_2
caption: Experiment 1 (Section 5, Fig. 1a): the 4 benchmark graph families and privacy loss reproduced live from muffliato.py.
---

# Experiments I: Synthetic Benchmarks (Reproduced Live)

> All four benchmark graph families alongside privacy loss reproduced directly from the authors' muffliato.py.

## Notes

Now let's verify the theory empirically by running the authors' official code. Click 1: Here are visual examples of the four synthetic topologies in Experiment 1: Exponential Graph (Hypercube), Erdős-Rényi G(n, q), Random Geometric Graph (modeling proximity networks), and 2D Grid. Click 2: Running muffliato.py at n=1024 reproduces Figure 1(a) live: Exponential and Erdős-Rényi crush privacy loss within a few hops, Random Geometric decays steadily with distance, while the slow-mixing 2D Grid lags behind.
