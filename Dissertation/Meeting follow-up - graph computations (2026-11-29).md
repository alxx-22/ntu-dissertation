# Supervisor meeting follow-up: graph computations (29 November 2026)

Everything in the meeting notes has been computed on NCT's weekday timetable (Wednesday 25 November 2026). The computations are in `code/network_metrics.py` and the figures in `code/network_figures.py`; all outputs are in `outputs/network_metrics/`. The next steps in section 4 are suggestions only; none of them has been started.

## 1. Meeting notes and what was done

| Note from the meeting | What was done | Result |
| --- | --- | --- |
| Betweenness centrality of edges in shortest paths | Edge betweenness on the undirected graph, weighted by road distance (also by hops, and on the directed graph) | The Pryzm to Victoria Centre W1 link (0.27) and the Meadows to Trent Bridge links (Lammas Gardens, Eugene Gardens, Ryehill Street, Trent Bridge: about 0.25 each) lie on about a quarter of all stop-to-stop shortest paths. Very unequal (Gini 0.70) and only weakly related to buses per day (Spearman 0.27) |
| Bus stops within ten minutes' walking distance | Every pair of stops within 800 m (10 minutes at 4.8 km/h) along paths and pavements | 10,088 pairs, 8,301 of them not already joined by a bus link. Median walk 517 m; 1,464 of 1,496 stops have at least one; a typical stop has 11 others within 10 minutes |
| Walking over road data | OpenStreetMap extract for Nottinghamshire (Geofabrik, downloaded 29 Nov 2026): 438,541 path nodes; motorways and private paths excluded | 98.9% of Nottingham residents live within a 10-minute walk of an NCT stop and 81.1% within 5 minutes (median 249 m), using neighbourhood population-weighted centres |
| Weight the edges | Road distance between consecutive stops, measured along each route's path in `shapes.txt`; also scheduled minutes and buses per day | 710 km of bus links. Road distance is a median 1.04 times the straight line between stops |
| Undirected edges, and separate edges for each direction of bus travel | Two graphs on the same 1,496 stops | 1,911 undirected links and 2,670 directed links. Reciprocity is 0.57: 43% of directed links have no return link (one-way streets, loops, different routes each way) |
| Standard graph diameter, and the widest (weighted) diameter | Hop diameter and weighted diameters, undirected and on the directed graph's largest strongly connected component | Undirected: 102 stops; 61.6 km by road; 88 minutes by timetable. Directed: 115 stops; 65.3 km; 128 minutes. The ends are on route 1 (Loughborough) and county route 747; the road-distance diameter ends on route 90 at Newark |
| Strongly connected components | Strongly connected components of the directed graph | 3 components: one of 1,494 stops (99.9%) and two single stops, City Parliament St P3 and P5, departure stands that buses leave but never arrive at |
| Modularity of the graph | Leiden communities weighted by buses per day, compared with degree-preserving random rewiring and with NCT's colour corridors | 32 communities, Q = 0.90 (unweighted 0.93, against 0.78 ± 0.003 for rewired copies). NCT's 16 colour corridors, used as a partition, score Q = 0.80. Agreement with the communities: NMI 0.65, adjusted Rand 0.29 |
| Centrality measures | Degree, buses per day, betweenness (hops, road, time; directed), harmonic closeness, eigenvector, PageRank | Top-10 lists are in `results.json`. Betweenness by road and by time agree (Spearman 0.78); neither tracks buses per day (0.34 to 0.36). Eigenvector centrality localises on the city centre: 98% of stops score below 0.1% of the maximum (inverse participation ratio 0.11, against 0.0007 if spread evenly), so it is not a useful measure for this network |

## 2. What it shows

1. **One corridor carries the network.** Victoria Centre to the Meadows to Trent Bridge, continuing into West Bridgford (Radcliffe Road, Priory Road), carries about a quarter of all shortest paths. Everything travelling between north and south of the river has to cross there.
2. **Direction matters, but every stop is still reachable.** 43% of links are one-way, yet following bus directions 99.9% of stops can reach every other stop.
3. **Walking does not change the story.** With 10,088 walking links, betweenness rankings barely move (Spearman 0.87), the city centre's share of the top 50 stays at 14%, and walking carries only 4.8% of the shortest-path load. So the centre's low betweenness is structural (radial routes end there), not an artefact of missing walking transfers. That answers the question raised after the first-look results.
4. **The community structure is real.** Q = 0.93 against 0.78 for random graphs with the same degrees. The communities partly follow NCT's colour corridors (NMI 0.65).
5. **The weights change the answer.** By road distance the city-centre links top the edge-betweenness ranking. By travel time the ring road (Western Boulevard, Valley Road) and Trent Bridge do. Say which weight you use, and why.

## 3. Presentation focus (10 minutes, then 2 to 3 minutes of questions)

| Part (from your notes) | Time | Content |
| --- | --- | --- |
| Background | 1.5 min | Why Nottingham's buses; what a complex network is; the research questions |
| Network and dataset | 2 min | NCT's open timetable data; 1,496 stops; undirected and directed graphs; edges weighted by road distance; walking links from OpenStreetMap |
| Progress: the graph and its computations | 4.5 min | One slide summarising the measures (diameter, components, reciprocity, modularity), then the two figures below |
| Next stages | 1.5 min | Three or four items from section 4 |
| Summary | 0.5 min | The three or four points from section 2 |

**Graph A: `fig_edge_betweenness.png`, "A quarter of all shortest paths use one corridor".**

- **Say:** edge betweenness is the share of all stop-to-stop shortest paths, by road distance, that use a link. The darkest links run from Victoria Centre through the Meadows to Trent Bridge. The busiest links are elsewhere (Spearman 0.27 with buses per day), so structural importance is not the same as traffic. The reason is the River Trent: north–south journeys have to cross at Trent Bridge.
- **Likely question:** "Does that mean those links are overloaded?" No. Betweenness measures position, not passengers; checking it against demand is a next step.

**Graph B: `fig_communities.png`, "Network communities partly follow NCT's colour corridors".**

- **Say:** modularity Q measures how much more connected the groups are inside than chance would give. Q = 0.93 sounds very high, but sparse spatial networks score high anyway (0.78 for randomly rewired copies), so the gap is what matters. The communities match NCT's colours moderately well (NMI 0.65, rising to 0.68 in the core network of section 7): the branding mostly follows the network's structure, but corridors that share roads mix.
- **Likely question:** "Why compare with random graphs?" Because modularity has no absolute scale. The null model shows what to expect by chance, and modularity also has a known resolution limit.

**Research points for one sentence each:** directed graph (43% one-way, 99.9% strongly connected); diameter (102 stops, set by long county routes and school-time extensions, so it raises a data-cleaning choice); walking (99% of residents within 10 minutes, yet centrality barely changes).

With only 2 to 3 minutes for questions, have short answers ready for: why road distance rather than time; why 10 minutes (800 m); why include county routes; what modularity means.

The other two figures, `fig_walking_effect.png` and `fig_diameter.png`, make good backup slides for questions.

## 4. Suggested next steps (not started)

| # | Step | What it will do | Why it matters |
| --- | --- | --- | --- |
| 1 | Decide which services count, for example re-running without school-time extensions and county routes. **Done on 29 November: see section 7** | Re-runs every measure on the core city network as a sensitivity check | The diameter and the periphery are set by a few long routes, some with 2 or 3 trips a day; conclusions should not hinge on them |
| 2 | Add waiting time to bus and walking journeys (half the headway, or E[H²]/(2E[H]) at each boarding) | Makes walking-or-wait trade-offs realistic | At the moment changing buses is free, which flatters bus-to-bus transfers and may understate walking |
| 3 | Build networks by time of day and for Sunday | Repeats diameter, components and betweenness hour by hour | Sunday has 42% of weekday trips; tests whether the corridor stays critical when service thins |
| 4 | Trent minimum cut (maximum flow) | Counts the links and buses an hour crossing the river and finds the smallest cut | Backs the edge-betweenness finding with a theorem (max-flow min-cut) |
| 5 | Check the communities are stable (repeated Leiden runs, a sweep of the resolution, a stochastic block model) | Shows the communities are not an accident of one run | Needed before claiming the communities mean anything |
| 6 | Null-model ladder for robustness (hypothesis H1 in the research guide) | Rewires the network keeping degrees, then degree pairs, then geography | Explains why the real network is more fragile than random-graph theory predicts |
| 7 | Add the NET tram as a second layer, with its frequencies | A multilayer bus and tram graph | Earlier test: 16–36% more robust to random failures, with a second river crossing on the Clifton line |
| 8 | Compare edge betweenness with demand (census commuting flows) or live bus data | Sets structural importance against real use | Answers "but is it busy?" |
| 9 | Register for the Bus Open Data Service and record live bus positions (you need to create the account yourself) | Actual running times and delays | Needed for the traffic part of the dissertation |
| 10 | Write up the definitions and proofs: diameter, strongly connected components (Tarjan's algorithm), modularity and its null model, Brandes' algorithm for edge betweenness | Turns these computations into dissertation maths | Mathematical content is 60% of the module mark |

## 5. Method notes and caveats

- **Walking:** 80 m a minute (4.8 km/h), so 10 minutes = 800 m. Stops are snapped to the nearest path within 200 m; 21 stop points had no path that close and get no walking links.
- **Road distance:** each stop is placed on its route's path, moving forward only. 22 placements needed a wider search, 26 stop pairs came out at zero length and were skipped, and 10 links had no route path, so they use the straight line × 1.3.
- **Coverage:** uses neighbourhood (LSOA) population-weighted centres, so it is an approximation, not a count of addresses.
- **Walking with buses:** this test uses scheduled travel times with no waiting, which is generous to changing buses (step 2 fixes this).
- **Modularity:** Leiden is randomised. Seeds are fixed, but results vary slightly from run to run (step 5).
- **The diameter's ends:** Loughborough Endowed Schools (route 1, 3 trips a day reach it), Miners Welfare (county route 747) and Fernwood, Suthers School (route 90, Newark, 2 trips a day).

- **Corrected on 30 November.** Two neighbourhood centres and some stops had snapped onto small pieces of path not joined to the rest of the walking network, so they looked unreachable. Snapping now uses only the main connected piece: coverage rose from 97.9% to 98.9% and walking pairs from 10,016 to 10,088. Separately, the first look's "buses a day" at a stop added up the buses on all its links, which counts every bus passing through twice; it is now halved (busiest stops 1,140 a day, not 2,280), and the busy-against-betweenness scatter was redrawn. Rankings and correlations are unchanged.

## 6. Files

| File | Contents |
| --- | --- |
| `code/network_metrics.py` | All computations above; about 30 seconds to run |
| `code/network_figures.py` | The four figures, drawn from the outputs |
| `outputs/network_metrics/results.json` | Every number in this note |
| `outputs/network_metrics/stop_measures.csv` | One row per stop: all centralities, community, colour corridor, walking neighbours |
| `outputs/network_metrics/edges_undirected.csv` | One row per link: road length, buses per day, edge betweenness |
| `outputs/network_metrics/walking_links_10min.csv` | The 10,088 walking pairs with their walking distance |
| `outputs/network_metrics/coverage_lsoa.csv` | Walking distance to the nearest stop for each Nottingham neighbourhood |
| `outputs/network_metrics/stops_outside_largest_scc.csv` | The two departure stands |
| `outputs/network_metrics/bus_undirected.graphml`, `bus_directed.graphml` | The graphs, for Gephi or networkx |
| `outputs/network_metrics/fig_*.png` | Edge betweenness, communities, walking effect, diameter |
| `data/raw/osm_geofabrik/` | The OpenStreetMap extract (ODbL licence) |
| `code/service_sensitivity.py` | Step 1: full, NCT-only and core networks, and the cut-off sweep |
| `outputs/service_sensitivity/` | `variants.csv`, `sweep.csv`, `results.json`, `fig_service_sensitivity.png`, plus every output file for the NCT-only (`nct_only/`) and core (`core/`) networks |

## 7. Step 1 result: does the choice of services matter? (29 November 2026)

Mostly not. The corridor, the community structure, coverage and the walking result all survive. The diameter does not: it depends on which outlying routes are included, so quote it for a stated network and use the mean path length as the "typical size" instead.

Three versions of the network were compared:

- **Full:** every route in the feed.
- **NCT only:** drops county-council route 747 and Centrebus route 833, which together run 54 of the 4,966 weekday trips and are the only routes serving 85 stops.
- **Core:** NCT routes, keeping only links with at least 10 buses a day across both directions (about 5 each way), then the largest connected piece. This drops 100 stops served only by school-time extensions, terminus loops and similar, such as Beechdale Road (Trinity School), Adbolton Lane terminus and Blenheim Industrial Estate.

| Measure | Full | NCT only | Core |
| --- | --- | --- | --- |
| Routes, stops, links | 95, 1,496, 1,911 | 93, 1,411, 1,807 | 93, 1,311, 1,637 |
| Reciprocity; largest strongly connected component | 0.57; 99.9% | 0.56; 99.9% | 0.58; 99.2% |
| Diameter (stops) | 102 | 121 | 121 |
| Diameter by road; by time | 61.6 km; 88 min | 62.9 km; 93 min | 62.7 km; 94 min |
| Mean path length (stops) | 33.5 | 33.0 | 35.1 |
| Top link and its share of shortest paths | Pryzm to Victoria Centre W1, 0.27 | same, 0.28 | same, 0.29 |
| Top-20 links shared with the full network | 20 | 15 | 14 |
| Trent Bridge's rank (betweenness by road) | 2 | 3 | 3 |
| Edge betweenness against buses per day (Spearman) | 0.27 | 0.27 | 0.24 |
| Modularity Q, unweighted (rewired copies) | 0.93 (0.78) | 0.93 (0.78) | 0.93 (0.79) |
| Agreement with NCT's colours (NMI) | 0.65 | 0.65 | 0.68 |
| Residents within 10 and 5 minutes' walk of a stop | 98.9%, 81.1% | 98.9%, 81.1% | 98.4%, 79.0% |
| Walking links' effect on betweenness (Spearman) | 0.87 | 0.85 | 0.83 |

**What it shows.**

1. **The corridor finding is robust.** The same four links top the edge betweenness in every version (Pryzm to Victoria Centre W1, then Lammas Gardens, Eugene Gardens, Ryehill Street and Trent Bridge), and their share of shortest paths rises slightly as rare links go. The core network's ten most central stops are all on the centre and Meadows to Trent Bridge corridor.
2. **The diameter is the fragile measure.** Removing the two county routes lengthens the diameter from 102 to 121 stops, because they were shortcuts between outer branches. Its ends move to Oakland Grove and Fernwood, Great North Road (route 90 to Newark). By road it stays about 62–63 km.
3. **Community structure holds, and fits NCT's colours better in the core.** Q stays at 0.93 against 0.78–0.79 for rewired copies, and agreement with the colour corridors rises from 0.65 to 0.68 (adjusted Rand 0.29 to 0.34).
4. **The sweep (`fig_service_sensitivity.png`) shows where the network changes character.** Everything above holds up to a cut-off of about 20 buses a day. At 40 a day only 863 stops remain connected, Trent Bridge falls to 54th, and the top-20 links are almost all different. At 160 a day only 68 stops remain. That collapse is itself a percolation result: the frequent network is a much smaller, different object.

**Suggested choice for the dissertation.** Use the core network (NCT routes, links with at least 10 buses a day) as the main network, because it is regular service and every finding is stated for it. Report the full network as a sensitivity check. Agree the choice with your supervisor.

**New ideas this raised (not started).**
- **Frequency-threshold percolation.** Treat the cut-off as a control parameter and find where the giant component collapses, in the spirit of Li et al. (2015) on traffic. It needs a finer sweep between 20 and 80 buses a day.
- **Eigenvector localisation.** Eigenvector centrality concentrates on the dense centre. Martin, Zhang and Newman (2014, *Physical Review E* 90, 052808) explain this and propose a non-backtracking alternative. Check the reference before citing.
