# Presentation outline: 9 slides, 10 minutes

**Monday 7 December 2026.** 10 minutes, then 2–3 minutes of questions, with a small group and two lecturers.

- The backbone is the latest supervisor meeting (`../Supervisor meeting notes - presentation.md`) and the student's flight notes of 6 December.
- The question running through the talk: **what does Nottingham's bus network look like once you compare it with random graphs that keep only its size, or only its degrees, and do its communities follow NCT's colour lines?**

**The slides are built.**

- The deck is `Nottingham buses against random graphs - 9 slides.pptx` in this folder, and `deck/previews/` has a picture of every slide.
- Slides 1–9 are the talk. After them come two what's-next slides, first looks at walking links and commuting zones (slide 10) and the quotient graph (slide 11), and the references (slide 12). The student chose on 6 December to keep only these, so the talk stays on what it covers; the other backups described below are switched off in `deck/build_deck.js` (`ALL_BACKUPS`), and their slide numbers below are those of the full version.
- Each talk slide's speaker notes hold the script and its timing.
- Every formula is typeset in LaTeX; the LaTeX source is in `deck/equations.js`, ready to paste into the report.
- All the maths is about the undirected graph. Every step is proved in `revision/Flight notes - answers.md` or cited, and estimates are labelled as estimates.

**Before Monday:**

- Put your name and your supervisor's on slide 1.
- Check every reference. The table at the end says which ones Claude has checked online.

To rebuild the deck, see `deck/README.md`. The answers to the flight notes, one by one, are in `revision/Flight notes - answers.md`.

How it is marked (`2026-27/.../MATH30324 Presentation Grading Grid.doc`), in three columns:

- **Presentation:** structure, pace, the amount on each slide, and references.
- **Mathematical content:** understanding, material beyond the taught course, and initiative beyond what the supervisor suggested.
- **Future direction:** specific, measurable goals and a plan.

The talk runs in four parts:

- **First look (slides 3–5), high level:** the network's shape and distances, which stops matter, and central against busy.
- **The maths (slide 6):** the three random graphs.
- **The two results (slides 7 and 8).**
- **Take-home and plan (slide 9).**

The modelling choices and the deeper maths (merging, direction, Poisson against binomial, ν and stub matching) are backups 10–12, ready for questions. Backups 13–16 give each "what's next" item its first results, which shows the plan is concrete (the "future direction" column).

## What changed on 6 December

These changes come from the student's flight notes:

- **Nine talk slides instead of seven.**
  - The first look is now three slides, high level first: shape and distance, betweenness, and central against busy.
  - Spearman's rank correlation has its own slide.
  - The old backup "from timetable to weighted graph" is merged into slide 2.
- **Every formula is in LaTeX.**
- **Slide 2** says why the graph is undirected. Backup 10 sets out the merging rule and the direction choice side by side, with the numbers.
- **Slide 3** says why the comparison is Poisson and not binomial. Backup 11 has the limit.
- **Slide 4** labels the outer ring road (A6514) and has a five-stop toy example of betweenness.
- **Slide 6** explains each random graph:
  - why G(n, m)'s mean degree is fixed;
  - stub matching, with ν and the Poisson counts of loops and double links;
  - the swap chain, and why it samples uniformly.
- **Slide 7** gives real examples and the formulas behind them.
  - Examples: Clifton Library to Arnold High Street is 35 stops; triangles in Clifton (Lark Hill), at Arnold High Street and at the Queens Drive park and ride.
  - The formulas say why random graphs have short paths and few triangles. They are labelled as estimates.
- **Slide 8** explains how Louvain works, with a short literature strip: Girvan and Newman 2002, Newman and Girvan 2004, Blondel et al. 2008, Traag et al. 2019.
- **Slide 9:** the next steps have no dates.
  - NMI, the commuting zones and the walking layer moved there.
  - The walking layer replaces the tram.
  - Random failures, comparing splits (NMI and the adjusted Rand index) and the quotient graph are all next.
- **Speaker notes** fit the time: about 9.6 minutes at 140 words a minute. "If asked" lines below the script cover likely questions.

## The talk

| # | Slide | Time | One message | On the slide | Key numbers |
| --- | --- | --- | --- | --- | --- |
| 1 | **Nottingham's bus network against random graphs** | 0:25 | Two questions: which features are special against random graphs, and do the communities follow NCT's colour lines? | Network backdrop | 4,966 trips on 95 routes, Wednesday 25 Nov 2026 |
| 2 | **From a bus timetable to a weighted graph** | 1:10 | Stops become vertices and consecutive stops links, weighted by scheduled minutes | Route map in NCT's colours; the four steps from timetable to graph | 1,964 stops (same name within 35 m merged: about the median gap). 2,474 links, 91% served one way only. Whole-minute times: 20% of links showed 0 s; now 0.3% are under 10 s. 16,334 walking links (next) |
| 3 | **Long chains along roads** | 1:10 | 67% of stops have two neighbours: chains along roads, unlike a random graph's Poisson degrees | Native degree chart against Poisson; the Poisson formula; diameter map | Mean degree 2.52. Poisson: a quarter with two, 8% with none. Binomial and Poisson differ by at most 0.0002. Diameter 102 stops; mean shortest path 34.2 stops, 32.3 min |
| 4 | **Two corridors carry the shortest paths** | 1:05 | The outer ring road carries a quarter of all shortest paths, and Trent Bridge a fifth | Betweenness map with the ring road labelled; the formula; a five-stop toy example | Western Blvd 0.26, Trent Bridge 0.19. Toy example: b(C) = 4/6 |
| 5 | **The central stops are not the busy stops** | 0:55 | Betweenness and buses a day rank the stops differently | Scatter; Spearman's formula, which allows for ties | ρ = 0.25 with buses a day; 0.91 with the first look; −0.12 with distance from the centre. Busiest stops: 696–999 buses a day, b = 0.02 or less |
| 6 | **Three ways to make a random Nottingham** (the maths) | 1:30 | G(n, m) keeps the size; the configuration model keeps every degree, by stub matching or by edge swaps | Three panels, each with its formulas | 4,948 stubs; ν = 1.89. Loops ≈ Poisson(ν/2), double links ≈ Poisson(ν²/4). P(simple) = 0.159 (20,000 runs: 0.161). 10 swaps per link, 10 samples |
| 7 | **Longer paths and far more triangles than chance** | 1:00 | Same degrees, different behaviour: the difference is geography | Two native bar charts; formulas for ℓ and C, with the estimates labelled | Mean path 34.2 stops against 7.9–10.8; estimate ln n / ln⟨k⟩ ≈ 8.2. Clustering 0.028 against 0.0004–0.001 (30–80 ×). 54 triangles against about 2.7 and 1.1 expected |
| 8 | **Real communities, but not NCT's colour lines** | 1:30 | The 34 communities are real (Q 0.92); NCT's colour lines split the network less well than plain distance | Maps; the Q formula; how Louvain works; the literature strip; a Method / Score table of Q, each split into 16 parts | 95.6% of links inside against 3.6% by chance. Random graphs reach 0.72–0.78. With 16 parts: Louvain 0.90, k-means 0.86, colour lines 0.77 |
| 9 | **What it shows, and what comes next** | 0:45 | Three take-home points, what it means for an operator, then six next steps | Text | Next: the walking layer, waiting and transfer times, communities further, comparing splits, random failures, proofs |

The timings add up to 9:30, which leaves 30 seconds in hand. The spoken notes are 1,347 words, about 9.6 minutes at 140 words a minute; the "If asked" lines are not counted.

## Backups: when to use each

| # | Slide | Go to it when asked… |
| --- | --- | --- |
| 10 | Two modelling choices: merging stops, and direction | "Why merge stops?" "Why 35 m?" "Why undirected, when 91% of links are one way?" |
| 11 | Why Poisson, not binomial? | "Why Poisson?" "Isn't the degree binomial?" |
| 12 | Stub matching: theory against 20,000 runs | "What is ν?" "Where do the loop counts come from?" |
| 13 | What's next: walking links and commuting zones | "Have you included walking?" "What about commuting?" |
| 14 | What's next: the quotient graph | "What about the quotient graph?" |
| 15 | What's next: comparing splits | "How do the official areas compare?" "How similar are the colour lines and the communities?" (NMI, ARI) |
| 16 | What's next: random failures | "How robust is the network?" "What if a stop closes?" |
| 17 | Do the communities follow where people work? | "What about destinations or workplaces?" |
| 18 | Which links matter? (edge betweenness) | "Which links matter most?" |
| 19 | P-space is a small world | "What about route to route?" or "one space, two spaces" |
| 20 | References | — |

## What to say, slide by slide (short version)

The full script is in each slide's speaker notes.

1. "Every weekday NCT runs about 5,000 bus trips. I turn the timetable into a graph and ask two questions. Which of its features are special, compared with random graphs? And do its communities follow NCT's colour lines?"
2. "A vertex is a stop: points with the same name within 35 metres, about the median gap between such points, are one stop. A link joins consecutive stops on a trip, weighted by its scheduled minutes, so shortest paths follow travel time. The walking links are built and come next."
3. "67% of stops have exactly two neighbours: chains along roads. A random graph of the same size has binomial degrees, which are Poisson in the limit. The longest shortest path is 102 stops."
4. "Betweenness is the share of shortest paths through a stop. A quarter pass through the outer ring road, and a fifth over Trent Bridge."
5. "Rank the stops by betweenness and by buses a day: Spearman's ρ is 0.25. Central is not busy, because with no waiting time a quiet link is as fast as a busy one."
6. "G(n, m) keeps the size; the configuration model keeps every degree. Stub matching makes loops and double links in Poisson numbers, so 16% of its graphs are simple. Edge swaps are a symmetric chain that can reach every simple graph, so they sample uniformly."
7. "Paths up to 4.3 times longer and 30 to 80 times more clustering than random graphs: the difference is geography."
8. "Modularity Q: links inside minus links expected by chance. Louvain's 34 communities score 0.92, above any random graph. NCT's colour lines score 0.77, below plain distance."
9. The take-home points:
   1. Chains along roads, unlike random graphs.
   2. Two corridors carry the shortest paths, and they are not the busy stops.
   3. Real, geographic communities that the colour lines do not follow.

   Then what it means for an operator, and the next steps.

## Likely questions

The full bank is section 6 of `revision/Revision pack.md`, built around three kinds of question: "why is the graph like this?", "why did you look at that?" and "have you looked at…?". The most likely ones:

- **Why undirected, when 91% of links are one way?** Backup 10. For half of the one-way links the buses back run between the same-name stops across the road, so the questions about which stops are joined don't need direction.
- **Why merge stops with the same name within 35 m?** Backup 10. 35 m is about the median distance from a pole to the nearest pole with the same name (36.7 m): facing stops merge, staggered ones don't.
- **Why is the ring road so central when it is not busy?** Slide 5: there are no waiting times yet.
- **Why Poisson and not binomial?** Slide 3 and backup 11.
- **Why two versions of the configuration model?** Slide 6: stub matching has exact theory but makes loops; swaps always give simple graphs.
- **Have you included walking?** It is built (16,334 links), with first results on backup 13, and it is next.
- **Have you looked at the tram?** Not yet. Walking comes first because it touches every stop; the NET tram could be a further layer.
- **Have you looked at robustness?** Backup 16.
- **Does Louvain depend on direction?** A directed check finds 31 communities, agreeing with these 34 at NMI 0.84 (backup 10).
- **What does this mean for NCT?** Slide 9. High-betweenness stops with few buses, and the 108 links between communities, are where a closure hurts most.

## References: checked online on 6 December

Claude checked each reference's details against the publisher's or an index's record by web search: authors, year, title, journal, volume and pages. That confirms each reference exists and is cited correctly. It is not a reading of each paper. **NTU's rules still need you to check every reference yourself.**

| Reference | Used for | Details match a publisher or index record? | Note |
| --- | --- | --- | --- |
| Blondel et al. (2008), *J. Stat. Mech.* P10008 | Louvain | Yes | |
| Callaway et al. (2000), *Phys. Rev. Lett.* 85(25), 5468–5471 | Random failures: half the network at 28% | Yes | Backup 16 |
| Cohen et al. (2000), *Phys. Rev. Lett.* 85(21), 4626–4628 | Random failures, f_c | Yes | Backup 16 |
| Danon et al. (2005), *J. Stat. Mech.* P09008 | NMI | Yes | arXiv orders the authors Danon, Duch, Díaz-Guilera, Arenas; journal-style citations (and the deck) use Danon, Díaz-Guilera, Duch, Arenas. Check the published PDF |
| Erdős and Rényi (1959), *Publ. Math. Debrecen* 6, 290–297 | Random graphs | Yes | Issue 3–4 |
| Fortunato and Barthélemy (2007), *PNAS* 104(1), 36–41 | Resolution limit | Yes | Online December 2006 |
| Fosdick et al. (2018), *SIAM Review* 60(2), 315–355 | Configuration models and swaps | Yes | |
| Freeman (1977), *Sociometry* 40(1), 35–41 | Betweenness | Yes | |
| Girvan and Newman (2002), *PNAS* 99(12), 7821–7826 | Communities by cutting high-betweenness links | Yes | Slide 8 |
| Hubert and Arabie (1985), *J. Classification* 2(1), 193–218 | Adjusted Rand index | Yes | Backup 15 |
| Leicht and Newman (2008), *Phys. Rev. Lett.* 100, 118703 | Directed modularity, for the direction check | Yes | Backup 10 |
| Molloy and Reed (1995), *Random Structures & Algorithms* 6(2–3), 161–180 | Giant component (ν > 1) | Yes | |
| Newman and Girvan (2004), *Phys. Rev. E* 69, 026113 | Modularity | Yes | |
| Traag et al. (2019), *Scientific Reports* 9, 5233 | Leiden | Yes | |
| van der Hofstad (2017), *Random Graphs and Complex Networks*, Vol. 1, CUP | Configuration model, loop counts (ch. 7) | Yes | The hardback came out on 22 December 2016; the copyright year is 2017 and the online edition January 2017. 2017 is fine; some lists give 2016 |
| von Ferber et al. (2009), *Eur. Phys. J. B* 68, 261–275 | L-space and P-space | Yes | Issue 2 |
| Watts and Strogatz (1998), *Nature* 393, 440–442 | Small worlds, clustering | Yes | |

The answers sheet also cites Brandes (2001) and Norris (1997), which are not on the slides. Norris's theorem number is only partly checked; see the table in `revision/Flight notes - answers.md`.

The full list, as on slide 20:

- Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, P10008.
- Callaway, D. S., Newman, M. E. J., Strogatz, S. H. and Watts, D. J. (2000) 'Network robustness and fragility: percolation on random graphs', *Physical Review Letters*, 85(25), pp. 5468–5471.
- Cohen, R., Erez, K., ben-Avraham, D. and Havlin, S. (2000) 'Resilience of the Internet to random breakdowns', *Physical Review Letters*, 85(21), pp. 4626–4628.
- Danon, L., Díaz-Guilera, A., Duch, J. and Arenas, A. (2005) 'Comparing community structure identification', *Journal of Statistical Mechanics*, P09008.
- Erdős, P. and Rényi, A. (1959) 'On random graphs I', *Publicationes Mathematicae Debrecen*, 6, pp. 290–297.
- Fortunato, S. and Barthélemy, M. (2007) 'Resolution limit in community detection', *PNAS*, 104(1), pp. 36–41.
- Fosdick, B. K., Larremore, D. B., Nishimura, J. and Ugander, J. (2018) 'Configuring random graph models with fixed degree sequences', *SIAM Review*, 60(2), pp. 315–355.
- Freeman, L. C. (1977) 'A set of measures of centrality based on betweenness', *Sociometry*, 40(1), pp. 35–41.
- Girvan, M. and Newman, M. E. J. (2002) 'Community structure in social and biological networks', *PNAS*, 99(12), pp. 7821–7826.
- Hubert, L. and Arabie, P. (1985) 'Comparing partitions', *Journal of Classification*, 2(1), pp. 193–218.
- Leicht, E. A. and Newman, M. E. J. (2008) 'Community structure in directed networks', *Physical Review Letters*, 100, 118703.
- Molloy, M. and Reed, B. (1995) 'A critical point for random graphs with a given degree sequence', *Random Structures & Algorithms*, 6(2–3), pp. 161–180.
- Newman, M. E. J. and Girvan, M. (2004) 'Finding and evaluating community structure in networks', *Physical Review E*, 69, 026113.
- Traag, V. A., Waltman, L. and van Eck, N. J. (2019) 'From Louvain to Leiden: guaranteeing well-connected communities', *Scientific Reports*, 9, 5233.
- van der Hofstad, R. (2017) *Random Graphs and Complex Networks, Volume 1*. Cambridge University Press. Chapter 7 covers the configuration model and its self-loops and multiple edges.
- von Ferber, C., Holovatch, T., Holovatch, Yu. and Palchykov, V. (2009) 'Public transport networks: empirical analysis and modeling', *European Physical Journal B*, 68, pp. 261–275.
- Watts, D. J. and Strogatz, S. H. (1998) 'Collective dynamics of "small-world" networks', *Nature*, 393, pp. 440–442.

Data credits (on slides 2, 13, 17 and 20):

- **NCT timetable:** the Nottingham City Transport GTFS timetable, downloaded 23 November 2026 (service day Wednesday 25 November).
- **Office for National Statistics, 2011 Census:**
  - Table WU03EW (travel to work by method, MSOA to MSOA), for the commuting zones.
  - For the destinations:
    - table WP703EW (method of travel to work, workplace population), from Nomis;
    - the Workplace Zones (December 2011) outlines and population-weighted centroids;
    - the Classification of Workplace Zones (2011).
  - Licence: Open Government Licence v3.0; contains OS data © Crown copyright and database right.
  - Check the exact wording of the credit on the ONS website.
- **House of Commons Library, MSOA Names 1.21:** used only for labels (Open Parliament Licence).
- **© OpenStreetMap contributors (Open Database Licence):** the walking paths, and the site names on the destination map.
