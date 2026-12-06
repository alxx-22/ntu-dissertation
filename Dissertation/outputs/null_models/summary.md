# Real network against random graphs

Written by `code/null_models.py`. Real: Nottingham's bus network (L-space, 1,964 stops, 2,474 links). Each random family: mean ± standard deviation over 10 graphs. Times are smoothed scheduled minutes (see `code/network_build.py`); random graphs get the real link times in a random order.

| Measure | Real | ER G(n, m) | Configuration, edge swaps | Configuration, stub matching (simple only) |
| --- | --- | --- | --- | --- |
| Connected pieces | 1.0 | 179.3 ± 7.8 | 1.0 ± 0.0 | 1.0 ± 0.0 |
| Largest piece (share of stops) | 1.000 | 0.897 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Mean shortest path (stops) | 34.2 | 7.9 ± 0.1 | 10.8 ± 0.1 | 10.8 ± 0.1 |
| Mean shortest path (minutes) | 32.3 | 7.0 ± 0.1 | 9.9 ± 0.1 | 9.8 ± 0.1 |
| Diameter (stops) | 102 | 19 ± 1 | 26 ± 3 | 24 ± 1 |
| Diameter (minutes) | 102 | 24 ± 3 | 27 ± 1 | 26 ± 2 |
| Global efficiency | 0.042 | 0.110 ± 0.001 | 0.102 ± 0.001 | 0.102 ± 0.001 |
| Mean clustering | 0.0285 | 0.0010 ± 0.0006 | 0.0004 ± 0.0004 | 0.0007 ± 0.0005 |
| Transitivity | 0.0346 | 0.0014 ± 0.0008 | 0.0005 ± 0.0007 | 0.0008 ± 0.0007 |
| Degree assortativity | -0.078 | -0.011 ± 0.005 | -0.003 ± 0.015 | -0.000 ± 0.026 |
| Gini of stop betweenness | 0.67 | 0.61 ± 0.01 | 0.51 ± 0.01 | 0.50 ± 0.01 |
| Share of shortest paths (minutes) on the top link | 0.222 | 0.023 ± 0.004 | 0.044 ± 0.007 | 0.048 ± 0.012 |
| Modularity Q, Louvain | 0.921 | 0.719 ± 0.002 | 0.781 ± 0.002 | 0.780 ± 0.002 |
| Communities, Louvain | 37 | 208 ± 8 | 35 ± 1 | 35 ± 1 |
| Modularity Q, Leiden | 0.925 | 0.742 ± 0.002 | 0.796 ± 0.003 | 0.796 ± 0.002 |
| Communities, Leiden | 36 | 207 ± 8 | 33 ± 1 | 34 ± 1 |
| Agreement of Louvain and Leiden (NMI) | 0.88 | 0.58 ± 0.01 | 0.54 ± 0.02 | 0.53 ± 0.02 |
| Largest adjacency eigenvalue | 4.12 | 3.91 ± 0.06 | 3.65 ± 0.06 | 3.66 ± 0.11 |
| Its localisation (IPR) | 0.142 | 0.022 ± 0.029 | 0.086 ± 0.028 | 0.078 ± 0.022 |
| Algebraic connectivity | 0.0008 | 0.0500 ± 0.0069 | 0.0320 ± 0.0080 | 0.0333 ± 0.0074 |
| Share removed at random to halve the network | 0.141 | 0.303 ± 0.002 | 0.281 ± 0.002 | 0.282 ± 0.003 |
| … removing the highest degree first | 0.023 | 0.126 ± 0.005 | 0.106 ± 0.004 | 0.106 ± 0.003 |
| … removing the highest betweenness first | 0.094 | 0.157 ± 0.005 | 0.166 ± 0.008 | 0.170 ± 0.007 |
| … at random, configuration-model theory | 0.282 | 0.302 ± 0.001 | 0.282 ± 0.000 | 0.282 ± 0.000 |

## Stub matching: theory against 20,000 simulations

With ν = Σk(k−1)/Σk = 1.892:

| | Theory | Simulation |
| --- | --- | --- |
| Mean self-loops | ν/2 = 0.946 (exact 0.946) | 0.942 (variance 0.943) |
| Mean double links | ν²/4 = 0.895 (exact 0.895) | 0.889 (variance 0.887) |
| P(simple graph) | e^(−ν/2−ν²/4) = 0.159 | 0.161 |

## Journey times on the real network (mean over all pairs of stops, no waiting time)

| Graph | Stops | Mean minutes | Longest minutes |
| --- | --- | --- | --- |
| Bus, either direction (smoothed times) | 1,964 | 32.3 | 102 |
| Bus, either direction (raw whole-minute times) | 1,964 | 31.6 | 98 |
| Bus, direction of travel (smoothed) | 1,957 | 44.1 | 135 |
| Bus, direction of travel (raw) | 1,957 | 44.5 | 136 |
| Bus in direction of travel, plus walks of up to 10 minutes | 1,964 | 34.9 | 128 |
