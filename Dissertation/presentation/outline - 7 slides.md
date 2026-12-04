# Presentation outline: 7 slides, 10 minutes

**Monday 7 December 2026.** 10 minutes, then 2–3 minutes of questions, with a small group and two lecturers. The backbone is the latest supervisor meeting (`../Supervisor meeting notes - presentation.md`). The question running through the talk: **what does Nottingham's bus network look like once you compare it with random graphs that keep only its size, or only its degrees?**

**The slides are built (4 December).** The deck is `Nottingham buses against random graphs - 7 slides.pptx` in this folder, and `deck/previews/` has a picture of every slide. Slides 1–7 are the talk. Slides 8–11 are backups: edge betweenness, P-space, random failures and the references. Each slide's speaker notes give what to say and the timing. **Before Monday:** put your name and your supervisor's on slide 1, and check every reference (see the end of this file). To rebuild the deck, see `deck/README.md`.

How it is marked (`2026-27/.../MATH30324 Presentation Grading Grid.doc`), in three columns:

- **Presentation:** structure, pace, the amount on each slide, and references.
- **Mathematical content:** understanding, material beyond the taught course, and initiative beyond what the supervisor suggested.
- **Future direction:** specific, measurable goals and a plan.

Slide 3 carries the maths. Slides 4–6 show the initiative: checking theory against simulation, the quotient graph, a baseline for what geography alone gives, and fixing the rounded timetable times. Slide 7 is the plan.

**Decisions of 4 December:**

- **"On one space two space": reading A is recommended.** Reading A is the two kinds of loop that stub matching makes, a loop on one stop (self-loop) and a loop through two stops (double link). The phrase comes between "possibility of loops" and "markov chain approach", so it describes what stub matching does. In random-graph theory these are the 1-cycles and 2-cycles, and their numbers are approximately Poisson with means ν/2 and ν²/4. This is on slide 3, with the theory checked against 20,000 simulations. Reading B, L-space against P-space, is backup slide 9 in case the supervisor meant that.
- **The commuter destinations now come from official data:** the ONS 2011 Census workplace zones (`outputs/workplace_regions/`). They replace the OpenStreetMap picks, which stay in `outputs/target_regions/` as a check. The two sets of catchments agree at NMI 0.71, and the conclusion is the same.
- **The quotient graph is on slide 5**, next to the communities it is built from. Slide 6 is about the destinations only.

| # | Slide | Time | One message | Figure | Key numbers |
| --- | --- | --- | --- | --- | --- |
| 1 | **Nottingham's bus network against random graphs** (title and question) | 0:45 | A city's bus timetable is a graph, and random graphs tell us which of its features are special | Network backdrop (`outputs/talk_figures/cover_network.png`) | NCT open timetable for Wed 25 Nov 2026: 4,966 trips on 95 routes |
| 2 | **From timetable to weighted graph** | 1:30 | Stops become vertices and consecutive stops become edges. Bus edges are weighted by scheduled minutes, and walking edges join stops up to 10 minutes apart on foot | `outputs/presentation_figures/fig_weighted_graph.png` (city centre: bus links in route colours, walking links grey) | 1,496 stops, 1,911 links (2,670 one-way); 10,088 walking links within 800 m. The timetable rounds to whole minutes, so 26% of links showed 0 s; spreading each trip's minutes along the road fixes this (0.3% under 10 s, median 21 km/h). Mean journey between two stops: 39 min by bus, 34 min with walking |
| 3 | **Random graphs to compare with** (the maths slide) | 1:45 | ER G(n, m) keeps only the size. The configuration model keeps every stop's degree, and there are two ways to build it | `outputs/presentation_figures/fig_random_graphs.png` (the three models). Not in the deck: `outputs/null_models/fig_stub_matching.png`, `fig_swap_convergence.png` | G(n, m): n = 1,496, m = 1,911. Stub matching: ν = Σk(k−1)/Σk = 1.95, so theory expects 0.97 self-loops and 0.95 double links, and P(simple) = 0.146; 20,000 simulations give 0.97, 0.95 and 0.148. In P-space ν = 111, so P(simple) ≈ 10^−1,369 and only swaps work. Edge swaps: 10m swaps per sample, 10 samples |
| 4 | **Long, clustered and fragile, unlike random graphs** | 2:00 | Nottingham's network is long, chain-like and clustered. Its fragility comes from geography, not from its degrees | `outputs/null_models/fig_battery.png` (8 measures, the real network's line against 10 + 10 + 10 dots) | Real against ER and configuration: mean path 33.5 against 7.5 and 9.9 stops (29.9 against 6.4 and 8.6 min); diameter 102 against 18 and 22; clustering 0.107 against 0.001; by travel time the busiest link carries 23% of shortest paths against 3% and 5–6%; algebraic connectivity 0.0008 against 0.06 and 0.045; random failures to halve the network 11% against 31% and 29% (theory 29%). P-space: 1.67 changes on average, paths 1.36 × random, clustering 16 × random, so P-space is a small world and L-space is not |
| 5 | **Strong communities, and the communities as one graph** | 1:45 | The network splits into strong communities that random graphs cannot match. Shrinking each community to one vertex keeps Q exactly, with the city centre as the hub | `outputs/communities/fig_louvain_vs_leiden.png` (Louvain panel) and `outputs/quotient_graph/fig_quotient_graph.png` (bus panel) | Louvain Q 0.927 (34 communities), Leiden 0.929 (37), agreement NMI 0.89; random graphs 0.71–0.77, where the methods agree only at NMI 0.53–0.59. Quotient graph: 34 vertices, 54 edges, Q kept exactly (0.9274), city centre the hub (betweenness 0.39), every merge lowers Q. In the notes: with 10-minute walks 22 communities (NMI 0.79 with bus-only); directed Q 0.916 |
| 6 | **Do the communities follow where people work?** | 1:30 | Regions around the official commuter destinations split the network well, but no better than plain distance. The communities follow geography, not destinations | `outputs/workplace_regions/fig_workplace_destinations.png` (the destinations, coloured by ONS class) and `fig_workplace_regions.png` (catchments, communities and k-means side by side) | 36 destinations: the 2011 Census workplace zones with at least 750 commuters (55 zones; touching ones merged). They hold 28% of the commuters and 32% of the bus commuters working near the network. Each stop joins the destination it reaches soonest: median 3.9 min, 88% within 15 min; 34 of the 36 get stops. Q: catchments 0.83, 36 k-means regions 0.87, communities 0.93. NMI with the communities: catchments 0.73, k-means 0.74. The same holds for any threshold from 500 to 1,500 commuters |
| 7 | **What it shows, and what comes next** | 0:45 | Three take-home points, then a dated plan | None (text and a timeline) | Next: the NET tram as a second layer (Dec–Jan); time of day and waiting times at changes (January); writing up the proofs (Jan–Feb); weighting the destinations by jobs and the hierarchy of quotient graphs (February); poster 5 Mar, dissertation 14 Apr |

The timings add up to 10:00.

## What to say, slide by slide (short version)

The full script is in each slide's speaker notes.

1. "Every weekday NCT runs about 5,000 bus trips. Turn the timetable into a graph and you can ask which features are special. To know what is special, you need something to compare with: random graphs."
2. "A vertex is a stop. The two sides of a road count as one stop: points with the same name within 200 m are merged. An edge joins consecutive stops on a trip, and its weight is the scheduled time. The timetable gives whole minutes, so I spread each trip's minutes along the road distance. Walking edges join stops up to 10 minutes apart on foot, measured along OpenStreetMap paths."
3. "G(n, m) picks one of all graphs with n vertices and m edges, each equally likely. The configuration model keeps every vertex's degree. Stub matching cuts every edge in half and rejoins the half-edges at random, which can make self-loops and double links. Their numbers are approximately Poisson with means ν/2 and ν²/4. Here that predicts no loops at all in 14.6% of matchings, and 20,000 simulations give 14.8%. The Markov-chain method swaps the ends of two edges, rejecting any swap that makes a loop. It is a symmetric chain, so its long-run distribution is uniform over the simple graphs with these degrees."
4. "On every measure the real network is far from both random models. Paths are 3.4 to 4.5 times longer, clustering is about 100 times higher, and one link carries 23% of all shortest paths. Half the network is cut off after 11% of stops fail at random, against 29% for the rewired copies, and theory predicts the rewired value exactly. The degrees are the same, so the difference is geography. Join stops that share a route instead (P-space) and it becomes a small world: 1.67 changes on average."
5. "Modularity Q is the share of links inside groups minus the share expected by chance. Louvain finds 34 communities with Q = 0.93, and Leiden almost the same (NMI 0.89). On random graphs the two disagree, because there is no real structure to find, and they reach only 0.71–0.77. Shrink each community to one vertex, with its internal links as a self-loop: that is the quotient graph. Q is kept exactly, the city centre is the hub, and merging any two neighbours would lower Q. This is the step Louvain repeats."
6. "Do the communities follow where people work? For the destinations I used official data only: the ONS 2011 Census workplace zones, with how many people work in each and how they travel there. Every zone with at least 750 commuters is a destination: 36 of them, from QMC and City Hospital to the business parks. Each stop joins the one it reaches soonest. These catchments score Q = 0.83, but 36 plain k-means regions score 0.87, and both agree with the communities equally (NMI 0.73 against 0.74). So the communities are about geography, not destinations."
7. Take-home: (1) the network is spatial and chain-like, not random; (2) its community structure is real but largely geographic; (3) route to route it is a small world. Then the plan.

## Likely questions, with short answers

- **Why G(n, m) rather than G(n, p)?** It matches the number of links exactly, so differences come from how the links are placed, not how many there are. For large n the two behave almost the same.
- **Why compare with the configuration model at all?** It keeps the degrees, so anything that still differs (path length, clustering, robustness) comes from where the links go, which here means geography.
- **Why not use time weights for modularity?** Modularity reads a weight as the strength of a tie, so minutes would make slow links count as strong ones. Communities are found unweighted, with buses a day as a check.
- **Why is Q so high, even for random graphs?** Sparse graphs with mean degree 2.6 always have high modularity. That is why the random graphs matter.
- **Why does the quotient graph keep Q?** Each community's vertex has strength d_c (its self-loop counts twice) and the total weight is still m, so the quotient graph with every vertex on its own has exactly the same Q. Louvain uses this at every level.
- **How were the destinations chosen?** By one rule on official data: every 2011 Census workplace zone with at least 750 commuters (people who work there, minus those working mainly at home) and a stop within 500 m. Touching zones are merged. The ONS classification says what kind of place each one is. The result holds for any threshold from 500 to 1,500.
- **Why 2011 and not 2021?** Census 2021 was taken during a lockdown, so the ONS advises care with its travel-to-work data. Some sites have changed since 2011; for example, the Broadmarsh shopping centre has been demolished.
- **Why does the figure say 34 catchments?** The two destinations in Loughborough are no stop's nearest, so 34 of the 36 get stops. k-means uses 36 regions, so it is not helped by having fewer parts.
- **What is P-space?** Stops are joined when one route serves both, so path length minus one is the number of changes. Every route becomes a clique, which is why its clustering is so high.
- **Is 10 samples enough?** The spread across samples is tiny compared with the gap to the real network: for example, Louvain gives Q = 0.767 ± 0.002 on the configuration graphs against 0.927 on the real one.

## References (the student must check each one)

These are on slide 11 and in the slide footers. Claude has not checked any of them against the original. They are standard sources, but check every detail (authors, year, title, journal, pages) before Monday:

- Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, P10008. (Louvain)
- Erdős, P. and Rényi, A. (1959) 'On random graphs I', *Publicationes Mathematicae Debrecen*, 6, pp. 290–297.
- Fortunato, S. and Barthélemy, M. (2007) 'Resolution limit in community detection', *PNAS*, 104(1), pp. 36–41.
- Fosdick, B. K., Larremore, D. B., Nishimura, J. and Ugander, J. (2018) 'Configuring random graph models with fixed degree sequences', *SIAM Review*, 60(2), pp. 315–355. (The swap method and its pitfalls)
- Molloy, M. and Reed, B. (1995) 'A critical point for random graphs with a given degree sequence', *Random Structures & Algorithms*, 6(2–3), pp. 161–180.
- Newman, M. E. J. and Girvan, M. (2004) 'Finding and evaluating community structure in networks', *Physical Review E*, 69, 026113.
- Traag, V. A., Waltman, L. and van Eck, N. J. (2019) 'From Louvain to Leiden: guaranteeing well-connected communities', *Scientific Reports*, 9, 5233.
- van der Hofstad, R. (2017) *Random Graphs and Complex Networks, Volume 1*. Cambridge University Press. Chapter 7 covers the configuration model and its self-loops and multiple edges.
- von Ferber, C., Holovatch, T., Holovatch, Yu. and Palchykov, V. (2009) 'Public transport networks: empirical analysis and modeling', *European Physical Journal B*, 68, pp. 261–275. (L-space and P-space)
- Watts, D. J. and Strogatz, S. H. (1998) 'Collective dynamics of "small-world" networks', *Nature*, 393, pp. 440–442. (Small worlds)

Data credits (on slides 2, 6 and 11):

- Nottingham City Transport GTFS timetable, downloaded 23 November 2026 (service day Wednesday 25 November).
- Office for National Statistics, 2011 Census: table WP703EW (method of travel to work, workplace population) from Nomis; Workplace Zones (December 2011) outlines and population-weighted centroids; Classification of Workplace Zones (2011). Open Government Licence v3.0; contains OS data © Crown copyright and database right. Check the exact credit wording on the ONS website.
- House of Commons Library, MSOA Names 1.21, used only for labels (Open Parliament Licence).
- © OpenStreetMap contributors (Open Database Licence): walking paths, and the site names on the destination map.
- Not in the deck, only if the commuting communities come up: Office for National Statistics, 2011 Census table WU03EW (travel to work by method, MSOA to MSOA).
