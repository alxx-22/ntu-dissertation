# Supervisor meeting notes: the presentation

These are the notes from the latest supervisor meeting, the one after the meeting covered by `Meeting follow-up - graph computations (2026-11-29).md`. They are the backbone of the presentation on **Monday 7 December 2026**: 7 slides, 10 minutes, then 2–3 minutes of questions. Typed up on 3 December 2026; the meeting date still needs adding.

## 1. The notes, word for word

> Weights context, 10 mins foot as we did, for buses, times between stops  
> Erdos-rennyi graph, number of edges, not probability of edges, compare all analysis of normal graph vs ER graph Configuration graph will build same degrees but randomly connect again.
>
> Configuration cut ALL edges and random reconnection, possibility of loops, on one space two space, markov chain approach, or swap them, take 10 random graphs of conversational graph using markov chain approach and run all of same test,
>
> 7 slides
>
> What analysis do we actually want to do, modularity, average shortest path, modularity communities split out vs regions of cities, split city into different regions, to split graph, assign vertex to region, modularity score of each partition, then add in walking data, further connections via footpaths, directed case, quotient graph, treat each modula as a vertex basically higher level graph weighted by the lower level modularity score. Methods for computing communities, vains method? With and without walking network. Commute communities using vains and compare with communities of bus network.

## 2. What the shorthand means

Clarified by the student on 3 December:

- **Weights:** weight edges by time. Walking links are the same as before (up to 10 minutes on foot, so 800 m at 80 m a minute). Bus links get the scheduled time between consecutive stops.
- **"Number of edges, not probability of edges":** the Erdős–Rényi model G(n, m). It keeps exactly n = 1,496 stops and m = 1,911 links, and every graph with that n and m is equally likely. The other version, G(n, p), joins each pair with probability p, so the number of links varies.
- **"Conversational graph":** the configuration graph (configuration model).
- **"Modula":** a module, meaning a community.
- **"Vains method":** the Louvain method. The existing results use Leiden, so compare the two.

Three notes were unclear. Their status after the student's answers of 3 and 4 December (results in sections 6 and 7):

- **"On one space two space":** reading A recommended on 4 December (section 6a). It is on slide 3; reading B is backup slide 9.
- **Quotient graph:** the first reading, with plain link counts as weights. Done (section 6b).
- **Regions:** regions built around commuter destinations (university campuses, the Lace Market, large office areas, hospitals, shopping areas). First built from OpenStreetMap (section 6c). On 4 December the student asked for an official dataset instead of our picks, so the destinations now come from the ONS 2011 Census workplace zones (section 7). The districts, MSOAs and k-means regions stay as comparisons.

The original table of readings:

| Note | Best reading | Other possible reading |
| --- | --- | --- |
| "possibility of loops, on one space two space" | The two kinds of loop that stub matching can create: a loop on **one** vertex (a self-loop) and a loop through **two** vertices (a double edge). This fits the sentence: cutting every edge and rejoining the ends at random can do both. | L-space and P-space. The supervisor would then want the null models in P-space (stops joined if one route serves both) as well as L-space |
| "quotient graph … weighted by the lower level modularity score" | Louvain's aggregation step. Each community becomes one vertex. The edge between two communities is weighted by the bus links (or buses a day) between them, and a self-loop holds the links inside. Each vertex carries its community's share of the modularity, Q_c = l_c/m − (d_c/2m)², and these shares add up to Q. | Weight each edge between communities c and d by its modularity-matrix entry B_cd = e_cd − a_c a_d, meaning how much more the two are linked than chance. Merging c and d changes Q by 2B_cd. |
| "regions of cities" | Official areas at two scales. Local authority districts (Nottingham, Rushcliffe, Gedling, Broxtowe and so on) cover the whole network, and census areas (MSOAs, about 7,000 residents each) give a finer split. The data for both is already in the repo. A third, purely geographic split as a baseline: k-means clusters of the stop positions, with as many clusters as there are communities. | City wards or postcode districts (NG1, NG2, …). These need a small download from the ONS. |

## 3. The tasks and where each one stands

Status as of 3 December 2026, before this week's new analyses. File paths are relative to `Dissertation/`.

| # | Task | Status | What already exists | What is missing |
| --- | --- | --- | --- | --- |
| 1 | **Time weights.** Walking links up to 10 minutes on foot; bus links by scheduled time between stops | Partly done | `network_metrics.py` gives every bus link its median scheduled time and every walking link its walking time. The combined bus-and-walking graph is used for betweenness only: rankings barely move (Spearman 0.87) and walking carries 4.8% of the shortest-path load. Diameter by time: 88 min undirected, 128 min directed (`outputs/network_metrics/results.json`) | The mean shortest path in minutes, and time weights in the comparisons with random graphs. **New problem found on 3 Dec:** the timetable gives whole minutes, so 26% of bus links have a scheduled time of 0 s (the median is 60 s). They need fixing first |
| 2 | **Erdős–Rényi G(n, m)**, and every analysis compared with it | Partly done | 20 samples in the first look, with hop statistics only (`outputs/first_look/network_statistics.csv`): mean path 7.5 stops (real 33.5), diameter 17.9 (real 102), 134 components (real 1), clustering 0.001 (real 0.107) | Modularity, betweenness, robustness and time-weighted paths, all on the same 10 samples |
| 3 | **Configuration model by stub matching**: cut every edge into two half-edges and rejoin the ends at random. Every stop keeps its degree, but self-loops and double edges can appear | Not started | The theory is ready. With ν = Σk(k−1)/Σk = 1.95, expect ν/2 = 0.97 self-loops and ν²/4 = 0.95 double edges, and P(no loops at all) ≈ e^(−ν/2−ν²/4) = 0.15 | Simulate it and check the counts against the theory |
| 4 | **Configuration model by the Markov-chain method**: swap the ends of two edges, many times. Take **10 samples and run every test** | Partly done | 20 swap samples in the first look, with hop statistics only: mean path 9.95, diameter 23.3. Modularity on 10 rewired copies: Q = 0.782 ± 0.003, against 0.929 for the real network (`outputs/network_metrics/results.json`). Robustness on 1 rewired copy: the network halves after removing 28.7% of stops at random, against 11.2% for the real network and 29.1% from theory (`outputs/first_look/results.json`) | One set of 10 swap samples through the full battery of tests |
| 5 | **7 slides** | In progress | Outline in `presentation/outline - 7 slides.md` | The slides themselves, once the format is chosen |
| 6 | **Modularity** | Done (Leiden) | Weighted by buses a day: 32 communities, Q = 0.904. Unweighted: 35 communities, Q = 0.929. NCT's 16 colour corridors used as a partition: Q = 0.803; their match with the communities is NMI 0.65, ARI 0.29 (`outputs/network_metrics/results.json`, `fig_communities.png`) | Louvain (task 12) and the random-graph comparison for ER (task 2) |
| 7 | **Average shortest path** | Done in stops | 33.5 stops undirected, 38.2 directed (largest strongly connected part) | The mean shortest path in minutes, by bus and by bus plus walking |
| 8 | **Communities against regions of the city**: put each stop in a region, then find the modularity of each partition and its match with the communities | Not started | Population-weighted centres for LSOAs (2021) and MSOAs (2011), and each LSOA's local authority from the 2025 deprivation file, all in `data/raw/` | Everything. The choice of regions needs confirming (section 2) |
| 9 | **Add walking**: footpath links between stops, then redo the communities | Partly done | 10,088 walking links within 10 minutes, 8,301 of them not already bus links (`outputs/network_metrics/walking_links_10min.csv`) | Communities with walking links |
| 10 | **Directed case** for communities | Not started | The directed graph exists: 2,670 links, reciprocity 0.57, 99.9% of stops in one strongly connected component | Directed modularity and communities |
| 11 | **Quotient graph**: each community becomes one vertex of a higher-level graph | Not started | — | Waiting for the weighting to be confirmed (section 2) |
| 12 | **Community methods**: Louvain and Leiden, with and without walking | Partly done | Leiden only (task 6) | Louvain, compared with Leiden on the same graphs |
| 13 | **Commuting communities**: Louvain on census commuting flows, compared with the bus network's communities | Not started | 2011 census travel to work, MSOA to MSOA by mode (`data/raw/census_od_2011/wu03ew_msoa.zip`). `layer_tests.py` part B already reads it: 76 MSOAs near a stop, 31,905 bus commuters, bus 22% of commuting in that area | The commuting network, its communities and the comparison |

## 4. Notes on method

- **Time weights are for distances, not for modularity.** Shortest paths, diameter and betweenness need a length, so minutes are right for them. Modularity reads a weight as the strength of a tie: a link with weight 2 counts as two links. Weighting by minutes would make slow links look like strong ties. So the communities are found unweighted, which is the main result, with buses a day and 1/time as checks.
- **Weights on random graphs.** ER and configuration graphs have no timetable. To compare time-weighted results, the real bus-link times are shuffled at random onto the random graph's edges. The same times are then placed at random.
- **The Markov-chain method.** Each step picks two edges, a–b and c–d, and rewires them to a–d and c–b. The step is rejected if it would create a self-loop or a double edge. Every swap can be undone with the same probability, so the chain's long-run distribution is uniform over the simple graphs it can reach. The rule of thumb is about 10m swaps. A check: after that many, almost none of the original links survive.
- **A second way to get exactly uniform samples**, as a check on the chain: use stub matching and keep only the samples with no loops. Each simple graph arises from the same number of stub matchings (the product of k_i! over the stops), so the kept graphs are exactly uniform. About 1 in 7 attempts succeeds here (task 3).

## 5. Results of 3 December, and the new status of each task

The scripts are `code/null_models.py`, `code/communities.py` and `code/presentation_figures.py`. Each output folder's `summary.md` has the full tables. Each random-graph value is the mean of 10 samples; the spread across samples is small (see the summaries).

| # | Task | Now | Key numbers | Where |
| --- | --- | --- | --- | --- |
| 1 | Time weights | **Done** | The rounding is fixed: each trip's minutes are spread along the road distance. Links under 10 s fall from 26% to 0.3%; the median speed is 21 km/h. Mean journey time between all pairs of stops: 39.3 min by bus in the direction of travel, 34.4 min with walks of up to 10 minutes, and 29.9 min ignoring direction (no waiting time included) | `outputs/null_models/summary.md` |
| 2, 4 | Every test on 10 ER and 10 configuration (Markov-chain) graphs | **Done** | Real against ER and configuration: mean path 33.5 against 7.5 and 9.9 stops, or 29.9 against 6.4 and 8.6 min; diameter 102 against 18 and 22 stops; clustering 0.107 against 0.001; Louvain Q 0.927 against 0.711 and 0.767; share of shortest paths on the busiest link 0.23 against 0.03 and 0.05; algebraic connectivity 0.0008 against 0.06 and 0.045; random failures needed to halve the network 0.11 against 0.31 and 0.29 (theory 0.29) | `outputs/null_models/` (`fig_battery.png`, `fig_robustness.png`) |
| 3 | Stub matching | **Done** | 20,000 simulations against the theory: 0.969 self-loops (0.974), 0.948 double links (0.947), P(simple) 0.148 (0.146). Ten exactly uniform simple graphs, from stub matching with rejection, agree with the Markov chain on every measure. The chain loses the original links as e^(−2t) for t swaps per link | `fig_stub_matching.png`, `fig_swap_convergence.png` |
| 6, 12 | Louvain against Leiden | **Done** | Unweighted: Louvain Q 0.927 with 34 communities, Leiden 0.929 with 37. They agree at NMI 0.89 on the real network but only 0.53–0.59 on random graphs: real communities are found whichever method is used. No community is disconnected under either method | `outputs/communities/` (`fig_louvain_vs_leiden.png`) |
| 7 | Average shortest path | **Done** | See tasks 1 and 2 | — |
| 8 | Regions | **Done; regions around commuter destinations added in section 6c** | Districts keep 96.8% of links inside, but chance alone would put 33.1% inside because Nottingham city is half the network, so Q = 0.637 (the most possible with these sizes is 0.669). MSOAs: Q 0.758 (83 areas). 34 k-means regions: Q 0.872, 94% of the communities' 0.927. NMI with the communities: districts 0.49, MSOAs 0.75, k-means 0.75 | `fig_regions.png`, `district_contributions.csv` |
| 9 | Walking | **Done** | With 10-minute walks: 22 communities (34 without), Q 0.853, NMI 0.79 with the bus-only communities. The city centre becomes one community. With 5-minute walks: 35 communities, NMI 0.84 | `fig_walking_communities.png` |
| 10 | Directed | **Done** | Directed Louvain: Q 0.916 with 30 communities, NMI 0.85 with the undirected ones. The undirected communities score 0.913 on directed modularity, so direction changes little | `outputs/communities/summary.md` |
| 11 | Quotient graph | **Done** (section 6b) | Link counts as weights, self-loops for internal links, Q_c on each vertex; Q is kept exactly | `outputs/quotient_graph/` |
| 13 | Commuting communities | **Done** | Bus commuters (2011, 32,899 journeys between 84 MSOAs): 5 communities, but weak (Q 0.11), because flows converge on the city centre. At the same scale (5 bus communities) the NMI is 0.52; 5 k-means regions give only 0.41, so bus commuting follows the bus network more than plain geography. All commuters: Q 0.22, NMI 0.49 against 0.55 for k-means | `fig_commuting.png`, `msoa_commuting_communities.csv` |
| 5 | Slides | **Done (4 Dec); rebuilt on 6 Dec from the student's flight notes:** PowerPoint, 9 talk slides plus 11 backups, every formula in LaTeX, speaker notes timed at 9:30. The 7-slide version (sections 7 and 8 below) is replaced; the student chose 9 slides | — | `presentation/Nottingham buses against random graphs - 9 slides.pptx`; plan in `presentation/outline - 9 slides.md` |

Caveats to say out loud:

- There is no waiting or transfer time, so changing buses is free.
- The census flows are from 2011. The 2021 census was taken during lockdown.
- Stops are placed in areas by the nearest population-weighted centre, not by boundaries.
- Modularity is high for any sparse spatial graph, which is why every Q above is compared with random graphs or with geographic splits.

## 6. Results of 3 December, part 2: the three answers

Scripts: `code/null_models_pspace.py`, `code/quotient_graph.py`, `code/osm_extract.py` and `code/target_regions.py`. Each output folder has a `summary.md` with the full tables.

### 6a. "On one space two space": both readings, with this network's numbers

**Reading A: the two kinds of loop that stub matching makes.** A loop on **one** stop is a self-loop. A loop through **two** stops is a double link. In L-space (the network used everywhere), ν = Σk(k−1)/Σk = 1.95, so a random matching has 0.97 self-loops and 0.95 double links on average, and 15% of matchings come out simple. Slide 3 already covers this, so nothing more needs running.

**Reading B: L-space and P-space.** In L-space, stops are joined when they are consecutive on a trip (1,911 links). In P-space, stops are joined when one route serves both (60,116 links: each of the 95 routes is a clique of 12 to 94 stops). A path of k links in P-space means k − 1 changes of bus. The same comparison, redone in P-space (`outputs/null_models_pspace/`):

| P-space measure | Real | ER G(n, m) | Configuration (swaps) |
| --- | --- | --- | --- |
| Mean shortest path (links) | 2.67 (1.67 changes) | 1.96 | 2.00 |
| Pairs of stops reachable with at most one change | 39% | 99% | 95% |
| Mean clustering | 0.86 | 0.05 | 0.10 |
| Louvain Q (communities) | 0.71 (9) | 0.10 (8) | 0.09 (9) |

- P-space is a small world: paths are only 1.36 times the random value, while clustering is 16 times higher. L-space is not: its paths are 4.4 times the random value (`fig_small_world.png`).
- Stub matching fails in P-space. With ν = 111, every sample has about 56 self-loops and 3,090 double links, and P(simple) ≈ e^(−ν/2−ν²/4) ≈ 10^−1,369. Deleting the loops loses 4.9% of the links, and 8.1% for the busiest tenth of stops, so the degrees are not kept. Only the swap method works there. The exact means, ΣC(k,2)/(2m−1) = 55.6 and 3,089, match the simulation (55.1 and 3,087 over 500 samples).
- An extra null model, the route shuffle, keeps every route's length and every stop's number of routes. It keeps the cliques, and with them most of the clustering (0.70). But Q falls to 0.25 and the mean path to 1.94, so the long paths and the strong communities come from which stops the routes share. That is geography.
- The 9 P-space communities agree with the 34 L-space communities at NMI 0.59, and with NCT's colour corridors at 0.66.

Both readings fit the talk: A on slide 3, and B as one line on slide 4 or a backup slide.

**Recommendation (4 December): reading A.** The phrase comes between "possibility of loops" and "markov chain approach", so it describes what stub matching does. In random-graph theory the self-loops and double links are the 1-cycles and 2-cycles, whose numbers are approximately Poisson with means ν/2 and ν²/4, and slide 3 checks exactly that against 20,000 simulations. Reading B is kept as backup slide 9, so either meaning is covered if the supervisor asks.

### 6b. Quotient graph (link counts as weights)

- **Q is kept exactly**: 0.927373 for the partition and for the quotient graph with each vertex on its own (bus), and 0.853058 with walking. The reason: each vertex's strength is 2l_c + Σ_d e_cd = d_c, and the total weight is m.
- Bus network: 34 vertices and 54 edges. 39 of the 54 neighbouring pairs share a single link. The quotient graph has diameter 7 and a mean path of 3.33 communities, with 21 independent cycles. **The hub is the City centre community** (80 stops, 7 neighbours, betweenness 0.39). Communities are named after the OpenStreetMap place nearest to most of their stops.
- **Every merge lowers Q**: ΔQ = e_cd/m − d_c d_d/(2m²) < 0 for all 54 pairs. The closest is −2.9 × 10⁻⁶ (Stapleford/Bramcote with Chilwell/Bramcote: 1 shared link, 1.0 expected). Two typical communities would need more than 3.3 shared links to merge, and most pairs share 1 or 2. The threshold d_c d_d/2m depends on the size of the whole network, not just on the two communities. That is the mechanism behind modularity's resolution limit.
- **Hierarchy**: in one Louvain run the levels go 1,496 stops → 576 → 217 → 74 → 37 communities, with Q 0.549 → 0.811 → 0.909 → 0.925. Each level is the quotient graph of the one before.
- With walking: 22 vertices and 37 edges. The City centre community holds 19.6% of Q, and the hub is the Wollaton Park community.
- Figure: `outputs/quotient_graph/fig_quotient_graph.png`.

### 6c. Regions around commuter destinations

*Replaced on 4 December by the official destinations in section 7. Kept as a check: the two sets of catchments agree at NMI 0.71, and the conclusion is the same.*

- **64 destinations** from OpenStreetMap, chosen by fixed rules, each with a stop within 500 m. They form **41 zones**, joining any closer than 500 m. The rules: university campuses ≥ 3 ha, hospitals ≥ 5 ha, shopping centres ≥ 1 ha, retail parks ≥ 2.5 ha, business parks ≥ 5 ha, office buildings with a footprint ≥ 0.2 ha, and colleges ≥ 1 ha, plus the Lace Market and the city and town centres as shopping areas. The city-centre zone holds 15 of them: the Lace Market, Victoria Centre, NTU City Campus, Unity Square and others. **The student should check the list** (`outputs/target_regions/commuter_targets.csv`).
- **Check against the 2011 census**: 16 of the 20 biggest workplace MSOAs near the network have a destination within 1 km (85% of their workers). Three of the misses are in Loughborough and North West Leicestershire, outside the OpenStreetMap extract (Nottinghamshire only); the fourth is Rushcliffe 007.
- **Catchments**: each stop joins the zone it reaches soonest by bus and walking, with no waiting time. Median time to the nearest destination 5.2 min; 93% of stops within 15 min; median 19.2 min to the city-centre zone.
- **Against the communities**:

| Partition | Parts | Q (bus) | NMI with the communities |
| --- | --- | --- | --- |
| Louvain communities | 34 | 0.927 | 1 |
| Destination catchments, by travel time | 40 | 0.862 | 0.74 |
| Destination catchments, by straight line | 41 | 0.832 | 0.72 |
| k-means regions | 41 | 0.880 | 0.75 |

- Message: the communities do not follow where commuters go any more than they follow plain geography. Catchments drawn in travel time fit the network better than straight-line ones, so the bus network does shape them.
- Figures: `outputs/target_regions/fig_commuter_targets.png` (the destinations) and `fig_target_regions.png` (catchments, communities and k-means side by side).

## 7. Results of 4 December: official commuter destinations, and the slides

Scripts: `code/get_census_workplaces.py` (downloads the data) and `code/workplace_regions.py`. Data in `data/raw/census_workplace_2011/`, results in `outputs/workplace_regions/` (`summary.md` has the full tables).

**The data, all from the Office for National Statistics (Open Government Licence v3.0):**

- **2011 Census workplace zones (WZs):** the census's unit for where people work, about 200 to 625 workers each, smaller where jobs are dense. There are 909 of them around the network.
- **Table WP703EW:** everyone who works in each WZ, by how they travel there. Commuters are all workers minus those working mainly at home: 466,099 workers in the 909 zones.
- **The Classification of Workplace Zones (COWZ):** what kind of place each WZ is, for example G2 "Healthcare and public administration", G3 "Large scale education", B2 "Administrative centres" or A5 "Shop until you drop".

**The rule:** a destination is a WZ with at least 750 commuters and a stop within 500 m of its outline; touching ones are merged. That gives **55 WZs in 36 destinations**, holding 28% of the commuters and 32% of the bus commuters who work near the network. The biggest are QMC and University Park (13,717 commuters), the ng2 Business Park and Castle Marina (9,693), the city-centre offices labelled College City Hub & Capital One (8,303), City Hospital (7,640) and Victoria Centre (3,165, of whom 53% come by bus). Names are labels only: the biggest OpenStreetMap site in the zone, otherwise the House of Commons Library's MSOA name.

**Catchments:** each stop joins the destination it reaches soonest by bus and walking (no waiting). Median 3.9 min to the nearest destination; 88% of stops within 15 min. The two Loughborough destinations are no stop's nearest, so 34 of the 36 get stops.

| Partition | Parts | Q (bus) | NMI with the communities |
| --- | --- | --- | --- |
| Louvain communities | 34 | 0.927 | 1 |
| Catchments, by travel time | 34 | 0.831 | 0.73 |
| Catchments, by straight line | 35 | 0.807 | 0.71 |
| k-means regions | 36 | 0.874 | 0.74 |
| Louvain at resolution 1.08 (36 communities) | 36 | 0.927 | 0.91 |
| Catchments of the OpenStreetMap destinations (section 6c) | 40 | 0.862 | 0.74 |

**Does the 750 matter?** No. For every threshold from 500 to 1,500 commuters (13 to 50 destinations), k-means scores at least as high a Q as the catchments (0.84–0.88 against 0.80–0.83), and both match the communities about equally (NMI 0.65–0.76).

**Message:** the communities follow geography, not where people work. Catchments drawn in travel time fit the network better than straight-line ones (0.83 against 0.81), so the bus network does shape them, but plain distance clusters do better still.

**The slides:** `presentation/Nottingham buses against random graphs - 7 slides.pptx`, PowerPoint as the student chose. Slides 1–7 follow `presentation/outline - 7 slides.md`; slides 8–11 were backups (edge betweenness, P-space, random failures, references). **Rebuilt later the same day: see section 8.** Each slide's speaker notes give the script and timing, and `presentation/deck/previews/` has a picture of every slide. Still to do by the student: their name and the supervisor's on slide 1, and checking every reference.

## 8. Results of 4 December, part 2: the first-run basics, NCT's colour lines, and the new running order

The student asked for the first-run basics (the graph itself, the diameter, betweenness) at the start of the talk, then NCT's colour lines against the communities and the commuting zones. Scripts: `code/basics_figures.py` (results in `outputs/basics/`) and `code/colour_lines.py` (results in `outputs/colour_lines/`). Each folder has a `summary.md` with the full tables.

### 8a. The first-run basics, redone with the smoothed times

The first look of 23 November weighted each link by the timetable's whole minutes, so a quarter of links took 0 s. Measures counted in stops do not change; measures in minutes do.

- **The graph:** 1,496 stops and 1,911 links. 1,152 links (60%) are served in one direction only. Mean degree 2.55, largest 9. 63% of stops have exactly two neighbours, against 25% in G(n, m) with the same n and m (Poisson with mean 2m/n): the network is chains along roads.
- **Diameter:** 102 stops (Loughborough Endowed Schools to Miners Welfare). In minutes 97 min and in km 61.6 km, both Loughborough to Fernwood. The 88 min in section 3 used the whole minutes. Mean shortest path: 33.5 stops, 29.9 min, 13.2 km.
- **Betweenness by travel time,** b(v) = Σ σ_st(v)/σ_st over pairs of other stops, divided by (n − 1)(n − 2)/2. Two corridors now tie at about 0.25: the ring road (Western Boulevard 0.254, Valley Road 0.236) and Trent Bridge (0.251). In the first look Trent Bridge led (0.27, then the Cricket Ground at 0.24) and the ring-road stops were at 0.15–0.21; the two rankings still agree closely (Spearman 0.91).
- **Central is not busy:** the three busiest stops (Forest Recreation Ground, Huntingdon Street, Woodborough Road, 1,140 buses a day each) have betweenness 0.043, 0.025 and 0.024. Spearman correlation with buses a day: 0.33. Betweenness is very unequal (Gini 0.68).

### 8b. NCT's colour lines as a partition

Each stop takes the colour of the route that calls there most often. That gives 15 colours plus one "no colour" class: the 393 stops whose main route has no colour (county and Centrebus routes, and some NCT routes). The colour words describe the timetable's colour codes; they are not NCT's official names. Every partition is scored on the same unweighted bus graph.

| Partition | Parts | Q | NMI with the communities |
| --- | --- | --- | --- |
| Louvain communities | 34 | 0.927 | 1 |
| Louvain forced to 16 communities | 16 | 0.908 | 0.84 |
| k-means, 16 regions | 16 | 0.853 | 0.70 |
| Catchments of the workplace destinations (section 7) | 34 | 0.831 | 0.73 |
| NCT colour lines | 16 | 0.746 | 0.58 |
| Louvain forced to 5 communities | 5 | 0.771 | 0.59 |
| Bus-commuting zones (2011 census flows, section 5 task 13) | 5 | 0.696 | 0.48 |
| k-means, 5 regions | 5 | 0.602 | 0.43 |
| Best Q in random graphs: G(n, m) / configuration | — | 0.711 / 0.767 | — |

- **The colour lines split the network less well than plain distance.** With 16 parts each: colour lines 0.746, k-means 0.853, Louvain 0.908. Giving each uncoloured route its own class (36 parts) raises the colour lines only to 0.784.
- **Lines are split, communities are mixed.** 12 of the 15 colours have at least 5 stops in each of 3 or more communities: a line's branches on opposite sides of the city fall into different communities. 21 of the 34 communities hold at least 5 stops of each of 2 or more lines.
- **The lines meet in the centre.** 280 links join two colour lines, against 72 between communities; 24% of them are within 1 km of the centre, three times the share of all links there.
- **Weighted by buses a day** the colour lines score 0.803. That is the figure in section 3 (task 6), which was weighted. The busiest links run inside lines, so the branding fits where the buses run better than it fits the shape of the network.
- **Commuting zones:** the 5 bus-commuting zones score 0.696, between 5 k-means regions (0.602) and Louvain forced to 5 (0.771). Their NMI with the colour lines is only 0.33.

**Message for slide 6:** the communities are real (far above random graphs), but they are not NCT's colour lines. Branding follows the routes out from the centre; the network's structure follows geography.

### 8c. The deck, rebuilt

`presentation/Nottingham buses against random graphs - 7 slides.pptx`. Slides 1–7 are the talk (9:30 in total): the cover; the graph (route map, the numbers, and a chart of the degrees against Poisson); the diameter and betweenness; the random-graph maths; real against random; communities against NCT's colour lines and the commuting zones; take-home points and the plan. Slides 8–16 are backups: the quotient graph, the workplace destinations, every split scored on one graph, betweenness against buses a day, the weighted city-centre close-up, edge betweenness, P-space, random failures, and the references.

**The quotient graph was on the supervisor's list, so it is the first swap-in** (backup 8). `presentation/outline - 7 slides.md` has the menu of parts and says how to swap one in. The charts on slides 2, 6 and 10 are native PowerPoint charts that read their numbers from the two new `results.json` files.
