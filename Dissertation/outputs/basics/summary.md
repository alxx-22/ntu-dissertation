# The first-run basics, with the smoothed link times

Written by `code/basics_figures.py`. Bus network in L-space: stops are vertices, consecutive stops on a trip are joined. Bus links are weighted by the smoothed scheduled times of `network_build.py`; the first look of 23 November used the timetable's whole minutes, so a quarter of links took 0 s. Measures in stops do not depend on the weights and match the first look.

## The graph

| Measure | Value |
| --- | --- |
| Stops (vertices) | 1,496 |
| Bus links (edges) | 1,911 (2,670 one-way links in the directed graph) |
| Links served in both directions | 759 (40%); the other 1,152 (60%) in one direction only. Reciprocity 0.57 |
| Mean degree | 2.55 (largest 9) |
| Mean of k² | 7.53 |
| Connected pieces | 1 (directed: 3 strongly connected pieces) |
| Mean clustering | 0.107 (transitivity 0.115) |

## Degrees against G(n, m)

G(n, m) with the same n and m has approximately Poisson degrees with mean 2m/n.

| Degree | Stops | Share | Poisson share |
| --- | --- | --- | --- |
| 0 | 0 | 0.0% | 7.8% |
| 1 | 17 | 1.1% | 19.9% |
| 2 | 943 | 63.0% | 25.4% |
| 3 | 353 | 23.6% | 21.6% |
| 4 | 117 | 7.8% | 13.8% |
| 5 | 34 | 2.3% | 7.0% |
| 6 | 16 | 1.1% | 3.0% |
| 7 | 6 | 0.4% | 1.1% |
| 8 | 6 | 0.4% | 0.3% |
| 9 | 4 | 0.3% | 0.1% |

## Paths and the diameter

Mean shortest path over all pairs of stops: 33.5 stops, 29.9 minutes, 13.2 km (undirected, no waiting time).

| Diameter | Length | From | To |
| --- | --- | --- | --- |
| In stops | 102 stops | Loughborough Endowed Schs | Miners Welfare |
| In minutes | 97.0 min | Loughborough Endowed Schs | Fernwood, Suthers School |
| In km | 61.6 km | Loughborough Endowed Schs | Fernwood, Suthers School |

## Betweenness by travel time

b(v) = Σ σ_st(v)/σ_st over pairs s, t, divided by (n − 1)(n − 2)/2: the share of shortest paths (in minutes) between other stops that pass through v.

| Rank | Stop | Betweenness | First look | Buses a day | Degree | km from the centre |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Western Blvd, Bluecoat Sch | 0.254 | 0.165 | 65 | 4 | 3.2 |
| 2 | Western Blvd, The Crown | 0.254 | 0.209 | 249 | 8 | 2.8 |
| 3 | Trent Bridge, Victoria Embknt | 0.251 | 0.268 | 804 | 6 | 1.7 |
| 4 | Valley Rd, Hucknall Rd | 0.236 | 0.178 | 69 | 4 | 3.8 |
| 5 | Western Blvd, Chalfont Drive | 0.226 | 0.154 | 58 | 3 | 3.0 |
| 6 | Western Blvd, Beechdale Rd | 0.225 | 0.155 | 29 | 2 | 2.9 |
| 7 | Cricket Ground | 0.225 | 0.240 | 424 | 3 | 2.1 |
| 8 | Aspley Gardens | 0.225 | 0.153 | 58 | 2 | 3.1 |
| 9 | Newlyn Drive | 0.213 | 0.160 | 33 | 2 | 3.2 |
| 10 | Western Blvd, Nuthall Rd | 0.213 | 0.160 | 65 | 3 | 3.2 |

- The busiest stops (Forest Recreation Ground, Huntingdon Street, Woodborough Road, 1,140 buses a day each) have betweenness 0.043, 0.025, 0.024.
- Spearman correlation of betweenness with buses a day: 0.33; with distance from the centre: -0.09; with betweenness in stops: 0.80; with the first look's betweenness: 0.91.
- Gini coefficient 0.68; 4.5% of stops have betweenness above 0.1.

Files: `stop_betweenness.csv` (every stop), `results.json`, `fig_betweenness_map.png`, `fig_busy_vs_betweenness.png`.
