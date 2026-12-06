# The first-run basics, with the smoothed link times

Written by `code/basics_figures.py`. Bus network in L-space: stops are vertices, consecutive stops on a trip are joined. Bus links are weighted by the smoothed scheduled times of `network_build.py`; the first look of 23 November used the timetable's whole minutes, so a quarter of links took 0 s. Measures in stops do not depend on the weights and match the first look.

## The graph

| Measure | Value |
| --- | --- |
| Stops (vertices) | 1,964 |
| Bus links (edges) | 2,474 (2,687 one-way links in the directed graph) |
| Links served in both directions | 213 (9%); the other 2,261 (91%) in one direction only. Reciprocity 0.16 |
| Mean degree | 2.52 (largest 10) |
| Mean of k² | 7.29 |
| Connected pieces | 1 (directed: 8 strongly connected pieces) |
| Mean clustering | 0.028 (transitivity 0.035) |

## Degrees against G(n, m)

G(n, m) with the same n and m has approximately Poisson degrees with mean 2m/n.

| Degree | Stops | Share | Poisson share |
| --- | --- | --- | --- |
| 0 | 0 | 0.0% | 8.1% |
| 1 | 12 | 0.6% | 20.3% |
| 2 | 1,323 | 67.4% | 25.6% |
| 3 | 367 | 18.7% | 21.5% |
| 4 | 189 | 9.6% | 13.5% |
| 5 | 36 | 1.8% | 6.8% |
| 6 | 20 | 1.0% | 2.9% |
| 7 | 10 | 0.5% | 1.0% |
| 8 | 2 | 0.1% | 0.3% |
| 9 | 3 | 0.2% | 0.1% |
| 10 | 2 | 0.1% | 0.0% |

## Paths and the diameter

Mean shortest path over all pairs of stops: 34.2 stops, 32.3 minutes, 13.7 km (undirected, no waiting time).

| Diameter | Length | From | To |
| --- | --- | --- | --- |
| In stops | 102 stops | Loughborough Endowed Schs | Miners Welfare |
| In minutes | 101.6 min | Loughborough Endowed Schs | Fernwood, Great North Rd |
| In km | 63.7 km | Loughborough Endowed Schs | Fernwood, Suthers School |

## Betweenness by travel time

b(v) = Σ σ_st(v)/σ_st over pairs s, t, divided by (n − 1)(n − 2)/2: the share of shortest paths (in minutes) between other stops that pass through v.

| Rank | Stop | Betweenness | First look | Buses a day | Degree | km from the centre |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Western Blvd, Bluecoat Sch | 0.255 | 0.248 | 65 | 6 | 3.2 |
| 2 | Valley Rd, Edwards La | 0.224 | 0.207 | 68 | 6 | 3.9 |
| 3 | Western Blvd, Chalfont Drive | 0.223 | 0.166 | 58 | 4 | 3.0 |
| 4 | Aspley Gardens (2) | 0.222 | 0.082 | 29 | 2 | 3.1 |
| 5 | Newlyn Drive | 0.216 | 0.207 | 33 | 2 | 3.2 |
| 6 | Radford Road | 0.216 | 0.207 | 65 | 4 | 3.4 |
| 7 | Western Blvd, Nuthall Rd | 0.216 | 0.207 | 33 | 2 | 3.2 |
| 8 | Newport Drive | 0.215 | 0.206 | 33 | 2 | 3.3 |
| 9 | Trent Bridge, Victoria Embknt | 0.188 | 0.188 | 401 | 5 | 1.7 |
| 10 | Western Blvd, The Crown | 0.186 | 0.071 | 125 | 4 | 2.8 |

- The busiest stops (Woodborough Road (2), 999 buses a day each) have betweenness 0.020.
- Spearman correlation of betweenness with buses a day: 0.25; with distance from the centre: -0.12; with betweenness in stops: 0.60; with the first look's betweenness: 0.91.
- Gini coefficient 0.70; 3.0% of stops have betweenness above 0.1.

Files: `stop_betweenness.csv` (every stop), `results.json`, `fig_betweenness_map.png`, `fig_busy_vs_betweenness.png`.
