<!-- Text version of `Teaching doc - the graphs and the maths behind them.docx` (exported from the Claude Doc at https://claude.ai/artifact/B6qusERsBVQKFS9ifoBcKi on 30 November 2026; that link only opens in the Claude account that made it). Generated on 2 December 2026 so it can be read, searched and edited in the repo. The Word and PDF files next to it are the formatted originals. -->

# Nottingham bus network: the graphs and the maths behind them

Nov 29, 2026 · @Alex

## Start here

This doc teaches you every graph we have made, the maths behind each one, and what it shows about Nottingham's buses, so you can explain it in your own words tomorrow. Each section follows the same order: the graph first, then what it shows and why, then the maths behind it, then a link to its code. Sections with several graphs repeat that for each graph, under its own subheading.

**The whole story in five sentences.**

1. NCT's timetable becomes a network of 1,496 stops and 1,911 links. Stop to stop it is long chains with branches, not a small world (33.5 stops between two stops on average), but route to route almost any journey needs at most two changes of bus.
1. A quarter of all shortest paths run along one corridor, Victoria Centre to the Meadows to Trent Bridge, because the River Trent forces north–south journeys through it. The busiest stops are somewhere else.
1. The network splits into strongly separated communities (modularity 0.93, against 0.78 for random networks with the same degrees), which partly match NCT's colour-coded routes.
1. It is far more fragile than random-graph theory predicts: it halves after losing 11% of stops at random, where theory says 29%, because of its geography.
1. These findings survive removing rarely served links and adding 10-minute walks between stops. Only the diameter depends on which routes you count.

**How to use it tomorrow.**

- Short on time: read the bold first line of each section.
- Section 11 has the formulas and key numbers on one screen.
- Section 10 shows the actual data, with example rows from every dataset.

**Which network each graph uses.** All the graphs use NCT's timetable for Wednesday 25 November 2026, with stop points of the same name within 200 m merged into one stop. Graphs from the first look (23 November) weight paths by scheduled travel time. The graphs made today weight them by road distance along the bus route.

## 1. From timetable to graph

**A graph is just dots (stops) and lines (links); the choices you make in drawing it, what counts as a dot, a line and a line's weight, shape every result after.**

![Map of NCT's bus network in route colours, with line width showing buses per day](teaching-doc-images/image1.png)

Figure 1. The bus network, with stops linked when a bus runs between them (L-space, defined below), in NCT's own route colours; line width is buses per day. Grey lines are links whose main route has no colour in the feed (white or blank), such as the county-council routes.

**What it shows.** Colour-coded corridors radiate from the city centre like spokes, joined by a few cross-links, with long single routes reaching out to Hucknall, Loughborough and Newark.

**Why.** NCT runs a radial network: most routes start in the centre and run out along one main road, and NCT brands each corridor with a colour. That design explains a lot of what follows: chains (section 2), long paths (section 3), a bottleneck at the river (section 4) and colour-shaped communities (section 6).

**The maths: how the timetable becomes a graph.** Four modelling choices, one per step below, turn the timetable into the network drawn in Figure 1.

**The idea.** A graph G = (V, E) is a set of nodes V and a set of edges E, each edge joining two nodes. Here a node is a bus stop and an edge says "a bus goes between these two stops". With n nodes we store it as an n × n adjacency matrix A, where Aᵢⱼ = 1 if stops i and j are linked and 0 otherwise. Every measure in this doc is computed from A, or from a weighted version W.

**Step 1: what is a stop?** The timetable lists stop points, and the two sides of a road are separate points. A passenger thinks of "the stop at Trent Bridge", not each pole, so stop points with the same name within 200 m are merged into one node. That turns the 2,414 stop points used on a weekday into n = 1,496 stops.

**Step 2: what is a link?** There are three standard ways to draw a transport network, and they answer different questions.

- **L-space** links stops that are consecutive on some trip. It is the physical network, and most of this doc uses it: 1,911 links.
- **P-space** links any two stops served by the same route. A shortest path then counts buses, so path length minus one is the number of changes.
- **C-space** makes each route a node, linked to every route it shares a stop with: 95 routes.

**Step 3: which way does the bus go?** An undirected edge {u, v} means a bus runs between u and v in at least one direction. A directed edge u → v means a bus runs from u to v. One-way streets and loops make the two differ: the directed graph has 2,670 edges, against 1,911 undirected ones.

**Step 4: weights.** A weight is a number on each edge, and a weighted path's length is the sum of the weights along it. We use three weights:

- **Road distance:** metres along the bus route between the two stops, measured by placing each stop on the route's path from the timetable's shape file. A typical link is only 4% longer than the straight line.
- **Time:** scheduled seconds between the stops.
- **Frequency:** buses per day on the link.

Two node-level counts follow from the matrix. Degree kᵢ = Σⱼ Aᵢⱼ is the number of neighbouring stops; strength sᵢ = Σⱼ Wᵢⱼ is the same sum with frequency weights. A bus passing through a stop uses two of its links, one arriving and one leaving, so the buses a day through the stop are sᵢ/2.

[Code for Figure 1](#figure-1-code-the-route-map)

**Code for this section:** [A1. From timetable to graph](#a1-from-timetable-to-graph).

## 2. Degree: how many neighbours each stop has

**63% of stops have exactly two neighbours, so the network is mostly chains of stops along roads, nothing like a random network.**

### Figure 2: how many neighbours each stop has

![Bar chart of the share of stops by number of neighbours; 63% have two](teaching-doc-images/image2.png)

Figure 2. How many neighbours each stop has (L-space). 63% have exactly two; a random graph of the same size would have 25%.

**The idea.** A stop's degree k is how many other stops it links to directly. The degree distribution pₖ is the fraction of stops with degree k. Its mean is ⟨k⟩ = 2m/n, because every one of the m links adds 1 to two degrees: 2 × 1,911 / 1,496 = 2.55.

**What it shows.** 63% of stops have exactly two neighbours and only 1% have one. Branching stops, with three or more, make up the other 36%.

**Why.** A bus route is a line, so every stop between two junctions has exactly two neighbours: the stop before and the stop after. Dead ends are rare because routes turn round in loops rather than stopping in a cul-de-sac. A random graph has no geography: it would happily link a stop in Clifton to one in Arnold, so its degrees spread out. The real network's links are short and local, because buses drive along roads. That single fact, being a spatial network, explains most of what follows.

[Code for Figure 2](#figure-2-code-neighbours-of-a-stop)

### Figure 3: the real network against a random one

![Degree distributions: L-space against a Poisson curve, and P-space on log-linear and log-log axes](teaching-doc-images/image3.png)

Figure 3. Left: the same distribution against the random graph's Poisson curve (orange). Middle and right: P-space degrees, the number of stops reachable without changing, shown as P(K ≥ k) on log-linear and log-log axes.

**How to read Figure 3's log plots.** P(K ≥ k) is the share of stops with degree at least k.

- If it falls as a straight line on log-linear axes, the tail is exponential: very large degrees are vanishingly rare.
- If it is straight on log-log axes, the tail is a power law (a "scale-free" network with hubs).

P-space is closer to straight on log-linear axes, so there are no extreme hubs. The best-connected stop, in the city centre, reaches 392 stops without changing.

**What it shows.** The random graph's Poisson curve badly misses both the spike at two neighbours and the near-absence of dead ends.

**The maths.** Where the orange Poisson curve comes from:

**The yardstick: a random graph.** In an Erdős–Rényi random graph each pair of stops is linked independently with the same probability. With many stops, degrees then follow a Poisson distribution with mean λ = ⟨k⟩:

```math
p_k = \frac{e^{-\lambda}\,\lambda^{k}}{k!}, \qquad \lambda = \langle k \rangle = 2.55
```

That gives 20% of stops with one neighbour, 25% with two and 22% with three. Comparing with this curve tells us what is special about the real network.

[Code for Figure 3](#figure-3-code-degree-distributions)

**Code for this section:** [A2. Degree](#a2-degree).

## 3. Paths, diameter and the small-world question

**Stop to stop the network is "large" (paths of 33.5 stops on average, 4.5 times a random graph's); route to route it is a small world (1.67 changes on average, never more than 4).**

### Figure 4: changes of bus

![Bar chart of the changes of bus needed between pairs of stops](teaching-doc-images/image4.png)

Figure 4. Changes of bus needed between every pair of stops (P-space): 5% need none, 34% one, 49% two, 11% three, almost none four.

**What it shows.** Route to route, the network is a small world. In P-space two stops are linked when one route serves both, so a path's length minus one counts the changes of bus. An average journey needs 1.67 changes, 39% of pairs of stops need at most one, and none need more than four.

**Why.** NCT's radial design sends almost every route through the centre, so one or two changes there reach nearly anywhere.

**The maths.** Whether a network is a small world depends on two things, its path lengths and its clustering, defined here.

**The idea.** A path is a sequence of linked stops; its length is its number of links, or the sum of its weights. The distance d(i, j) is the length of the shortest path from i to j. Breadth-first search finds it when links are unweighted. Dijkstra's algorithm finds it with weights, by always extending the closest unfinished stop first. Two summaries follow:

```math
L = \frac{1}{n(n-1)} \sum_{i \neq j} d(i,j), \qquad D = \max_{i,j}\, d(i,j)
```

L is the mean path length, the typical trip. D is the diameter, the single longest shortest path. Because D is a maximum it depends on the network's most extreme corner, while L averages over every pair.

**What is a small world?** Watts and Strogatz's small world has two properties at once:

- **High clustering:** the clustering coefficient Cᵢ is the share of a stop's pairs of neighbours that are linked to each other, so C is high when neighbours of neighbours are neighbours.
- **Short paths:** L is close to a random graph's, which grows only like ln n / ln ⟨k⟩.

The small-world coefficient bundles the two:

```math
\sigma = \frac{C / C_{\text{rand}}}{L / L_{\text{rand}}}
```

A value well above 1 is usually read as "small world".

**The numbers.** In L-space, C = 0.107 against 0.001 for a random graph (117 times higher), and L = 33.5 against 7.5 (4.5 times longer). So σ = 26. That looks like a small world, but it is misleading: σ is huge only because a random graph's clustering is almost zero, while the paths are clearly long. Stop to stop, this is not a small world.

In P-space the same test passes: clustering is 0.86 and paths are short (1.67 changes on average), so route to route it is a small world, as Figure 4 shows.

[Code for Figure 4](#figure-4-code-changes-of-bus)

### Figure 5: the diameter

![Map of the diameter path from Loughborough to Miners Welfare](teaching-doc-images/image5.png)

Figure 5. The diameter: the longest shortest path, 102 stops, from route 1's Loughborough end to county route 747.

**Diameter results.**

| Network | Diameter (stops) | By road | By time | Mean path (stops) |
|---|---|---|---|---|
| Undirected | 102 | 61.6 km | 88 min | 33.5 |
| Directed (following bus directions) | 115 | 65.3 km | 128 min | 38.2 |
| Without the two county routes | 121 | 62.9 km | 93 min | 33.0 |

**Why.**

- **Long paths:** in a spatial network you cannot jump across the city, so path lengths grow with physical distance. A random graph's few long-range links are exactly what makes its paths short.
- **A fragile diameter:** it sits at the outskirts, on long inter-urban routes with a few school-time extensions. Removing the two county routes takes away shortcuts between outer branches, so it grows from 102 to 121 stops. Quote it for a named network, and use L as the typical size.

[Code for Figure 5](#figure-5-code-the-diameter-path)

**Code for this section:** [A3. Paths, small world and diameter](#a3-paths-small-world-and-diameter).

## 4. Betweenness: which stops and links hold the network together

**A quarter of all shortest paths use one corridor, Victoria Centre to the Meadows to Trent Bridge, and the stops and links that matter most structurally are not the busiest ones.**

### Figure 6: which stops lie on the most shortest paths

![Map of stops sized and shaded by betweenness](teaching-doc-images/image6.png)

Figure 6. Stop betweenness by travel time (first look): bigger, darker stops lie on more shortest paths.

**The idea.** Imagine every pair of stops sending one passenger along the shortest path between them. A stop's betweenness is the share of those passengers who pass through it.

**What it shows.** By travel time, Trent Bridge is the top stop: 27% of shortest paths between other stops pass through it. Next come its neighbours on the corridor from the Meadows over the river into West Bridgford (Cricket Ground 0.24, then Lammas Gardens, Eugene Gardens and Ryehill Street at about 0.21), with the Western Boulevard ring road close behind.

**Why.** The River Trent can only be crossed at a few bridges, so every shortest path between north and south squeezes through the same few links. That is a bottleneck, and bottlenecks have high betweenness.

**The maths.** Formally, with σₛₜ the number of shortest paths from s to t and σₛₜ(v) the number of those through v:

```math
b(v) = \frac{2}{(n-1)(n-2)} \sum_{s \neq v \neq t} \frac{\sigma_{st}(v)}{\sigma_{st}}
```

The fraction in front scales the answer to between 0 and 1, so b(v) = 0.27 means 27% of all shortest paths between other stops pass through v.

**How it is computed.** Checking every path separately would be far too slow. Brandes' algorithm runs one shortest-path search from each stop s, counting how many shortest paths reach each stop. It then works backwards from the furthest stops, passing "credit" to the stops in front in proportion to how many shortest paths go through them. The total cost is about n × m steps, so seconds for our 1,496 stops.

**Weights change the answer.** "Shortest" can mean fewest stops, least road distance or least time, and each gives a different ranking. The first look used time; today's graphs use road distance.

[Code for Figure 6](#figure-6-code-the-betweenness-map)

### Figure 7: which links carry the most shortest paths

![Map of the links with the highest edge betweenness, from Victoria Centre to Trent Bridge](teaching-doc-images/image7.png)

Figure 7. Edge betweenness by road distance (today): the top 12% of links, width and shade showing their share of shortest paths.

**What it shows.** Edge betweenness is the same idea for a link: the share of all shortest paths that use it. By road distance the top link is Pryzm to Victoria Centre W1 (0.27), then Lammas Gardens to Eugene Gardens to Ryehill Street to Trent Bridge (about 0.25 each), continuing into West Bridgford along Radcliffe Road and Priory Road. About a quarter of all shortest paths use this one corridor, and the shares are very unequal: a Gini coefficient of 0.70 across links, and 0.66 across stops.

**Why.** It is the river bottleneck from Figure 6 seen link by link: by road, the shortest way between north and south runs from the city centre down through the Meadows to Trent Bridge.

**The maths.** Edge betweenness uses the same formula with links in place of stops, divided by the n(n − 1)/2 pairs of stops. How unequal the shares are is measured by the Gini coefficient:

- **The Gini coefficient** measures inequality from 0 (everyone equal) to 1 (one stop has everything). It is the mean absolute difference between all pairs, divided by twice the mean.

[Code for Figure 7](#figure-7-code-the-edge-betweenness-map)

### Figure 8: busy is not the same as critical

![Scatter plot of buses a day through each stop against its betweenness](teaching-doc-images/image8.png)

Figure 8. Buses a day through each stop against its betweenness: being busy is not the same as being critical.

**What it shows.** Busy is not critical. The busiest stops (Forest Recreation Ground, Woodborough Road, Huntingdon Street, 1,140 buses a day each) have low betweenness, while Priory Road, with 43 buses a day, has one of the highest. Ranked against each other, buses a day and betweenness barely agree: Spearman's ρ is only 0.29 for stops and 0.27 for links.

**Why.** The busiest stops are on trunk roads such as Mansfield Road. Many routes share them, but there are parallel alternatives, so no single stop is irreplaceable.

**The maths.** How the agreement between two rankings is measured:

- **Spearman's ρ** ranks both quantities (1st, 2nd, …) and correlates the ranks: 1 means the same order, 0 means unrelated, −1 means reversed. It suits skewed data like betweenness, because only the order matters. Without ties:
```math
\rho = 1 - \frac{6 \sum_i d_i^{2}}{n(n^{2}-1)}, \qquad d_i = \text{rank difference for stop } i
```

[Code for Figure 8](#figure-8-code-busy-against-critical)

### Figure 9: distance from the centre

![Scatter plot of betweenness against distance from the city centre](teaching-doc-images/image9.png)

Figure 9. Betweenness against distance from the city centre: no simple pattern (Spearman −0.09).

**What it shows.** Distance from the centre barely matters (Spearman's ρ = −0.09): stops near the city centre are not the most central in the network sense. By travel time the centre scores low, although by road distance the central links come top (Figure 7).

**Why.** Most routes end in the centre, so central stops are often endpoints rather than through-points, and slow central running makes time-shortest paths skirt round the centre. By distance, they cut straight through.

[Code for Figure 9](#figure-9-code-betweenness-against-distance-from-the-centre)

### Figure 10: do the measures agree?

![Heat map of Spearman correlations between seven centrality measures](teaching-doc-images/image10.png)

Figure 10. How strongly the centrality measures agree with each other, as Spearman rank correlations.

**What it shows.** The measures disagree. Degree and subgraph centrality agree (0.84), and betweenness by hops and by time agree (0.83), but betweenness and eigenvector centrality are almost unrelated (about 0.05, a value that shifts slightly between runs because most eigenvector scores are zero to within rounding error).

**The maths.** Two of the measures in Figure 10 are new. Closeness scores a stop by how near it is to all the others: n − 1 divided by the sum of its shortest-path times to every other stop. Subgraph centrality counts the closed walks that start and end at a stop, weighting a walk of length k by 1/k!, which adds up to a diagonal entry of the matrix exponential:

```math
SC(v) = \left(e^{A}\right)_{vv} = \sum_{k=0}^{\infty} \frac{\left(A^{k}\right)_{vv}}{k!}
```

**A warning from the maths: eigenvector centrality.** Eigenvector centrality scores a stop by the scores of its neighbours. That makes it the leading eigenvector x of A, with Ax = λ₁x. On this long, sparse network the vector localises: it piles up on the dense city centre and is almost zero elsewhere. 98% of stops score below 0.1% of the maximum. The inverse participation ratio Σ xᵢ⁴ (with x scaled to length 1) is 0.11, against 1/n = 0.0007 if it were spread evenly. So do not use eigenvector centrality here. Martin, Zhang and Newman (2014) explain this effect; check the reference before citing it.

[Code for Figure 10](#figure-10-code-do-the-centralities-agree)

**Code for this section:** [A4. Betweenness and other centralities](#a4-betweenness-and-other-centralities).

## 5. Direction: reciprocity and strongly connected components

**43% of links run one way only, yet following the buses' directions 1,494 of the 1,496 stops can still reach each other.**

**The idea.** In a directed graph you may only travel along an edge in its direction. Two questions follow.

- **Reciprocity:** how often a link comes with its reverse. It is the share of directed edges u → v whose reverse v → u also exists, here r = 0.57. So 43% of directed links have no return link.
- **Connectivity:** whether you can still get everywhere. A strongly connected component (SCC) is a largest set of stops in which every stop can reach every other following the arrows. A weakly connected component ignores the arrows.

**What it shows.**

| Measure | Result |
|---|---|
| Directed links | 2,670 (against 1,911 undirected) |
| Reciprocity | 0.57 |
| Weakly connected components | 1 |
| Strongly connected components | 3: one of 1,494 stops (99.9%), and two single stops |
| The two outside stops | City, Parliament St P3 and P5: buses depart from them but none arrives, because they are departure stands |
| Diameter following directions | 115 stops, 65.3 km, 128 min (undirected: 102 stops, 61.6 km, 88 min) |

**Why.**

- **One-way links:** one-way streets, loops in the city centre and terminus loops mean many links run one way.
- **Still strongly connected:** every route runs in both directions overall, so after a detour round a loop you can always come back.
- **The two outsiders:** the stands are where routes begin, so the timetable only ever leaves them.
- **The longer directed diameter:** you have to follow the loops the right way round.

This is why the undirected graph is fine for most structural questions, but journey times should use the directed one.

**The maths: how SCCs are found.** Tarjan's algorithm does one depth-first search. It gives each stop a visit number and a "low-link": the earliest-visited stop it can get back to. When a stop's low-link equals its own number, everything still on the search stack below it is one SCC. That takes time proportional to n + m, so it is instant here.

**Code for this section:** [A5. Direction and strongly connected components](#a5-direction-and-strongly-connected-components).

## 6. Communities and modularity

**The network splits into 32 well-separated communities (Q = 0.93 against 0.78 for random networks with the same degrees), and they partly follow NCT's colour corridors.**

![Two maps: Leiden communities beside NCT's route colours](teaching-doc-images/image11.png)

Figure 11. Left: the 32 Leiden communities, coloured so neighbouring communities differ. Right: NCT's route colours.

**The idea.** A community is a group of stops with many links inside it and few links out. Modularity Q scores a split into groups: the share of links that fall inside groups, minus the share you would expect if links were wired at random keeping every stop's degree.

**Comparing with NCT's colours.** Each stop is labelled with the colour of the route that runs most buses through it, giving 16 colour groups. Two scores compare that split with the communities:

- **Normalised mutual information (NMI):** how much knowing one grouping tells you about the other, from 0 (nothing) to 1 (identical).
- **Adjusted Rand index (ARI):** the share of pairs of stops the two groupings agree on (together or apart), corrected so chance scores 0.

**What it shows.**

| Measure | Result |
|---|---|
| Communities (weighted by buses a day) | 32, Q = 0.90 |
| Unweighted Q | 0.93 |
| Unweighted Q for 10 randomly rewired copies | 0.78 ± 0.003 |
| NCT's 16 colour groups, scored as a split | Q = 0.80 |
| Agreement of communities with colours | NMI 0.65, ARI 0.29 (core network: NMI 0.68, ARI 0.34) |

**Why.**

- **Each community is roughly one radial branch** of the network: a corridor of stops along one or two main roads, joined to the rest at a few points.
- **The brand partly follows the structure.** NCT colour-codes those same corridors, which is why the colours score a high Q themselves and agree with the communities. Where corridors share roads near the centre, communities mix colours.
- **The key mathematical point: high Q is easy in sparse spatial graphs.** With about 2.5 links per stop, even randomly rewired copies score 0.78, because sparse graphs can be cut into pieces cheaply. So Q = 0.93 means little on its own; the meaningful signal is the gap above the random baseline. Modularity also has a resolution limit: it can merge small genuine communities. That is why the next steps include checking the communities are stable.

**The maths.** Modularity turns the idea of a community into a number:

```math
Q = \frac{1}{2m} \sum_{i,j} \left[ A_{ij} - \frac{k_i k_j}{2m} \right] \delta(c_i, c_j)
```

Reading the formula:

- Aᵢⱼ says whether i and j are linked.
- kᵢkⱼ/2m is the expected number of links between them in random wiring that keeps degrees (the configuration model).
- δ(cᵢ, cⱼ) is 1 when i and j are in the same group and 0 otherwise.

So Q adds up "actual minus expected" over pairs in the same group. Q near 0 means the groups are no better than chance. The weighted version uses buses per day in place of A, and strengths in place of degrees.

**How the groups are found.** Finding the split with the highest Q exactly is computationally infeasible (NP-hard), so we use the Leiden algorithm. It moves single stops between groups whenever that raises Q, refines the groups so each stays connected, merges each group into a single node, and repeats.

[Code for Figure 11](#figure-11-code-communities-beside-ncts-colours)

**Code for this section:** [A6. Communities and modularity](#a6-communities-and-modularity).

## 7. Walking links and coverage

**99% of residents live within a 10-minute walk of a stop, and adding 10-minute walks between stops barely changes which stops are central, so the centre's low score is structural, not a missing-walks artefact.**

![Scatter plot of each stop's betweenness with and without walking links](teaching-doc-images/image12.png)

Figure 12. Each dot is a stop: betweenness by bus only (across) against with 10-minute walking links (up). Orange dots are within 1 km of the centre.

**The idea.** Passengers change buses on foot, so stops a short walk apart are connected in practice even with no bus between them. The meeting asked for walking measured over real roads, not straight lines, so we built a second graph: the walking network.

**Does walking change who is central?** Make a combined graph: bus links in their direction of travel, weighted by scheduled time, plus walking links both ways, weighted by walking time. Recompute betweenness, and compare the rankings with and without walks using Spearman's ρ.

**What it shows.**

| Measure | Result |
|---|---|
| Pairs of stops within a 10-minute walk | 10,088 (8,301 not already joined by a bus link) |
| Typical walk between them | 517 m (median) |
| Walking neighbours of a typical stop | 11 |
| Residents within 5 / 10 minutes of a stop | 81.1% / 98.9% (median 249 m) |
| Rankings with and without walks | Spearman 0.87 |
| Centre's share of the top-50 stops | 14% without walks, 14% with |
| Share of shortest-path traffic walking carries | 4.8% |

**Why.**

- **Coverage is high** because NCT's network is dense: in the city almost every street is within a few hundred metres of a route.
- **Walks change little**, because the network's bottleneck is the river. No walk under 10 minutes creates a new crossing, and radial routes still meet only in the centre. Walking mostly helps short local hops, which do not change the big picture.
- **One caveat:** this model has no waiting time, so changing buses is free. That flatters bus-to-bus transfers, and adding waits is one of the next steps.

**The maths.** How the walking network, the walking links and the coverage figures were computed:

**Building the walking network.**

1. From OpenStreetMap's map data for Nottinghamshire, keep every road and path a pedestrian may use. That excludes motorways and private paths.
1. Its nodes are path junctions and bends (438,541 of them); its edges are path segments, weighted by length in metres.
1. Each bus stop is snapped to the nearest point of the main connected path network (within 200 m).

**10-minute walking links.** Walking at 80 m a minute (4.8 km/h), 10 minutes is 800 m. Running Dijkstra's algorithm from every stop, stopped at 800 m, finds every pair of stops within a 10-minute walk.

**Coverage.** Run Dijkstra once from all stops at the same time (a multi-source search). That gives the walking distance from every point to its nearest stop. We read it off at each neighbourhood's population-weighted centre and add up population, using the 179 neighbourhoods (LSOAs) of Nottingham city.

[Code for Figure 12](#figure-12-code-the-walking-effect)

**Code for this section:** [A7. Walking network and coverage](#a7-walking-network-and-coverage).

## 8. Robustness: percolation theory against the real network

**Theory says random failures should halve the network only after 29% of stops go; in reality it takes 11%, and the gap is caused by geography, not by the theory being wrong.**

![Robustness curves: share of stops still connected as stops are removed in different orders](teaching-doc-images/image13.png)

Figure 13. Share of stops still in the main connected network as stops are removed; the dots mark where each curve reaches 50%.

**The experiment.** Remove a fraction f of stops and measure S, the share of stops still in the largest connected piece (the giant component). We remove stops three ways:

- **Random failures:** stops in random order, averaged over 100 runs.
- **Degree attack:** the best-connected stops first.
- **Betweenness attack:** the highest-betweenness stops first, recalculated after each removal.

**What it shows.**

| How stops are removed | Network halves after removing |
|---|---|
| Highest degree first | 3% |
| Highest betweenness first (recalculated) | 5% |
| At random (average of 100 runs) | 11% |
| At random, on a randomly rewired copy with the same degrees | 29% |
| Theory (configuration model) | 29% |

**Why.**

- **The theory assumes random wiring:** every stop's links go to random other stops, so there are many independent routes around any failure.
- **The rewired copy proves the theory is right for that case.** It keeps every stop's degree but scrambles the wiring, and its 29% matches the prediction. So the gap between 11% and 29% measures the effect of geography.
- **The real network is corridors joined at a few points.** Removing a handful of stops on a corridor cuts off everything beyond them.
- **Chains alone are not the explanation.** We checked: runs of two-neighbour stops are no longer than in the rewired copies (1.96 against 1.97 stops on average). So it is the larger-scale arrangement, few independent loops between corridors.
- **Targeted attacks are worse still**, because they hit the junctions and bottlenecks first.

**What else we tested.** Adding the NET tram as a second layer, linked to nearby bus stops, raises the 50% point from 10.8% to 12.6–14.7%: 16–36% more robust, depending on the walking distance allowed.

**The maths.** The theory curve in Figure 13 comes from percolation theory on a random network with the same degrees as Nottingham's:

**The theory: generating functions.** For a random network with a given degree distribution pₖ (the configuration model), percolation theory predicts S exactly. Encode the degrees in two generating functions. G₀ describes a random stop; G₁ describes the stop at the end of a random link, which has k − 1 further links with probability proportional to k pₖ:

```math
G_0(x) = \sum_k p_k x^k, \qquad G_1(x) = \frac{G_0'(x)}{G_0'(1)} = \frac{1}{\langle k \rangle}\sum_k k\, p_k\, x^{k-1}
```

Keep each stop with probability φ = 1 − f. Let u be the probability that following a random link does *not* lead into the giant component. The link fails either because the stop it reaches was removed (probability 1 − φ), or because the stop survived but all its onward links fail (probability φ G₁(u)). That gives a fixed-point equation for u, then the giant component's size:

```math
u = 1 - \phi + \phi\, G_1(u), \qquad S = \phi\,\bigl[\,1 - G_0(u)\,\bigr]
```

You solve for u by iterating from u = 0, which always converges because G₁ is increasing on [0, 1].

**When does the giant component vanish?** Think of exploring outwards from a stop as a branching process: each link you follow leads, on average, to φ G₁′(1) new links. If that is above 1 the exploration can go on forever (a giant component); below 1 it dies out. Setting φ G₁′(1) = 1 gives the critical fraction, with κ = ⟨k²⟩/⟨k⟩:

```math
f_c = 1 - \frac{1}{\kappa - 1}
```

The Molloy–Reed condition says a giant component exists at all only if κ > 2.

**For Nottingham:** ⟨k⟩ = 2.55, ⟨k²⟩ = 7.53, so κ = 2.95 and f_c = 1 − 1/1.95 = 0.49. The network falls apart completely at 49% removed, and halves at 29%.

[Code for Figure 13](#figure-13-code-the-robustness-curves)

**Code for this section:** [A8. Robustness and percolation](#a8-robustness-and-percolation).

## 9. Does it depend on which buses we count?

**No, except for the diameter: the corridor, the communities, coverage and the walking result all survive removing county routes and rarely served links.**

![Four panels showing how stops, diameter, corridor share and modularity change with the buses-a-day cut-off](teaching-doc-images/image14.png)

Figure 14. How four measures change as rarely served links are dropped. The shaded column is the core network.

**The idea.** Any network you build involves choices, and a result that only holds for one choice is weak. This is a sensitivity analysis: re-run every measure on different reasonable versions of the network and see what changes.

**The versions.**

- **Full:** every route.
- **NCT only:** drops county-council route 747 and Centrebus route 833, which run 54 of the 4,966 weekday trips.
- **Core:** NCT links with at least 10 buses a day across both directions. That drops 100 stops served only by school-time extensions, terminus loops and similar, then keeps the largest connected piece.
- **The sweep:** raise the cut-off step by step (0, 2, 5, 10, 20, 40, 80, 160 buses a day) and recompute everything each time.

**What it shows.**

| Measure | Full | NCT only | Core |
|---|---|---|---|
| Stops and links | 1,496 and 1,911 | 1,411 and 1,807 | 1,311 and 1,637 |
| Top link (share of shortest paths) | Pryzm to Victoria Centre W1 (0.27) | same (0.28) | same (0.29) |
| Trent Bridge's betweenness rank | 2 | 3 | 3 |
| Modularity Q (random copies) | 0.93 (0.78) | 0.93 (0.78) | 0.93 (0.79) |
| Agreement with NCT's colours (NMI) | 0.65 | 0.65 | 0.68 |
| Diameter | 102 stops | 121 stops | 121 stops |
| Residents within 10 minutes' walk | 98.9% | 98.9% | 98.4% |

**Why.**

- **The core findings live in the frequent corridors.** Rare links sit on the outskirts, so dropping them leaves the corridor and the communities untouched.
- **The diameter is a maximum, so it is decided by the most extreme corner.** The county routes were shortcuts between outer branches, so without them the longest shortest path grows. An average such as the mean path length (33–35 stops) barely moves, which is why averages are more robust than extremes.
- **The communities fit NCT's colours better in the core** (0.68), because the colours describe the frequent trunk routes, and the odd rare links blur that.

**A percolation result in disguise.** Beyond about 20 buses a day the network changes character. At 40 only 863 stops stay connected and Trent Bridge falls to 54th; at 160 only 68 stops remain. Raising the frequency threshold is like removing links at random in section 8: past a critical point the connected network breaks up. That is a possible extra result for the dissertation.

[Code for Figure 14](#figure-14-code-the-cut-off-sweep)

**Code for this section:** [A9. Sensitivity to which buses count](#a9-sensitivity-to-which-buses-count).

## 10. The data: every dataset, where it comes from, and a few example rows

**Every graph comes from one file, NCT's timetable. Today added OpenStreetMap's roads and paths for walking, and where people live, for coverage. Four more datasets were downloaded on 24 November to test a second layer.**

**The datasets.**

| Dataset | Source | What it holds | Folder in data/raw/ | Used for |
|---|---|---|---|---|
| NCT timetable (GTFS) | Nottingham City Transport's open data on [Discover Passenger](https://data.discoverpassenger.com/operator/nctx/dataset/current/download/gtfs), downloaded 23 November | Stops, routes, trips, stop times, service days and each route's path on the map | nct_gtfs_2026-11-23 | Every bus graph (sections 1–9) |
| OpenStreetMap, Nottinghamshire extract | © OpenStreetMap contributors (ODbL licence), from [Geofabrik](https://download.geofabrik.de/europe/united-kingdom/england/nottinghamshire.html), downloaded today (38.9 MB) | Every road and path as a chain of points with tags | osm_geofabrik | Walking network, walking links and coverage (section 7) |
| English Indices of Deprivation 2025, File 7 | MHCLG on [GOV.UK](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025) | For each neighbourhood (LSOA, about 1,500 residents): deprivation scores and mid-2022 population | imd2025 | Residents for coverage (today); Sunday-service test (24 November) |
| LSOA 2021 population-weighted centroids | ONS [Open Geography Portal](https://geoportal.statistics.gov.uk) | The point where each LSOA's residents live on average | ons_geography | Where the coverage walks start (today); Sunday-service test (24 November) |
| Road traffic counts | Department for Transport, [roadtraffic.dft.gov.uk](https://roadtraffic.dft.gov.uk) | Nottingham's count points, their average daily flows and hourly manual counts | dft_traffic | Do counted buses match the timetable? (24 November) |
| Census 2011 travel to work (WU03EW) | ONS 2011 Census, from [Nomis](https://www.nomisweb.co.uk/output/census/2011/wu03ew_msoa.zip) | Commuters from each home area (MSOA) to each work area, by mode | census_od_2011 | Does commuter demand predict service? (24 November) |
| MSOA 2011 population-weighted centroids | ONS Open Geography Portal | The point where each MSOA's residents (5,000–15,000 people) live on average | ons_geography | Placing the census flows on the map (24 November) |
| NET tram routes | © OpenStreetMap contributors, through the [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) | Each tram line in each direction, with its stops in order | osm | The tram as a second layer (24 November) |

**What was done with the data today (29 November).**

1. **Downloaded OpenStreetMap for Nottinghamshire** and kept every road and path people can walk on: every way with a highway tag except motorways and their slip roads, busways, raceways, platforms, lifts, escape lanes, and roads that are only proposed, under construction or abandoned. Anything marked foot=no or private, or access=no or private without a foot exception, was dropped too. Each pair of consecutive points on a way became a walking edge, weighted by its length in metres.
1. **Measured the road length of every bus link.** Each stop was placed on its trip's path from shapes.txt, in order and never going backwards, and the distance along the path between consecutive stops became the link's length. Trips on the same link can draw slightly different paths, so each link takes the median length, weighted by number of trips.
1. **Built the directed and undirected networks,** each link carrying three weights: road metres, scheduled minutes and buses per day.
1. **Found every pair of stops within a 10-minute walk.** Each stop was snapped to the nearest point of the walking network, then Dijkstra's algorithm searched outwards from it, stopping at 800 m (10 minutes at 80 m a minute). That gave 10,088 pairs.
1. **Measured coverage.** One Dijkstra search started from all stops at once gives every point of the walking network its distance to the nearest stop. Reading that off at each neighbourhood's population-weighted centre, and counting its mid-2022 residents, gives the coverage figures.
1. **Caught and fixed a bug.** Two neighbourhood centres and some stops had snapped onto small pieces of path that are not joined to the rest of the walking network, so they looked infinitely far from everything. Snapping only onto the main connected piece fixed it: coverage went from 97.9% to 98.9%, and walking pairs from 10,016 to 10,088.
1. **Ran every measure in sections 3 to 7** and saved the results as tables (CSV) and networks (GraphML, which Gephi and igraph can open).
1. **Step 1, the sensitivity check (section 9).** Rebuilt everything for NCT only and for the core network (links with at least 10 buses a day), then swept the cut-off through 0, 2, 5, 10, 20, 40, 80 and 160 buses a day.

**Example rows.** Each table below shows real rows from the file, keeping only the columns we use, with some names shortened and numbers rounded.

### NCT timetable (GTFS)

A GTFS feed is a zip of plain-text tables linked by IDs: routes.txt → trips.txt (by route_id) → stop_times.txt (by trip_id) → stops.txt (by stop_id). Each trip also points to calendar.txt (which days it runs, by service_id) and shapes.txt (the path it draws, by shape_id).

**stops.txt** has one row per stop point. These two are both called Trent Bridge, Victoria Embknt and stand 43 m apart, so merging same-named points within 200 m makes them one stop in the graph.

| stop_id | stop_name | stop_lat | stop_lon |
|---|---|---|---|
| 3390ME05 | Trent Bridge, Victoria Embknt | 52.9394734 | -1.1379179 |
| 3390ME06 | Trent Bridge, Victoria Embknt | 52.9393791 | -1.1385448 |

**routes.txt** has one row per route, with its operator (agency_id) and its colour on NCT's maps (route_color, a hex code: 002663 is route 1's dark navy). Section 6's colour groups come from this column. Route 747 belongs to another agency, NOTB. Routes 1 and 747 sit at the two ends of the diameter (section 3).

| route_id | agency_id | route_short_name | route_color |
|---|---|---|---|
| NOTB:747 | NOTB | 747 | FFFFFF |
| NCT:1 | NCT | 1 | 002663 |
| NCT:90 | NCT | 90 | FFFFFF |

**trips.txt** has one row per journey. NCT:1:2 runs to Loughborough (direction_id 1) and NCT:1:3 back to Nottingham (direction 0). service_id says which days a trip runs and shape_id which path it draws. block_id says which bus works it: trips with the same block are driven one after another by one vehicle.

| route_id | service_id | trip_id | trip_headsign | direction_id | block_id | shape_id |
|---|---|---|---|---|---|---|
| NCT:1 | NCT:1:2 | NCT:1:2 | Loughborough | 1 | 7001 | 1:18 |
| NCT:1 | NCT:1:3 | NCT:1:3 | Nottingham | 0 | 1001 | 1:1 |

**stop_times.txt** is the heart of the timetable: each trip's stops in order, with times (stop_name added here from stops.txt). Consecutive rows of a trip make a directed link (Beastmarket Hill B2 → Maid Marian Way M2 → …). Counting the trips that use a link on 25 November gives its buses per day, and the time difference gives its scheduled minutes. The feed marks every time as approximate (timepoint = 0), so times between timing points are estimates.

| trip_id | stop_sequence | stop_id | stop_name | arrival_time | departure_time |
|---|---|---|---|---|---|
| NCT:1:2 | 1 | 3390B2 | City, Beastmarket Hill B2 | 07:05:00 | 07:05:00 |
| NCT:1:2 | 2 | 3390M2 | City, Maid Marian Way M2 | 07:06:00 | 07:06:00 |
| NCT:1:2 | 3 | 3390C2 | Canal St, Broadmarsh C2 | 07:07:00 | 07:07:00 |
| NCT:1:2 | 4 | 3390S2 | Nottingham Station S2 | 07:09:00 | 07:09:00 |

**shapes.txt** is the path a trip draws on the map, as a long run of points in order. Its shape_dist_traveled column, which would give distances along the path, is empty in this feed, which is why the road lengths were computed by placing stops on the line.

| shape_id | shape_pt_lat | shape_pt_lon | shape_pt_sequence | shape_dist_traveled |
|---|---|---|---|---|
| 1:18 | 52.9533205 | -1.1513667 | 0 | (empty) |
| 1:18 | 52.953391 | -1.1515 | 1 | (empty) |
| 1:18 | 52.953429 | -1.151572 | 2 | (empty) |

**calendar.txt** says service NCT:1:2 runs Monday to Friday from 27 September to 12 December 2026, so its trips run on Wednesday 25 November, the day studied.

| service_id | mon | tue | wed | thu | fri | sat | sun | start_date | end_date |
|---|---|---|---|---|---|---|---|---|---|
| NCT:1:2 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 20260927 | 20261212 |

### OpenStreetMap (walking network)

OpenStreetMap stores a road as a way: a list of points (nodes) plus tags. London Road is split into many ways; these two have 6 and 2 points. An empty foot tag means no special rule, so walking is allowed. Each pair of consecutive points becomes a walking edge, weighted by its length in metres.

| way_id | highway | name | foot | nodes |
|---|---|---|---|---|
| 4440664 | primary | London Road | (empty) | 6 |
| 194167769 | residential | London Road | (empty) | 2 |

### DfT road traffic counts

**Count points.** A count point is a stretch of road where DfT counts traffic. Point 7176 is on the A6005 between its junctions with the A6130 and A6008.

| count_point_id | road_name | road_type | start_junction | end_junction | latitude | longitude |
|---|---|---|---|---|---|---|
| 7176 | A6005 | Major | A6130 | A6008 | 52.94677319 | -1.17101568 |
| 7350 | A6514 | Major | A52(T) | A609 | 52.94834671 | -1.19063026 |
| 7351 | A60 | Major | A6011 | A6008 | 52.94529464 | -1.14008932 |

**Average daily flows (AADF).** Vehicles on an average day of the year. 2023 was a real count (112 buses and coaches, 16,757 motor vehicles a day); 2024 and 2025 are estimates carried forward from it.

| count_point_id | year | estimation_method | buses_and_coaches | cars_and_taxis | all_motor_vehicles |
|---|---|---|---|---|---|
| 7176 | 2023 | Counted | 112 | 14414 | 16757 |
| 7176 | 2024 | Estimated | 112 | 14632 | 17015 |
| 7176 | 2025 | Estimated | 110 | 14650 | 17073 |

**Hourly counts.** The manual counts behind the averages, from one weekday. On 13 July 2023 between 16:00 and 17:00, 5 of the 626 vehicles heading east were buses. In the 24 November test, counted buses matched timetabled buses past each point well (Spearman 0.75).

| count_point_id | direction | count_date | hour | buses_and_coaches | all_motor_vehicles |
|---|---|---|---|---|---|
| 7176 | E | 2023-07-13 | 16 | 5 | 626 |
| 7176 | E | 2023-07-13 | 9 | 5 | 656 |
| 7176 | W | 2023-07-13 | 8 | 8 | 568 |

### Census 2011 travel to work, and MSOA centroids

**WU03EW.** Each row is a flow of commuters in 2011 from a home area (MSOA) to a work area. 414 people lived in E02002877 (Nottingham 010, about 3.5 km north of the centre) and worked in E02006904 (Nottingham 039, the city centre); 212 of them went by bus. These are the three biggest bus flows between areas of the city, and all three end in the centre.

| residence_msoa | workplace_msoa | all_methods | bus_minibus_coach |
|---|---|---|---|
| E02002877 | E02006904 | 414 | 212 |
| E02002879 | E02006904 | 451 | 207 |
| E02002873 | E02006904 | 317 | 182 |

**MSOA centroids.** x and y are British National Grid coordinates, in metres east and north of a fixed origin; pyproj converts them to latitude and longitude.

| Code | Name | x | y |
|---|---|---|---|
| E02002868 | Nottingham 001 | 455446.7 | 346072.6 |
| E02002869 | Nottingham 002 | 453904.7 | 345841.6 |
| E02002871 | Nottingham 004 | 454579.8 | 344888.4 |

### English Indices of Deprivation 2025, and LSOA centroids

**File 7.** One row per LSOA. The IMD score combines seven kinds of deprivation (income, employment, education, health, crime, barriers to housing and services, and living environment); a higher score means more deprived. Decile 1 means among England's most deprived 10%, and all three of these neighbourhoods are in it. The population column (mid-2022) gave each neighbourhood's residents for coverage.

| LSOA code | LSOA name | IMD score | IMD decile | population |
|---|---|---|---|---|
| E01013810 | Nottingham 018A | 54.609 | 1 | 1998 |
| E01013811 | Nottingham 018B | 63.876 | 1 | 1436 |
| E01013812 | Nottingham 018C | 74.818 | 1 | 1618 |

**LSOA centroids.** Each LSOA's population-weighted centre in British National Grid metres. The coverage walks start here.

| Code | x | y |
|---|---|---|
| E01013810 | 455370.7 | 341285.6 |
| E01013811 | 455751.4 | 341237.6 |
| E01013812 | 455642.4 | 341004.7 |

### NET tram routes (OpenStreetMap)

OpenStreetMap stores each tram line in each direction as a route relation listing its stops in order: two lines, two directions each. Consecutive stops became tram links in the second-layer test.

| relation_id | name | from | to | stops |
|---|---|---|---|---|
| 170076 | NET Line 1 North (Hucknall) | Toton Lane | Hucknall | 32 |
| 1984324 | NET Line 1 South (Toton Lane) | Hucknall | Toton Lane | 31 |
| 1984325 | NET Line 2 South (Clifton South) | Phoenix Park | Clifton South | 26 |
| 1984359 | NET Line 2 North (Phoenix Park) | Clifton South | Phoenix Park | 27 |

### Files we computed

**walking_links_10min.csv.** One row per pair of stops within 800 m on foot. also_bus_link = True means a bus already joins the pair.

| name_u | name_v | walk_m | also_bus_link |
|---|---|---|---|
| Meadows Way, Ryehill St | Trent Bridge, Victoria Embknt | 192 | True |
| Trent Bridge, Victoria Embknt | Ryehill Street | 247 | True |
| Trent Bridge, Victoria Embknt | Bathley St, Bunbury St | 303 | True |

**stop_measures.csv.** One row per stop, with its measures from sections 2 to 6. Pryzm has 7 neighbours and 863 buses a day, and 30% of all shortest road paths pass through it. Weighting by time changes single stops a lot: Victoria Centre W1 falls from 0.27 to 0.004, because the shortest path in minutes is often not the shortest in metres (section 4). community is the stop's Leiden community (section 6).

| name | degree | buses_per_day | betweenness_road | betweenness_time | community |
|---|---|---|---|---|---|
| Pryzm | 7 | 863 | 0.304 | 0.123 | 31 |
| Trent Bridge, Victoria Embknt | 6 | 804 | 0.282 | 0.253 | 17 |
| City, Victoria Centre W1 | 3 | 129 | 0.27 | 0.004 | 31 |

**edges_undirected.csv.** One row per link. Pryzm to Victoria Centre W1 is only 132 m long, yet 27% of all shortest paths use it.

| name_u | name_v | road_m | buses_per_day | edge_betweenness_road |
|---|---|---|---|---|
| Pryzm | City, Victoria Centre W1 | 132.1 | 128 | 0.27 |
| Lammas Gardens | Eugene Gardens | 242.4 | 740 | 0.254 |
| Eugene Gardens | Ryehill Street | 233.1 | 372 | 0.252 |

**coverage_lsoa.csv.** One row per neighbourhood, with its residents and the walk from its centre to the nearest stop. 018C's centre is 86 m from a stop; 018B's is 658 m, just over 8 minutes.

| LSOA code | LSOA name | residents (mid-2022) | walk_to_stop_m |
|---|---|---|---|
| E01013810 | Nottingham 018A | 1998 | 357 |
| E01013811 | Nottingham 018B | 1436 | 658 |
| E01013812 | Nottingham 018C | 1618 | 86 |

**sweep.csv.** One row per cut-off from section 9, starting from the NCT-only network (cut-off 0, 1,411 stops). At 40 buses a day only 863 stops remain and the diameter shrinks to 36 km, because the outer branches have gone.

| min_link_buses | stops | links | diameter_road_km | top_link_share | Q_unweighted | residents_within_10min |
|---|---|---|---|---|---|---|
| 0 | 1411 | 1807 | 62.9 | 0.275 | 0.927 | 0.989 |
| 10 | 1311 | 1637 | 62.7 | 0.29 | 0.928 | 0.984 |
| 40 | 863 | 1033 | 36.0 | 0.335 | 0.918 | 0.984 |

**Code for this section:** loading the timetable is in [A1](#a1-from-timetable-to-graph), and the walking network and coverage in [A7](#a7-walking-network-and-coverage).

## 11. Quick reference: formulas, key numbers and likely questions

**The formulas, the numbers worth knowing by heart, and short answers to the questions you are most likely to be asked.**

**Code behind the formulas:** [A2 degree](#a2-degree) · [A3 paths, clustering, σ and diameter](#a3-paths-small-world-and-diameter) · [A4 betweenness, Spearman, Gini and eigenvector](#a4-betweenness-and-other-centralities) · [A5 reciprocity](#a5-direction-and-strongly-connected-components) · [A6 modularity and NMI](#a6-communities-and-modularity) · [A7 walking](#a7-walking-network-and-coverage) · [A8 percolation](#a8-robustness-and-percolation).

**Formulas.** n is the number of stops (1,496) and m the number of links (1,911).

| Measure | Formula | Nottingham |
|---|---|---|
| Mean degree | ⟨k⟩ = 2m / n | 2.55 |
| Random-graph degrees (Poisson) | pₖ = e^(−λ) λᵏ / k!, with λ = ⟨k⟩ | 25% would have two neighbours; really 63% |
| Mean path length | L = average of d(i, j) over all pairs i ≠ j | 33.5 stops (random graph 7.5) |
| Diameter | D = max d(i, j) | 102 stops, 61.6 km, 88 min |
| Clustering | Cᵢ = (links among i's neighbours) / (kᵢ(kᵢ − 1)/2) | 0.107 (random graph 0.001) |
| Small-world coefficient | σ = (C / C_rand) / (L / L_rand) | 26, but misleading |
| Betweenness | b(v) = [2 / ((n − 1)(n − 2))] Σ σₛₜ(v) / σₛₜ | Pryzm 0.30 by road; top link 0.27 |
| Spearman correlation | ρ = 1 − 6 Σ dᵢ² / (n(n² − 1)) | buses a day against betweenness: 0.29 |
| Gini coefficient | G = Σᵢ (2i − n − 1) x₍ᵢ₎ / (n Σ x), with x sorted | 0.66 stops, 0.70 links |
| Reciprocity | r = share of directed links u → v whose v → u exists | 0.57 |
| Modularity | Q = (1 / 2m) Σᵢⱼ [Aᵢⱼ − kᵢkⱼ / 2m] δ(cᵢ, cⱼ) | 0.93 (rewired copies 0.78) |
| Normalised mutual information | NMI = 2 I(X; Y) / (H(X) + H(Y)) | 0.65 with NCT's colours |
| Inverse participation ratio | IPR = Σ xᵢ⁴, with Ax = λ₁x and Σ xᵢ² = 1 | 0.11 (even spread: 0.0007) |
| Generating functions | G₀(x) = Σ pₖ xᵏ; G₁(x) = G₀′(x) / G₀′(1) | used in the next row |
| Random failure (keep a fraction φ) | u = 1 − φ + φ G₁(u); S = φ [1 − G₀(u)] | halves at 29% removed in theory, 11% in reality |
| Collapse point | κ = ⟨k²⟩ / ⟨k⟩; f_c = 1 − 1 / (κ − 1) | κ = 2.95, f_c = 0.49 |
| Walking limit | 10 min × 80 m per min | 800 m |

**Numbers to know by heart.**

- **Size:** 1,496 stops and 1,911 links (2,670 directed), from 4,966 trips on 95 routes on Wednesday 25 November 2026.
- **Shape:** 63% of stops have exactly two neighbours (a random graph: 25%).
- **Distance:** 33.5 stops between two stops on average (random: 7.5), but only 1.67 changes of bus, and never more than 4.
- **Diameter:** 102 stops, 61.6 km or 88 minutes; 121 stops without the two county routes.
- **Bottleneck:** Victoria Centre to the Meadows to Trent Bridge carries about a quarter of all shortest paths. Busy and critical barely agree (Spearman 0.29).
- **Direction:** 43% of links run one way, yet 1,494 of the 1,496 stops can all reach each other.
- **Communities:** 32, with Q = 0.93 against 0.78 for rewired copies, and NMI 0.65 with NCT's colours.
- **Walking:** 98.9% of residents live within 10 minutes of a stop (81.1% within 5). Adding walks leaves the rankings almost unchanged (Spearman 0.87).
- **Fragility:** the network halves after 11% of stops fail at random (theory: 29%), or after 3% are removed in degree order.

**Questions you are likely to get.**

**Why stops as nodes rather than routes?** We use both. Stops as nodes (L-space) describe the physical network: roads, chains and the river. Routes (P-space) describe the passenger's view, the number of changes. They answer different questions.

**Why merge stops within 200 m?** The feed has a separate point for each side of the road and each stand. Unmerged, one place becomes several nodes and paths look longer than they are. Merging same-named points within 200 m joins them without joining different places. Under two other rules (merging everything within 100 m, and no merging) the exact top ten changes, but stops on the corridor from the city centre over Trent Bridge lead every time (`outputs/first_look/summary.md`).

**σ = 26, so isn't it a small world?** No. σ is big only because a random graph's clustering is almost zero, while the paths are 4.5 times longer than random. Stop to stop it is a large world; route to route, with 1.67 changes on average, it is a small one.

**Why is it so much more fragile than the theory?** The theory assumes random wiring. A rewired copy with exactly the same degrees matches the theory (29%), so the degrees are not the cause; the wiring is. Real links follow roads, in corridors joined at a few points, so there are few independent ways round a failure. Chains of two-neighbour stops are not the reason: they are no longer than in the rewired copies.

**Isn't Q = 0.93 just geography?** Partly. Any network drawn on a map tends to score a high Q, and the rewired copies throw the geography away, so beating them is a low bar. The planned checks are repeated Leiden runs with a resolution sweep, and null models that keep the geography (next steps 5 and 6 in the follow-up note).

**Why not eigenvector centrality?** It localises: 98% of stops score below 0.1% of the maximum (IPR 0.11, against 0.0007 for an even spread), so it cannot rank most stops. Its correlations in Figure 10 even shift slightly between runs, because so many of its scores are zero to within rounding error.

**How reliable are the timetable times?** The feed marks every time as approximate (timepoint = 0), so times between timing points are estimates. That is one reason today's graphs use road distance. Live bus positions from the Bus Open Data Service would give real running times.

**Why does the diameter jump from 102 to 121 stops?** It is a maximum, set by the single most extreme pair of stops. The county routes were shortcuts between outer branches, so without them the longest shortest path grows. Averages barely move (mean path 33–35 stops).

**Does walking between stops change anything?** Hardly. Rankings with and without walks correlate at 0.87, the centre's share of the top 50 stays at 14%, and walks carry 4.8% of shortest-path traffic. One caveat: changing buses costs nothing in the model, so adding waiting time is a next step.

**How did you count buses a day at a stop?** As half the buses on its links, because each bus passing through uses two of them, one arriving and one leaving. The first look forgot to halve, which doubled the busiest stops to 2,280 a day; the right figure is 1,140, and Figure 8 is now corrected.

**What comes next?** Agree the main network with the supervisor (the suggestion is the core, with the full network as a check). Then add the NET tram as a second layer, which raised the 50% point from 10.8% to 12.6–14.7% in the earlier test; test the communities' stability; and write up the proofs behind the key results (Brandes, Tarjan, the percolation threshold).

## Appendix: the Python code behind each section

**Every number and figure in this doc comes from the code below, copied exactly from the scripts that produced them. Each part starts with a link back to its section, and each figure in the main text links to its code here.**

**Where the code is.** There are eight scripts in the dissertation's code folder, on your PC at D:\Claude\University\Dissertation\code and in the NTU OneDrive folder Dissertation - Transport networks. README.md beside them says how to install Python and re-run everything.

| Script | What it does | Figures in this doc |
|---|---|---|
| nottnet.py | The library: loading the timetable, merging stops, building L- and P-space, random nulls, percolation theory, removal curves | none |
| first_look.py | The first look (23 November): statistics against random nulls, centralities by time, robustness | 3, 9, 10 |
| talk_figures.py | Figures sized for slides | 1, 2, 4, 6, 8, 13 |
| network_metrics.py | Today's measures: road distances, walking network, coverage, components, diameters, betweenness, communities | none |
| network_figures.py | Today's figures | 5, 7, 11, 12 |
| service_sensitivity.py | Step 1: full, NCT-only and core networks, and the cut-off sweep | 14 |
| data_audit.py | Timetable checks: frequencies, waiting, vehicle blocks, chains | none |
| layer_tests.py | The second-layer tests (24 November): traffic counts, census, deprivation, tram | none |

**Libraries.** pandas and NumPy hold the tables. NetworkX builds the graphs, and python-igraph 1.0 computes most measures fast (shortest paths, betweenness, components, Leiden). SciPy gives sparse Dijkstra and k-d trees for the walking network, pyosmium reads OpenStreetMap, pyproj converts coordinates, and matplotlib draws the figures.

**How to read the excerpts.** Each excerpt names its file and lines. Excerpts from inside a long function, such as analyse() or main(), have their indentation removed and use variables set up earlier in that function. Constants such as KX and KY, which turn degrees into metres, are set at the top of each file. Helpers that only lay out or style figures (map frames, labels, fonts, saving) are left out; they sit at the top of talk_figures.py and network_figures.py.

### A1. From timetable to graph

**Back to** [**section 1**](#1-from-timetable-to-graph)**.** Four steps turn the timetable into a graph: pick the trips that run on 25 November, merge stop points into stops, turn each trip's run of stops into consecutive pairs (the links), and measure each link's length along the road.

**What to look for in the code.**

- **Which trips run:** a trip runs if its service's calendar covers the date and that weekday. calendar_dates.txt, when present, can add a service (exception_type 1) or remove one (2).
- **Merging:** union–find. Every pair of same-named stop points within 200 m is joined (haversine distance, along the Earth's surface), and each joined group becomes one node.
- **Links:** stop_times is sorted by trip and sequence, and shift(-1) pairs each stop with the next. A pair that merging turned into a loop from a stop to itself is dropped. Scheduled time is the next arrival minus this departure.
- **L-space and P-space:** L-space groups the pairs by link, counting trips (buses per day) and taking the median time. P-space links every two stops that share a route, so each route becomes a complete subgraph.
- **Road length:** project_monotone places each stop on the route's path, only ever searching forwards, so a route that doubles back is not confused. Each link then takes the trip-weighted median (wmedian).
- **Directed and undirected:** D keeps each direction separately. U merges the two directions, adding their buses and keeping the shorter road length and time. Only the largest connected piece is kept.

**nottnet.py, lines 28–70:** load the timetable and find the trips that run on the day.

```
def load_gtfs(folder: str | Path) -> dict[str, pd.DataFrame]:    """Read the GTFS text files we need. Identifiers are kept as strings."""    folder = Path(folder)    read = lambda name: pd.read_csv(folder / f"{name}.txt", dtype=str, keep_default_na=False)    g = {name: read(name) for name in ("agency", "routes", "stops", "trips", "calendar", "stop_times")}    if (folder / "calendar_dates.txt").exists():        g["calendar_dates"] = read("calendar_dates")    s = g["stops"]    s["stop_lat"] = s["stop_lat"].astype(float)    s["stop_lon"] = s["stop_lon"].astype(float)    # Some feeds contain placeholder coordinates (0, 0). Borrow the position of a stop with the same    # name (normally the stop on the other side of the road); otherwise leave the position missing.    bad = (s["stop_lat"].abs() < 1) & (s["stop_lon"].abs() < 1)    good = s[~bad].groupby("stop_name")[["stop_lat", "stop_lon"]].mean()    for i in s.index[bad]:        name = s.at[i, "stop_name"]        s.loc[i, ["stop_lat", "stop_lon"]] = good.loc[name].values if name in good.index else (np.nan, np.nan)    g["fixed_stops"] = s.loc[bad, ["stop_id", "stop_name"]].assign(imputed=s.loc[bad, "stop_lat"].notna())    st = g["stop_times"]    st["stop_sequence"] = st["stop_sequence"].astype(int)    st["arr_s"] = hhmmss_to_seconds(st["arrival_time"])    st["dep_s"] = hhmmss_to_seconds(st["departure_time"])    return gdef hhmmss_to_seconds(col: pd.Series) -> pd.Series:    """GTFS times may exceed 24:00:00 (trips running past midnight), so parse manually."""    parts = col.str.split(":", expand=True).astype(int)    return parts[0] * 3600 + parts[1] * 60 + parts[2]def active_trip_ids(g: dict[str, pd.DataFrame], date: str) -> set[str]:    """Trips running on `date` (YYYYMMDD), using calendar.txt (+ calendar_dates.txt if present)."""    cal = g["calendar"]    weekday = datetime.strptime(date, "%Y%m%d").strftime("%A").lower()    on = cal[(cal["start_date"] <= date) & (cal["end_date"] >= date) & (cal[weekday] == "1")]    services = set(on["service_id"])    if "calendar_dates" in g:        cd = g["calendar_dates"][g["calendar_dates"]["date"] == date]        services |= set(cd.loc[cd["exception_type"] == "1", "service_id"])        services -= set(cd.loc[cd["exception_type"] == "2", "service_id"])    trips = g["trips"]    return set(trips.loc[trips["service_id"].isin(services), "trip_id"])
```

**nottnet.py, lines 76–148:** merge stop points into stops, and turn each trip into consecutive pairs.

```
def haversine_m(lat1, lon1, lat2, lon2):    """Great-circle distance in metres (vectorised)."""    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2    return 2 * EARTH_RADIUS_M * np.arcsin(np.sqrt(a))# --------------------------------------------------------------------------------------# Stop merging: GTFS lists each side of the road as a separate stop. For an undirected# network we merge stops with the same name that lie within `radius_m` of each other.# radius_m = 0 keeps every stop point separate (use this for a sensitivity check).# --------------------------------------------------------------------------------------def merge_stops(stops: pd.DataFrame, radius_m: float = 200.0, any_name_radius_m: float = 0.0) -> tuple[dict[str, int], pd.DataFrame]:    """Union of two rules: same-name stops within `radius_m`, and (optionally) ANY stops within    `any_name_radius_m` (e.g. stops on different streets at the same junction)."""    parent = {sid: sid for sid in stops["stop_id"]}    def find(x):        while parent[x] != x:            parent[x] = parent[parent[x]]            x = parent[x]        return x    if radius_m > 0:        for _, grp in stops.groupby("stop_name"):            ids, lat, lon = grp["stop_id"].to_numpy(), grp["stop_lat"].to_numpy(), grp["stop_lon"].to_numpy()            for i in range(len(ids)):                d = haversine_m(lat[i], lon[i], lat[i + 1:], lon[i + 1:])                for j in np.nonzero(d <= radius_m)[0]:                    parent[find(ids[i + 1 + j])] = find(ids[i])    if any_name_radius_m > 0:        ids, lat, lon = stops["stop_id"].to_numpy(), stops["stop_lat"].to_numpy(), stops["stop_lon"].to_numpy()        for i in range(len(ids)):            d = haversine_m(lat[i], lon[i], lat[i + 1:], lon[i + 1:])            for j in np.nonzero(d <= any_name_radius_m)[0]:                parent[find(ids[i + 1 + j])] = find(ids[i])    roots = stops["stop_id"].map(find)    groups = stops.assign(root=roots).groupby("root")    nodes = groups.agg(name=("stop_name", "first"), lat=("stop_lat", "mean"),                       lon=("stop_lon", "mean"), n_stop_points=("stop_id", "size")).reset_index()    # disambiguate repeated names, e.g. two different "Main Street" clusters    dup = nodes.groupby("name").cumcount()    nodes["label"] = np.where(dup > 0, nodes["name"] + " (" + (dup + 1).astype(str) + ")", nodes["name"])    nodes["node"] = np.arange(len(nodes))    root_to_node = dict(zip(nodes["root"], nodes["node"]))    stop_to_node = {sid: root_to_node[r] for sid, r in zip(stops["stop_id"], roots)}    return stop_to_node, nodes.drop(columns="root")# --------------------------------------------------------------------------------------# Network construction# --------------------------------------------------------------------------------------def _consecutive_pairs(g, trips: set[str], stop_to_node: dict[str, int]) -> pd.DataFrame:    st = g["stop_times"]    st = st[st["trip_id"].isin(trips)].sort_values(["trip_id", "stop_sequence"]).copy()    st["node"] = st["stop_id"].map(stop_to_node)    st = st.dropna(subset=["node"])                              # stop_times rows whose stop is missing from stops.txt    st["node"] = st["node"].astype(int)    st["next_node"] = st.groupby("trip_id")["node"].shift(-1)    st["next_arr_s"] = st.groupby("trip_id")["arr_s"].shift(-1)    pairs = st.dropna(subset=["next_node"]).copy()    pairs["next_node"] = pairs["next_node"].astype(int)    pairs = pairs[pairs["node"] != pairs["next_node"]]          # drop self-loops created by merging    pairs["time_s"] = (pairs["next_arr_s"] - pairs["dep_s"]).clip(lower=0)    route_of = dict(zip(g["trips"]["trip_id"], g["trips"]["route_id"]))    pairs["route_id"] = pairs["trip_id"].map(route_of)    return pairsdef _add_nodes(G: nx.Graph, nodes: pd.DataFrame, used: set[int]) -> None:    for r in nodes[nodes["node"].isin(used)].itertuples():        G.add_node(int(r.node), name=r.label, lat=float(r.lat), lon=float(r.lon), n_stop_points=int(r.n_stop_points))
```

**nottnet.py, lines 151–197:** build L-space and P-space.

```
def build_lspace(g, trips, stop_to_node, nodes, peak=(7 * 3600, 10 * 3600)) -> nx.Graph:    """Undirected L-space graph. Edge attributes:       trips     : trips per day along the link (both directions)       peak_tph  : trips per hour during the `peak` window (default 07:00-10:00)       time_s    : median scheduled in-vehicle time (seconds)       n_routes  : number of distinct routes using the link       route_id  : the route running most trips on the link (used for colouring maps)       dist_m    : straight-line distance between the two stop clusters"""    p = _consecutive_pairs(g, trips, stop_to_node)    p["a"] = p[["node", "next_node"]].min(axis=1)    p["b"] = p[["node", "next_node"]].max(axis=1)    p["is_peak"] = (p["dep_s"] >= peak[0]) & (p["dep_s"] < peak[1])    agg = p.groupby(["a", "b"]).agg(trips=("trip_id", "size"), peak_trips=("is_peak", "sum"),                                    time_s=("time_s", "median"), n_routes=("route_id", "nunique")).reset_index()    top_route = p.groupby(["a", "b", "route_id"]).size().reset_index(name="k").sort_values("k").drop_duplicates(["a", "b"], keep="last")    agg = agg.merge(top_route[["a", "b", "route_id"]], on=["a", "b"])    G = nx.Graph()    _add_nodes(G, nodes, set(agg["a"]) | set(agg["b"]))    for r in agg.itertuples():        G.add_edge(int(r.a), int(r.b), trips=int(r.trips), peak_tph=float(r.peak_trips) / ((peak[1] - peak[0]) / 3600),                   time_s=max(float(r.time_s), 1.0), n_routes=int(r.n_routes), route_id=r.route_id)    for u, v in G.edges:        G[u][v]["dist_m"] = float(haversine_m(G.nodes[u]["lat"], G.nodes[u]["lon"], G.nodes[v]["lat"], G.nodes[v]["lon"]))    return Gdef route_node_sets(g, trips, stop_to_node) -> dict[str, set[int]]:    st = g["stop_times"]    st = st[st["trip_id"].isin(trips)]    route_of = dict(zip(g["trips"]["trip_id"], g["trips"]["route_id"]))    df = pd.DataFrame({"route_id": st["trip_id"].map(route_of), "node": st["stop_id"].map(stop_to_node)}).dropna()    return {r: set(grp["node"].astype(int)) for r, grp in df.groupby("route_id")}def build_pspace(route_sets: dict[str, set[int]], nodes: pd.DataFrame) -> nx.Graph:    """Undirected P-space graph; edge weight `n_routes` = number of routes serving both stops."""    G = nx.Graph()    _add_nodes(G, nodes, set().union(*route_sets.values()))    for members in route_sets.values():        m = sorted(members)        for i in range(len(m)):            for j in range(i + 1, len(m)):                if G.has_edge(m[i], m[j]):                    G[m[i]][m[j]]["n_routes"] += 1                else:                    G.add_edge(m[i], m[j], n_routes=1)    return G
```

**network_metrics.py, lines 56–111:** road length of each link, measured along the route's path.

```
def xy_m(lat, lon):    return np.column_stack([np.asarray(lon, float) * KX, np.asarray(lat, float) * KY])def wmedian(values, weights):    o = np.argsort(values)    v, w = np.asarray(values, float)[o], np.asarray(weights, float)[o]    return float(v[np.searchsorted(np.cumsum(w), 0.5 * w.sum())])# ------------------------------------------------------------------------------ road distance along shapesdef project_monotone(S, P, C, window=600, lost=150.0):    """Position along a route shape (metres) of each stop, moving forward only."""    j0, out, fallbacks = 0, [], 0    for s in S:        j1 = min(len(P), j0 + window)        d = np.hypot(*(P[j0:j1] - s).T)        j = j0 + int(np.argmin(d))        if d.min() > lost:                                     # lost the route: search the rest of the shape            d2 = np.hypot(*(P[j0:] - s).T)            j = j0 + int(np.argmin(d2))            fallbacks += 1        out.append(C[j])        j0 = j    return np.array(out), fallbacksdef road_distances(g, trips, gtfs, s2n):    st = g["stop_times"]    st = st[st["trip_id"].isin(trips)].sort_values(["trip_id", "stop_sequence"])    shape_of = dict(zip(g["trips"]["trip_id"], g["trips"]["shape_id"]))    stops = g["stops"].set_index("stop_id")    sh = pd.read_csv(Path(gtfs) / "shapes.txt", dtype={"shape_id": str}).sort_values(["shape_id", "shape_pt_sequence"])    shapes = {}    for sid, d in sh.groupby("shape_id"):        P = xy_m(d["shape_pt_lat"].values, d["shape_pt_lon"].values)        shapes[sid] = (P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))])    patterns = st.groupby("trip_id")["stop_id"].apply(tuple)    counts = pd.Series([(shape_of[t], seq) for t, seq in patterns.items()]).value_counts()    rec, fallbacks, nonpos = {}, 0, 0    for (sid, seq), n_trips in counts.items():        S = xy_m(stops.loc[list(seq), "stop_lat"].values, stops.loc[list(seq), "stop_lon"].values)        if sid not in shapes or np.isnan(S).any():            continue        pos, fb = project_monotone(S, *shapes[sid])        fallbacks += fb        for a, b, d in zip(seq[:-1], seq[1:], np.diff(pos)):            u, v = s2n.get(a), s2n.get(b)            if u is None or v is None or u == v:                continue            if d <= 0:                nonpos += 1                continue            rec.setdefault((int(u), int(v)), []).append((d, n_trips))    road = {k: wmedian([d for d, _ in r], [w for _, w in r]) for k, r in rec.items()}    return road, {"patterns": int(len(counts)), "projection_fallbacks": int(fallbacks), "non_positive_segments": int(nonpos)}
```

**network_metrics.py, lines 236–262:** prepare() loads everything once.

```
def prepare(gtfs, osm, raw, date, tick=print):    raw = Path(raw)    g = nn.load_gtfs(gtfs)    trips = nn.active_trip_ids(g, date)    s2n, nodes = nn.merge_stops(g["stops"], 200.0)    pairs = nn._consecutive_pairs(g, trips, s2n)    road, rinfo = road_distances(g, trips, gtfs, s2n)    info = nodes.set_index("node")    used = sorted(set(pairs["node"]) | set(pairs["next_node"]))    lat, lon = info.loc[used, "lat"].values.astype(float), info.loc[used, "lon"].values.astype(float)    M, WXY, main = walking_graph(osm, (lat.min() - 0.02, lat.max() + 0.02, lon.min() - 0.03, lon.max() + 0.03))    tick(f"set-up: timetable, road distances and walking network ({M.shape[0]:,} OSM nodes)")    imd = pd.read_csv(raw / "imd2025/File_7_IoD2025_All_Ranks_Scores_Deciles_Population_Denominators.csv")    imd = imd[imd["Local Authority District name (2024)"] == "Nottingham"]    pop_col = next(c for c in imd.columns if c.lower().startswith("total population"))    ls = pd.read_csv(raw / "ons_geography/lsoa2021_pwc.csv", encoding="utf-8-sig")    imd = imd.merge(ls[["Code", "x", "y"]], left_on="LSOA code (2021)", right_on="Code")    lon_l, lat_l = Transformer.from_crs(27700, 4326, always_xy=True).transform(imd["x"].values, imd["y"].values)    tree = cKDTree(WXY[main])    d_l, n_l = snap(tree, main, xy_m(lat_l, lon_l))    agency_of_route = dict(zip(g["routes"]["route_id"], g["routes"]["agency_id"]))    agency = {t: agency_of_route[r] for t, r in zip(g["trips"]["trip_id"], g["trips"]["route_id"])}    st = g["stop_times"].loc[g["stop_times"]["trip_id"].isin(trips), ["trip_id", "stop_id"]]    colour = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"].fillna("").str.upper()))    return {"g": g, "date": date, "trips": trips, "s2n": s2n, "info": info, "pairs": pairs, "road": road, "rinfo": rinfo,            "M": M, "WXY": WXY, "main": main, "tree": tree, "imd": imd, "pop_col": pop_col, "d_l": d_l, "n_l": n_l,            "agency": agency, "st": st, "colour": colour}
```

**network_metrics.py, lines 266–324:** the first part of analyse(), building the directed and undirected bus graphs and their weights.

```
def analyse(ctx, label="full", operators=None, min_link_buses=0, walk=True, nulls=10, out=None, tick=print):    g, s2n, info, road = ctx["g"], ctx["s2n"], ctx["info"], ctx["road"]    trips = ctx["trips"] if not operators else {t for t in ctx["trips"] if ctx["agency"][t] in operators}    pairs = ctx["pairs"][ctx["pairs"]["trip_id"].isin(trips)]    R = {"label": label, "operators": sorted(operators) if operators else "all", "min_link_buses": min_link_buses,         "date": ctx["date"], "trips": len(trips), "routes": int(pairs["route_id"].nunique()),         "walk_speed_m_per_min": WALK_M_PER_MIN, "walk_limit_m": WALK_10, "road_distance": dict(ctx["rinfo"]),         "walk_network": {"osm_nodes": int(ctx["M"].shape[0]), "osm_links": int(ctx["M"].nnz // 2)}}    # ---------------------------------------------------------------- bus graphs    agg = pairs.groupby(["node", "next_node"]).agg(trips=("trip_id", "size"), time_s=("time_s", "median"),                                                   n_routes=("route_id", "nunique")).reset_index()    dom = pairs.groupby(["node", "next_node", "route_id"]).size().reset_index(name="k").sort_values("k").drop_duplicates(["node", "next_node"], keep="last")    agg = agg.merge(dom[["node", "next_node", "route_id"]], on=["node", "next_node"])    D = nx.DiGraph()    for n in set(agg["node"]) | set(agg["next_node"]):        r = info.loc[n]        D.add_node(int(n), name=r["label"], lat=float(r["lat"]), lon=float(r["lon"]))    XYn = {n: xy_m(D.nodes[n]["lat"], D.nodes[n]["lon"])[0] for n in D.nodes}    missing_road = 0    for r in agg.itertuples():        u, v = int(r.node), int(r.next_node)        line = float(np.hypot(*(XYn[u] - XYn[v])))        rd = road.get((u, v))        if rd is None:            rd, missing_road = line * 1.3, missing_road + 1            # no shape match: straight line x typical detour        D.add_edge(u, v, trips=int(r.trips), time_s=max(float(r.time_s), 1.0), road_m=max(rd, 1.0), line_m=line,                   n_routes=int(r.n_routes), route_id=r.route_id)    R["road_distance"]["edges_without_shape_match"] = missing_road    U = nx.Graph()    U.add_nodes_from(D.nodes(data=True))    for u, v, d in D.edges(data=True):        if U.has_edge(u, v):            e = U[u][v]            e["trips"] += d["trips"]            e["road_m"] = min(e["road_m"], d["road_m"])            e["time_s"] = min(e["time_s"], d["time_s"])            if d["trips"] > e["_top"]:                e["route_id"], e["_top"] = d["route_id"], d["trips"]        else:            U.add_edge(u, v, trips=d["trips"], road_m=d["road_m"], time_s=d["time_s"], line_m=d["line_m"],                       route_id=d["route_id"], _top=d["trips"])    for u, v in U.edges:        del U[u][v]["_top"]    n0, m0 = U.number_of_nodes(), U.number_of_edges()    if min_link_buses > 0:                                         # drop rarely served links        U.remove_edges_from([(u, v) for u, v, d in U.edges(data=True) if d["trips"] < min_link_buses])        D.remove_edges_from([e for e in list(D.edges) if not U.has_edge(*e)])    keep = max(nx.connected_components(U), key=len)                # largest connected piece    dropped = sorted(set(U.nodes) - keep, key=lambda n: U.nodes[n]["name"])    U, D = U.subgraph(keep).copy(), D.subgraph(keep).copy()    R["filter"] = {"stops_before": n0, "links_before": m0, "stops_kept": U.number_of_nodes(), "links_kept": U.number_of_edges(),                   "stops_dropped": len(dropped)}    ratio = np.array([d["road_m"] / max(d["line_m"], 1) for _, _, d in U.edges(data=True)])    R["graphs"] = {"nodes": U.number_of_nodes(), "undirected_edges": U.number_of_edges(), "directed_edges": D.number_of_edges(),                   "road_km_total_undirected": float(sum(d["road_m"] for *_, d in U.edges(data=True)) / 1000),                   "median_road_over_straight": float(np.median(ratio))}    tick(f"[{label}] bus graphs: {U.number_of_nodes()} stops, {U.number_of_edges()} undirected / {D.number_of_edges()} directed links")
```

#### Figure 1 code: the route map

Each link takes the colour of its main route (route_color); white or blank colours are drawn grey. Line width grows with the square root of buses per day, so busy corridors stand out without swamping the map.

**talk_figures.py, lines 213–231:** route_map().

```
def route_map(G, route_colours, path, sizes):    """Right-hand map panel for 'Why Nottingham's buses?': links in NCT route colours, width = buses per day."""    w, h = 920, 1080    fig = new_fig(w, h, CARD)    m = MapFrame(fig, w, h, (470, 500), 64)    E, segs, trips = edges_km(G)    s = np.sqrt(trips / trips.max())    cols = []    for u, v in E:        c = route_colours.get(G[u][v]["route_id"])        c = str(c).strip() if isinstance(c, str) else ""        cols.append("#" + c if len(c) == 6 and c.upper() != "FFFFFF" else "#AEB6C2")    o = np.argsort(trips)    m.ax.add_collection(LineCollection(segs[o], colors=np.array(cols)[o], linewidths=(1.4 + 6.2 * s[o]) * PT,                                       capstyle="round", joinstyle="round"))    m.ax.scatter([0], [0], s=(22 * PT) ** 2, facecolor="none", edgecolor=INK, linewidths=3.5 * PT, zorder=6)    placed = [scale_bar(m, 2, CARD)]    place_labels(m, [(0, 0, "City centre")], CARD, placed)    save(fig, path, sizes, w, h)
```

### A2. Degree

**Back to** [**section 2**](#2-degree-how-many-neighbours-each-stop-has)**.** Degree is read straight off the graph: L.degree() gives each stop's number of neighbours. The Poisson comparison uses the same mean, λ = ⟨k⟩ = 2.55.

#### Figure 2 code: neighbours of a stop

share[k − 1] is the fraction of stops with exactly k neighbours, and the highlighted bar is k = 2. poisson_share_k2 is the Poisson prediction for the same bar, e^(−λ)λ²/2 = 25%.

**talk_figures.py, lines 432–438:** degree shares and the Poisson share, in main().

```
deg = np.array([d for _, d in L.degree()])share = np.array([np.mean(deg == k) for k in range(1, deg.max() + 1)])bars(share, [str(k) for k in range(1, deg.max() + 1)], 1, f"{share[1]:.0%}", "Neighbours of a stop (degree)",     out / "bars_degree.png", sizes, ymax=0.72, yticks=[0, 0.2, 0.4, 0.6])lam = deg.mean()facts["degree_share"] = {int(k): round(float(s), 4) for k, s in zip(range(1, deg.max() + 1), share)}facts["poisson_share_k2"] = round(float(np.exp(-lam) * lam ** 2 / 2), 4)
```

**talk_figures.py, lines 323–344:** bars(), the bar chart behind Figures 2 and 4.

```
def bars(values, labels, highlight, value_text, xlabel, path, sizes, ymax, yticks):    """Small bar chart for the two cards on 'Is it a small world?' (one series, one bar highlighted)."""    w, h = 736, 270    fig = new_fig(w, h, CARD)    ax = ax_px(fig, w, h, left=72, bottom=68, right=8, top=40)    ax.set_facecolor(CARD)    for sp in ("top", "right", "left"):        ax.spines[sp].set_visible(False)    ax.grid(axis="y", color=GRID, lw=2 * PT)    ax.set_axisbelow(True)    xs = np.arange(len(values))    ax.set_xlim(-0.6, len(values) - 0.4)    ax.set_ylim(0, ymax)    ax.set_xticks(xs)    ax.set_xticklabels(labels)    ax.set_yticks(yticks)    ax.set_yticklabels([f"{t:.0%}" for t in yticks])    rounded_bars(fig, ax, xs, values, [BLUE if i == highlight else OTHER for i in xs], width_px=28)    ax.annotate(value_text, (highlight, values[highlight]), xytext=(0, 10 * PT), textcoords="offset points",                ha="center", va="bottom", fontsize=24 * PT, fontweight="bold", color=INK)    fig.text((w - 8) / w, 4 / h, xlabel, fontsize=24 * PT, color=INK2, ha="right", va="bottom")    save(fig, path, sizes, w, h)
```

#### Figure 3 code: degree distributions

Left: the L-space degree distribution against the Poisson pmf with the same mean. Middle and right: P-space's complementary cumulative distribution P(K ≥ k) on log-linear and log-log axes. A straight line on log-linear axes means exponential decay; on log-log axes it would mean a power law.

**first_look.py, lines 244–262:** Figure 3, in main().

```
fig, axs = plt.subplots(1, 3, figsize=FIGSIZE)kL = np.array([d for _, d in L.degree()])ks = np.arange(1, kL.max() + 1)axs[0].bar(ks, [np.mean(kL == k) for k in ks], color="#4c72b0", label="NCT L-space")lam = kL.mean()from scipy.stats import poissonaxs[0].plot(ks, poisson.pmf(ks, lam), "o-", color="#dd8452", label=f"Poisson, mean {lam:.2f} (Erdős–Rényi)")axs[0].set_xlabel("degree k (neighbouring stops)"); axs[0].set_ylabel("P(k)"); axs[0].set_title("L-space degree distribution"); axs[0].legend(fontsize=9)kP = np.sort(np.array([d for _, d in P.degree()]))ccdf = 1 - np.arange(len(kP)) / len(kP)axs[1].semilogy(kP, ccdf, ".", ms=3, color="#55a868"); axs[1].set_title("P-space: P(K ≥ k), log-linear")axs[1].set_xlabel("degree k (stops reachable without changing)"); axs[1].set_ylabel("P(K ≥ k)")axs[2].loglog(kP, ccdf, ".", ms=3, color="#55a868"); axs[2].set_title("P-space: P(K ≥ k), log-log")axs[2].set_xlabel("degree k")axs[2].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())      # avoid overlapping minor tick labelsfor ax in axs:    ax.grid(alpha=0.3)fig.suptitle("Degree distributions: a straight line on log-linear axes suggests exponential decay; on log-log axes, a power law", fontsize=11)fig.tight_layout(); fig.savefig(out / "fig3_degree_distributions.png", dpi=DPI); plt.close(fig)
```

### A3. Paths, small world and diameter

**Back to** [**section 3**](#3-paths-diameter-and-the-small-world-question)**.** igraph computes the mean path length and the clustering coefficient. The random graphs behind σ are Erdős–Rényi G(N, M) graphs with the same numbers of stops and links. Diameters come from igraph's get_diameter: unweighted for stops, weighted for road metres and seconds.

**What to look for in the code.**

- **Clustering:** avg_clustering counts stops with fewer than two neighbours as 0, as in the definition of Cᵢ.
- **σ:** the ratio of clustering coefficients divided by the ratio of mean path lengths, against the average over the Erdős–Rényi samples.
- **Directed diameter:** computed on the largest strongly connected component (G_scc), because outside it some pairs of stops cannot reach each other at all.

**nottnet.py, lines 216–271:** giant component, summary statistics and random-graph nulls.

```
def giant(G: nx.Graph) -> nx.Graph:    return G.subgraph(max(nx.connected_components(G), key=len)).copy()def summarise(G: nx.Graph) -> dict:    """Standard statistics. Path-based quantities are computed on the giant component."""    GC = giant(G)    deg = np.array([d for _, d in G.degree()])    return {        "nodes": G.number_of_nodes(), "edges": G.number_of_edges(),        "mean_degree": deg.mean(), "max_degree": int(deg.max()),        "density": nx.density(G), "components": nx.number_connected_components(G),        "giant_fraction": GC.number_of_nodes() / G.number_of_nodes(),        "diameter": nx.diameter(GC), "avg_path_length": nx.average_shortest_path_length(GC),        "avg_clustering": nx.average_clustering(G), "transitivity": nx.transitivity(G),        "assortativity": nx.degree_assortativity_coefficient(G),        "global_efficiency": nx.global_efficiency(G),    }def summarise_fast(G: nx.Graph) -> dict:    """Same statistics as `summarise`, computed with igraph (needed for dense P-space graphs).    avg_clustering counts nodes of degree < 2 as zero (matches networkx.average_clustering)."""    h, _ = to_igraph(G)    n, m = h.vcount(), h.ecount()    deg = np.array(h.degree())    comps = h.connected_components()    gc = comps.giant()    return {        "nodes": n, "edges": m, "mean_degree": float(deg.mean()), "max_degree": int(deg.max()),        "density": 2 * m / (n * (n - 1)), "components": len(comps), "giant_fraction": gc.vcount() / n,        "diameter": gc.diameter(), "avg_path_length": gc.average_path_length(),        "avg_clustering": h.transitivity_avglocal_undirected(mode="zero"),        "transitivity": h.transitivity_undirected(),        "assortativity": h.assortativity_degree(directed=False),        "global_efficiency": _efficiency(h, n),    }def null_samples(G: nx.Graph, kind: str, n: int, seed: int = 0) -> list[nx.Graph]:    """'er' = Erdos-Renyi G(N, M) with the same N and M;       'config' = degree-preserving rewiring (Maslov & Sneppen 2002), ~10 swaps per edge."""    rng = np.random.default_rng(seed)    out = []    for _ in range(n):        s = int(rng.integers(1 << 31))        if kind == "er":            out.append(nx.gnm_random_graph(G.number_of_nodes(), G.number_of_edges(), seed=s))        elif kind == "config":            H = nx.Graph(G)            m = H.number_of_edges()            nx.double_edge_swap(H, nswap=10 * m, max_tries=100 * m, seed=s)            out.append(H)        else:            raise ValueError(kind)    return out
```

**first_look.py, lines 138–152:** statistics for each network against its nulls, in main().

```
# ---------------------------------------------------------------- 4. statistics + nullsstats = {"L-space (stops merged)": nn.summarise_fast(L), "L-space (no merging)": nn.summarise_fast(L0),         "L-space (also merge any stops within 100 m)": nn.summarise_fast(LB),         "P-space": nn.summarise_fast(P), "C-space (routes)": nn.summarise_fast(C)}for kind, label in (("er", "Erdős–Rényi null (same N, M)"), ("config", "Degree-preserving null")):    samples = [nn.summarise_fast(H) for H in nn.null_samples(L, kind, a.null_samples, seed=a.seed)]    stats[label] = {k: float(np.mean([s[k] for s in samples])) for k in samples[0]}    stats[label + " (sd)"] = {k: float(np.std([s[k] for s in samples])) for k in samples[0]}Ls, Er = stats["L-space (stops merged)"], stats["Erdős–Rényi null (same N, M)"]sigma = (Ls["avg_clustering"] / Er["avg_clustering"]) / (Ls["avg_path_length"] / Er["avg_path_length"]) if Er["avg_clustering"] > 0 else float("nan")R["small_world_sigma_L"] = sigmastats_df = pd.DataFrame(stats).Tstats_df.to_csv(out / "network_statistics.csv")tick("statistics done")
```

**network_metrics.py, lines 378–400:** diameters by stops, road metres and time, in analyse().

```
def diam(h, nodes_, w, directed):    path = h.get_diameter(directed=directed, weights=w)    if w is None:        length = len(path) - 1    else:        eids = h.get_eids(pairs=list(zip(path[:-1], path[1:])), directed=directed)        length = float(sum(h.es[e][w] for e in eids))    return {"length": length, "from": name(nodes_, path[0]), "to": name(nodes_, path[-1]), "stops_on_path": len(path),            "path_nodes": [int(nodes_[i]) for i in path]}G_scc = hD.induced_subgraph(giant)nodes_scc = [nodesD[i] for i in giant]R["diameter"] = {    "undirected_hops": diam(hU, nodesU, None, False),    "undirected_road_m": diam(hU, nodesU, "road_m", False),    "undirected_time_s": diam(hU, nodesU, "time_s", False),    "directed_scc_hops": diam(G_scc, nodes_scc, None, True),    "directed_scc_road_m": diam(G_scc, nodes_scc, "road_m", True),    "directed_scc_time_s": diam(G_scc, nodes_scc, "time_s", True),    "undirected_mean_hops": float(hU.average_path_length(directed=False)),    "directed_scc_mean_hops": float(G_scc.average_path_length(directed=True)),}
```

#### Figure 4 code: changes of bus

In P-space a path of length d uses d routes, so it needs d − 1 changes. The histogram of P-space path lengths, shifted by one, is therefore the distribution of changes; path_length_hist counts each pair of stops once. The bars are drawn by bars() from A2.

**talk_figures.py, lines 440–448:** changes of bus from P-space path lengths, in main().

```
hist = nn.to_igraph(P)[0].path_length_hist(directed=False)counts = {int(lo): int(c) for lo, hi, c in hist.bins()}total = sum(counts.values()) + getattr(hist, "unconnected", 0)changes = np.array([counts.get(d, 0) / total for d in range(1, max(counts) + 1)])facts["changes_share"] = {d - 1: round(float(s), 4) for d, s in zip(range(1, max(counts) + 1), changes)}facts["at_most_one_change"] = round(float(changes[:2].sum()), 4)hi = int(np.argmax(changes))bars(changes, [str(c) for c in range(len(changes))], hi, f"{changes[hi]:.0%}", "Changes of bus needed",     out / "bars_changes.png", sizes, ymax=0.72, yticks=[0, 0.2, 0.4, 0.6])
```

#### Figure 5 code: the diameter path

The path is the one get_diameter returned for the undirected graph counted in stops. It is drawn in orange over the whole network, with its two end stops labelled.

**network_figures.py, lines 152–172:** Figure 5, in main().

```
# ------------------------------------------------------------ 4. diameter pathw, h = 1200, 900fig = tf.new_fig(w, h, tf.CARD)path = R["diameter"]["undirected_hops"]["path_nodes"]P = np.array([pos[n] for n in path])span = np.ptp(P, axis=0)k = min((w - 200) / span[0], (h - 260) / span[1], 60)c = P.min(0) + span / 2m = tf.MapFrame(fig, w, h, (w / 2 - c[0] * k, h / 2 + 50 + c[1] * k), k)m.ax.add_collection(LineCollection(seg, colors="#D3D7DE", linewidths=1.2 * tf.PT, capstyle="round", zorder=1))m.ax.plot(P[:, 0], P[:, 1], color=tf.ORANGE, lw=4 * tf.PT, solid_capstyle="round", zorder=3)m.ax.scatter(P[[0, -1], 0], P[[0, -1], 1], s=(16 * tf.PT) ** 2, color=tf.INK, edgecolors=tf.CARD, linewidths=2 * tf.PT, zorder=4)placed = [tf.scale_bar(m, 5, tf.CARD), (0, 0, w, 130)]tf.place_labels(m, [(P[0, 0], P[0, 1], name[path[0]]), (P[-1, 0], P[-1, 1], name[path[-1]])], tf.CARD, placed, fs=22)d = R["diameter"]# end stops checked in the timetable: route 1 (Loughborough, 3 trips a day reach the school stop) and county route 747title(fig, w, h, f"The diameter runs {d['undirected_hops']['length']} stops, Loughborough to Miners Welfare",      f"Ends of route 1 and county route 747. By road: {d['undirected_road_m']['length'] / 1000:.1f} km to route 90's Newark end, "      f"{d['undirected_time_s']['length'] / 60:.0f} min")tf.save(fig, out / "fig_diameter.png", sizes, w, h)print(json.dumps(sizes))
```

### A4. Betweenness and other centralities

**Back to** [**section 4**](#4-betweenness-which-stops-and-links-hold-the-network-together)**.** There are two generations of code here. The first look (23 November) used NetworkX on the network weighted by time; today's analyse() uses igraph on the road-distance graphs. Both libraries count shortest paths with Brandes' algorithm.

**What to look for in the code.**

- **Normalising:** igraph returns the raw sum of σₛₜ(v)/σₛₜ, so norm_b divides by the number of pairs of other stops, (n − 1)(n − 2)/2 for an undirected graph, and norm_e divides edge betweenness by the n(n − 1)/2 pairs of stops. NetworkX normalises by itself.
- **Gini:** the sorted form G = Σᵢ (2i − n − 1) x₍ᵢ₎ / (n Σ x), with x sorted from smallest to largest. It equals the mean absolute difference divided by twice the mean.
- **Spearman:** pandas' corr(method="spearman") and SciPy's spearmanr both rank the values, then correlate the ranks.
- **Eigenvector localisation:** the vector is rescaled to length 1, then IPR = Σ xᵢ⁴.
- **Buses a day:** the first look's strength_buses_per_day adds up the buses on a stop's links, which counts every bus passing through twice, once arriving and once leaving. Today's code halves it, and Figure 8 now does too. Halving changes no ranking, so the Spearman values stay the same.
- **Which weights feed which figure:** the first look's betweenness by time drives Figures 6, 8 and 9; today's road-distance edge betweenness drives Figure 7.

**first_look.py, lines 153–185:** centralities on the first look, and the merging check, in main().

```
# ---------------------------------------------------------------- 5. centralities (L-space giant component)GC = nn.giant(L)A = nx.to_numpy_array(GC, nodelist=list(GC.nodes))sub = np.diag(expm(A))cen = pd.DataFrame({    "name": [GC.nodes[n]["name"] for n in GC.nodes],    "lat": [GC.nodes[n]["lat"] for n in GC.nodes], "lon": [GC.nodes[n]["lon"] for n in GC.nodes],    "degree": [GC.degree(n) for n in GC.nodes],    "strength_buses_per_day": [GC.degree(n, weight="trips") for n in GC.nodes],}, index=list(GC.nodes))cen["betweenness_hops"] = pd.Series(nx.betweenness_centrality(GC))cen["betweenness_time"] = pd.Series(nx.betweenness_centrality(GC, weight="time_s"))cen["closeness_time"] = pd.Series(nx.closeness_centrality(GC, distance="time_s"))cen["eigenvector"] = pd.Series(nx.eigenvector_centrality_numpy(GC))cen["subgraph_centrality"] = subcen["km_from_centre"] = nn.haversine_m(cen["lat"], cen["lon"], CENTRE[0], CENTRE[1]) / 1000cen.index.name = "node"cen.sort_values("betweenness_time", ascending=False).to_csv(out / "stop_centralities.csv")measures = ["degree", "strength_buses_per_day", "betweenness_hops", "betweenness_time", "closeness_time", "eigenvector", "subgraph_centrality"]spear = cen[measures].corr(method="spearman")spear.to_csv(out / "centrality_spearman.csv")b = np.sort(cen["betweenness_time"].to_numpy())R["betweenness_gini"] = float((2 * np.arange(1, len(b) + 1) - len(b) - 1).dot(b) / (len(b) * b.sum()))R["spearman_betweenness_vs_km_from_centre"] = float(cen[["betweenness_time", "km_from_centre"]].corr(method="spearman").iloc[0, 1])# sensitivity: does the ranking survive a different stop-merging rule?GB = nn.giant(LB)bB = pd.Series(nx.betweenness_centrality(GB, weight="time_s"))R["top10_betweenness_merge_any_100m"] = [GB.nodes[n]["name"] for n in bB.sort_values(ascending=False).index[:10]]G0 = nn.giant(L0)b0 = pd.Series(nx.betweenness_centrality(G0, weight="time_s"))R["top10_betweenness_no_merging"] = [G0.nodes[n]["name"] for n in b0.sort_values(ascending=False).index[:10]]tick("centralities done")
```

**network_metrics.py, lines 216–232:** igraph conversion and normalised betweenness.

```
def to_ig(G, directed, keys=()):    nodes = list(G.nodes)    idx = {n: i for i, n in enumerate(nodes)}    h = ig.Graph(n=len(nodes), edges=[(idx[u], idx[v]) for u, v in G.edges], directed=directed)    for k in keys:        h.es[k] = [float(G[u][v][k]) for u, v in G.edges]    return h, nodesdef norm_b(h):    n = h.vcount()    return (n - 1) * (n - 2) / (1 if h.is_directed() else 2)def norm_e(h):    n = h.vcount()    return n * (n - 1) / (1 if h.is_directed() else 2)
```

**network_metrics.py, lines 401–440:** betweenness, edge betweenness, eigenvector localisation, Gini and Spearman, in analyse().

```
# ---------------------------------------------------------------- centralitiesC = pd.DataFrame({"node": nodesU, "name": [U.nodes[n]["name"] for n in nodesU],                  "lat": [U.nodes[n]["lat"] for n in nodesU], "lon": [U.nodes[n]["lon"] for n in nodesU]})C["degree"] = hU.degree()C["buses_per_day"] = [sum(U[n][m]["trips"] for m in U[n]) / 2 for n in nodesU]C["betweenness_hops"] = np.array(hU.betweenness(directed=False)) / norm_b(hU)C["betweenness_road"] = np.array(hU.betweenness(directed=False, weights="road_m")) / norm_b(hU)C["betweenness_time"] = np.array(hU.betweenness(directed=False, weights="time_s")) / norm_b(hU)C["harmonic_road"] = hU.harmonic_centrality(weights="road_m", normalized=True)with warnings.catch_warnings():    # igraph warns that many values are near zero: on this long, sparse network the leading eigenvector    # localises on the dense city centre. That is a result, measured below, not an error.    warnings.simplefilter("ignore", RuntimeWarning)    ev = np.array(hU.eigenvector_centrality())C["eigenvector"] = evx = ev / np.linalg.norm(ev)R["eigenvector_localisation"] = {"inverse_participation_ratio": float((x ** 4).sum()),                                 "ipr_if_spread_evenly": 1 / len(x),                                 "share_of_stops_below_0.1pct_of_max": float((ev < 1e-3 * ev.max()).mean())}idxD = {n: i for i, n in enumerate(nodesD)}bD = np.array(hD.betweenness(directed=True, weights="road_m")) / norm_b(hD)prD = hD.pagerank(directed=True, weights="trips")bT = np.array(hD.betweenness(directed=True, weights="time_s")) / norm_b(hD)C["betweenness_directed_road"] = [bD[idxD[n]] for n in nodesU]C["pagerank_directed"] = [prD[idxD[n]] for n in nodesU]C["betweenness_directed_time_bus"] = [bT[idxD[n]] for n in nodesU]C["km_from_centre"] = np.hypot(*(xy_m(C["lat"], C["lon"]) - xy_m(52.9534, -1.1500)).T) / 1000ebU = np.array(hU.edge_betweenness(directed=False, weights="road_m")) / norm_e(hU)E = pd.DataFrame({"u": [nodesU[e.source] for e in hU.es], "v": [nodesU[e.target] for e in hU.es]})E["name_u"] = E["u"].map(lambda n: U.nodes[n]["name"])E["name_v"] = E["v"].map(lambda n: U.nodes[n]["name"])E["road_m"], E["buses_per_day"] = hU.es["road_m"], hU.es["trips"]E["edge_betweenness_road"] = ebUE["edge_betweenness_hops"] = np.array(hU.edge_betweenness(directed=False)) / norm_e(hU)E["route_id"] = [U[u][v]["route_id"] for u, v in zip(E["u"], E["v"])]top_e = E.nlargest(15, "edge_betweenness_road")R["edge_betweenness_top15"] = top_e[["name_u", "name_v", "edge_betweenness_road", "buses_per_day", "road_m"]].round(4).to_dict("records")R["edge_betweenness_gini"] = float((lambda x: (2 * np.arange(1, len(x) + 1) - len(x) - 1).dot(np.sort(x)) / (len(x) * x.sum()))(ebU))R["edge_betweenness_vs_buses_spearman"] = float(stats.spearmanr(E["edge_betweenness_road"], E["buses_per_day"]).statistic)
```

#### Figure 6 code: the betweenness map

Stops are sized and shaded by the first look's betweenness by time (stop_centralities.csv). Labels go on the ten most central stops, keeping labelled stops at least 450 m apart.

**talk_figures.py, lines 234–281:** betweenness_map().

```
def betweenness_map(G, cen, path, sizes):    """Right-hand map panel for 'Which stops matter?': stops sized and shaded by betweenness."""    w, h = 920, 1080    fig = new_fig(w, h, CARD)    top = cen.nlargest(10, "betweenness_time")    X, Y = km(top.lat.values, top.lon.values)    X, Y = np.append(X, 0.0), np.append(Y, 0.0)                               # keep the city centre in view    k = min((w - 300) / np.ptp(X), (h - 520) / np.ptp(Y), 150)    cx, cy = (X.max() + X.min()) / 2, (Y.max() + Y.min()) / 2    m = MapFrame(fig, w, h, (w / 2 - cx * k, h / 2 - 40 + cy * k), k)    E, segs, trips = edges_km(G)    s = np.sqrt(trips / trips.max())    m.ax.add_collection(LineCollection(segs, colors="#C6CCD5", linewidths=(1.0 + 3.6 * s) * PT, capstyle="round", zorder=1))    b = cen.betweenness_time.values    r = b / b.max()    x, y = km(cen.lat.values, cen.lon.values)    o = np.argsort(b)    d = 4 + 30 * r ** 0.85    m.ax.scatter(x[o], y[o], s=(d[o] * PT) ** 2, c=SEQ(r[o]), edgecolors=CARD, linewidths=2 * PT, zorder=3)    m.ax.scatter([0], [0], s=(26 * PT) ** 2, facecolor="none", edgecolor=INK, linewidths=3.5 * PT, zorder=6)    # colour key, bottom left    kx, ky, kw, kh = 64, h - 64 - 18, 300, 18    backing(m, (kx - 24, ky - 76, kx + kw + 24, h - 20), CARD)    kax = fig.add_axes([kx / w, (h - ky - kh) / h, kw / w, kh / h])    kax.imshow(np.linspace(0, 1, 256)[None, :], cmap=SEQ, aspect="auto", extent=(0, b.max(), 0, 1))    kax.set_yticks([])    kax.set_xticks([0, 0.1, 0.2])    kax.set_xticklabels(["0", "0.1", "0.2"])    kax.tick_params(axis="x", pad=6 * PT, colors=INK2)    for sp in kax.spines.values():        sp.set_visible(False)    fig.text(kx / w, (h - ky + 14) / h, "Betweenness", fontsize=24 * PT, color=INK, fontweight="bold", va="bottom")    placed = [(kx - 24, ky - 76, kx + kw + 24, h - 20), scale_bar(m, 1, CARD)]    for i in np.argsort(b)[-40:]:                                             # keep labels off the big stops        px, py = m.px(x[i], y[i])        rr = d[i] / 2 + 2        placed.append((px - rr, py - rr, px + rr, py + rr))    items, chosen = [(0.0, 0.0, "City centre")], []    for _, row in top.iterrows():                                              # label within the 10 most central        if all(nn.haversine_m(row.lat, row.lon, q.lat, q.lon) > 450 for q in chosen):            chosen.append(row)            xx, yy = km(row.lat, row.lon)            items.append((float(xx), float(yy), short(row["name"])))    labelled = place_labels(m, items, CARD, placed)    save(fig, path, sizes, w, h)    return labelled
```

#### Figure 7 code: the edge betweenness map

Only the top 12% of links by edge betweenness (road distance) are drawn in colour, wider and darker the larger their share. The four top links that are far enough apart are labelled.

**network_figures.py, lines 59–83:** Figure 7, in main().

```
# ------------------------------------------------------------ 1. edge betweenness mapw, h = 1200, 900fig = tf.new_fig(w, h, tf.CARD)m = tf.MapFrame(fig, w, h, (600, 470), 58)eb = E["edge_betweenness_road"].valuesm.ax.add_collection(LineCollection(seg, colors="#D3D7DE", linewidths=1.2 * tf.PT, capstyle="round", zorder=1))top = np.argsort(eb)[-int(len(eb) * 0.12):]r = eb[top] / eb.max()o = np.argsort(r)m.ax.add_collection(LineCollection(seg[top][o], colors=tf.SEQ(0.25 + 0.75 * r[o]), linewidths=(1.5 + 9 * r[o]) * tf.PT,                                   capstyle="round", zorder=3))placed = [tf.scale_bar(m, 2, tf.CARD), (0, 0, w, 130)]items = []for i in np.argsort(eb)[::-1]:    mid = seg[i].mean(0)    if all(np.hypot(*(mid - np.array(p[:2]))) > 1.2 for p in items):        items.append((mid[0], mid[1], f"{name[E['u'][i]]} – {name[E['v'][i]]}"))    if len(items) == 4:        breaktf.place_labels(m, [(x, y, t.replace("Trent Bridge, Victoria Embknt", "Trent Bridge").replace("City, ", "")) for x, y, t in items],                tf.CARD, placed, fs=22)title(fig, w, h, "A quarter of all shortest paths use one corridor",      "Victoria Centre to Trent Bridge; edge betweenness by road distance, top 12% of links")tf.save(fig, out / "fig_edge_betweenness.png", sizes, w, h)
```

#### Figure 8 code: busy against critical

Each dot is a stop: buses a day through it, against its betweenness by time. Fixed today: the x values are halved, because strength counts each bus twice. Before the fix the axis ran to 2,400 and Priory Road read 86 buses a day.

**talk_figures.py, lines 284–320:** scatter_busy().

```
def scatter_busy(cen, path, sizes):    """Buses per day through each stop against its betweenness."""    w, h = 808, 420    fig = new_fig(w, h, PAPER)    ax = ax_px(fig, w, h, left=78, bottom=70, right=24, top=56)    ax.set_facecolor(PAPER)    for sp in ("top", "right", "left"):        ax.spines[sp].set_visible(False)    ax.grid(axis="y", color=GRID, lw=2 * PT)    ax.set_axisbelow(True)    x, y = cen.strength_buses_per_day.values / 2, cen.betweenness_time.values   # strength counts each bus twice, in and out    ax.scatter(x, y, s=(8 * PT) ** 2, color="#A3B1C4", alpha=0.75, linewidths=0, zorder=2)    ax.set_xlim(0, 1200)    ax.set_ylim(0, 0.30)    ax.set_xticks([0, 250, 500, 750, 1000])    ax.set_xticklabels(["0", "250", "500", "750", "1,000"])    ax.set_yticks([0, 0.1, 0.2, 0.3])    ax.set_yticklabels(["0", "0.1", "0.2", "0.3"])    fig.text(78 / w, (h - 22) / h, "Betweenness", fontsize=24 * PT, color=INK2, va="top")    fig.text((w - 24) / w, 6 / h, "Buses a day through the stop", fontsize=24 * PT, color=INK2, ha="right", va="bottom")    def mark(name_mask, text, xytext, ha):        sel = cen[name_mask]        ax.scatter(sel.strength_buses_per_day / 2, sel.betweenness_time, s=(13 * PT) ** 2, color=INK,                   edgecolors=PAPER, linewidths=2.5 * PT, zorder=4)        top = sel.sort_values("betweenness_time").iloc[-1]        t = ax.annotate(text, (top.strength_buses_per_day / 2, top.betweenness_time), xytext=xytext, textcoords="offset points",                        ha=ha, va="center", fontsize=24 * PT, color=INK, zorder=5,                        arrowprops=dict(arrowstyle="-", color=INK, lw=1.5 * PT, shrinkA=2, shrinkB=7 * PT))        halo(t, PAPER)    mark(cen.name == "Trent Bridge, Victoria Embknt", "Trent Bridge", (-44 * PT, 0), "right")    mark(cen.name == "Cricket Ground", "Cricket Ground", (-44 * PT, 0), "right")    mark(cen.name == "Priory Road", "Priory Rd: 43 buses a day", (44 * PT, 0), "left")    busiest = cen.strength_buses_per_day >= cen.strength_buses_per_day.max()    mark(busiest, f"{int(busiest.sum())} busiest stops", (-34 * PT, 76 * PT), "right")    save(fig, path, sizes, w, h)
```

#### Figure 9 code: betweenness against distance from the centre

Betweenness by time on a log scale, with 0.00001 added so stops on no shortest path still show, against distance from Old Market Square.

**first_look.py, lines 297–302:** Figure 9, in main().

```
fig, ax = plt.subplots(figsize=(10, 6.5))ax.scatter(cen["km_from_centre"], cen["betweenness_time"] + 1e-5, s=8, alpha=0.6, color="#c44e52")ax.set_yscale("log"); ax.set_xlabel("distance from Old Market Square (km)"); ax.set_ylabel("betweenness (travel-time weighted)")ax.set_title(f"How central are stops near the city centre? (Spearman ρ = {R['spearman_betweenness_vs_km_from_centre']:.2f})", loc="left")ax.grid(alpha=0.3)fig.tight_layout(); fig.savefig(out / "fig6_betweenness_vs_distance.png", dpi=DPI); plt.close(fig)
```

#### Figure 10 code: do the centralities agree?

The Spearman correlation matrix of seven centralities (spear, computed in the first excerpt above), drawn as a heat map with each value printed in its cell.

**first_look.py, lines 264–273:** Figure 10, in main().

```
fig, ax = plt.subplots(figsize=(9, 7.5))labels = ["degree", "strength\n(buses/day)", "betweenness\n(hops)", "betweenness\n(time)", "closeness\n(time)", "eigenvector", "subgraph\n(e^A)"]im = ax.imshow(spear.values, cmap="RdBu_r", vmin=-1, vmax=1)ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels, fontsize=9); ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels, fontsize=9)for i in range(len(labels)):    for j in range(len(labels)):        ax.text(j, i, f"{spear.values[i, j]:.2f}", ha="center", va="center", fontsize=9, color="white" if abs(spear.values[i, j]) > 0.6 else "black")fig.colorbar(im, ax=ax, shrink=0.8, label="Spearman rank correlation")ax.set_title("Do the centrality measures agree? (L-space giant component)", loc="left")fig.tight_layout(); fig.savefig(out / "fig4_centrality_agreement.png", dpi=DPI); plt.close(fig)
```

### A5. Direction and strongly connected components

**Back to** [**section 5**](#5-direction-reciprocity-and-strongly-connected-components)**.** igraph does both jobs. connected_components(mode="strong") finds the strongly connected components, the job Tarjan's algorithm does in section 5, and reciprocity() gives the share of directed links whose reverse also exists.

to_ig converts the NetworkX graphs to igraph, carrying road_m, time_s and trips as edge attributes. outside lists the stops not in the largest SCC, and outside_no_arrivals counts those no bus arrives at, which picks out the two Parliament Street departure stands.

**network_metrics.py, lines 360–377:** components and reciprocity, in analyse().

```
# ---------------------------------------------------------------- components, reciprocity, diametershU, nodesU = to_ig(U, False, ("road_m", "time_s", "trips"))hD, nodesD = to_ig(D, True, ("road_m", "time_s", "trips"))name = lambda nodes_, i: D.nodes[nodes_[i]]["name"]scc = hD.connected_components(mode="strong")giant = max(scc, key=len)gset = set(giant)sizes = sorted((len(c) for c in scc), reverse=True)outside = [nodesD[i] for i in range(hD.vcount()) if i not in gset]R["components"] = {"undirected_connected_components": len(hU.connected_components()),                   "weakly_connected_components": len(hD.connected_components(mode="weak")),                   "strongly_connected_components": len(scc), "largest_scc": len(giant),                   "largest_scc_share": len(giant) / hD.vcount(), "scc_sizes_top": sizes[:8],                   "stops_outside_largest_scc": len(outside),                   "outside_no_departures": int(sum(D.out_degree(n) == 0 for n in outside)),                   "outside_no_arrivals": int(sum(D.in_degree(n) == 0 for n in outside)),                   "reciprocity": float(hD.reciprocity())}
```

### A6. Communities and modularity

**Back to** [**section 6**](#6-communities-and-modularity)**.** igraph's community_leiden maximises modularity Q, once weighted by buses a day and once unweighted. nmi() and ari() are written out by hand, so you can see section 6's formulas as code.

**What to look for in the code.**

- **nmi():** builds the contingency table C of the two groupings, turns it into joint probabilities P, and returns 2I(X; Y) / (H(X) + H(Y)), with I = Σ P log(P / (pₓ pᵧ)).
- **ari():** counts pairs of stops with c2(v) = v(v − 1)/2 and returns (index − expected) / (maximum − expected), the Hubert–Arabie adjusted Rand index.
- **Rewired copies:** rewire(mode="simple") swaps the ends of links 10 times per link, keeping every stop's degree, and Leiden runs again on each copy.
- **Seeds:** Leiden is randomised, so random.seed fixes each run. Anything that changes the order of random draws moves the results slightly; today's refactor moved NMI from 0.643 to 0.649.
- **Colour groups:** each stop takes the colour of the route running most trips through it, and the colours' own Q is computed with the same bus weights.
- **Saving:** the end of analyse() writes every computed table and graph listed in section 10.

**network_metrics.py, lines 194–213:** nmi() and ari().

```
def nmi(x, y):    x, y = pd.factorize(pd.Series(x))[0], pd.factorize(pd.Series(y))[0]    C = np.zeros((x.max() + 1, y.max() + 1))    np.add.at(C, (x, y), 1)    P = C / C.sum()    px, py = P.sum(1), P.sum(0)    nz = P > 0    I = (P[nz] * np.log(P[nz] / np.outer(px, py)[nz])).sum()    H = lambda p: -(p[p > 0] * np.log(p[p > 0])).sum()    return float(2 * I / (H(px) + H(py)))def ari(x, y):    x, y = pd.factorize(pd.Series(x))[0], pd.factorize(pd.Series(y))[0]    C = np.zeros((x.max() + 1, y.max() + 1))    np.add.at(C, (x, y), 1)    c2 = lambda v: v * (v - 1) / 2    s, a, b, n = c2(C).sum(), c2(C.sum(1)).sum(), c2(C.sum(0)).sum(), c2(C.sum())    e = a * b / n    return float((s - e) / (0.5 * (a + b) - e))
```

**network_metrics.py, lines 470–519:** Leiden communities, rewired copies and NCT's colours, then saving, at the end of analyse().

```
# ---------------------------------------------------------------- modularity and NCT colour corridorsby_node = pairs.groupby(["node", "route_id"]).size().reset_index(name="k").sort_values("k").drop_duplicates("node", keep="last")node_colour = {int(r.node): (ctx["colour"].get(r.route_id) or "FFFFFF") for r in by_node.itertuples()}C["colour_corridor"] = [node_colour.get(n, "FFFFFF") for n in nodesU]random.seed(1)part_w = hU.community_leiden(objective_function="modularity", weights="trips", n_iterations=-1)part_u = hU.community_leiden(objective_function="modularity", n_iterations=-1)C["community"] = part_w.membershipcolour_codes = pd.factorize(C["colour_corridor"])[0]null_q = []for s in range(nulls):    random.seed(100 + s)    hn = hU.copy()    hn.rewire(n=10 * hn.ecount(), mode="simple")    null_q.append(hn.community_leiden(objective_function="modularity", n_iterations=-1).modularity)R["modularity"] = {    "communities_weighted": len(part_w), "Q_weighted_by_buses": float(part_w.modularity),    "communities_unweighted": len(part_u), "Q_unweighted": float(part_u.modularity),    "Q_unweighted_rewired_mean": float(np.mean(null_q)) if null_q else None,    "Q_unweighted_rewired_sd": float(np.std(null_q)) if null_q else None,    "colour_corridors": int(C["colour_corridor"].nunique()),    "Q_of_colour_corridors_weighted": float(hU.modularity(colour_codes, weights="trips")),    "nmi_communities_vs_colours": nmi(part_w.membership, C["colour_corridor"]),    "ari_communities_vs_colours": ari(part_w.membership, C["colour_corridor"]),    "community_sizes_top": sorted((len(c) for c in part_w), reverse=True)[:10],}cols = [c for c in ["degree", "buses_per_day", "betweenness_hops", "betweenness_road", "betweenness_time", "harmonic_road",                    "eigenvector", "betweenness_directed_road", "pagerank_directed", "betweenness_directed_time_bus",                    "betweenness_directed_time_bus_walk"] if c in C]R["top10"] = {c: C.nlargest(10, c)["name"].tolist() for c in cols}tick(f"[{label}] measures done")if out is not None:    out = Path(out)    out.mkdir(parents=True, exist_ok=True)    if W is not None:        W.to_csv(out / "walking_links_10min.csv", index=False)    imd[["LSOA code (2021)", "LSOA name (2021)", ctx["pop_col"], "walk_to_stop_m"]].to_csv(out / "coverage_lsoa.csv", index=False)    pd.DataFrame({"node": outside, "name": [D.nodes[n]["name"] for n in outside],                  "in_degree": [D.in_degree(n) for n in outside], "out_degree": [D.out_degree(n) for n in outside]}                 ).to_csv(out / "stops_outside_largest_scc.csv", index=False)    if dropped:        pd.DataFrame({"node": dropped, "name": [info.loc[n, "label"] for n in dropped]}).to_csv(out / "stops_dropped.csv", index=False)    E.sort_values("edge_betweenness_road", ascending=False).to_csv(out / "edges_undirected.csv", index=False)    C.to_csv(out / "stop_measures.csv", index=False)    C[cols].corr(method="spearman").round(3).to_csv(out / "centrality_spearman.csv")    nx.write_graphml(U, out / "bus_undirected.graphml")    nx.write_graphml(D, out / "bus_directed.graphml")    (out / "results.json").write_text(json.dumps(R, indent=2, default=str), encoding="utf-8")return R, C, E
```

#### Figure 11 code: communities beside NCT's colours

Left: each link inside a community takes that community's colour, using a greedy colouring of the community graph so neighbouring communities differ; links between communities are grey. Right: the same links in NCT's route colours.

**network_figures.py, lines 84–118:** Figure 11, in main().

```
# ------------------------------------------------------------ 2. communities beside NCT colour corridorsw, h = 1600, 900fig = tf.new_fig(w, h, tf.CARD)comm = dict(zip(S["node"], S["community"]))CG = nx.Graph()CG.add_nodes_from(set(comm.values()))for u, v in zip(E["u"], E["v"]):    if comm[u] != comm[v]:        CG.add_edge(comm[u], comm[v])shade = nx.greedy_color(CG, strategy="largest_first")for panel, x0 in (("comm", 0), ("colour", 800)):    ax = fig.add_axes([x0 / w, 0, 800 / w, 760 / h])    ax.set_axis_off()    k = 46    ax.set_xlim(-400 / k, 400 / k)    ax.set_ylim(-420 / k, 340 / k)    if panel == "comm":        cols = [CAT[shade[comm[u]] % len(CAT)] if comm[u] == comm[v] else "#C9CED6" for u, v in zip(E["u"], E["v"])]    else:        g = nn.load_gtfs(a.gtfs)        rc = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"].fillna("")))        cols = [("#" + rc[r]) if isinstance(rc.get(r), str) and len(rc[r]) == 6 and rc[r].upper() != "FFFFFF" else "#AEB6C2"                for r in E["route_id"]]    ax.add_collection(LineCollection(seg, colors=cols, linewidths=2.6 * tf.PT, capstyle="round"))md = R["modularity"]fig.text(40 / w, 1 - 34 / h, f"Network communities partly follow NCT's colour corridors", fontsize=32 * tf.PT,         fontweight="bold", color=tf.INK, va="top")fig.text(40 / w, 1 - 84 / h, f"Left: {md['communities_weighted']} Leiden communities, modularity Q = {md['Q_weighted_by_buses']:.2f} "         f"(weighted by buses). Right: NCT's {md['colour_corridors']} route colours. Agreement NMI = {md['nmi_communities_vs_colours']:.2f}",         fontsize=24 * tf.PT, color=tf.INK2, va="top")fig.text(40 / w, 1 - 118 / h, f"Unweighted Q = {md['Q_unweighted']:.2f} against {md['Q_unweighted_rewired_mean']:.2f} ± "         f"{md['Q_unweighted_rewired_sd']:.3f} for degree-preserving rewired copies: sparse spatial graphs score high even at random",         fontsize=24 * tf.PT, color=tf.INK2, va="top")tf.save(fig, out / "fig_communities.png", sizes, w, h)
```

### A7. Walking network and coverage

**Back to** [**section 7**](#7-walking-links-and-coverage)**.** The walking network is a sparse matrix M of path lengths between OpenStreetMap points. SciPy's dijkstra runs on it in two ways: from every stop with limit=800 for the walking links, and from all stops at once for coverage.

**What to look for in the code.**

- **WalkWays:** pyosmium calls way() for every OpenStreetMap way. The filter drops the EXCLUDE list and anything closed to people on foot, and each pair of consecutive points inside the study area becomes an edge.
- **walking_graph:** removes duplicate edges, weights each by its length in metres, and stores the network as a symmetric sparse matrix M. main is its largest connected piece, the only part that stops and neighbourhood centres may snap to: this is today's bug fix.
- **walking_links:** Dijkstra from 40 stops at a time, stopping at 800 m, with the snapping distances at both ends added on. Stops more than 200 m from any path (SNAP_MAX) are not snapped.
- **Coverage:** one multi-source Dijkstra (min_only=True, out to 2 km) gives every point its distance to the nearest stop, which is read off at each neighbourhood's centre.
- **Bus plus walking:** a directed graph CW with bus links in their direction of travel and walking links both ways, all weighted in seconds (walk_m / 80 × 60). Betweenness is computed with and without the walks, and the two rankings compared with Spearman.

**network_metrics.py, lines 49–53:** walking speed and the ways left out.

```
WALK_M_PER_MIN = 80.0                                          # 4.8 km/hWALK_10 = 10 * WALK_M_PER_MIN                                  # 800 mSNAP_MAX = 200.0                                               # a stop further than this from any path is not snappedEXCLUDE = {"motorway", "motorway_link", "bus_guideway", "busway", "construction", "proposed", "raceway",           "abandoned", "razed", "platform", "escape", "elevator", "no"}
```

**network_metrics.py, lines 115–190:** the walking network, snapping, and 10-minute walking links.

```
class WalkWays(osmium.SimpleHandler):    def __init__(self, bbox):        super().__init__()        self.lat0, self.lat1, self.lon0, self.lon1 = bbox        self.idx, self.lat, self.lon, self.a, self.b = {}, [], [], [], []    def _node(self, ref, la, lo):        i = self.idx.get(ref)        if i is None:            i = self.idx[ref] = len(self.lat)            self.lat.append(la)            self.lon.append(lo)        return i    def way(self, w):        t = w.tags        hw = t.get("highway")        if hw is None or hw in EXCLUDE:            return        foot, access = t.get("foot"), t.get("access")        if foot in ("no", "private") or (access in ("no", "private") and foot not in ("yes", "designated", "permissive")):            return        prev = None        for n in w.nodes:            loc = n.location            if not loc.valid():                prev = None                continue            la, lo = loc.lat, loc.lon            if not (self.lat0 <= la <= self.lat1 and self.lon0 <= lo <= self.lon1):                prev = None                continue            i = self._node(n.ref, la, lo)            if prev is not None and prev != i:                self.a.append(prev)                self.b.append(i)            prev = idef walking_graph(pbf, bbox):    h = WalkWays(bbox)    h.apply_file(str(pbf), locations=True)    lat, lon = np.array(h.lat), np.array(h.lon)    a, b = np.array(h.a), np.array(h.b)    lo, hi = np.minimum(a, b), np.maximum(a, b)    key = np.unique(lo.astype(np.int64) * len(lat) + hi)    lo, hi = key // len(lat), key % len(lat)    XY = xy_m(lat, lon)    w = np.hypot(*(XY[lo] - XY[hi]).T)    n = len(lat)    M = coo_matrix((np.r_[w, w], (np.r_[lo, hi], np.r_[hi, lo])), shape=(n, n)).tocsr()    labels = connected_components(M, directed=False)[1]    main = np.flatnonzero(labels == np.bincount(labels).argmax())   # snap only onto the main connected path network    return M, XY, maindef snap(tree, main, pts):    d, k = tree.query(pts)    return d, main[k]def walking_links(M, XY, main, stop_ids, stop_xy, limit, chunk=40):    """Network walking distance (m) between all pairs of stop points within `limit`, snap distances included."""    d0, node = snap(cKDTree(XY[main]), main, stop_xy)    ok = d0 <= SNAP_MAX    src = np.where(ok)[0]    pairs = []    for k in range(0, len(src), chunk):        idx = src[k:k + chunk]        D = dijkstra(M, directed=False, indices=node[idx], limit=limit)        sub = D[:, node[src]] + d0[idx][:, None] + d0[src][None, :]        r, c = np.nonzero(sub <= limit)        for i, j in zip(r, c):            if idx[i] < src[j]:                pairs.append((stop_ids[idx[i]], stop_ids[src[j]], float(sub[i, j])))    return pairs, int((~ok).sum())
```

**network_metrics.py, lines 325–359:** coverage and walking links, in analyse().

```
# ---------------------------------------------------------------- stops of this version, coverage, walking linksst = ctx["st"][ctx["st"]["trip_id"].isin(trips)]used_stops = sorted(s for s in set(st["stop_id"]) if s2n.get(s) in keep)stops = g["stops"].set_index("stop_id").loc[used_stops].dropna(subset=["stop_lat"])sxy = xy_m(stops["stop_lat"].values, stops["stop_lon"].values)M, WXY, imd = ctx["M"], ctx["WXY"], ctx["imd"].copy()d_s, n_s = snap(ctx["tree"], ctx["main"], sxy)Dmin = dijkstra(M, directed=False, indices=np.unique(n_s[d_s <= SNAP_MAX]), limit=2000, min_only=True)imd["walk_to_stop_m"] = Dmin[ctx["n_l"]] + ctx["d_l"]pop = imd[ctx["pop_col"]].valuesR["coverage"] = {"lsoas": int(len(imd)), "population": int(pop.sum()),                 "share_within_5min_400m": float(pop[imd["walk_to_stop_m"] <= 400].sum() / pop.sum()),                 "share_within_10min_800m": float(pop[imd["walk_to_stop_m"] <= 800].sum() / pop.sum()),                 "median_walk_to_stop_m": float(np.median(imd["walk_to_stop_m"]))}W = Noneif walk:    wl, unsnapped = walking_links(M, WXY, ctx["main"], list(stops.index), sxy, WALK_10)    best = {}    for sa, sb, dm in wl:        u, v = s2n.get(sa), s2n.get(sb)        if u is None or v is None or u == v or u not in D or v not in D:            continue        k = (min(u, v), max(u, v))        best[k] = min(best.get(k, np.inf), dm)    W = pd.DataFrame([(u, v, d) for (u, v), d in best.items()], columns=["u", "v", "walk_m"])    W["name_u"], W["name_v"] = W["u"].map(lambda n: D.nodes[n]["name"]), W["v"].map(lambda n: D.nodes[n]["name"])    W["also_bus_link"] = [U.has_edge(u, v) for u, v in zip(W["u"], W["v"])]    deg_w = pd.Series(0, index=list(D.nodes)).add(pd.concat([W["u"], W["v"]]).value_counts(), fill_value=0)    R["walking_links"] = {"stop_points_unsnapped": unsnapped, "links": int(len(W)),                          "links_not_already_bus_links": int((~W["also_bus_link"]).sum()),                          "median_walk_m": float(W["walk_m"].median()),                          "stops_with_at_least_one": int((deg_w > 0).sum()),                          "median_walk_neighbours_per_stop": float(deg_w.median())}    tick(f"[{label}] walking links: {len(W):,}")
```

**network_metrics.py, lines 441–469:** bus plus walking, in analyse().

```
# bus plus walking (time): bus links in their direction of travel, walking links both waysif walk:    CW = nx.DiGraph()    CW.add_nodes_from(D.nodes)    for u, v, d in D.edges(data=True):        CW.add_edge(u, v, time_s=d["time_s"], mode="bus")    for r in W.itertuples():        t = r.walk_m / WALK_M_PER_MIN * 60        for u, v in ((r.u, r.v), (r.v, r.u)):            if not CW.has_edge(u, v) or CW[u][v]["time_s"] > t:                CW.add_edge(u, v, time_s=t, mode="walk")    hW, nodesW = to_ig(CW, True, ("time_s",))    idxW = {n: i for i, n in enumerate(nodesW)}    bW = np.array(hW.betweenness(directed=True, weights="time_s")) / norm_b(hW)    C["betweenness_directed_time_bus_walk"] = [bW[idxW[n]] for n in nodesU]    C["walk_neighbours_10min"] = [int(deg_w.get(n, 0)) for n in nodesU]    ebW = np.array(hW.edge_betweenness(directed=True, weights="time_s")) / norm_e(hW)    modes = np.array(["walk" if CW[nodesW[e.source]][nodesW[e.target]]["mode"] == "walk" else "bus" for e in hW.es])    R["walking_effect"] = {        "centre_stops": int((C["km_from_centre"] <= 1.0).sum()),        "centre_share_of_top50_bus_only": float(C.nlargest(50, "betweenness_directed_time_bus")["km_from_centre"].le(1.0).mean()),        "centre_share_of_top50_bus_walk": float(C.nlargest(50, "betweenness_directed_time_bus_walk")["km_from_centre"].le(1.0).mean()),        "spearman_bus_vs_bus_walk": float(stats.spearmanr(C["betweenness_directed_time_bus"], C["betweenness_directed_time_bus_walk"]).statistic),        "spearman_betweenness_vs_km_from_centre_bus": float(stats.spearmanr(C["betweenness_directed_time_bus"], C["km_from_centre"]).statistic),        "spearman_betweenness_vs_km_from_centre_bus_walk": float(stats.spearmanr(C["betweenness_directed_time_bus_walk"], C["km_from_centre"]).statistic),        "walk_share_of_shortest_path_load": float(ebW[modes == "walk"].sum() / ebW.sum()),        "walk_links_in_combined_graph": int((modes == "walk").sum()),    }
```

#### Figure 12 code: the walking effect

Each dot is a stop: betweenness by time with buses only (across) against with walking links added (up). Dots on the dashed diagonal did not change; orange dots are within 1 km of the centre.

**network_figures.py, lines 119–151:** Figure 12, in main().

```
# ------------------------------------------------------------ 3. walking effect on betweennessw, h = 1200, 820fig = tf.new_fig(w, h, tf.PAPER)ax = tf.ax_px(fig, w, h, left=110, bottom=100, right=40, top=170)ax.set_facecolor(tf.PAPER)for sp in ("top", "right"):    ax.spines[sp].set_visible(False)x = S["betweenness_directed_time_bus"].valuesy = S["betweenness_directed_time_bus_walk"].valuescentre = S["km_from_centre"].values <= 1.0lim = max(x.max(), y.max()) * 1.05ax.plot([0, lim], [0, lim], color=tf.MUTED, lw=1.5 * tf.PT, ls=(0, (3, 3)), zorder=1)ax.scatter(x[~centre], y[~centre], s=(8 * tf.PT) ** 2, color="#A3B1C4", alpha=0.75, linewidths=0, zorder=2)ax.scatter(x[centre], y[centre], s=(10 * tf.PT) ** 2, color=tf.ORANGE, edgecolors=tf.PAPER, linewidths=1.5 * tf.PT, zorder=3)for nm in ("Trent Bridge, Victoria Embknt", "Priory Road", "Western Blvd, Bluecoat Sch"):    i = int(np.flatnonzero(S["name"].values == nm)[0])    ax.scatter([x[i]], [y[i]], s=(12 * tf.PT) ** 2, color=tf.INK, edgecolors=tf.PAPER, linewidths=2 * tf.PT, zorder=4)    right = x[i] > 0.6 * max(x.max(), y.max())    tf.halo(ax.annotate(nm.replace("Trent Bridge, Victoria Embknt", "Trent Bridge"), (x[i], y[i]),                        xytext=((-14 if right else 14) * tf.PT, -4 * tf.PT), textcoords="offset points",                        ha="right" if right else "left", fontsize=22 * tf.PT, color=tf.INK, va="top", zorder=5), tf.PAPER)ax.set_xlim(0, lim)ax.set_ylim(0, lim)ax.grid(color=tf.GRID, lw=1.5 * tf.PT)ax.set_axisbelow(True)ax.set_xlabel("Betweenness, buses only (travel time)", fontsize=24 * tf.PT, color=tf.INK2)ax.set_ylabel("With 10-minute walking links", fontsize=24 * tf.PT, color=tf.INK2)we = R["walking_effect"]title(fig, w, h, "Walking links barely change which stops are central",      f"Spearman ρ = {we['spearman_bus_vs_bus_walk']:.2f} across {len(S):,} stops. Orange: within 1 km of the centre, "      f"{we['centre_share_of_top50_bus_walk']:.0%} of the top 50 either way")tf.save(fig, out / "fig_walking_effect.png", sizes, w, h)
```

### A8. Robustness and percolation

**Back to** [**section 8**](#8-robustness-percolation-theory-against-the-real-network)**.** percolation_theory() solves section 8's equations numerically, and removal_curve() runs the experiment: delete stops in some order and record S, the share of stops still in the largest connected piece.

**What to look for in the code.**

- **Theory:** pk is the degree distribution, and G0 and G1 are its generating functions written as Python functions. For each removed fraction f (so φ = 1 − f), u is found by iterating u ← 1 − φ + φG₁(u) from 0 until it changes by less than 10⁻¹²; then S = φ[1 − G₀(u)]. κ = ⟨k²⟩/⟨k⟩ gives f_c.
- **Experiment:** removal_curve deletes stops in the given order and records the giant fraction after each step. The betweenness attack recalculates betweenness on the damaged network before each step.
- **Random failures:** many random orders (100 in the run used here), averaged, with the 5th and 95th percentiles kept for the shaded band.
- **Ties:** stops with equal degree or betweenness are put in random order (lexsort with a random tie-breaker), so the attacks do not depend on how the file happens to be sorted.
- **The 50% points:** interp_crossing and crossing find where a curve first drops below 0.5, interpolating linearly between steps.
- **Chains:** chain_stats finds runs of two-neighbour stops as the connected pieces of the subgraph of degree-2 stops.

**nottnet.py, lines 282–351:** percolation theory and removal curves.

```
def percolation_theory(degrees: np.ndarray, fractions: np.ndarray) -> tuple[np.ndarray, float]:    kmax = int(degrees.max())    pk = np.bincount(degrees, minlength=kmax + 1) / len(degrees)    k = np.arange(kmax + 1)    mean_k = (k * pk).sum()    G0 = lambda x: (pk * x ** k).sum()    G1 = lambda x: (k[1:] * pk[1:] * x ** (k[1:] - 1)).sum() / mean_k    S = []    for f in fractions:        phi, u = 1 - f, 0.0        for _ in range(5000):            u_new = 1 - phi + phi * G1(u)            if abs(u_new - u) < 1e-12:                break            u = u_new        S.append(phi * (1 - G0(u)))    kappa = (k ** 2 * pk).sum() / mean_k    f_c = 1 - 1 / (kappa - 1) if kappa > 2 else 0.0    return np.array(S), f_c# --------------------------------------------------------------------------------------# Robustness simulations (python-igraph for speed)# --------------------------------------------------------------------------------------def to_igraph(G: nx.Graph):    import igraph as ig    nodes = list(G.nodes)    idx = {n: i for i, n in enumerate(nodes)}    return ig.Graph(n=len(nodes), edges=[(idx[u], idx[v]) for u, v in G.edges]), nodesdef _giant_frac(h, n0: int) -> float:    return max(h.connected_components().sizes()) / n0 if h.vcount() else 0.0def _efficiency(h, n0: int) -> float:    if h.vcount() < 2:        return 0.0    d = np.asarray(h.distances(), dtype=float)    with np.errstate(divide="ignore"):        inv = 1.0 / d    inv[~np.isfinite(inv)] = 0.0    return inv.sum() / (n0 * (n0 - 1))     # removed nodes count as unreachabledef removal_curve(h0, order: list[int] | None, fractions: np.ndarray, *, adaptive: str | None = None,                  efficiency: bool = True) -> tuple[np.ndarray, np.ndarray]:    """Remove nodes in `order` (vertex indices of h0) and record the giant-component fraction S    and normalised global efficiency E/E0 at each removal fraction.    adaptive='betweenness' recomputes betweenness on the damaged graph before each step."""    n0 = h0.vcount()    E0 = _efficiency(h0, n0) if efficiency else 1.0    h = h0.copy()    h.vs["orig"] = list(range(n0))    S, E, removed = [], [], 0    for f in fractions:        target = int(round(f * n0))        while removed < target:            k = target - removed            if adaptive == "betweenness":                b = np.asarray(h.betweenness())                kill = [int(i) for i in np.argsort(-b)[:k]]            else:                alive = {o: i for i, o in enumerate(h.vs["orig"])}                kill = [int(alive[o]) for o in order[removed:removed + k] if o in alive]            h.delete_vertices(kill)            removed += k        S.append(_giant_frac(h, n0))        E.append(_efficiency(h, n0) / E0 if efficiency else np.nan)    return np.array(S), np.array(E)
```

**first_look.py, lines 45–50:** interp_crossing(), where a curve crosses 50%.

```
def interp_crossing(f, S, level=0.5):    """Removal fraction at which S first falls below `level` (linear interpolation)."""    for i in range(1, len(S)):        if S[i] < level <= S[i - 1]:            return f[i - 1] + (S[i - 1] - level) * (f[i] - f[i - 1]) / (S[i - 1] - S[i])    return float("nan")
```

**first_look.py, lines 186–225:** random failures, attacks and the rewired copy, in main().

```
# ---------------------------------------------------------------- 6. robustnessh, order_nodes = nn.to_igraph(GC)n0 = h.vcount()fr = np.round(np.arange(0, 0.6001, 0.02), 2)deg = np.array(h.degree())runs_S, runs_E = [], []for r in range(a.random_runs):    S, E = nn.removal_curve(h, list(rng.permutation(n0)), fr, efficiency=(r < 20))    runs_S.append(S)    if r < 20:        runs_E.append(E)runs_S, runs_E = np.array(runs_S), np.array(runs_E)tie = rng.random(n0)order_deg = list(np.lexsort((tie, -deg)))btw = np.array(h.betweenness())order_btw = list(np.lexsort((tie, -btw)))curves = {    "Random failure (mean)": (runs_S.mean(0), runs_E.mean(0)),    "Degree attack": nn.removal_curve(h, order_deg, fr),    "Betweenness attack": nn.removal_curve(h, order_btw, fr),    "Betweenness attack (recalculated)": nn.removal_curve(h, None, fr, adaptive="betweenness"),}# random failures on a degree-preserving rewired copy: isolates the effect of spatial structureHc = nn.null_samples(GC, "config", 1, seed=a.seed)[0]hc, _ = nn.to_igraph(Hc)null_S = np.array([nn.removal_curve(hc, list(rng.permutation(n0)), fr, efficiency=False)[0] for _ in range(max(20, a.random_runs // 2))])fine = np.linspace(0, 0.9, 181)kk = np.array([d for _, d in GC.degree()])theory_S, f_c = nn.percolation_theory(kk, fine)k2 = (kk.astype(float) ** 2).mean()R["degree_moments"] = {"mean_k": float(kk.mean()), "mean_k2": float(k2), "kappa": float(k2 / kk.mean())}R["theory_f_c"] = float(f_c)R["f50"] = {name: float(interp_crossing(fr, c[0])) for name, c in curves.items()}R["f50"]["Random failure on degree-preserving null"] = float(interp_crossing(fr, null_S.mean(0)))R["f50"]["Configuration-model theory"] = float(interp_crossing(fine, theory_S))pd.DataFrame({"fraction_removed": fr, **{f"S {k}": v[0] for k, v in curves.items()}, **{f"E/E0 {k}": v[1] for k, v in curves.items()},              "S random (5th pct)": np.percentile(runs_S, 5, axis=0), "S random (95th pct)": np.percentile(runs_S, 95, axis=0),              "S random on degree-preserving null": null_S.mean(0)}).to_csv(out / "robustness_curves.csv", index=False)tick("robustness done")
```

**data_audit.py, lines 36–43:** chain_stats(), chains of two-neighbour stops.

```
def chain_stats(G):    """Maximal runs of degree-2 nodes (connected components of the degree-2 subgraph)."""    two = [n for n, d in G.degree() if d == 2]    sizes = np.array([len(c) for c in nx.connected_components(G.subgraph(two))])    both = np.mean([all(G.degree(m) == 2 for m in G[n]) for n in two])    return {"chains": int(len(sizes)), "mean_len": float(sizes.mean()), "median_len": float(np.median(sizes)),            "p90_len": float(np.percentile(sizes, 90)), "max_len": int(sizes.max()),            "share_deg2_with_both_neighbours_deg2": float(both)}
```

#### Figure 13 code: the robustness curves

The curves come from robustness_curves.csv, written by the first look; the theory curve is recomputed on a finer grid. Dots mark each curve's 50% point, and the short vertical line marks f_c.

**talk_figures.py, lines 450–454:** the theory curve and 50% points, in main().

```
fine = np.linspace(0, 0.6, 601)theory_S, f_c = nn.percolation_theory(deg, fine)facts["f50"] = robustness(rc, fine, theory_S, f_c, out / "robustness.png", sizes)facts["f50"]["rewired"] = crossing(rc.fraction_removed, rc["S random on degree-preserving null"])facts["f_c"] = float(f_c)
```

**talk_figures.py, lines 183–188:** crossing().

```
def crossing(f, S, level=0.5):    f, S = np.asarray(f, float), np.asarray(S, float)    for i in range(1, len(S)):        if S[i] < level <= S[i - 1]:            return f[i - 1] + (S[i - 1] - level) * (f[i] - f[i - 1]) / (S[i - 1] - S[i])    return float("nan")
```

**talk_figures.py, lines 347–387:** robustness().

```
def robustness(rc, fine, theory_S, f_c, path, sizes):    w, h = 960, 520    fig = new_fig(w, h, PAPER)    ax = ax_px(fig, w, h, left=86, bottom=70, right=30, top=56)    ax.set_facecolor(PAPER)    for sp in ("top", "right", "left"):        ax.spines[sp].set_visible(False)    ax.grid(axis="y", color=GRID, lw=2 * PT)    ax.set_axisbelow(True)    f = rc.fraction_removed.values    lw = 3.5 * PT    ax.fill_between(f, rc["S random (5th pct)"], rc["S random (95th pct)"], color=BLUE, alpha=0.10, linewidth=0, zorder=1)    ax.plot(fine, theory_S, color=INK, lw=lw, zorder=3)    ax.plot(f, rc["S random on degree-preserving null"], color=BLUE, lw=lw, ls=(0, (1.2, 1.8)), dash_capstyle="round", zorder=4)    ax.plot(f, rc["S Random failure (mean)"], color=BLUE, lw=lw, zorder=4)    ax.plot(f, rc["S Degree attack"], color=ORANGE, lw=lw, zorder=4)    ax.plot(f, rc["S Betweenness attack (recalculated)"], color=AQUA, lw=lw, zorder=4)    ax.axhline(0.5, color=MUTED, lw=2 * PT, ls=(0, (3, 3)), zorder=2)    ax.plot([f_c, f_c], [0, 0.22], color=INK, lw=2 * PT, zorder=2)    ax.annotate(f"$f_c$ = {f_c:.2f}", (f_c, 0.22), xytext=(0, 8 * PT), textcoords="offset points", ha="center", va="bottom",                fontsize=24 * PT, color=INK)    marks = {        "degree": (crossing(f, rc["S Degree attack"]), ORANGE, (-14, -16), "right", "top"),        "between": (crossing(f, rc["S Betweenness attack (recalculated)"]), AQUA, (12, 14), "left", "bottom"),        "random": (crossing(f, rc["S Random failure (mean)"]), BLUE, (14, 14), "left", "bottom"),        "theory": (crossing(fine, theory_S), INK, (14, 14), "left", "bottom"),    }    for key, (val, col, (dx, dy), ha, va) in marks.items():        ax.scatter([val], [0.5], s=(15 * PT) ** 2, color=col, edgecolors=PAPER, linewidths=3 * PT, zorder=6)        halo(ax.annotate(f"{val:.0%}", (val, 0.5), xytext=(dx * PT, dy * PT), textcoords="offset points", ha=ha, va=va,                         fontsize=24 * PT, fontweight="bold", color=INK, zorder=7), PAPER)    ax.set_xlim(0, 0.6)    ax.set_ylim(0, 1.02)    ax.set_xticks(np.arange(0, 0.61, 0.1))    ax.set_xticklabels([f"{t:.0%}" for t in np.arange(0, 0.61, 0.1)])    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])    ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])    fig.text(86 / w, (h - 20) / h, "Stops still in the main connected network", fontsize=24 * PT, color=INK2, va="top")    fig.text((w - 30) / w, 6 / h, "Stops removed", fontsize=24 * PT, color=INK2, ha="right", va="bottom")    save(fig, path, sizes, w, h)    return {k: float(v[0]) for k, v in marks.items()}
```

### A9. Sensitivity to which buses count

**Back to** [**section 9**](#9-does-it-depend-on-which-buses-we-count)**.** service_sensitivity.py calls the same prepare() and analyse() from A1 with different settings, and summary() pulls one row of results out of each run.

**What to look for in the code.**

- **The versions:** full (every operator, no cut-off), nct_only (operators {"NCT"}) and core (NCT, with CORE_K = 10 buses a day).
- **The sweep:** NCT only, with cut-offs SWEEP = 0, 2, 5, 10, 20, 40, 80 and 160, run without walking links and with 3 rewired copies each to save time.
- **Comparing like with like:** the full network's top 4 links (the corridor) and top 20 links are found first, and each version is scored on how many it keeps. pairkey makes a link's key the same in both directions.

**service_sensitivity.py, lines 36–71:** pairkey() and summary(), one row of results per version.

```
def pairkey(u, v):    return (min(int(u), int(v)), max(int(u), int(v)))def summary(R, C, E, full_corridor, full_top20, label, k):    d = R["diameter"]    eb = {pairkey(u, v): b for u, v, b in zip(E["u"], E["v"], E["edge_betweenness_road"])}    top20 = {pairkey(u, v) for u, v in E.nlargest(20, "edge_betweenness_road")[["u", "v"]].values}    top = E.nlargest(1, "edge_betweenness_road").iloc[0]    tb = C.sort_values("betweenness_road", ascending=False).reset_index(drop=True)    tb_rank = int(tb.index[tb["name"] == "Trent Bridge, Victoria Embknt"][0]) + 1 if (tb["name"] == "Trent Bridge, Victoria Embknt").any() else None    md = R["modularity"]    row = {        "label": label, "min_link_buses": k, "routes": R["routes"], "trips": R["trips"],        "stops": R["graphs"]["nodes"], "links": R["graphs"]["undirected_edges"], "directed_links": R["graphs"]["directed_edges"],        "stops_dropped": R["filter"]["stops_dropped"],        "reciprocity": R["components"]["reciprocity"], "largest_scc_share": R["components"]["largest_scc_share"],        "diameter_stops": d["undirected_hops"]["length"], "diameter_from": d["undirected_hops"]["from"], "diameter_to": d["undirected_hops"]["to"],        "diameter_road_km": d["undirected_road_m"]["length"] / 1000, "diameter_road_from": d["undirected_road_m"]["from"],        "diameter_road_to": d["undirected_road_m"]["to"], "diameter_time_min": d["undirected_time_s"]["length"] / 60,        "directed_diameter_stops": d["directed_scc_hops"]["length"], "directed_diameter_road_km": d["directed_scc_road_m"]["length"] / 1000,        "mean_path_stops": d["undirected_mean_hops"],        "top_link": f"{top['name_u']} - {top['name_v']}", "top_link_share": float(top["edge_betweenness_road"]),        "corridor_links_present": sum(c in eb for c in full_corridor),        "corridor_max_share": max((eb[c] for c in full_corridor if c in eb), default=np.nan),        "top20_links_shared_with_full": len(top20 & full_top20),        "trent_bridge_rank_betweenness_road": tb_rank,        "edge_betweenness_vs_buses_spearman": R["edge_betweenness_vs_buses_spearman"],        "communities": md["communities_weighted"], "Q_weighted": md["Q_weighted_by_buses"], "Q_unweighted": md["Q_unweighted"],        "Q_rewired_mean": md["Q_unweighted_rewired_mean"], "nmi_vs_colours": md["nmi_communities_vs_colours"],        "residents_within_10min": R["coverage"]["share_within_10min_800m"], "residents_within_5min": R["coverage"]["share_within_5min_400m"],    }    if "walking_effect" in R:        row["walk_spearman_bus_vs_bus_walk"] = R["walking_effect"]["spearman_bus_vs_bus_walk"]        row["walk_centre_share_top50"] = R["walking_effect"]["centre_share_of_top50_bus_walk"]    return row
```

**service_sensitivity.py, lines 122–166:** main(), the three versions and the sweep.

```
def main():    ap = argparse.ArgumentParser()    ap.add_argument("--gtfs", required=True)    ap.add_argument("--osm", required=True)    ap.add_argument("--raw", required=True)    ap.add_argument("--out", required=True)    ap.add_argument("--date", default="20261125")    a = ap.parse_args()    out = Path(a.out)    out.mkdir(parents=True, exist_ok=True)    t0 = time.time()    tick = lambda m: print(f"[{time.time() - t0:6.1f}s] {m}", flush=True)    ctx = nm.prepare(a.gtfs, a.osm, a.raw, a.date, tick)    Rf, Cf, Ef = nm.analyse(ctx, "full", None, 0, walk=True, nulls=10, tick=tick)    corridor = [pairkey(u, v) for u, v in Ef.nlargest(4, "edge_betweenness_road")[["u", "v"]].values]    top20 = {pairkey(u, v) for u, v in Ef.nlargest(20, "edge_betweenness_road")[["u", "v"]].values}    rows = [summary(Rf, Cf, Ef, corridor, top20, "full", 0)]    for label, ops, k in (("nct_only", {"NCT"}, 0), ("core", {"NCT"}, CORE_K)):        R, C, E = nm.analyse(ctx, label, ops, k, walk=True, nulls=10, out=out / label, tick=tick)        rows.append(summary(R, C, E, corridor, top20, label, k))    variants = pd.DataFrame(rows)    variants.to_csv(out / "variants.csv", index=False)    sweep = []    for k in SWEEP:        R, C, E = nm.analyse(ctx, f"nct_k{k}", {"NCT"}, k, walk=False, nulls=3, tick=tick)        sweep.append(summary(R, C, E, corridor, top20, f"nct_k{k}", k))    sweep = pd.DataFrame(sweep)    sweep.to_csv(out / "sweep.csv", index=False)    sizes = {}    figure(sweep, out, sizes)    (out / "results.json").write_text(json.dumps({"corridor_links": [[int(a_), int(b_)] for a_, b_ in corridor],                                                  "variants": rows, "sweep": sweep.to_dict("records")}, indent=2, default=str),                                      encoding="utf-8")    tick("done")    show = ["label", "min_link_buses", "routes", "stops", "links", "stops_dropped", "reciprocity", "largest_scc_share",            "diameter_stops", "diameter_from", "diameter_to", "diameter_road_km", "diameter_road_to", "diameter_time_min",            "mean_path_stops", "top_link", "top_link_share", "corridor_links_present", "corridor_max_share",            "top20_links_shared_with_full", "trent_bridge_rank_betweenness_road", "communities", "Q_weighted", "Q_unweighted",            "Q_rewired_mean", "nmi_vs_colours", "residents_within_10min", "residents_within_5min",            "walk_spearman_bus_vs_bus_walk", "walk_centre_share_top50"]    with pd.option_context("display.max_columns", None, "display.width", 250, "display.max_colwidth", 40):        print(variants[[c for c in show if c in variants]].T.to_string())        print(sweep[[c for c in show if c in sweep and not c.startswith("walk")]].T.to_string())
```

#### Figure 14 code: the cut-off sweep

Four panels with one point per cut-off; the shaded column is the core network (10 buses a day). The modularity panel also shows the rewired copies' Q as a dashed line.

**service_sensitivity.py, lines 74–119:** figure().

```
def figure(sweep, out, sizes):    w, h = 1600, 900    fig = tf.new_fig(w, h, tf.PAPER)    panels = [("stops", "Stops in the network", "{:.0f}"),              ("diameter_road_km", "Diameter by road (km)", "{:.0f}"),              ("corridor_max_share", "Corridor link's share\nof shortest paths", "{:.2f}"),              ("Q_unweighted", "Modularity Q:\nreal and rewired", "{:.2f}")]    xs = np.arange(len(sweep))    core_i = int(np.flatnonzero(sweep["min_link_buses"].values == CORE_K)[0])    for i, (col, label, fmt) in enumerate(panels):        x0 = 70 + i * 385        ax = tf.ax_px(fig, w, h, left=x0 + 50, bottom=110, right=w - (x0 + 345), top=250)        ax.set_facecolor(tf.PAPER)        for sp in ("top", "right", "left"):            ax.spines[sp].set_visible(False)        ax.grid(axis="y", color=tf.GRID, lw=1.5 * tf.PT)        ax.set_axisbelow(True)        ax.axvspan(core_i - 0.4, core_i + 0.4, color=tf.ORANGE, alpha=0.12, lw=0, zorder=0)        y = sweep[col].values.astype(float)        ax.plot(xs, y, color=tf.BLUE, lw=3 * tf.PT, marker="o", ms=7 * tf.PT, zorder=3)        if col == "Q_unweighted":            ax.plot(xs, sweep["Q_rewired_mean"].values, color=tf.MUTED, lw=2.5 * tf.PT, ls=(0, (3, 2)), marker="o", ms=5 * tf.PT, zorder=2)            tf.halo(ax.annotate("real", (xs[2], y[2]), xytext=(0, -14 * tf.PT), textcoords="offset points", ha="center", va="top",                                fontsize=22 * tf.PT, color=tf.INK), tf.PAPER)            tf.halo(ax.annotate("rewired", (xs[2], sweep["Q_rewired_mean"].values[2]), xytext=(0, -14 * tf.PT), textcoords="offset points",                                ha="center", va="top", fontsize=22 * tf.PT, color=tf.INK2), tf.PAPER)        for j in (0, core_i, len(xs) - 1):            tf.halo(ax.annotate(fmt.format(y[j]), (xs[j], y[j]), xytext=(0, 12 * tf.PT), textcoords="offset points", ha="center",                                fontsize=22 * tf.PT, fontweight="bold", color=tf.INK, zorder=5), tf.PAPER)        lo, hi = np.nanmin(y), np.nanmax(y)        if col == "Q_unweighted":            lo = min(lo, np.nanmin(sweep["Q_rewired_mean"].values))        pad = (hi - lo) * 0.25 or 0.1        ax.set_ylim(0 if col in ("stops", "diameter_road_km") else lo - pad, hi + pad * 1.6)        ax.set_xticks(xs)        ax.set_xticklabels([str(k) for k in sweep["min_link_buses"]], fontsize=20 * tf.PT)        ax.tick_params(axis="y", labelsize=20 * tf.PT)        fig.text((x0 + 50) / w, 1 - 228 / h, label, fontsize=22 * tf.PT, fontweight="bold", color=tf.INK, va="bottom",                 linespacing=1.15)    fig.text(40 / w, 1 - 34 / h, "Dropping rarely served links trims the network's outskirts, not its core findings",             fontsize=32 * tf.PT, fontweight="bold", color=tf.INK, va="top")    fig.text(40 / w, 1 - 84 / h, "NCT routes only. Each point drops links with fewer buses a day (both directions together) than the "             "value on the axis,\nthen keeps the largest connected piece. Shaded: the core network used in the write-up (10 buses a day).",             fontsize=22 * tf.PT, color=tf.INK2, va="top", linespacing=1.3)    fig.text(w / 2 / w, 30 / h, "Minimum buses a day on a link", fontsize=22 * tf.PT, color=tf.INK2, ha="center")    tf.save(fig, out / "fig_service_sensitivity.png", sizes, w, h)
```
