# P-space against random graphs, and the two spaces side by side

Written by `code/null_models_pspace.py`. P-space joins two stops when at least one route serves both, so each of the 95 routes is a clique (from 12 to 120 stops, mean 53.4). A shortest path of k links means k − 1 changes of bus. Each random family: mean ± standard deviation over 10 graphs.

## L-space and P-space side by side

| | L-space (consecutive stops) | P-space (stops sharing a route) |
| --- | --- | --- |
| Links | 2,474 | 101,762 |
| Mean degree | 2.52 | 103.6 |
| ν = Σk(k−1)/Σk | 1.89 | 143.5 |
| Stub matching: self-loops (loop on one stop), theory / simulation | 0.95 / 0.94 | 71.8 / 72.0 |
| Stub matching: double links (loop through two stops), theory / simulation | 0.89 / 0.89 | 5,142 / 5,145 |
| P(stub matching gives a simple graph) | 0.159 (simulation 0.161) | about 10^-2,268 |
| Mean shortest path: real / ER / configuration | 34.21 / 7.94 / 10.80 stops | 2.676 / 1.951 / 1.978 links |
| Mean clustering: real / ER / configuration | 0.028 / 0.0010 / 0.0004 | 0.866 / 0.053 / 0.102 |
| Path ratio real ÷ ER (≈ 1 for a small world) | 4.31 | 1.37 |
| Clustering ratio real ÷ ER (≫ 1 for a small world) | 29 | 16 |
| Modularity Q, Louvain: real / ER / configuration | 0.921 / 0.719 / 0.781 | 0.719 / 0.084 / 0.079 |
| Communities, Louvain (real) | 37 (34 in `communities.py`, best of 20 runs) | 10 |

## Stub matching in P-space

500 samples. Every sample has at least 47 self-loops and 4,927 double links, so keeping only simple results is hopeless: P(simple) ≈ e^(−ν/2−ν²/4) ≈ 10^-2,268. Deleting the loops and the extra copies instead loses 4.8% of the links, and not evenly: the tenth of stops with the highest degree lose 8.1% of their links, the lower half 2.1%. So the degrees are no longer kept, and the edge-swap chain is the only one of the two configuration methods that works here.

Exact finite-m means: self-loops Σ C(k,2)/(2m−1) = 71.8 (simulation 72.0 ± 8.3); pairs of parallel links ((Σ C(k,2))² − Σ C(k,2)²)/((2m−1)(2m−3)) = 5,142 (simulation 5,145 ± 70). The Poisson limits ν/2 = 71.8 and ν²/4 = 5,151 are still close; what changes is the size of the numbers.

## The battery of tests in P-space

| Measure | Real | ER G(n, m) | Configuration, edge swaps | Route shuffle |
| --- | --- | --- | --- | --- |
| Links | 101,762 | 101,762 ± 0 | 101,762 ± 0 | 147,082 ± 234 |
| Connected pieces | 1 | 1 ± 0 | 1 ± 0 | 1 ± 0 |
| Mean shortest path (links) | 2.676 | 1.951 ± 0.000 | 1.978 ± 0.000 | 1.943 ± 0.002 |
| Diameter (links) | 5 | 3 ± 0 | 3 ± 0 | 3 ± 0 |
| Density (share of pairs of stops on a common route) | 0.053 | 0.053 ± 0.000 | 0.053 ± 0.000 | 0.076 ± 0.000 |
| Pairs of stops reachable with at most one change | 0.391 | 0.996 ± 0.000 | 0.969 ± 0.000 | 0.981 ± 0.002 |
| … with at most two changes | 0.880 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Global efficiency | 0.415 | 0.526 ± 0.000 | 0.521 ± 0.000 | 0.535 ± 0.000 |
| Mean clustering | 0.866 | 0.053 ± 0.000 | 0.102 ± 0.000 | 0.706 ± 0.001 |
| Transitivity | 0.616 | 0.053 ± 0.000 | 0.097 ± 0.000 | 0.371 ± 0.001 |
| Degree assortativity | -0.048 | -0.002 ± 0.004 | -0.042 ± 0.002 | -0.081 ± 0.002 |
| Gini of stop betweenness | 0.93 | 0.11 ± 0.00 | 0.60 ± 0.00 | 0.83 ± 0.00 |
| Modularity Q, Louvain | 0.719 | 0.084 ± 0.001 | 0.079 ± 0.001 | 0.270 ± 0.005 |
| Communities, Louvain | 10.0 | 8.1 ± 0.7 | 8.1 ± 0.7 | 14.5 ± 1.2 |
| Modularity Q, Leiden | 0.720 | 0.084 ± 0.001 | 0.080 ± 0.001 | 0.276 ± 0.004 |
| Communities, Leiden | 9.0 | 8.2 ± 0.9 | 7.5 ± 0.5 | 12.8 ± 0.8 |
| Agreement of Louvain and Leiden (NMI) | 0.91 | 0.02 ± 0.00 | 0.02 ± 0.00 | 0.56 ± 0.04 |
| Largest adjacency eigenvalue | 154.4 | 104.6 ± 0.0 | 142.5 ± 0.1 | 250.1 ± 1.1 |
| Algebraic connectivity | 2.447 | 68.876 ± 2.608 | 19.476 ± 0.180 | 9.718 ± 1.307 |

Swap-chain check: after 10m swap attempts 10.0% of the real links are still present, the same as the chance level Σ k_u k_v / (2m²) = 10.1% (links that a random graph with these degrees would contain anyway), so the chain has forgotten the real network. Route shuffle: 6.1% of the stop-route pairs are unchanged.

## P-space communities

Louvain finds 10 communities (sizes 338, 317, 242, 230, 210, 178, 164, 107, 95, 83). Agreement with the 34 L-space communities: NMI 0.61, ARI 0.26; with the districts: NMI 0.36; with NCT's colour corridors: NMI 0.70. Saved per stop in `pspace_communities.csv`.
