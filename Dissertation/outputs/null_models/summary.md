# Real network against random graphs

Written by `code/null_models.py`. Real: Nottingham's bus network (L-space, 1,496 stops, 1,911 links). Each random family: mean ± standard deviation over 10 graphs. Times are smoothed scheduled minutes (see `code/network_build.py`); random graphs get the real link times in a random order.

| Measure | Real | ER G(n, m) | Configuration, edge swaps | Configuration, stub matching (simple only) |
| --- | --- | --- | --- | --- |
| Connected pieces | 1.0 | 129.6 ± 4.7 | 1.1 ± 0.3 | 1.0 ± 0.0 |
| Largest piece (share of stops) | 1.000 | 0.900 ± 0.005 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Mean shortest path (stops) | 33.5 | 7.5 ± 0.1 | 9.9 ± 0.1 | 9.9 ± 0.1 |
| Mean shortest path (minutes) | 29.9 | 6.4 ± 0.1 | 8.6 ± 0.1 | 8.6 ± 0.1 |
| Diameter (stops) | 102 | 18 ± 1 | 22 ± 1 | 22 ± 2 |
| Diameter (minutes) | 97 | 23 ± 3 | 24 ± 2 | 25 ± 4 |
| Global efficiency | 0.044 | 0.117 ± 0.001 | 0.111 ± 0.001 | 0.111 ± 0.001 |
| Mean clustering | 0.1070 | 0.0011 ± 0.0008 | 0.0013 ± 0.0014 | 0.0008 ± 0.0010 |
| Transitivity | 0.1153 | 0.0016 ± 0.0012 | 0.0013 ± 0.0014 | 0.0006 ± 0.0008 |
| Degree assortativity | 0.008 | -0.006 ± 0.024 | -0.002 ± 0.018 | -0.005 ± 0.016 |
| Gini of stop betweenness | 0.67 | 0.61 ± 0.01 | 0.51 ± 0.01 | 0.51 ± 0.01 |
| Share of shortest paths (minutes) on the top link | 0.226 | 0.027 ± 0.007 | 0.053 ± 0.007 | 0.060 ± 0.014 |
| Modularity Q, Louvain | 0.927 | 0.711 ± 0.004 | 0.767 ± 0.002 | 0.766 ± 0.002 |
| Communities, Louvain | 35 | 155 ± 6 | 32 ± 1 | 30 ± 2 |
| Modularity Q, Leiden | 0.929 | 0.732 ± 0.004 | 0.784 ± 0.002 | 0.782 ± 0.002 |
| Communities, Leiden | 35 | 154 ± 4 | 29 ± 1 | 30 ± 1 |
| Agreement of Louvain and Leiden (NMI) | 0.90 | 0.59 ± 0.01 | 0.54 ± 0.02 | 0.53 ± 0.02 |
| Largest adjacency eigenvalue | 4.08 | 3.96 ± 0.05 | 3.62 ± 0.08 | 3.63 ± 0.09 |
| Its localisation (IPR) | 0.113 | 0.013 ± 0.008 | 0.054 ± 0.024 | 0.061 ± 0.028 |
| Algebraic connectivity | 0.0008 | 0.0603 ± 0.0117 | 0.0454 ± 0.0072 | 0.0409 ± 0.0103 |
| Share removed at random to halve the network | 0.108 | 0.306 ± 0.003 | 0.289 ± 0.003 | 0.291 ± 0.003 |
| … removing the highest degree first | 0.029 | 0.129 ± 0.004 | 0.109 ± 0.004 | 0.110 ± 0.006 |
| … removing the highest betweenness first | 0.049 | 0.157 ± 0.006 | 0.176 ± 0.011 | 0.176 ± 0.007 |
| … at random, configuration-model theory | 0.291 | 0.306 ± 0.000 | 0.291 ± 0.000 | 0.291 ± 0.000 |

## Stub matching: theory against 20,000 simulations

With ν = Σk(k−1)/Σk = 1.948:

| | Theory | Simulation |
| --- | --- | --- |
| Mean self-loops | ν/2 = 0.974 (exact 0.974) | 0.969 (variance 0.962) |
| Mean double links | ν²/4 = 0.948 (exact 0.947) | 0.948 (variance 0.952) |
| P(simple graph) | e^(−ν/2−ν²/4) = 0.146 | 0.148 |

## Journey times on the real network (mean over all pairs of stops, no waiting time)

| Graph | Stops | Mean minutes | Longest minutes |
| --- | --- | --- | --- |
| Bus, either direction (smoothed times) | 1,496 | 29.9 | 97 |
| Bus, either direction (raw whole-minute times) | 1,496 | 27.8 | 88 |
| Bus, direction of travel (smoothed) | 1,494 | 39.3 | 128 |
| Bus, direction of travel (raw) | 1,494 | 39.7 | 128 |
| Bus in direction of travel, plus walks of up to 10 minutes | 1,496 | 34.4 | 126 |
