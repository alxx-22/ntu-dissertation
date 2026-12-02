<!-- Text version of `Nottingham transport networks - research guide.docx` (exported from the Claude Doc at https://claude.ai/artifact/S1HACj9mywj7YHVv299ddS on 30 November 2026; that link only opens in the Claude account that made it). Generated on 2 December 2026 so it can be read, searched and edited in the repo. The Word and PDF files next to it are the formatted originals. -->

# Nottingham transport networks: dissertation research guide

Nov 24, 2026 · @Alex

## At a glance

Your NCT data is a full timetable and works as the backbone. On test, the best second layer is the NET tram, with deprivation as a cheap equity layer and live bus positions for the traffic question.

1. **Build around maths, not description.** The dissertation's mathematical content is worth 60% of the whole module. Aim for about three chapters of derived and tested maths, with four or five proofs (sections 1 and 5).
1. **The data is richer than the first look used.** Besides stops, it has 161,347 timed stop events on a weekday, vehicle blocks and road shapes. Morning-peak trips are scheduled a median 22% longer than evening ones, so the timetable already shows where traffic slows buses (section 2).
1. **Second layer: the NET tram.** Of four layers tested, only the tram changes a headline result: it makes the network 16–36% more robust to random failures. Add IMD 2025 deprivation for the equality outcome, MLO6 (section 3).
1. **Traffic needs live bus positions.** DfT counts match the timetable's bus numbers (ρ = 0.75) but not its slow-downs, so get a free BODS key and start recording in January.
1. **Build on five hypotheses.** H1 (why the network is more fragile than theory), H2 (the Trent as a minimum cut), H3 (waiting time and centrality), H4 (timetable coordination as optimisation) and H5 (traffic) (section 4).
1. **Read the 14 starred references first** (section 7), and confirm every reference yourself before citing it. The school's AI guidance requires that, and an AI usage form with each submission.
## 1. What the module asks for

The dissertation carries 70% of this 40-credit module, and 60 of those 70 marks are for mathematical content. So the project has to be built around maths you derive, prove and test on the data, not around describing the data.

| Element | Weight | Deadline | Audience | Marked on |
|---|---|---|---|---|
| Oral presentation | 10% | Week 20, 7–11 Dec 2026 | Two staff (one is your supervisor) and a few students | Slides, oral communication, level of maths, plans for future work |
| Poster | 10% | 14:30 Fri 5 Mar 2027; showcase Wed 10 Mar | Non-specialists, including visiting employers | Aims, hypotheses, methods, results so far, future work; A1 portrait |
| Dissertation | 70% (60% content, 10% presentation) | 14:30 Wed 14 Apr 2027 | Two staff, one is your supervisor | The grade descriptors below |
| Portfolio | 10% | 14:30 Tue 20 Apr 2027 | Module staff | Reflective essay on your skills and graduate employment |

You must pass all four. You may also submit a draft chapter for feedback during the year, ideally in January.

**Shape of the dissertation.** A one-page abstract, an introduction, about three chapters of mathematical work, a 3–6 page conclusion, references and appendices. A good report is typically 40–50 pages excluding appendices, written in the LaTeX template. That is shorter than the 60-page split you described, and it has no stand-alone literature review. Unless your supervisor asked for that split, weave the literature into each chapter: the grid rewards work grounded in its wider context, not a separate survey.

**What a First looks like (content, 60%).** The grade descriptors ask for:

- depth and breadth that "significantly extends or adds to the material taught on the degree"
- "considerable evidence of originality and independence", shown through examples, proofs, software and insight
- work "well grounded in the broader context within mathematics and its applications"
- "an exceptional range of references at an appropriate level"
- technical terms and methods explained, illustrated by examples and used correctly.

Presentation (10%) rewards clear structure, correct notation, numbered and cross-referenced equations and figures, informative captions, and consistent Harvard or numeric referencing.

**What this means for the project.**

1. Network science isn't taught on your degree, so random graphs, percolation, spectral graph theory and network flows all count as extending the taught material.
1. Originality has to be visible. Section 4 proposes hypotheses that go beyond repeating published methods, such as explaining why Nottingham is more fragile than theory predicts.
1. Include proofs and derivations, not just results. Section 5 marks the ones that fit naturally.
1. Learning outcome MLO6 asks you to synthesise "information from across the course" and to consider "ethics, data security, sustainability, and equality, diversity and inclusion". Tie each chapter to a taught module, and use the accessibility and deprivation layer in section 3.
1. Your Python code counts as software development only if you can explain every line of it.

**Rules that affect how you work.**

- **Ethics:** submit the Student Project Ethical Approval Checklist. Open data with no participants is low risk, but declare any live data you record, such as bus positions.
- **Academic integrity:** pass the plagiarism assessment (80% or more) before the Dropboxes open, and run the TurnItIn test a week or two before 14 April.
- **Generative AI:** the School of Science and Technology requires an AI usage acknowledgement form with every submission, saying which tools you used, for what, and with which prompts. The guidance warns that AI tools fabricate references, so check every reference in this guide on Library OneSearch before citing it. It also says not to upload NTU documents to AI tools other than Copilot and Adobe's; ask Dr Crofts, the module leader, how that applies to the module files you've shared here.

Sources: [Final-year Project Information 2026-27](https://now.ntu.ac.uk/d2l/le/content/1176324/viewContent/14971252/View), [Module Document](https://now.ntu.ac.uk/d2l/le/content/1176324/viewContent/14971245/View), [Dissertation Grading Grid](https://now.ntu.ac.uk/d2l/le/content/1176324/viewContent/14971284/View), [Generative AI at SST](https://now.ntu.ac.uk/d2l/le/content/1176324/viewContent/14971269/View), [Ethics slides](https://now.ntu.ac.uk/d2l/le/content/1176324/viewContent/14971250/View) (all NTU login).

## 2. Is the NCT dataset suitable?

Yes, as the backbone. It is a complete timetable, not a list of stops: every trip's time at every stop, which days it runs, which bus runs it and the road it follows. Its limits are that it is one operator group's scheduled service, with no passenger numbers or actual running times, so a strong dissertation adds at least one independent layer from section 3.

| File | Rows | What it gives you |
|---|---|---|
| stop_times | 364,465 (161,347 on a weekday) | Arrival and departure at every stop on every trip |
| trips | 11,131 | Every journey in the timetable period, with direction, vehicle block and road shape |
| calendar | 11,131 | Which days each trip runs |
| shapes | 217,410 points | Each route's path along the roads, with distance travelled |
| stops | 2,425 | Stop points with coordinates and a wheelchair-boarding flag |
| routes | 101 | Route numbers and NCT's colours |
| agency | 3 | Nottingham City Transport, Nottinghamshire County Council, Centrebus |

**Your question: stops only, or the timetable too?** The timetable too, and the first look already used part of it: buses per day on each link and through each stop, buses per hour in the 07:00–10:00 peak, and the scheduled minutes between stops for travel-time betweenness and closeness. It did not yet use time of day, headways and waiting, vehicle blocks, road shapes, direction (links were treated as two-way), or days other than Wednesday 25 November. The structure and robustness results treated the network as unweighted.

**Four things the timetable shows that the first look didn't use.** I ran these quick checks with a new script, `code/data_audit.py`, on the weekday timetable.

| Check | Result | Why it matters |
|---|---|---|
| Frequency | 27% of the 2,553 directed links running between 10:00 and 15:00 have 6 or more buses an hour ("turn up and go"). The busiest, Forest Recreation Ground to Forest Road, has 36 an hour from 14 routes. | Frequency-weighted networks, and which links matter to passengers |
| Waiting | On busy links shared by 2 or more routes, a passenger arriving at random waits a median 14% longer than if the same buses were evenly spaced. Turpin Avenue to Newton Road has 12 buses an hour but an average wait of 4.1 minutes instead of 2.5. | The inspection paradox, and coordinating timetables as an optimisation problem |
| Planned congestion | Across 84 route patterns, morning-peak trips (07:30–09:00) are scheduled a median 22% longer than evening trips (19:00–23:00). Routes 70 and 71 take about 43 minutes instead of 27. | The timetable already shows where traffic slows buses, before any traffic data |
| Vehicles | 260 vehicle blocks run on a weekday, while at most 222 trips run at once (15:35). 154 blocks switch routes during the day. | Fleet size as an optimisation problem, checked against the operator's real schedule |

**Limits to state in the dissertation.**

- **One operator group.** The feed covers NCT and some county-council routes, but not other operators such as trentbarton, the NET tram or trains. Corridors served jointly look thinner than they are.
- **Scheduled, not actual.** No delays, cancellations or bunching on the day, and peak running time includes boarding time as well as traffic.
- **Interpolated stop times.** Every `timepoint` flag is 0, and most times carry seconds (08:05:16), which suggests interpolation between whole-minute timing points. Measure link-level running times between whole-minute stops only.
- **No passengers.** Frequency measures supply, not demand.
- **One snapshot.** Timetables change, so keep the downloaded feed (already archived in `data/raw`) and date every result.

**Verdict.** Suitable for all three research questions, and stronger than the first look suggested, because time of day, waiting and vehicles are all in the data. The main gap is anything independent of the operator's own plan: demand, real traffic or other modes.

## 3. Layering more data

The tests at the end of this section pick the NET tram as the best second layer: it is the only candidate that changes a main result. For your traffic idea, DfT counts confirm the timetable's bus numbers but can't locate congestion, so that part needs live bus positions.

| Layer | Source and access | What it adds | Maths it unlocks | Effort |
|---|---|---|---|---|
| Walking transfers | Stop coordinates you already have; footpaths from OpenStreetMap via OSMnx (open) | Links between stops a few minutes' walk apart, which may make the city centre more central | Transfer edges weighted by walking time; how results change with the walking threshold | Low |
| NET tram | Tram timetable through BODS or the Traveline National Dataset (both need a free account); or build it by hand from NaPTAN stops and NET's published frequencies (two lines, about 50 stops) | A second mode, and a second river crossing on the Clifton line | Multilayer networks, interlayer transfers, robustness of coupled layers | Low to medium |
| Other bus operators | [Bus Open Data Service](https://www.gov.uk/guidance/find-and-use-bus-open-data) timetables (TransXChange; free account and API key) | The full Nottingham bus network, not just NCT's part | The same tools; how much the conclusions depend on one operator | Medium |
| Road traffic counts | DfT road traffic statistics (open, OGL): 199 count points in Nottingham, with annual average daily flow by vehicle type | Independent traffic volumes to compare with the timetable's planned slow-downs | Correlation and regression of bus slow-downs on traffic; spatial statistics | Low |
| Road network | OpenStreetMap via OSMnx, matched to the route paths in `shapes.txt` | Which roads carry the most bus routes, and where corridors share road space | Planar spatial networks; road betweenness against bus betweenness | Medium |
| Live bus positions | [BODS location data](https://findtransportdata.dft.gov.uk/dataset/bus-open-data---published-bus-locations-1833b6e753a) (SIRI-VM or GTFS-RT, free API key). I couldn't confirm a public archive, so record your own sample of two weeks or more, starting early | Actual running times, delays and bunching: where buses really slow down | Headway variance, bunching as an instability, traffic as a PDE | High |
| Commuting demand | [Census 2021 origin–destination flows](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/methodologies/userguidetocensus2021origindestinationdataenglandandwales) on Nomis (OGL), by MSOA and method of travel. ONS warns 2021 flows reflect pandemic travel, so check against the 2011 flows | Where people need to go, against where buses run | Gravity and entropy-maximising flow models; demand-weighted betweenness; supply against demand | Medium |
| Deprivation and population | [English Indices of Deprivation 2025](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025) (33,755 neighbourhoods, seven domains) and ONS population estimates (both open) | Who is well or poorly served, which covers MLO6's equality, diversity and inclusion | Accessibility measures, Lorenz curves and Gini or concentration indices | Low to medium |
| The 2010 network | [Gallotti and Barthelemy (2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4412150): every GB bus, coach, rail, ferry and metro or tram timetable for one week of October 2010, with NaPTAN codes ([data on Dryad](https://datadryad.org/resource/doi:10.5061/dryad.pc8m3)) | How Nottingham's network changed between 2010 and 2026 | Comparing networks over time with the same measures and null models | Medium |

**A traffic layer in four steps.** These cover the "second part" you suggested.

1. **Timetable alone (now).** Compare peak and evening running times between whole-minute timing points, and map the ratios onto the roads in `shapes.txt`. This shows where NCT expects buses to be slow.
1. **DfT counts (tested).** They match the timetable's bus numbers (ρ = 0.75) but not its slow-downs (ρ ≈ 0), so use them as validation only.
1. **Live positions (BODS key).** Measure actual running times and delays, and compare them with the schedule to find real bottlenecks and bunching.
1. **Maths.** Treat slow links as partly failed and ask when the fast part of the network stops being connected. That is percolation again, as in Li et al. (2015) on Beijing traffic.

**Tests of four candidate layers (24 November 2026).** I downloaded four open datasets and tested each against the bus network with a new script, `code/layer_tests.py`.

| Layer | Test | Result | Verdict |
|---|---|---|---|
| NET tram, from OpenStreetMap (4 route directions, 48 stops) | Random failures, with tram stops linked to bus stops within walking distance | The 50% breakdown point rises from 10.8% to 12.6–14.7% of stops (16–36% more robust), for walking limits of 150–400 m and even when tram stops fail too | Changes a headline result: the strongest layer |
| DfT traffic counts (72 count points on bus routes, counted since 2015) | DfT bus counts against timetable buses; traffic against the timetable's peak slow-downs | Bus counts agree well (ρ = 0.75, p < 10⁻¹³), with DfT seeing 1.28 times NCT's buses (other operators and coaches). Traffic shows no link to slow-downs (ρ = −0.08 with daily volume, n = 60; ρ = 0.00 with the morning peak, n = 57) | Good validation, wrong tool for congestion |
| Census 2011 bus commuting (76 areas, 31,905 commuters) | Commuter flows routed on shortest paths, against buses per day; a gravity model | Commuter load predicts frequency only slightly better than betweenness (ρ = 0.24 against 0.20). Network travel time explains commuting better than straight-line distance (14.3% against 9.9% of deviance) | Sound maths, weak signal, dated data |
| IMD 2025 deprivation (179 neighbourhoods, 327,000 people) | Buses an hour within 400 m, against deprivation | No daytime gradient (ρ = −0.08, p = 0.30), but deprived areas keep more of their service on Sundays (ρ = 0.27, p = 0.0003) | A clear finding for MLO6 |

**Recommendation: layer the NET tram.** It is the only candidate that changes a main result, it fits the maths you already use (a multilayer network with transfer links between layers, and multiplex percolation), it adds the Clifton line's river crossing to H2, and its data are open. Before relying on it, take tram frequencies from NET's timetable rather than treating every tram link as equal, and report the walking-distance sensitivity above.

**Then add IMD 2025 as an attribute layer.** It costs little, covers MLO6, and already has a result to explain: Sunday service is relatively better kept in deprived areas.

**For traffic, go to live bus positions.** The counts confirm the timetable's bus volumes but say nothing about slow-downs. Traffic-flow theory predicts this: the same flow occurs at a light density and at a heavy, congested one (the fundamental diagram behind the LWR model), so volume alone can't identify congestion. Speeds from BODS location data can.

## 4. Research questions and hypotheses

Frame the dissertation as one aim, four research questions and a set of testable hypotheses. Hypotheses show the "scientific methods of enquiry" that MLO1 asks for, and give every chapter a result that could have come out the other way.

**Aim.** Explain how the structure, timetable and geography of Nottingham's bus network decide which places matter and how it fails, and test where random-graph theory breaks down.

1. **Structure.** What kind of network is it, stop to stop and route to route, and which of its features does geography explain?
1. **Importance.** Which stops and links matter most, structurally, to passengers and to demand, and do these agree?
1. **Resilience.** How does it fail under random failures, targeted attacks and realistic closures, and why does it differ from theory?
1. **Traffic (second part).** Where and when are buses slowed down, and how does that change the answers to 2 and 3?

| # | Hypothesis | How to test it | Extra data | Priority |
|---|---|---|---|---|
| H1 | The extra fragility comes from large-scale geography, not from the degrees or local chains | Random failures on a ladder of null models: same degrees, same degree pairs, same clustering, then rewiring only between nearby stops. Find the simplest model that reproduces 11%. | None | Core |
| H2 | The River Trent is the network's minimum cut | Maximum flow between stops north and south of the river, with capacity = buses an hour; then close the cut links and measure the extra travel time | River line from OpenStreetMap | Core |
| H3 | Counting waiting time changes which stops are central | Recompute betweenness and closeness with in-vehicle time plus expected wait E[H²]/(2E[H]), and compare the rankings | None | Core |
| H4 | Uncoordinated timetables waste passenger time, and choosing route offsets recovers most of it | Minimise total expected wait on shared links over each route's departure offset, by simulated annealing or integer programming | None | Core |
| H5 | The timetable's peak slow-downs mark real congestion | Peak-to-evening ratios between timing points, mapped to roads; compare with live delays (DfT counts showed no link) | DfT counts, then BODS | Second part |
| H6 | Frequency follows demand, not structure | Assign census bus commuters to shortest paths; compare buses per day with demand load and with betweenness | Census flows | Optional |
| H7 | Communities match NCT's colour corridors | Leiden modularity with a spatial null model; agreement with the colours by NMI and adjusted Rand index | None | Optional |
| H8 | Access is unequal by deprivation, most of all in the evening and on Sunday | People or jobs reachable within 30 or 45 minutes of each neighbourhood at 08:00, 20:00 and on Sunday, compared by deprivation decile with a concentration index | IMD 2025, population, jobs | Optional (MLO6) |
| H9 | The minimum fleet is close to NCT's 260 buses | Minimum path cover by bipartite matching, with turnaround and empty-running times; compare with the 222–260 range from section 2 | None | Optional |
| H10 | The network has become more centralised since 2010 | The same measures on the October 2010 national data | Gallotti and Barthelemy (2015) | Optional |

**Evidence so far for H1.** I tested the obvious explanation, long chains of two-neighbour stops, and it fails. The real network's chains average 1.96 stops (longest 17), against 1.97 (longest 11) in ten rewired copies; two-neighbour stops sit next to each other a little more often (31% against 24%). So the cause is larger-scale. The network has 416 independent cycles (1,911 links − 1,496 stops + 1), and the question is whether those loops are local, such as one-way systems, or span the city.

**Suggested core.** H1–H4, with H5 as the second part. That gives three maths-heavy chapters (structure and resilience; passengers and optimisation; traffic) and room for one optional hypothesis, ideally H8 for MLO6.

## 5. Mathematical concepts

Thirteen topics carry the project. Each row says what to understand, which hypothesis uses it, and which of your modules it builds on, which is how you show MLO6's synthesis across the course. Branching processes and network flows aren't taught on your degree, so those parts count as extending the taught material.

| Topic | What to understand | Used for | Builds on |
|---|---|---|---|
| Graphs as matrices | Adjacency matrix A; the stop-by-route incidence matrix B, whose products BBᵀ and BᵀB give P-space and C-space; powers Aᵏ count walks; directed and weighted graphs | Building L-, P- and C-space | Linear Systems |
| Paths and small worlds | Weighted shortest paths, diameter, efficiency, clustering; small-world measures σ and ω, and why σ misleads for spatial networks | RQ1 | Algorithms (section 6) |
| Centrality | Degree and strength, closeness, harmonic centrality, betweenness; eigenvector centrality (Perron–Frobenius), Katz centrality (I − αA)⁻¹, subgraph centrality and communicability from eᴬ; the Gini coefficient | RQ2, H3 | Linear Systems: eigenvalues, the matrix exponential, the power method |
| Random graphs and percolation | Erdős–Rényi and configuration models; degree generating functions G₀ and G₁; the Molloy–Reed criterion; site percolation and targeted attacks; random graphs with degree correlations or clustering | H1 | Stochastic Processes: generating functions. Numerical Analysis: fixed-point iteration and Newton's method |
| Null models and inference | Degree-preserving rewiring as a Markov chain on graphs; the dK series; spatial null models; z-scores, permutation tests, bootstrap intervals, Spearman's ρ; Moran's I for spatial patterns | H1, H6 and every comparison | Stochastic Processes: Markov chains |
| Spectral graph theory | The Laplacian L = D − A; algebraic connectivity λ₂ and the Fiedler vector; Cheeger's inequality; effective resistance; natural connectivity; diffusion du/dt = −Lu | Robustness measures, where to add a link, communities | Linear Systems; PDEs: the heat equation |
| Flows and cuts | Max-flow min-cut, Menger's theorem, linear programming duality; articulation points and bridges; k-cores | H2, single points of failure | Not taught: extends the degree |
| Waiting and headways | Passengers arriving as a Poisson process; the inspection paradox; the common-lines problem (taking the first of several routes); optimal strategies | H3, H4 | Stochastic Processes: Poisson processes, renewal theory |
| Temporal networks | Time-respecting paths, earliest-arrival journeys, Pareto-optimal journeys (time against changes), accessibility that varies through the day | H8, time of day | Not taught |
| Communities | Modularity and its resolution limit; Louvain and Leiden; spectral modularity; spatial null models; stochastic block models; NMI and adjusted Rand index | H7 | Linear Systems: spectral methods |
| Multilayer networks | Supra-adjacency and supra-Laplacian matrices, coupling between layers, interdependent percolation | Tram and walking layers | Linear Systems: block matrices |
| Traffic flow | Link performance functions, Wardrop equilibrium, Braess's paradox; the LWR model with its characteristics and shocks; bus bunching as an unstable equilibrium | H5, the traffic part | PDEs: characteristics and shocks. Dynamical Systems: stability of fixed points |
| Accessibility and inequality | Cumulative-opportunity and gravity accessibility; Lorenz curves, Gini and concentration indices | H8, MLO6 | Not taught |

**Derivations and proofs worth including.** The grid lists proofs as evidence of originality, so plan four or five of these into your chapters.

1. (Aᵏ)ᵢⱼ counts walks of length k from i to j, by induction; so subgraph centrality, the diagonal of eᴬ, counts closed walks weighted by 1/k!.
1. The Katz series Σ αᵏAᵏ converges to (I − αA)⁻¹ exactly when α is below 1/ρ(A), the reciprocal of the spectral radius.
1. xᵀLx is the sum over links of wᵢⱼ(xᵢ − xⱼ)², so L is positive semidefinite, and λ₂ > 0 exactly when the graph is connected.
1. Adding a link (i, j) raises λ₂ by about (vᵢ − vⱼ)² to first order, where v is the unit Fiedler vector: a principled answer to "which new link helps most?".
1. The giant-component equations below: derive them as a branching process, prove that iterating from u = 0 converges monotonically (G₁ is increasing and convex on [0, 1]), and derive the threshold f_c = 1 − 1/(κ − 1).
1. The inspection paradox by renewal theory; with exponential headways the expected wait equals the mean headway, and the first of several independent routes arrives at the sum of their rates.
1. Max-flow min-cut, by augmenting paths or LP duality, applied to the Trent.
1. In the LWR model, density travels along characteristics at speed q′(ρ), and a queue's back moves at the Rankine–Hugoniot shock speed s = (qᵣ − qₗ)/(ρᵣ − ρₗ).

**Three equations at the centre of the project.** Giant component under random removal of a fraction f of stops (φ = 1 − f):

```math
u = 1 - \phi + \phi\, G_1(u), \qquad S = \phi\,\bigl[1 - G_0(u)\bigr], \qquad f_c = 1 - \frac{1}{\kappa - 1}, \quad \kappa = \frac{\langle k^2 \rangle}{\langle k \rangle}
```

Expected wait for a passenger arriving at random, with headway H:

```math
\mathbb{E}[W] = \frac{\mathbb{E}[H^2]}{2\,\mathbb{E}[H]} = \frac{\mathbb{E}[H]}{2}\left(1 + \mathrm{CV}^2\right)
```

Traffic density ρ(x, t) on a road, with flow q(ρ):

```math
\frac{\partial \rho}{\partial t} + \frac{\partial q(\rho)}{\partial x} = 0
```

## 6. Algorithms and optimisation

You need about a dozen standard algorithms to measure the network, and four optimisation problems give the dissertation original results. Each of the four has a real answer in the data to compare against, which makes it stronger than an optimisation on made-up inputs.

| Algorithm | What it does | Cost or guarantee | Used for |
|---|---|---|---|
| Breadth-first search; Dijkstra's algorithm | Shortest paths, unweighted and weighted | O(n + m); O(m + n log n) with a heap | Path lengths, closeness |
| Brandes' algorithm | Betweenness of every stop in one pass | O(nm) unweighted; O(nm + n² log n) weighted | RQ2, attacks |
| Connection Scan Algorithm; RAPTOR | Earliest-arrival and Pareto-optimal journeys on the real timetable | One scan of the day's connections per query; one round per change of bus | H8, time of day |
| Union–find | Merging stop points into stops (already in `nottnet.py`) | Almost linear | Data preparation |
| Hopcroft–Tarjan depth-first search | Articulation points, bridges, biconnected components | O(n + m) | Single points of failure, H1 |
| k-core decomposition (Batagelj–Zaversnik) | Nested cores of the network | O(m) | Core and periphery |
| Power method; Lanczos | Leading eigenvalues and eigenvectors | Converges at rate λ₂/λ₁ (power method) | Eigenvector centrality, λ₂ |
| Edmonds–Karp | Maximum flow and minimum cut | O(nm²) | H2 |
| Double-edge swaps (Maslov–Sneppen) | Random graphs with the same degrees, as a Markov chain | Mixing checked empirically | H1 |
| Fixed-point iteration; Newton's method | Solving the giant-component equation for u | Monotone convergence; quadratic near the root | H1 |
| Leiden | Communities by maximising modularity | Heuristic; communities are guaranteed connected | H7 |
| Hopcroft–Karp | Maximum bipartite matching | O(m√n) | H9 |
| Simulated annealing | Searching a non-convex objective | Converges with slow enough cooling | H4 |
| Frank–Wolfe | User-equilibrium traffic assignment | Error falls like 1/k | Road layer |
| Hidden Markov map matching (Viterbi) | Snapping noisy bus positions to roads | O(T·K²) for T fixes and K candidate roads | Live positions |

**Four optimisation problems on your own data.**

1. **Coordinate the timetable (H4).** On links shared by several routes, choose each route's departure offset to minimise the total expected wait, the sum of h²/(2Σh) over the gaps h, keeping every route's own headway and running times. Solve the Turpin Avenue example exactly by search, then the whole network by simulated annealing. Report passenger-minutes saved per day.
1. **Minimum fleet (H9).** Make each trip a node, with an arc from trip i to trip j when one bus can finish i and start j in time (end of i + turnaround + empty running ≤ start of j). By the Dantzig–Fulkerson argument, the fewest buses needed is the number of trips minus a maximum matching. Compare the answer with NCT's 260 vehicle blocks.
1. **The best new link (resilience design).** Add the one link that most raises λ₂ or the 50% breakdown point. Compare the Fiedler-vector rule from section 5 with brute force over pairs of stops less than 1 km apart, and ask whether a new river crossing beats strengthening Trent Bridge.
1. **The worst-case attack (a vulnerability bound).** Find the k stops whose removal shrinks the network most. The problem is NP-hard, so compare recalculated betweenness, Collective Influence and simulated annealing, and ask how much worse than the first look's 3% it could be.

**Software habits the markers can see.** Keep the code in Python with networkx, igraph, SciPy and an integer-programming library such as PuLP or OR-Tools. Fix random seeds, test each function on small graphs with known answers (betweenness on a path graph, the minimum cut of a ladder), and put the code in an appendix or a public repository. The grid counts "development of software" as originality, but only for code you can explain line by line.

## 7. Reading list

Start with the 14 starred items: together they cover the theory behind every core hypothesis and the closest published studies. The rest support individual chapters. I checked the less familiar papers online (linked); the others are standard references. Confirm every entry in Library OneSearch before citing it, as the AI guidance requires.

**Books and reviews (start here)**

| Reference | Take from it | First |
|---|---|---|
| Newman, M.E.J. (2018) *Networks*. 2nd edn. Oxford University Press | Random graphs, generating functions and percolation, in the notation to adopt | ★ |
| Barthelemy, M. (2011) Spatial networks. *Physics Reports* 499(1–3), 1–101 | Why space changes everything; transport examples | ★ |
| Barthelemy, M. (2022) *Spatial Networks: A Complete Introduction*. Springer | Fuller book version of the review |  |
| Barabási, A.-L. (2016) *Network Science*. Cambridge University Press (free online) | Readable introduction to robustness and degree distributions |  |
| Estrada, E. (2011) *The Structure of Complex Networks*. Oxford University Press | Matrix functions, communicability, spectral measures |  |
| Latora, V., Nicosia, V. and Russo, G. (2017) *Complex Networks: Principles, Methods and Applications*. Cambridge University Press | Algorithms with worked examples |  |
| Holme, P. and Saramäki, J. (2012) Temporal networks. *Physics Reports* 519(3), 97–125 | Time-respecting paths, for timetable analysis |  |
| Kivelä, M. et al. (2014) Multilayer networks. *Journal of Complex Networks* 2(3), 203–271 | Notation for bus, tram and walking layers |  |
| Fortunato, S. (2010) Community detection in graphs. *Physics Reports* 486(3–5), 75–174 | Modularity and its limits |  |
| Ahuja, R.K., Magnanti, T.L. and Orlin, J.B. (1993) *Network Flows*. Prentice Hall | Max-flow, matching, minimum-cost flow |  |
| Chung, F.R.K. (1997) *Spectral Graph Theory*. American Mathematical Society | Laplacian eigenvalues and Cheeger's inequality |  |
| Sheffi, Y. (1985) *Urban Transportation Networks*. Prentice-Hall (free online) | Equilibrium assignment and Frank–Wolfe |  |
| Ortúzar, J. de D. and Willumsen, L.G. (2011) *Modelling Transport*. 4th edn. Wiley | Demand models and the transport-planning context |  |
| Larson, R.C. and Odoni, A.R. (1981) *Urban Operations Research*. Prentice-Hall (free online) | Waiting times and the inspection paradox for buses |  |
| Ross, S.M. (2019) *Introduction to Probability Models*. 12th edn. Academic Press | Renewal theory behind the waiting-time results |  |

**Transport networks as complex networks**

| Reference | Take from it | First |
|---|---|---|
| von Ferber, C., Holovatch, T., Holovatch, Yu. and Palchykov, V. (2009) Public transport networks: empirical analysis and modeling. *European Physical Journal B* 68, 261–275 | L-, P- and C-space defined, with 14 cities to compare against | ★ |
| de Regt, R., von Ferber, C., Holovatch, Yu. and Lebovka, M. (2019) [Public transportation in Great Britain viewed as a complex network](https://arxiv.org/abs/1705.07266v2). *Transportmetrica A* 15(2), 722–748 | The GB study that left out Nottingham: your gap | ★ |
| Gallotti, R. and Barthelemy, M. (2015) [The multilayer temporal network of public transport in Great Britain](https://pmc.ncbi.nlm.nih.gov/articles/PMC4412150). *Scientific Data* 2, 140056 | The 2010 national dataset for H10 | ★ |
| Guimerà, R., Mossa, S., Turtschi, A. and Amaral, L.A.N. (2005) The worldwide air transportation network: anomalous centrality, community structure, and cities' global roles. *PNAS* 102(22), 7794–7799 | "Anomalous centrality": the published version of busy ≠ critical | ★ |
| Latora, V. and Marchiori, M. (2002) Is the Boston subway a small-world network? *Physica A* 314, 109–113 | Efficiency-based small-world test for transport |  |
| Sen, P. et al. (2003) Small-world properties of the Indian railway network. *Physical Review E* 67, 036106 | Early P-space analysis |  |
| Sienkiewicz, J. and Hołyst, J.A. (2005) Statistical analysis of 22 public transport networks in Poland. *Physical Review E* 72, 046127 | City bus networks in L- and P-space |  |
| Kurant, M. and Thiran, P. (2006) Extraction and analysis of traffic and topologies of transportation networks. *Physical Review E* 74, 036114 | Topology against traffic in transport |  |
| Derrible, S. and Kennedy, C. (2010) The complexity and robustness of metro networks. *Physica A* 389(17), 3678–3691 | Robustness measures for transit |  |
| Derrible, S. and Kennedy, C. (2011) Applications of graph theory and network science to transit network design. *Transport Reviews* 31(4), 495–519 | Review linking network measures to transit planning |  |
| Roth, C., Kang, S.M., Batty, M. and Barthelemy, M. (2012) A long-time limit for world subway networks. *Journal of the Royal Society Interface* 9, 2540–2550 | Core-and-branches structure of urban rail |  |
| Gallotti, R. and Barthelemy, M. (2014) Anatomy and efficiency of urban multimodal mobility. *Scientific Reports* 4, 6911 | Time-respecting journeys in British cities |  |
| Kujala, R. et al. (2018) A collection of public transport network data sets for 25 cities. *Scientific Data* 5, 180089 | GTFS-based comparison networks |  |
| Chopra, S.S., Dillon, T., Bilec, M.M. and Khanna, V. (2016) A network-based framework for assessing infrastructure resilience: a case study of the London metro system. *Journal of the Royal Society Interface* 13, 20160113 | A resilience study to model yours on |  |
| Gao, S., Wang, Y., Gao, Y. and Liu, Y. (2013) Understanding urban traffic-flow characteristics: a rethinking of betweenness centrality. *Environment and Planning B* 40(1), 135–153 | Betweenness only partly predicts real flow |  |

**Centrality and matrix functions**

| Reference | Take from it | First |
|---|---|---|
| Estrada, E. and Higham, D.J. (2010) Network properties revealed through matrix functions. *SIAM Review* 52(4), 696–714 | eᴬ, resolvents and walks; the bridge to Linear Systems | ★ |
| Freeman, L.C. (1977) A set of measures of centrality based on betweenness. *Sociometry* 40(1), 35–41 | The original definition of betweenness |  |
| Brandes, U. (2001) A faster algorithm for betweenness centrality. *Journal of Mathematical Sociology* 25(2), 163–177 | The algorithm you run, with its proof |  |
| Estrada, E. and Rodríguez-Velázquez, J.A. (2005) Subgraph centrality in complex networks. *Physical Review E* 71, 056103 | Subgraph centrality |  |
| Estrada, E. and Hatano, N. (2008) Communicability in complex networks. *Physical Review E* 77, 036111 | Communicability between pairs of stops |  |
| Benzi, M. and Klymko, C. (2013) Total communicability as a centrality measure. *Journal of Complex Networks* 1(2), 124–149 | A cheaper matrix-function centrality |  |
| Crofts, J.J. and Higham, D.J. (2009) A weighted communicability measure applied to complex brain networks. *Journal of the Royal Society Interface* 6(33), 411–414 | Weighted communicability, by your module leader |  |
| Barrat, A., Barthélemy, M., Pastor-Satorras, R. and Vespignani, A. (2004) The architecture of complex weighted networks. *PNAS* 101(11), 3747–3752 | Strength and weighted clustering |  |

**Random graphs, percolation and robustness**

| Reference | Take from it | First |
|---|---|---|
| Newman, M.E.J., Strogatz, S.H. and Watts, D.J. (2001) Random graphs with arbitrary degree distributions and their applications. *Physical Review E* 64, 026118 | The generating-function method in full | ★ |
| Callaway, D.S., Newman, M.E.J., Strogatz, S.H. and Watts, D.J. (2000) Network robustness and fragility: percolation on random graphs. *Physical Review Letters* 85, 5468–5471 | The equations behind your 29% prediction | ★ |
| Albert, R., Jeong, H. and Barabási, A.-L. (2000) Error and attack tolerance of complex networks. *Nature* 406, 378–382 | Random failures against targeted attacks | ★ |
| Erdős, P. and Rényi, A. (1960) On the evolution of random graphs. *Publications of the Mathematical Institute of the Hungarian Academy of Sciences* 5, 17–61 | The original giant-component transition |  |
| Molloy, M. and Reed, B. (1995) A critical point for random graphs with a given degree sequence. *Random Structures & Algorithms* 6(2–3) | The κ > 2 criterion, proved rigorously |  |
| Cohen, R., Erez, K., ben-Avraham, D. and Havlin, S. (2000) Resilience of the Internet to random breakdowns. *Physical Review Letters* 85, 4626–4628 | f_c = 1 − 1/(κ − 1) derived |  |
| Cohen, R., Erez, K., ben-Avraham, D. and Havlin, S. (2001) Breakdown of the Internet under intentional attack. *Physical Review Letters* 86, 3682–3685 | Attack thresholds |  |
| Holme, P., Kim, B.J., Yoon, C.N. and Han, S.K. (2002) Attack vulnerability of complex networks. *Physical Review E* 65, 056109 | Recalculated attacks, as in your figure |  |
| Schneider, C.M. et al. (2011) Mitigation of malicious attacks on networks. *PNAS* 108(10), 3838–3841 | The robustness measure R, and improving it |  |
| Vázquez, A. and Moreno, Y. (2003) [Resilience to damage of graphs with degree correlations](https://arxiv.org/abs/cond-mat/0209182). *Physical Review E* 67, 015101(R) | How degree correlations shift the threshold (H1) |  |
| Goltsev, A.V., Dorogovtsev, S.N. and Mendes, J.F.F. (2008) [Percolation on correlated networks](https://arxiv.org/pdf/0810.1742). *Physical Review E* 78, 051105 | The branching-matrix generalisation (H1) |  |
| Newman, M.E.J. (2009) [Random graphs with clustering](https://ui.adsabs.harvard.edu/abs/2009PhRvL.103e8701N). *Physical Review Letters* 103, 058701 | Percolation with triangles (H1) |  |
| Morone, F. and Makse, H.A. (2015) Influence maximization in complex networks through optimal percolation. *Nature* 524, 65–68 | Collective Influence attacks |  |
| Braunstein, A., Dall'Asta, L., Semerjian, G. and Zdeborová, L. (2016) Network dismantling. *PNAS* 113(44), 12368–12373 | Near-optimal attacks; a bound for yours |  |

**Null models, small worlds and spatial structure**

| Reference | Take from it | First |
|---|---|---|
| Orsini, C. et al. (2015) Quantifying randomness in real networks. *Nature Communications* 6, 8627 | The dK-series ladder of null models (H1) | ★ |
| Li, D., Kosmidis, K., Bunde, A. and Havlin, S. (2011) [Dimension of spatially embedded networks](https://www.nature.com/articles/nphys1932). *Nature Physics* 7, 481–484 | Measuring how "spatial" a network is | ★ |
| Watts, D.J. and Strogatz, S.H. (1998) Collective dynamics of 'small-world' networks. *Nature* 393, 440–442 | The small-world idea |  |
| Latora, V. and Marchiori, M. (2001) Efficient behavior of small-world networks. *Physical Review Letters* 87, 198701 | Global efficiency |  |
| Humphries, M.D. and Gurney, K. (2008) Network 'small-world-ness'. *PLoS ONE* 3(4), e0002051 | The σ coefficient you computed |  |
| Telesford, Q.K. et al. (2011) The ubiquity of small-world networks. *Brain Connectivity* 1(5), 367–375 | ω, which fixes σ's flaw |  |
| Maslov, S. and Sneppen, K. (2002) Specificity and stability in topology of protein networks. *Science* 296, 910–913 | Degree-preserving rewiring |  |
| Mahadevan, P., Krioukov, D., Fall, K. and Vahdat, A. (2006) Systematic topology analysis and generation using degree correlations. *ACM SIGCOMM Computer Communication Review* 36(4), 135–146 | The original dK-series |  |
| Bashan, A., Berezin, Y., Buldyrev, S.V. and Havlin, S. (2013) The extreme vulnerability of interdependent spatially embedded networks. *Nature Physics* 9, 667–672 | Why spatial networks break more easily |  |
| Kirkley, A., Barbosa, H., Barthelemy, M. and Ghoshal, G. (2018) From the betweenness centrality in street networks to structural invariants in random planar graphs. *Nature Communications* 9, 2501 | Where betweenness concentrates in spatial graphs |  |
| Expert, P., Evans, T.S., Blondel, V.D. and Lambiotte, R. (2011) Uncovering space-independent communities in spatial networks. *PNAS* 108(19), 7663–7668 | A spatial null model for modularity (H7) |  |
| Boeing, G. (2017) OSMnx. *Computers, Environment and Urban Systems* 65, 126–139 | Road networks from OpenStreetMap |  |

**Spectral methods, communities and multilayer networks**

| Reference | Take from it | First |
|---|---|---|
| Fiedler, M. (1973) Algebraic connectivity of graphs. *Czechoslovak Mathematical Journal* 23(2), 298–305 | λ₂ and connectivity |  |
| Ghosh, A. and Boyd, S. (2006) Growing well-connected graphs. *Proceedings of the 45th IEEE Conference on Decision and Control*, 6605–6611 | Adding links to raise λ₂ |  |
| Klein, D.J. and Randić, M. (1993) Resistance distance. *Journal of Mathematical Chemistry* 12, 81–95 | Effective resistance as a robustness measure |  |
| Wu, J., Barahona, M., Tan, Y.-J. and Deng, H.-Z. (2010) Natural connectivity of complex networks. *Chinese Physics Letters* 27(7), 078901 | A robustness measure built from eᴬ |  |
| Newman, M.E.J. and Girvan, M. (2004) Finding and evaluating community structure in networks. *Physical Review E* 69, 026113 | Modularity defined |  |
| Newman, M.E.J. (2006) Modularity and community structure in networks. *PNAS* 103(23), 8577–8582 | The spectral method for modularity |  |
| Blondel, V.D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) Fast unfolding of communities in large networks. *Journal of Statistical Mechanics* P10008 | The Louvain algorithm |  |
| Traag, V.A., Waltman, L. and van Eck, N.J. (2019) From Louvain to Leiden. *Scientific Reports* 9, 5233 | The algorithm to use |  |
| Fortunato, S. and Barthélemy, M. (2007) Resolution limit in community detection. *PNAS* 104(1), 36–41 | Why modularity misses small communities |  |
| Danon, L., Díaz-Guilera, A., Duch, J. and Arenas, A. (2005) Comparing community structure identification. *Journal of Statistical Mechanics* P09008 | Normalised mutual information |  |
| Hubert, L. and Arabie, P. (1985) Comparing partitions. *Journal of Classification* 2, 193–218 | Adjusted Rand index |  |
| De Domenico, M. et al. (2013) Mathematical formulation of multilayer networks. *Physical Review X* 3, 041022 | Tensor and supra-matrix formalism |  |
| De Domenico, M., Solé-Ribalta, A., Gómez, S. and Arenas, A. (2014) Navigability of interconnected networks under random failures. *PNAS* 111(23), 8351–8356 | Multilayer resilience, using the London network |  |
| Aleta, A., Meloni, S. and Moreno, Y. (2017) A multilayer perspective for the analysis of urban transportation systems. *Scientific Reports* 7, 44359 | Bus and metro as coupled layers |  |
| Buldyrev, S.V. et al. (2010) Catastrophic cascade of failures in interdependent networks. *Nature* 464, 1025–1028 | Interdependent percolation |  |

**Timetables, waiting, routing and optimisation**

| Reference | Take from it | First |
|---|---|---|
| Spiess, H. and Florian, M. (1989) Optimal strategies: a new assignment model for transit networks. *Transportation Research Part B* 23(2), 83–102 | How frequency shapes route choice, as a linear program | ★ |
| Ceder, A., Golany, B. and Tal, O. (2001) [Creating bus timetables with maximal synchronization](https://ideas.repec.org/a/eee/transa/v35y2001i10p913-928.html). *Transportation Research Part A* 35(10), 913–928 | Integer programming for timetable coordination (H4) |  |
| Dantzig, G.B. and Fulkerson, D.R. (1954) [Minimizing the number of tankers to meet a fixed schedule](https://ideas.repec.org/a/wly/navlog/v1y1954i3p217-222.html). *Naval Research Logistics Quarterly* 1(3), 217–222 | The minimum-fleet argument (H9) |  |
| Chriqui, C. and Robillard, P. (1975) Common bus lines. *Transportation Science* 9(2), 115–121 | Which of several routes to wait for |  |
| Guihaire, V. and Hao, J.-K. (2008) Transit network design and scheduling: a global review. *Transportation Research Part A* 42(10), 1251–1273 | Map of the optimisation literature |  |
| Dibbelt, J., Pajor, T., Strasser, B. and Wagner, D. (2018) Connection scan algorithm. *ACM Journal of Experimental Algorithmics* 23, 1.7 | Fast timetable journey planning |  |
| Delling, D., Pajor, T. and Werneck, R.F. (2015) Round-based public transit routing. *Transportation Science* 49(3), 591–604 | RAPTOR |  |
| Kujala, R., Weckström, C., Mladenović, M.N. and Saramäki, J. (2018) Travel times and transfers in public transport: comprehensive accessibility analysis based on Pareto-optimal journeys. *Computers, Environment and Urban Systems* 67, 41–54 | Accessibility with time and changes together |  |
| Ford, L.R. and Fulkerson, D.R. (1956) Maximal flow through a network. *Canadian Journal of Mathematics* 8, 399–404 | Max-flow min-cut (H2) |  |
| Hopcroft, J. and Tarjan, R. (1973) Algorithm 447: efficient algorithms for graph manipulation. *Communications of the ACM* 16(6), 372–378 | Articulation points and bridges |  |
| Kirkpatrick, S., Gelatt, C.D. and Vecchi, M.P. (1983) Optimization by simulated annealing. *Science* 220, 671–680 | The search method for H4 |  |

**Traffic and congestion**

| Reference | Take from it | First |
|---|---|---|
| Li, D. et al. (2015) [Percolation transition in dynamical traffic network with evolving critical bottlenecks](https://pmc.ncbi.nlm.nih.gov/articles/PMC4311803). *PNAS* 112(3), 669–672 | Traffic as percolation: the bridge from your robustness work to congestion | ★ |
| Lighthill, M.J. and Whitham, G.B. (1955) On kinematic waves II: a theory of traffic flow on long crowded roads. *Proceedings of the Royal Society A* 229, 317–345 | The LWR model; characteristics and shocks |  |
| Richards, P.I. (1956) Shock waves on the highway. *Operations Research* 4(1), 42–51 | The other half of LWR |  |
| Wardrop, J.G. (1952) Some theoretical aspects of road traffic research. *Proceedings of the Institution of Civil Engineers* 1(3), 325–362 | User equilibrium |  |
| Beckmann, M., McGuire, C.B. and Winsten, C.B. (1956) *Studies in the Economics of Transportation*. Yale University Press | Equilibrium as a convex program |  |
| Braess, D., Nagurney, A. and Wakolbinger, T. (2005) On a paradox of traffic planning. *Transportation Science* 39(4), 446–450 | English translation of Braess (1968) |  |
| Roughgarden, T. and Tardos, É. (2002) How bad is selfish routing? *Journal of the ACM* 49(2), 236–259 | The price of anarchy |  |
| Youn, H., Gastner, M.T. and Jeong, H. (2008) Price of anarchy in transportation networks. *Physical Review Letters* 101, 128701 | Braess's paradox in real road networks |  |
| Geroliminis, N. and Daganzo, C.F. (2008) Existence of urban-scale macroscopic fundamental diagrams. *Transportation Research Part B* 42(9), 759–770 | City-wide speed–flow curves |  |
| Daganzo, C.F. (2009) A headway-based approach to eliminate bus bunching. *Transportation Research Part B* 43(10), 913–921 | Bunching and how to control it |  |
| Gershenson, C. and Pineda, L.A. (2009) Why does public transport not arrive on time? The pervasiveness of equal headway instability. *PLoS ONE* 4(10), e7292 | Bunching as an instability, simply explained |  |
| Newell, G.F. and Potts, R.B. (1964) Maintaining a bus schedule. *Proceedings of the 2nd Australian Road Research Board Conference* | The original bunching model; widely cited, but I couldn't find it online, so locate it through the Library or cite it via Daganzo (2009) |  |
| Newson, P. and Krumm, J. (2009) Hidden Markov map matching through noise and sparseness. *Proceedings of the 17th ACM SIGSPATIAL Conference*, 336–343 | Matching live bus positions to roads |  |

**Demand, accessibility, equity and statistics**

| Reference | Take from it | First |
|---|---|---|
| Wilson, A.G. (1967) A statistical theory of spatial distribution models. *Transportation Research* 1(3), 253–269 | Entropy-maximising gravity models (H6) |  |
| Simini, F., González, M.C., Maritan, A. and Barabási, A.-L. (2012) A universal model for mobility and migration patterns. *Nature* 484, 96–100 | The radiation model, a parameter-free rival |  |
| Hansen, W.G. (1959) How accessibility shapes land use. *Journal of the American Institute of Planners* 25(2), 73–76 | The classic accessibility measure |  |
| Geurs, K.T. and van Wee, B. (2004) Accessibility evaluation of land-use and transport strategies. *Journal of Transport Geography* 12(2), 127–140 | Which accessibility measure to choose (H8) |  |
| Lucas, K. (2012) Transport and social exclusion: where are we now? *Transport Policy* 20, 105–113 | The equality context for MLO6 |  |
| Efron, B. and Tibshirani, R.J. (1993) *An Introduction to the Bootstrap*. Chapman & Hall | Confidence intervals for network statistics |  |
| Moran, P.A.P. (1950) Notes on continuous stochastic phenomena. *Biometrika* 37(1–2), 17–23 | Moran's I for spatial patterns |  |

## 8. Chapters, marks and a plan to April

Six chapters of about 45–50 pages fit the handbook, with the literature woven into each chapter and most pages on the maths that earns the 60% content mark.

| Chapter | Content | Pages | What it earns |
|---|---|---|---|
| Abstract | One page | 1 | Presentation |
| 1. Introduction | Nottingham's network, the gap in the literature, research questions, the data and its limits | 6–8 | Context and references |
| 2. Mathematical background | Graphs as matrices, centrality and matrix functions, random graphs and percolation, with derivations 1–5 from section 5 | 10–12 | Depth, rigour, proofs |
| 3. Structure and resilience | L-, P- and C-space; the small-world result; H1's null-model ladder; H2's Trent cut; the tram layer | 10–12 | Originality and insight |
| 4. Passengers and timetables | Waiting times and the inspection paradox; H3's frequency-aware centrality; H4's timetable optimisation | 8–10 | Models and optimisation |
| 5. Traffic and equity | H5's planned against actual slow-downs; deprivation from IMD 2025 | 6–8 | Broader context, MLO6 |
| 6. Conclusions | Each hypothesis answered, limitations, future work | 3–6 | Critical reflection |
| Appendices | Code, extra figures, data sources and licences | – | Software development |

![plan to April · 13 rows, fixed deadlines and suggested work blocks](research-guide-images/image1.png)

plan to April · 13 rows, fixed deadlines and suggested work blocks

Start recording live bus positions in January, because the traffic chapter needs weeks of data. The poster, showcase, dissertation and portfolio dates are fixed; the draft chapter and TurnItIn dates are my suggestions.
