# First look: NCT bus network as a complex network

Timetable: NCT open GTFS (downloaded 23 Nov 2026), service day **Wednesday 25 November 2026** (4,966 trips on 95 routes). Operators in the feed: Nottinghamshire County Council, Centrebus (North), Nottingham City Transport LTD. Stop points with the same name within 200 m are merged into one node.

Trips per day this week: Mon 23 Nov: 4,966, Tue 24 Nov: 4,966, Wed 25 Nov: 4,966, Thu 26 Nov: 4,966, Fri 27 Nov: 4,966, Sat 28 Nov: 4,059, Sun 29 Nov: 2,106

## Network statistics

| | nodes | edges | mean degree | max degree | components | giant fraction | diameter | avg path length | avg clustering | transitivity | assortativity | global efficiency |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L-space (stops merged) | 1,496 | 1,911 | 2.555 | 9 | 1 | 1.000 | 102 | 33.509 | 0.107 | 0.115 | 0.008 | 0.044 |
| Erdős–Rényi null (same N, M) | 1,496 | 1,911 | 2.555 | 9 | 134 | 0.899 | 18 | 7.518 | 0.001 | 0.001 | -0.005 | 0.117 |
| Degree-preserving null | 1,496 | 1,911 | 2.555 | 9 | 1 | 1.000 | 23 | 9.952 | 0.001 | 0.001 | 0.002 | 0.111 |
| L-space (no merging) | 2,414 | 2,708 | 2.244 | 9 | 1 | 1.000 | 111 | 37.102 | 0.007 | 0.011 | 0.076 | 0.037 |
| L-space (also merge any stops within 100 m) | 1,172 | 1,435 | 2.449 | 7 | 1 | 1.000 | 97 | 30.463 | 0.111 | 0.149 | 0.163 | 0.048 |
| P-space | 1,496 | 60,116 | 80.369 | 392 | 1 | 1.000 | 5 | 2.668 | 0.863 | 0.612 | -0.048 | 0.416 |
| C-space (routes) | 95 | 1,295 | 27.263 | 58 | 1 | 1.000 | 4 | 1.886 | 0.735 | 0.683 | 0.203 | 0.616 |

Null-model rows are means over 20 random graphs. 2 stop(s) had placeholder coordinates (0, 0) in the feed: Kevin Road, Humberston Road. They were given the position of the same-named stop opposite.

**Small world?** In L-space (stop to stop), clustering is 117× the random value but paths are 4.5× *longer* (σ = 26.1 only looks large because random clustering is tiny). So the stop-level network is a spatial, branching network, **not** a small world. In P-space (who can reach whom without changing bus), the average journey needs **1.67 changes**, at most 4, with clustering 0.86. That is the small-world view of the same system.

## Most central stops (L-space, travel-time betweenness)

| Rank | Stop | Betweenness | Buses/day | Degree | km from centre |
|---|---|---|---|---|---|
| 1 | Trent Bridge, Victoria Embknt | 0.268 | 804 | 6 | 1.7 |
| 2 | Cricket Ground | 0.240 | 424 | 3 | 2.1 |
| 3 | Lammas Gardens | 0.214 | 740 | 4 | 1.1 |
| 4 | Eugene Gardens | 0.213 | 740 | 3 | 1.3 |
| 5 | Ryehill Street | 0.212 | 372 | 2 | 1.5 |
| 6 | Western Blvd, The Crown | 0.209 | 249 | 8 | 2.8 |
| 7 | Popham Street | 0.198 | 129 | 3 | 0.6 |
| 8 | Canal Street | 0.196 | 129 | 3 | 0.7 |
| 9 | Priory Road | 0.196 | 43 | 4 | 3.5 |
| 10 | Radcliffe Road, Cyril Road | 0.191 | 43 | 3 | 3.1 |

## Busiest stops (buses per day through the stop)

| Rank | Stop | Buses/day | Betweenness |
|---|---|---|---|
| 1 | Forest Recreation Ground | 1,140 | 0.045 |
| 2 | Woodborough Road | 1,140 | 0.027 |
| 3 | Huntingdon Street | 1,140 | 0.028 |
| 4 | Mansfield Rd, Redcliffe Rd | 883 | 0.042 |
| 5 | Pryzm | 863 | 0.122 |
| 6 | Trent Bridge, Victoria Embknt | 804 | 0.268 |
| 7 | Eugene Gardens | 740 | 0.213 |
| 8 | Lammas Gardens | 740 | 0.214 |
| 9 | Forest Road | 702 | 0.000 |
| 10 | City, Victoria Centre J1 | 696 | 0.001 |

**Sensitivity check:** top-10 betweenness stops under other stop-merging rules.

- Also merge any stops within 100 m: County Hall; City, Elite E1; Arkwright Street; Nottingham Station S2; Canal Street; Popham Street; Priory Road; Woodborough Road; Lwr Parliament St, Boston St; Woodland Road
- No merging (every stop point separate): Canal Street; Popham Street; Tollhouse Hill; Belward Street, Ice Arena; Trent Bridge, Victoria Embknt; Medical School; Pryzm; Wollaton Street; Radcliffe Road, Cyril Road; City, Maid Marian Way M2

Betweenness is very unequal: Gini coefficient **0.66**. Spearman correlation between betweenness and distance from Old Market Square: **-0.09**.

## Robustness (L-space giant component)

Degree moments: ⟨k⟩ = 2.55, ⟨k²⟩ = 7.53, κ = ⟨k²⟩/⟨k⟩ = 2.95. Configuration-model theory predicts random failures destroy the giant component at **f_c = 1 − 1/(κ − 1) = 0.49**.

| Strategy | Fraction of stops removed before the giant component falls below 50% |
|---|---|
| Random failure (mean) | 0.112 |
| Degree attack | 0.033 |
| Betweenness attack | 0.057 |
| Betweenness attack (recalculated) | 0.048 |
| Random failure on degree-preserving null | 0.287 |
| Configuration-model theory | 0.291 |

## Figures

- `fig1_network_betweenness.png`: network map coloured by betweenness
- `fig2_network_route_colours.png`: same network in NCT route colours
- `fig3_degree_distributions.png`
- `fig4_centrality_agreement.png`
- `fig5_robustness.png`
- `fig6_betweenness_vs_distance.png`

Data files: `network_statistics.csv`, `stop_centralities.csv`, `centrality_spearman.csv`, `robustness_curves.csv`, `results.json`.