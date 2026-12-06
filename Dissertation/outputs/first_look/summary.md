# First look: NCT bus network as a complex network

Timetable: NCT open GTFS (downloaded 23 Nov 2026), service day **Wednesday 25 November 2026** (4,966 trips on 95 routes). Operators in the feed: Nottinghamshire County Council, Centrebus (North), Nottingham City Transport LTD. Stop points with the same name within 35 m are merged into one node.

Trips per day this week: Mon 23 Nov: 4,966, Tue 24 Nov: 4,966, Wed 25 Nov: 4,966, Thu 26 Nov: 4,966, Fri 27 Nov: 4,966, Sat 28 Nov: 4,059, Sun 29 Nov: 2,106

## Network statistics

| | nodes | edges | mean degree | max degree | components | giant fraction | diameter | avg path length | avg clustering | transitivity | assortativity | global efficiency |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L-space (stops merged) | 1,964 | 2,474 | 2.519 | 10 | 1 | 1.000 | 102 | 34.213 | 0.028 | 0.035 | -0.078 | 0.042 |
| Erdős–Rényi null (same N, M) | 1,964 | 2,474 | 2.519 | 10 | 183 | 0.893 | 19 | 7.885 | 0.001 | 0.001 | -0.001 | 0.110 |
| Degree-preserving null | 1,964 | 2,474 | 2.519 | 10 | 1 | 1.000 | 25 | 10.758 | 0.001 | 0.001 | 0.000 | 0.102 |
| L-space (no merging) | 2,414 | 2,708 | 2.244 | 9 | 1 | 1.000 | 111 | 37.102 | 0.007 | 0.011 | 0.076 | 0.037 |
| L-space (also merge any stops within 100 m) | 1,263 | 1,581 | 2.504 | 8 | 1 | 1.000 | 98 | 30.632 | 0.099 | 0.124 | 0.059 | 0.048 |
| P-space | 1,964 | 101,762 | 103.627 | 499 | 1 | 1.000 | 5 | 2.676 | 0.866 | 0.616 | -0.048 | 0.415 |
| C-space (routes) | 95 | 1,260 | 26.526 | 58 | 1 | 1.000 | 4 | 1.918 | 0.736 | 0.688 | 0.218 | 0.608 |

Null-model rows are means over 20 random graphs. 2 stop(s) had placeholder coordinates (0, 0) in the feed: Kevin Road, Humberston Road. They were given the position of the same-named stop opposite.

**Small world?** In L-space (stop to stop), clustering is 39× the random value but paths are 4.3× *longer* (σ = 9.0 only looks large because random clustering is tiny). So the stop-level network is a spatial, branching network, **not** a small world. In P-space (who can reach whom without changing bus), the average journey needs **1.68 changes**, at most 4, with clustering 0.87. That is the small-world view of the same system.

## Most central stops (L-space, travel-time betweenness)

| Rank | Stop | Betweenness | Buses/day | Degree | km from centre |
|---|---|---|---|---|---|
| 1 | Western Blvd, Bluecoat Sch | 0.248 | 65 | 6 | 3.2 |
| 2 | Newlyn Drive | 0.207 | 33 | 2 | 3.2 |
| 3 | Valley Rd, Edwards La | 0.207 | 68 | 6 | 3.9 |
| 4 | Radford Road | 0.207 | 65 | 4 | 3.4 |
| 5 | Western Blvd, Nuthall Rd | 0.207 | 33 | 2 | 3.2 |
| 6 | Newport Drive | 0.206 | 33 | 2 | 3.3 |
| 7 | Trent Bridge, Victoria Embknt | 0.188 | 401 | 5 | 1.7 |
| 8 | Popham Street | 0.176 | 129 | 3 | 0.6 |
| 9 | Canal Street | 0.174 | 129 | 3 | 0.7 |
| 10 | Trevelyan Road | 0.168 | 30 | 4 | 2.6 |

## Busiest stops (buses per day through the stop)

| Rank | Stop | Buses/day | Betweenness |
|---|---|---|---|
| 1 | Woodborough Road (2) | 999 | 0.021 |
| 2 | Forest Road | 702 | 0.001 |
| 3 | City, Victoria Centre J1 | 696 | 0.003 |
| 4 | Pryzm | 659 | 0.143 |
| 5 | City, S Sherwood St G3 | 606 | 0.000 |
| 6 | Cathedral | 585 | 0.072 |
| 7 | Forest Recreation Ground | 577 | 0.000 |
| 8 | Huntingdon Street | 577 | 0.000 |
| 9 | Tavistock Drive | 575 | 0.035 |
| 10 | Forest Recreation Ground (2) | 563 | 0.052 |

**Sensitivity check:** top-10 betweenness stops under other stop-merging rules.

- Also merge any stops within 100 m: City, Elite E1; Canal Street; Popham Street; Arkwright Street; Nottingham Station S2; Lwr Parliament St, Boston St; City, Maid Marian Way M5; Priory Road; Trent Bridge, Victoria Embknt; Lammas Gardens
- No merging (every stop point separate): Canal Street; Popham Street; Tollhouse Hill; Belward Street, Ice Arena; Trent Bridge, Victoria Embknt; Medical School; Pryzm; Wollaton Street; Radcliffe Road, Cyril Road; City, Maid Marian Way M2

Betweenness is very unequal: Gini coefficient **0.69**. Spearman correlation between betweenness and distance from Old Market Square: **-0.13**.

## Robustness (L-space giant component)

Degree moments: ⟨k⟩ = 2.52, ⟨k²⟩ = 7.29, κ = ⟨k²⟩/⟨k⟩ = 2.89. Configuration-model theory predicts random failures destroy the giant component at **f_c = 1 − 1/(κ − 1) = 0.47**.

| Strategy | Fraction of stops removed before the giant component falls below 50% |
|---|---|
| Random failure (mean) | 0.142 |
| Degree attack | 0.026 |
| Betweenness attack | 0.089 |
| Betweenness attack (recalculated) | 0.047 |
| Random failure on degree-preserving null | 0.282 |
| Configuration-model theory | 0.282 |

## Figures

- `fig1_network_betweenness.png`: network map coloured by betweenness
- `fig2_network_route_colours.png`: same network in NCT route colours
- `fig3_degree_distributions.png`
- `fig4_centrality_agreement.png`
- `fig5_robustness.png`
- `fig6_betweenness_vs_distance.png`

Data files: `network_statistics.csv`, `stop_centralities.csv`, `centrality_spearman.csv`, `robustness_curves.csv`, `results.json`.