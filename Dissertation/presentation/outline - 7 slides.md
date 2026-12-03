# Presentation outline: 7 slides, 10 minutes

**Monday 7 December 2026.** 10 minutes, then 2–3 minutes of questions, with a small group and two lecturers. The backbone is the latest supervisor meeting (`../Supervisor meeting notes - presentation.md`). The question running through the talk: **what does Nottingham's bus network look like once you compare it with random graphs that keep only its size, or only its degrees?**

How it is marked (`2026-27/.../MATH30324 Presentation Grading Grid.doc`), in three columns:

- **Presentation:** structure, pace, the amount on each slide, and references.
- **Mathematical content:** understanding, material beyond the taught course, and initiative beyond what the supervisor suggested.
- **Future direction:** specific, measurable goals and a plan.

Slide 3 carries the maths. Slides 4–6 show the initiative: checking theory against simulation, a baseline for what geography alone gives, and fixing the rounded timetable times. Slide 7 is the plan.

Ready means the numbers and figure exist now. Needs analysis means the numbers come from this week's runs (`outputs/null_models/`, `outputs/communities/`).

| # | Slide | Time | One message | Figure | Key numbers | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Nottingham's buses as a network** (title and question) | 0:45 | A city's bus timetable is a graph, and random graphs tell us which of its features are special | Network map coloured by NCT route colour (`outputs/talk_figures/cover_network.png` or `outputs/first_look/fig2_network_route_colours.png`) | NCT open timetable for Wed 25 Nov 2026: 4,966 trips on 95 routes | Ready |
| 2 | **From timetable to weighted graph** | 1:30 | Stops become vertices and consecutive stops become edges. Bus edges are weighted by scheduled minutes, and walking edges join stops up to 10 minutes apart on foot | A close-up of the city centre: bus links in colour, walking links grey (new, small) | 1,496 stops, 1,911 links (2,670 one-way); 10,088 walking links within 800 m. Bus times: the timetable rounds to whole minutes, so 26% of links showed 0 s until they were spread along the road | Needs the close-up figure and the corrected times |
| 3 | **Random graphs to compare with** (the maths slide) | 1:45 | ER G(n, m) keeps only size. The configuration model keeps every stop's degree, and there are two ways to build it | Three small panels: (a) G(n, m); (b) stub matching, showing a self-loop and a double edge; (c) one edge swap a–b, c–d → a–d, c–b | G(n, m): n = 1,496, m = 1,911. Stub matching: ν = Σk(k−1)/Σk = 1.95, so expect ν/2 = 0.97 self-loops and ν²/4 = 0.95 double edges, and P(simple) ≈ e^(−ν/2−ν²/4) ≈ 0.15, checked against simulation. Edge swaps: 10m swaps, then 10 samples | Theory ready; simulation check and schematic needed |
| 4 | **Real against random: paths and robustness** | 2:00 | Nottingham's network is long, chain-like and clustered. Its fragility comes from geography, not from its degrees | A table or dot plot: real, ER (10) and configuration (10) for each measure | Mean shortest path in stops (33.5 against 7.5 and 9.9) and in minutes; diameter; clustering (0.107 against about 0.001); components; the share of shortest paths on the busiest link; the 50% breakdown point for random failure (0.11 against 0.29 for the rewired network) | Needs analysis (the full battery on 10 + 10 samples) |
| 5 | **Communities: Louvain against Leiden, and the real network against random** | 1:45 | The network splits into strong, compact communities. Both methods agree, walking links merge neighbouring communities, and random graphs score much lower | A map of the Louvain communities, with a small table: Q for Louvain and Leiden; with and without walking; directed; real against ER and configuration | Q real 0.93 (Leiden, unweighted) against 0.78 for rewired copies; the Louvain–Leiden NMI; Q with walking; directed Q | Needs analysis |
| 6 | **Do the communities follow the city's regions, and how people commute?** | 1:30 | Communities match administrative areas and the census commuting communities only partly, and an equally fine purely geographic split already scores a high Q | Three small maps side by side: bus communities; regions (districts or MSOAs); commuting communities from the 2011 census. The quotient graph (communities as vertices) can replace one of them once its weighting is agreed | Q of each region partition; NMI and ARI against the bus communities; Q of k-means regions with the same number of parts; commuting communities against bus communities | Needs analysis. The regions and the quotient graph wait on the student's answers |
| 7 | **What it shows and what comes next** | 0:45 | Three take-home points, then a dated plan | None (text slide) | Next: the NET tram as a second layer; time of day; the quotient graph and hierarchy; demand (census and live bus data); writing up the proofs (Poisson loop counts, why swap-chain samples are uniform, modularity and the resolution limit). Timeline to April | Ready once slides 4–6 have numbers |

The timings add up to 10:00. Keep one backup slide after slide 7 with the edge-betweenness map (`outputs/network_metrics/fig_edge_betweenness.png`: a quarter of all shortest paths use the Victoria Centre–Trent Bridge corridor). It answers "which links matter?" if asked.

## What to say, slide by slide (draft)

1. "Every weekday NCT runs about 5,000 bus trips. Turn the timetable into a graph and you can ask which features are special. To know what is special, you need something to compare with: random graphs."
2. "A vertex is a stop. The two sides of a road count as one stop: points with the same name within 200 m are merged. An edge joins consecutive stops on a trip, and its weight is the scheduled time. The timetable gives whole minutes, so I spread each trip's minutes along the road distance. Walking edges join stops up to 10 minutes apart on foot, measured along OpenStreetMap paths."
3. "G(n, m) picks one of all graphs with n vertices and m edges, each equally likely. The configuration model keeps every vertex's degree. Stub matching cuts every edge in half and rejoins the half-edges at random, which can make self-loops and double edges. Their numbers are approximately Poisson with means ν/2 and ν²/4. Here that predicts no loops at all in 15% of matchings, and simulation agrees [number]. The Markov-chain method swaps the ends of two edges, rejecting any swap that makes a loop. It is a symmetric chain, so its long-run distribution is uniform over the simple graphs with these degrees."
4. "On every measure the real network is far from both random models. Paths are 3–4 times longer and clustering is 100 times higher. Half the network is cut off after 11% of stops fail at random, against 29% for the rewired copies. The degrees are the same, so the difference is geography."
5. "Modularity Q compares the links inside groups with what the configuration model expects. Louvain and Leiden find almost the same communities. Random graphs reach only 0.78, so the real structure is not chance."
6. "Do the communities match the map? [Q and NMI for districts and MSOAs.] A purely geographic split into the same number of compact regions already gives Q = [x], so much of the modularity is space itself. The commuting communities from the census are [similar or different]."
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
