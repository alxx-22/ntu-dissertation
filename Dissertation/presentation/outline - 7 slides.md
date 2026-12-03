# Presentation outline: 7 slides, 10 minutes

**Monday 7 December 2026.** 10 minutes, then 2–3 minutes of questions, with a small group and two lecturers. The backbone is the latest supervisor meeting (`../Supervisor meeting notes - presentation.md`). The question running through the talk: **what does Nottingham's bus network look like once you compare it with random graphs that keep only its size, or only its degrees?**

How it is marked (`2026-27/.../MATH30324 Presentation Grading Grid.doc`), in three columns:

- **Presentation:** structure, pace, the amount on each slide, and references.
- **Mathematical content:** understanding, material beyond the taught course, and initiative beyond what the supervisor suggested.
- **Future direction:** specific, measurable goals and a plan.

Slide 3 carries the maths. Slides 4–6 show the initiative: checking theory against simulation, a baseline for what geography alone gives, and fixing the rounded timetable times. Slide 7 is the plan.

**Updated 3 December, after the runs:** every slide now has its numbers and a working figure. The figures are in `outputs/null_models/`, `outputs/communities/` and `outputs/presentation_figures/`; each folder's `summary.md` has the full tables. Only the quotient graph waits for an answer. The slides themselves wait for the format.

| # | Slide | Time | One message | Figure | Key numbers | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Nottingham's buses as a network** (title and question) | 0:45 | A city's bus timetable is a graph, and random graphs tell us which of its features are special | Network map coloured by NCT route colour (`outputs/talk_figures/cover_network.png` or `outputs/first_look/fig2_network_route_colours.png`) | NCT open timetable for Wed 25 Nov 2026: 4,966 trips on 95 routes | Ready |
| 2 | **From timetable to weighted graph** | 1:30 | Stops become vertices and consecutive stops become edges. Bus edges are weighted by scheduled minutes, and walking edges join stops up to 10 minutes apart on foot | `outputs/presentation_figures/fig_weighted_graph.png` (city centre: bus links in route colours, walking links grey) | 1,496 stops, 1,911 links (2,670 one-way); 10,088 walking links within 800 m. The timetable rounds to whole minutes, so 26% of links showed 0 s; spreading each trip's minutes along the road fixes this (0.3% under 10 s, median 21 km/h). Mean journey between two stops: 39 min by bus, 34 min with walking | Ready |
| 3 | **Random graphs to compare with** (the maths slide) | 1:45 | ER G(n, m) keeps only size. The configuration model keeps every stop's degree, and there are two ways to build it | `outputs/presentation_figures/fig_random_graphs.png` (the three models). Backup: `outputs/null_models/fig_stub_matching.png`, `fig_swap_convergence.png` | G(n, m): n = 1,496, m = 1,911. Stub matching: ν = Σk(k−1)/Σk = 1.95, so theory expects 0.97 self-loops and 0.95 double edges and P(simple) = 0.146; 20,000 simulations give 0.97, 0.95 and 0.148. Edge swaps: original links vanish as e^(−2t); 10m swaps per sample | Ready |
| 4 | **Real against random: paths and robustness** | 2:00 | Nottingham's network is long, chain-like and clustered. Its fragility comes from geography, not from its degrees | `outputs/null_models/fig_battery.png` (8 measures, real line against 10 + 10 + 10 dots) or `fig_robustness.png` | Real against ER and configuration: mean path 33.5 against 7.5 and 9.9 stops (29.9 against 6.4 and 8.6 min); diameter 102 against 18 and 22; clustering 0.107 against 0.001; busiest link carries 23% of shortest paths against 3% and 5%; algebraic connectivity 0.0008 against 0.06 and 0.045; random failures to halve the network 11% against 31% and 29% (theory 29%) | Ready |
| 5 | **Communities: Louvain against Leiden, and the real network against random** | 1:45 | The network splits into strong, compact communities. Both methods agree, walking links merge neighbouring communities, and random graphs score much lower | `outputs/communities/fig_louvain_vs_leiden.png`; for walking, `fig_walking_communities.png` | Louvain Q 0.927 (34 communities), Leiden 0.929 (37), against 0.77 (configuration) and 0.71 (ER). Louvain and Leiden agree at NMI 0.89 on the real network but only 0.53–0.59 on random graphs. With 10-minute walks: 22 communities, NMI 0.79 with bus-only. Directed: Q 0.916, NMI 0.85 | Ready |
| 6 | **Do the communities follow the city's regions, and how people commute?** | 1:30 | Communities match administrative areas and the census commuting communities only partly, and an equally fine purely geographic split already scores a high Q | Three small maps side by side: bus communities; regions (districts or MSOAs); commuting communities from the 2011 census. The quotient graph (communities as vertices) can replace one of them once its weighting is agreed | Districts: 96.8% of links inside but 33.1% expected by chance, so Q = 0.637 (most possible 0.669). MSOAs Q 0.758. 34 k-means regions Q 0.872. NMI with communities: districts 0.49, MSOAs and k-means 0.75. Bus commuting (2011): 5 weak communities (Q 0.11), NMI 0.52 with 5 bus communities against 0.41 for 5 k-means regions | Ready (`outputs/communities/fig_regions.png`, `fig_commuting.png`). The quotient graph waits on the weighting |
| 7 | **What it shows and what comes next** | 0:45 | Three take-home points, then a dated plan | None (text slide) | Next: the NET tram as a second layer; time of day; the quotient graph and hierarchy; demand (census and live bus data); writing up the proofs (Poisson loop counts, why swap-chain samples are uniform, modularity and the resolution limit). Timeline to April | Ready once slides 4–6 have numbers |

The timings add up to 10:00. Keep one backup slide after slide 7 with the edge-betweenness map (`outputs/network_metrics/fig_edge_betweenness.png`: a quarter of all shortest paths use the Victoria Centre–Trent Bridge corridor). It answers "which links matter?" if asked.

## What to say, slide by slide (draft)

1. "Every weekday NCT runs about 5,000 bus trips. Turn the timetable into a graph and you can ask which features are special. To know what is special, you need something to compare with: random graphs."
2. "A vertex is a stop. The two sides of a road count as one stop: points with the same name within 200 m are merged. An edge joins consecutive stops on a trip, and its weight is the scheduled time. The timetable gives whole minutes, so I spread each trip's minutes along the road distance. Walking edges join stops up to 10 minutes apart on foot, measured along OpenStreetMap paths."
3. "G(n, m) picks one of all graphs with n vertices and m edges, each equally likely. The configuration model keeps every vertex's degree. Stub matching cuts every edge in half and rejoins the half-edges at random, which can make self-loops and double edges. Their numbers are approximately Poisson with means ν/2 and ν²/4. Here that predicts no loops at all in 14.6% of matchings, and 20,000 simulations give 14.8%. The Markov-chain method swaps the ends of two edges, rejecting any swap that makes a loop. It is a symmetric chain, so its long-run distribution is uniform over the simple graphs with these degrees."
4. "On every measure the real network is far from both random models. Paths are 3.4 to 4.5 times longer, clustering is about 100 times higher, and one link carries 23% of all shortest paths. Half the network is cut off after 11% of stops fail at random, against 29% for the rewired copies, and theory predicts the rewired value exactly. The degrees are the same, so the difference is geography."
5. "Modularity Q is the share of links inside groups minus the share expected by chance. Louvain and Leiden find almost the same 34–37 communities (NMI 0.89). On random graphs they disagree (NMI about 0.55), because there is no real structure to find. Random graphs reach only 0.71–0.77."
6. "Do the communities match the map? The districts keep 97% of links inside, yet Q is only 0.64, because Nottingham city is half the network and chance alone puts a third of links inside. A purely geographic split into 34 compact regions already gives Q = 0.87, so most of the modularity is space itself. Commuting by bus is so centre-bound that its communities are weak (Q = 0.11), but they line up with the bus network's communities better than with plain geography."
7. Take-home: (1) the network is spatial and chain-like, not random; (2) its community structure is real but largely geographic; (3) what is left for the dissertation, with a timeline.

## Likely questions, with short answers

- **Why G(n, m) rather than G(n, p)?** It matches the number of links exactly, so differences come from how the links are placed, not how many there are. For large n the two behave almost the same.
- **Why compare with the configuration model at all?** It keeps the degrees, so anything that still differs (path length, clustering, robustness) comes from where the links go, which here means geography.
- **Why not use time weights for modularity?** Modularity reads a weight as the strength of a tie, so minutes would make slow links count as strong ones. Communities are found unweighted, with buses a day as a check.
- **Why is Q so high, even for random graphs?** Sparse graphs with mean degree 2.6 always have high modularity. That is why the null models matter.
- **Is 10 samples enough?** The spread across samples is tiny compared with the gap to the real network (for example Q = 0.782 ± 0.003 against 0.929).

## References to put on the slides (the student must check each one)

None of these has been verified in this session. They are standard sources, but check every detail (authors, year, title, pages) before using them:

- Erdős, P. and Rényi, A. (1959) 'On random graphs I', *Publicationes Mathematicae Debrecen*, 6, pp. 290–297.
- Molloy, M. and Reed, B. (1995) 'A critical point for random graphs with a given degree sequence', *Random Structures & Algorithms*, 6(2–3), pp. 161–180.
- van der Hofstad, R. (2017) *Random Graphs and Complex Networks, Volume 1*. Cambridge University Press. Chapter 7 covers the configuration model and its self-loops and multiple edges.
- Newman, M. E. J. and Girvan, M. (2004) 'Finding and evaluating community structure in networks', *Physical Review E*, 69, 026113.
- Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, P10008. (Louvain)
- Traag, V. A., Waltman, L. and van Eck, N. J. (2019) 'From Louvain to Leiden: guaranteeing well-connected communities', *Scientific Reports*, 9, 5233.
- Fosdick, B. K., Larremore, D. B., Nishimura, J. and Ugander, J. (2018) 'Configuring random graph models with fixed degree sequences', *SIAM Review*, 60(2), pp. 315–355. (The swap method and its pitfalls)
- Office for National Statistics, 2011 Census table WU03EW (travel to work by method, MSOA to MSOA).
