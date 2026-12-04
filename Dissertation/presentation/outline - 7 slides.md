# Presentation outline: 7 slides, 10 minutes

**Monday 7 December 2026.** 10 minutes, then 2–3 minutes of questions, with a small group and two lecturers. The backbone is the latest supervisor meeting (`../Supervisor meeting notes - presentation.md`). The question running through the talk: **what does Nottingham's bus network look like once you compare it with random graphs that keep only its size, or only its degrees, and do its communities follow NCT's colour lines?**

**The slides are built (rebuilt on 4 December, part 4).** The deck is `Nottingham buses against random graphs - 7 slides.pptx` in this folder, and `deck/previews/` has a picture of every slide. Slides 1–7 are the talk. Slides 8–16 are backups and alternatives. Each slide's speaker notes give what to say and the timing. **Before Monday:** put your name and your supervisor's on slide 1, and check every reference (see the end of this file). To rebuild the deck, see `deck/README.md`.

How it is marked (`2026-27/.../MATH30324 Presentation Grading Grid.doc`), in three columns:

- **Presentation:** structure, pace, the amount on each slide, and references.
- **Mathematical content:** understanding, material beyond the taught course, and initiative beyond what the supervisor suggested.
- **Future direction:** specific, measurable goals and a plan.

Slides 3 and 4 carry the maths (betweenness, then the random-graph models). Slides 5 and 6 show the initiative: checking theory against simulation, baselines for what geography alone gives, NCT's colour lines and the census commuting zones as partitions, and fixing the rounded timetable times. Slide 7 is the plan.

## The menu: which parts go in the talk

On 4 December the student asked for the first-run basics (the graph itself, the diameter, betweenness) at the start, and for NCT's colour lines against the communities and the commuting zones. With 7 slides that means five content slides. The recommended selection is below; every other part is a ready-made backup slide. To swap one in, drag it into the talk section in PowerPoint's slide sorter (the speaker notes travel with it).

| Part | Where now | Recommended? | Why |
| --- | --- | --- | --- |
| The graph itself: map, degrees against Poisson, one-way links, weights | **Slide 2** | In | Asked for; the supervisor's first note was the weights |
| Diameter and betweenness | **Slide 3** | In | Asked for; one formula, two maps, a clear finding (central is not busy) |
| The three random-graph models (the maths) | **Slide 4** | In | The core of the supervisor's notes |
| Real against random: the battery of tests | **Slide 5** | In | The main result |
| Communities against NCT's colour lines and the commuting zones | **Slide 6** | In | Asked for; also covers "commute communities" and "regions" from the supervisor's list |
| Take-home and plan | **Slide 7** | In | Marked under "future direction" |
| Communities and the quotient graph | Backup 8 | First swap-in | On the supervisor's list. Swap it for slide 3, or go to 8 slides (the timings then need 1:30 trimmed) |
| Do the communities follow where people work? (official destinations) | Backup 9 | Swap-in | Its result is one bar group on slide 6 |
| Every split scored on the same graph (incl. districts and MSOAs) | Backup 10 | For questions | — |
| Central is not busy (betweenness against buses a day) | Backup 11 | For questions | — |
| From timetable to weighted graph (city-centre close-up) | Backup 12 | For questions | Was slide 2 in the first version |
| Which links matter? (edge betweenness) | Backup 13 | For questions | — |
| P-space is a small world (reading B of "one space two space") | Backup 14 | For questions | — |
| Random failures against theory | Backup 15 | For questions | — |
| References | Backup 16 | Keep at the end | — |

## The talk

| # | Slide | Time | One message | Figure | Key numbers |
| --- | --- | --- | --- | --- | --- |
| 1 | **Nottingham's bus network against random graphs** (title and question) | 0:30 | A bus timetable is a graph; random graphs tell us which of its features are special, and NCT's colour lines give a real-world split to test | Network backdrop (`outputs/talk_figures/cover_network.png`) | NCT open timetable for Wed 25 Nov 2026: 4,966 trips on 95 routes |
| 2 | **Nottingham's buses as a graph** | 1:30 | Stops become vertices and consecutive stops edges. Most stops have two neighbours: chains along roads, unlike the Poisson degrees of a random graph | `outputs/talk_figures/map_routes.png` (every link in NCT's route colours) and a native chart of the degrees against Poisson (`outputs/basics/results.json`) | 1,496 stops, 1,911 links, mean degree 2.55 (most 9). 63% of stops have degree 2 (Poisson: 25%, and 8% with none). 1,152 of 1,911 links (60%) run one way only. Weights: scheduled minutes, smoothed along the road (links under 10 s: 26% → 0.3%); 10,088 walking links within 10 minutes |
| 3 | **Long paths, and two corridors that carry them** | 1:30 | The diameter is 102 stops. A quarter of all shortest paths pass through the ring road and through Trent Bridge, but the busiest stops are not central | `outputs/network_metrics/fig_diameter.png` (cropped) and `outputs/basics/fig_betweenness_map.png` | Diameter 102 stops, Loughborough Endowed Schools to Miners Welfare (by km and minutes: to Fernwood, 61.6 km, 97 min). Mean shortest path 33.5 stops, 29.9 min. Betweenness b(v) = Σ σ_st(v)/σ_st by travel time: Western Blvd 0.254, Trent Bridge 0.251, Valley Rd 0.236. Busiest stops (1,140 buses a day): 0.02–0.04. Spearman with buses a day 0.33 |
| 4 | **Random graphs to compare with** (the maths slide) | 1:30 | ER G(n, m) keeps only the size. The configuration model keeps every stop's degree, and there are two ways to build it | `outputs/presentation_figures/fig_random_graphs.png` | G(n, m): n = 1,496, m = 1,911. Stub matching: ν = 1.95, so theory expects 0.97 self-loops and 0.95 double links, and P(simple) = 0.146; 20,000 simulations give 0.97, 0.95 and 0.148. In P-space ν = 111, so P(simple) ≈ 10^−1,369 and only swaps work. Edge swaps: 10m swaps per sample, 10 samples |
| 5 | **Long, clustered and fragile, unlike random graphs** | 1:30 | The measures of slide 3, against random graphs: the fragility comes from geography, not from the degrees | `outputs/null_models/fig_battery.png` | Mean path 33.5 against 7.5 and 9.9 stops; diameter 102 against 18 and 22; clustering 0.107 against 0.001; busiest link 23% of shortest paths against 3% and 5–6%; random failures to halve the network 11% against 31% and 29% (theory 29%). P-space: 1.67 changes on average, a small world |
| 6 | **Real communities, but not NCT's colour lines** | 2:15 | The communities are real (Q 0.93 against 0.71–0.77 for random graphs). NCT's colour lines and the census commuting zones split the network less well than plain distance | `outputs/colour_lines/fig_colour_lines_vs_communities.png` (maps) and a native chart of Q (`outputs/colour_lines/results.json`) | Q with 16 parts: Louvain 0.91, k-means 0.85, colour lines 0.75. With 5: Louvain 0.77, commuting zones 0.70, k-means 0.60. With 34: communities 0.93, k-means 0.87, workplace catchments 0.83. Colour lines against communities: NMI 0.58; 12 of 15 colours fall into 3 or more communities; 280 links join two lines, 72 join two communities |
| 7 | **What it shows, and what comes next** | 0:45 | Three take-home points, then a dated plan | None (text and a timeline) | Next: the NET tram as a second layer (Dec–Jan); time of day and waiting times (January); the proofs (Jan–Feb); destinations weighted by jobs and the hierarchy of quotient graphs (February); poster 5 Mar, dissertation 14 Apr |

The timings add up to 9:30, which leaves 30 seconds in hand.

## What to say, slide by slide (short version)

The full script is in each slide's speaker notes.

1. "Every weekday NCT runs about 5,000 bus trips. Turn the timetable into a graph and you can measure it. To know which features are special, compare it with random graphs. And then: do its communities follow NCT's colour lines?"
2. "A vertex is a stop, with the two sides of a road merged; an edge joins consecutive stops on a trip. 63% of stops have exactly two neighbours: chains along roads. A random graph with the same mean degree has Poisson degrees, only 25% with two. For distances each link gets its scheduled minutes, smoothed along the road, plus walking links up to 10 minutes."
3. "The diameter, the longest shortest path, runs 102 stops from Loughborough to Miners Welfare; an average shortest path is 33.5 stops. Betweenness is the share of shortest paths through a stop. A quarter of them pass through the ring road and through Trent Bridge. But the busiest stops, at 1,140 buses a day, have almost none: central is not busy."
4. "G(n, m) keeps only the size. The configuration model keeps every degree. Stub matching rejoins half-edges at random and can make self-loops and double links, whose numbers are approximately Poisson with means ν/2 and ν²/4; that predicts 14.6% simple, and 20,000 simulations give 14.8%. The swap chain is symmetric, so it samples uniformly."
5. "On every measure the real network is far from both random models: paths 3.4 to 4.5 times longer, clustering 100 times higher, half the network cut off after 11% of random failures against 29%. Same degrees, so the difference is geography. Route to route (P-space) it is a small world."
6. "Modularity Q is the share of links inside the parts minus the share expected by chance. Louvain's 34 communities score 0.93, far above random graphs. Give each stop the colour of its busiest route and NCT's colour lines become a split too: they score 0.75, below plain distance with the same 16 parts (0.85). Lines branch across the city, so communities cut them up. The census bus-commuting zones score 0.70: better than distance, worse than the network's own communities."
7. Take-home: (1) long chains, with shortest paths through a few corridors, unlike random graphs; (2) communities real and geographic, and the branding and commuting zones fit less well than distance; (3) route to route, a small world. Then the plan.

## Likely questions, with short answers

- **Why G(n, m) rather than G(n, p)?** It matches the number of links exactly, so differences come from how the links are placed, not how many there are. For large n the two behave almost the same.
- **Why compare with the configuration model at all?** It keeps the degrees, so anything that still differs (path length, clustering, robustness) comes from where the links go, which here means geography.
- **Why does the betweenness ranking differ from the first look?** The first look (23 November) used the timetable's whole minutes, so a quarter of links took 0 s. With the smoothed times the ranking is almost the same (Spearman 0.91), but the ring road edges ahead of Trent Bridge (0.254 against 0.251).
- **Why do the busiest stops have low betweenness?** Betweenness counts where shortest paths could go; buses a day counts where NCT runs buses. With no waiting time a link with 65 buses a day counts as fast as one with 1,000; adding waiting times (January's plan) would penalise thinly served links.
- **How is a stop given a colour?** It takes the colour of the route that calls there most often, from the colour codes in the GTFS file. 393 stops have no colour (county, Centrebus and some NCT routes). The colour names in the analysis describe the codes; they are not NCT's official names.
- **Isn't "no colour" unfair to the branding?** Giving each uncoloured route its own class instead: 36 parts, Q 0.78, still below plain distance (backup 10).
- **What about weights?** Weighted by buses a day the colour lines score 0.80, against 0.90 for communities found on that weighted graph: the busiest links run inside lines.
- **Why not use time weights for modularity?** Modularity reads a weight as the strength of a tie, so minutes would make slow links count as strong ones. Communities are found unweighted, with buses a day as a check.
- **Why is Q so high, even for random graphs?** Sparse graphs with mean degree 2.6 always have high modularity. That is why the random graphs and the same-number-of-parts comparisons matter.
- **What are the commuting zones?** Louvain on the 2011 census flows of bus commuters between MSOAs (WU03EW), giving 5 zones; each stop takes the zone of its nearest MSOA centre.
- **Why does the quotient graph keep Q?** Each community's vertex has strength d_c (its self-loop counts twice) and the total weight is still m, so the quotient graph with every vertex on its own has exactly the same Q (backup 8).
- **Why 2011 and not 2021?** Census 2021 was taken during a lockdown, so the ONS advises care with its travel-to-work data.
- **What is P-space?** Stops are joined when one route serves both, so path length minus one is the number of changes (backup 14).
- **Is 10 samples enough?** The spread across samples is tiny compared with the gap to the real network: Louvain gives Q = 0.767 ± 0.002 on the configuration graphs against 0.927 on the real one.

## References (the student must check each one)

These are on slide 16 and in the slide footers. Claude has not checked any of them against the original. They are standard sources, but check every detail (authors, year, title, journal, pages) before Monday:

- Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, P10008. (Louvain)
- Danon, L., Díaz-Guilera, A., Duch, J. and Arenas, A. (2005) 'Comparing community structure identification', *Journal of Statistical Mechanics*, P09008. (NMI for comparing partitions; added 4 December)
- Erdős, P. and Rényi, A. (1959) 'On random graphs I', *Publicationes Mathematicae Debrecen*, 6, pp. 290–297.
- Fortunato, S. and Barthélemy, M. (2007) 'Resolution limit in community detection', *PNAS*, 104(1), pp. 36–41.
- Fosdick, B. K., Larremore, D. B., Nishimura, J. and Ugander, J. (2018) 'Configuring random graph models with fixed degree sequences', *SIAM Review*, 60(2), pp. 315–355. (The swap method and its pitfalls)
- Freeman, L. C. (1977) 'A set of measures of centrality based on betweenness', *Sociometry*, 40(1), pp. 35–41. (Betweenness; added 4 December)
- Molloy, M. and Reed, B. (1995) 'A critical point for random graphs with a given degree sequence', *Random Structures & Algorithms*, 6(2–3), pp. 161–180.
- Newman, M. E. J. and Girvan, M. (2004) 'Finding and evaluating community structure in networks', *Physical Review E*, 69, 026113.
- Traag, V. A., Waltman, L. and van Eck, N. J. (2019) 'From Louvain to Leiden: guaranteeing well-connected communities', *Scientific Reports*, 9, 5233.
- van der Hofstad, R. (2017) *Random Graphs and Complex Networks, Volume 1*. Cambridge University Press. Chapter 7 covers the configuration model and its self-loops and multiple edges.
- von Ferber, C., Holovatch, T., Holovatch, Yu. and Palchykov, V. (2009) 'Public transport networks: empirical analysis and modeling', *European Physical Journal B*, 68, pp. 261–275. (L-space and P-space)
- Watts, D. J. and Strogatz, S. H. (1998) 'Collective dynamics of "small-world" networks', *Nature*, 393, pp. 440–442. (Small worlds)

Data credits (on slides 2, 6, 9 and 16):

- Nottingham City Transport GTFS timetable, downloaded 23 November 2026 (service day Wednesday 25 November).
- Office for National Statistics, 2011 Census: table WU03EW (travel to work by method, MSOA to MSOA) for the commuting zones; table WP703EW (method of travel to work, workplace population) from Nomis, Workplace Zones (December 2011) outlines and population-weighted centroids, and the Classification of Workplace Zones (2011) for the destinations. Open Government Licence v3.0; contains OS data © Crown copyright and database right. Check the exact credit wording on the ONS website.
- House of Commons Library, MSOA Names 1.21, used only for labels (Open Parliament Licence).
- © OpenStreetMap contributors (Open Database Licence): walking paths, and the site names on the destination map.
