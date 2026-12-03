# P-space against random graphs, and the two spaces side by side

Written by `code/null_models_pspace.py`. P-space joins two stops when at least one route serves both, so each of the 95 routes is a clique (from 12 to 94 stops, mean 42.9). A shortest path of k links means k − 1 changes of bus. Each random family: mean ± standard deviation over 10 graphs.

## L-space and P-space side by side

| | L-space (consecutive stops) | P-space (stops sharing a route) |
| --- | --- | --- |
| Links | 1,911 | 60,116 |
| Mean degree | 2.55 | 80.4 |
| ν = Σk(k−1)/Σk | 1.95 | 111.3 |
| Stub matching: self-loops (loop on one stop), theory / simulation | 0.97 / 0.97 | 55.6 / 55.1 |
| Stub matching: double links (loop through two stops), theory / simulation | 0.95 / 0.95 | 3,089 / 3,087 |
| P(stub matching gives a simple graph) | 0.146 (simulation 0.148) | about 10^-1,369 |
| Mean shortest path: real / ER / configuration | 33.51 / 7.54 / 9.92 stops | 2.668 / 1.959 / 1.996 links |
| Mean clustering: real / ER / configuration | 0.107 / 0.0011 / 0.0013 | 0.863 / 0.054 / 0.104 |
| Path ratio real ÷ ER (≈ 1 for a small world) | 4.44 | 1.36 |
| Clustering ratio real ÷ ER (≫ 1 for a small world) | 100 | 16 |
| Modularity Q, Louvain: real / ER / configuration | 0.927 / 0.711 / 0.767 | 0.711 / 0.096 / 0.090 |
| Communities, Louvain (real) | 35 (34 in `communities.py`, best of 20 runs) | 9 |

## Stub matching in P-space

500 samples. Every sample has at least 34 self-loops and 2,928 double links, so keeping only simple results is hopeless: P(simple) ≈ e^(−ν/2−ν²/4) ≈ 10^-1,369. Deleting the loops and the extra copies instead loses 4.9% of the links, and not evenly: the tenth of stops with the highest degree lose 8.1% of their links, the lower half 2.1%. So the degrees are no longer kept, and the edge-swap chain is the only one of the two configuration methods that works here.

Exact finite-m means: self-loops Σ C(k,2)/(2m−1) = 55.6 (simulation 55.1 ± 7.4); pairs of parallel links ((Σ C(k,2))² − Σ C(k,2)²)/((2m−1)(2m−3)) = 3,089 (simulation 3,087 ± 52). The Poisson limits ν/2 = 55.6 and ν²/4 = 3,096 are still close; what changes is the size of the numbers.

## The battery of tests in P-space

| Measure | Real | ER G(n, m) | Configuration, edge swaps | Route shuffle |
| --- | --- | --- | --- | --- |
| Links | 60,116 | 60,116 ± 0 | 60,116 ± 0 | 90,877 ± 180 |
| Connected pieces | 1 | 1 ± 0 | 1 ± 0 | 1 ± 0 |
| Mean shortest path (links) | 2.668 | 1.959 ± 0.000 | 1.996 ± 0.001 | 1.942 ± 0.003 |
| Diameter (links) | 5 | 3 ± 0 | 3 ± 0 | 3 ± 0 |
| Density (share of pairs of stops on a common route) | 0.054 | 0.054 ± 0.000 | 0.054 ± 0.000 | 0.081 ± 0.000 |
| Pairs of stops reachable with at most one change | 0.392 | 0.988 ± 0.000 | 0.951 ± 0.001 | 0.976 ± 0.002 |
| … with at most two changes | 0.886 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Global efficiency | 0.416 | 0.525 ± 0.000 | 0.519 ± 0.000 | 0.537 ± 0.000 |
| Mean clustering | 0.863 | 0.054 ± 0.000 | 0.104 ± 0.000 | 0.696 ± 0.000 |
| Transitivity | 0.612 | 0.054 ± 0.000 | 0.098 ± 0.000 | 0.366 ± 0.001 |
| Degree assortativity | -0.048 | -0.002 ± 0.003 | -0.044 ± 0.002 | -0.090 ± 0.003 |
| Gini of stop betweenness | 0.93 | 0.12 ± 0.00 | 0.61 ± 0.00 | 0.83 ± 0.00 |
| Modularity Q, Louvain | 0.711 | 0.096 ± 0.001 | 0.090 ± 0.001 | 0.254 ± 0.004 |
| Communities, Louvain | 9.0 | 8.4 ± 0.7 | 8.6 ± 1.1 | 12.3 ± 1.1 |
| Modularity Q, Leiden | 0.713 | 0.097 ± 0.001 | 0.091 ± 0.001 | 0.261 ± 0.004 |
| Communities, Leiden | 9.0 | 7.9 ± 0.9 | 7.8 ± 0.6 | 11.6 ± 1.0 |
| Agreement of Louvain and Leiden (NMI) | 0.99 | 0.03 ± 0.01 | 0.02 ± 0.01 | 0.51 ± 0.03 |
| Largest adjacency eigenvalue | 120.7 | 81.3 ± 0.0 | 110.7 ± 0.1 | 202.3 ± 0.8 |
| Algebraic connectivity | 2.065 | 50.395 ± 2.851 | 15.531 ± 0.291 | 9.788 ± 1.016 |

Swap-chain check: after 10m swap attempts 10.3% of the real links are still present, the same as the chance level Σ k_u k_v / (2m²) = 10.3% (links that a random graph with these degrees would contain anyway), so the chain has forgotten the real network. Route shuffle: 6.5% of the stop-route pairs are unchanged.

## P-space communities

Louvain finds 9 communities (sizes 272, 238, 235, 185, 166, 134, 130, 68, 68). Agreement with the 34 L-space communities: NMI 0.59, ARI 0.23; with the districts: NMI 0.36; with NCT's colour corridors: NMI 0.66. Saved per stop in `pspace_communities.csv`.
