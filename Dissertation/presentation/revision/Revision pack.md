# Revision pack for Monday's talk

**Nottingham's bus network against random graphs** · Monday 7 December 2026 · 10 minutes plus 2–3 minutes of questions

*For the 9-slide deck and your flight notes, 6 December.* This pack goes with the podcast in `podcast/` and the video in `video/`. It has:

- every slide, with a picture and what to say;
- the numbers to know;
- the maths, step by step;
- the likely questions, with model answers (the drill episode reads these);
- exercises to do on paper;
- the caveats and references.

Every number comes from the deck, its speaker notes and the `summary.md` files in `outputs/`. Your flight notes are answered one by one, with the maths in LaTeX, in `Flight notes - answers.md`, next to this pack.

**How the maths is backed up.** All the maths is about the undirected graph: a link joins two stops, whichever way the buses run. Every step is either proved here or in the answers sheet, or cited to a published result (section 9). Rough approximations are labelled **estimate**.

## 1. Before Monday

- [ ] Put your name and your supervisor's on slide 1 of `presentation/Nottingham buses against random graphs - 9 slides.pptx`.
- [ ] Check every reference (section 9).
- [ ] Open the deck in PowerPoint and look at every slide. The pictures in this pack come from LibreOffice, which can wrap text slightly differently.
- [ ] Say the talk out loud once against a stopwatch. Aim for 9:30.
- [ ] Take the deck on a USB stick as well as online.

The podcast episodes all follow the 9-slide deck:

- **Episodes 1–6** teach the content: the story, the graph, the random-graph maths, real against random, communities, and what comes next.
- **Episode 7** is the talk read through, and **episode 8** is the question drill.
- The video, `Flight notes explained`, goes through all 24 of your flight notes with the maths on screen.

## 2. A plan for Sunday evening and Monday morning

| When | What |
| --- | --- |
| Sunday evening | Read `Flight notes - answers.md`, or watch the video. Notes 1, 2, 5, 7, 16 and 23 are the ones most likely to come up |
| Sunday evening | Episode 8, the question drill (about 25 minutes). Tick the questions you missed in section 6 and read their answers |
| Sunday evening | Go through section 3 against the deck, then say the talk once against a stopwatch |
| Monday morning | Episode 7, the talk read through (about 10 minutes). Then sections 3 and 8 once more |

## 3. The talk, slide by slide

**1 · Nottingham's bus network against random graphs · 0:25**

![Slide 1](../deck/previews/slide-01.jpg)

- **Say:** I turn NCT's timetable into a graph and ask which of its features are special against random graphs, and whether its communities follow NCT's colour lines.
- **Numbers:** 4,966 trips on 95 routes, Wednesday 25 November 2026.

**2 · From a bus timetable to a weighted graph · 1:10**

![Slide 2](../deck/previews/slide-02.jpg)

- **Say:**
    - A vertex is a stop: points with the same name within 35 m are one stop. 35 m is about the median distance from a point to its nearest same-name point.
    - A link joins consecutive stops on a trip. Links are undirected.
    - Links are weighted by scheduled minutes, spread along the road.
    - The walking links are built and come next.
- **Numbers:**
    - 1,964 stops. Woodborough Road's two poles, 18 m apart, are one stop with 999 buses a day.
    - 2,474 links, 91% served one way only (backup 10).
    - Links under 10 s: 20% → 0.3%.
    - 16,334 walking links of up to 10 minutes (800 m).

**3 · Long chains along roads · 1:10**

![Slide 3](../deck/previews/slide-03.jpg)

- **Say:**
    - 67% of stops have two neighbours: chains along roads.
    - A random graph's degrees are binomial, which is Poisson in the limit.
    - The longest shortest path is 102 stops.
- **Numbers:**
    - Mean degree 2.52, at most 10.
    - Poisson: 26% of stops with two neighbours, 8% with none.
    - The binomial and the Poisson differ by at most 0.0002.
    - Diameter 102 stops, Loughborough to Miners Welfare.
    - Mean shortest path 34.2 stops, 32.3 min. Clifton Library to Arnold High Street is 35 stops.

**4 · Two corridors carry the shortest paths · 1:05**

![Slide 4](../deck/previews/slide-04.jpg)

- **Say:**
    - Betweenness is the share of shortest paths through a stop. In the toy example, b(C) = 4/6.
    - The outer ring road (the A6514) carries a quarter, and Trent Bridge a fifth.
- **Numbers:**
    - Western Blvd 0.255 (on the slide, 0.26), Valley Rd 0.224, Trent Bridge 0.188 (0.19).
    - 1,925,703 pairs of other stops, so 0.255 is about 491,000 pairs.

**5 · The central stops are not the busy stops · 0:55**

![Slide 5](../deck/previews/slide-05.jpg)

- **Say:**
    - Rank the stops by betweenness and by buses a day; tied stops share the average rank. Spearman's ρ is 0.25.
    - With no waiting time, a quiet link is as fast as a busy one.
- **Numbers:**
    - ρ = 0.25 with buses a day, 0.91 with the first look, −0.12 with distance from the centre.
    - The busiest stops: Woodborough Rd by Victoria Centre (999 buses a day), Forest Rd (702), Victoria Centre J1 (696). Their betweenness is 0.02 or less.
    - The top ring-road stop has 0.26 with 65 buses a day.
    - 155 stops have betweenness 0, so there are many ties.

**6 · Three ways to make a random Nottingham (the maths) · 1:30**

![Slide 6](../deck/previews/slide-06.jpg)

- **Say:**
    - G(n, m) keeps the size.
    - The configuration model keeps every degree, built in one of two ways:
        - stub matching, which makes loops and double links in Poisson numbers, so redo until simple;
        - edge swaps: each swap is as likely as the swap back, so in the long run every simple graph with these degrees is equally likely.
- **Numbers:**
    - 4,948 stubs; ν = 1.89.
    - Loops: 0.95 expected. Double links: 0.90 expected.
    - P(simple) = 0.159 (20,000 runs: 0.161).
    - 10 swaps per link; 10 samples of each model.
- **If asked:** networkx's swaps favour no graph by more than 0.22% (proved in note 5).

**7 · Longer paths and far more triangles than chance · 1:00**

![Slide 7](../deck/previews/slide-07.jpg)

- **Say:**
    - Paths up to 4.3 times longer, and 30 to 80 times more clustering, than random graphs with the same size or degrees.
    - The difference is geography.
- **Numbers:**
    - Mean path 34.2 stops, against 7.9 (G(n, m)) and 10.8 (same degrees). Estimate: ln n / ln⟨k⟩ ≈ 8.2.
    - Clustering 0.028, against 0.0004–0.001.
    - 54 triangles, against about 2.7 and 1.1 expected (estimates).
    - Clifton Library to Arnold High Street: 35 stops.

**8 · Real communities, but not NCT's colour lines · 1:30**

![Slide 8](../deck/previews/slide-08.jpg)

- **Say:**
    - Q is the share of links inside the groups minus the share expected inside by chance.
    - Louvain's 34 communities score 0.92, above any random graph.
    - NCT's colour lines score 0.77, below plain distance.
- **Numbers:**
    - 95.6% of links inside, against 3.6% by chance.
    - Random graphs: 0.72–0.78.
    - With 16 parts: Louvain 0.90, k-means 0.86, colour lines 0.77.
    - Louvain's levels: 1,964 → 775 → 291 → 86 → 36 → 34.

**9 · What it shows, and what comes next · 0:45**

![Slide 9](../deck/previews/slide-09.jpg)

- **Say:**
    - Three take-home points.
    - For an operator: high-betweenness stops with few buses, and the 108 links between communities.
    - Then six next steps, with no dates.
- **Next:**
    1. The walking layer.
    2. Waiting and transfer times.
    3. Communities, further: the quotient graph, the census commuting zones, the directed case.
    4. Comparing splits (NMI, ARI).
    5. Random failures and closures.
    6. Proofs.

The timings total 9:30, so there are 30 seconds in hand. The speaker notes are 1,347 words, about 9.6 minutes at a steady pace.

### The backup slides

Show one only when a question calls for it. In the slide show, type its number and press Enter to jump there.

**10 · Two modelling choices: merging stops, and direction**

![Slide 10](../deck/previews/slide-10.jpg)

- **When:** "why merge stops?", "why 35 m?", "why undirected, when 91% of links are one way?"
- **Numbers, merging:**
    - 1,848 of the 2,414 served points share a name. The median distance to the nearest same-name point is 36.7 m (the middle half 19–66 m).
    - No merging: 2,414 stops, diameter 111, clustering 0.007.
    - From 35 m to 200 m: diameter 102 and mean path 33.5–34.2 throughout.
    - 35 m, plus any poles within 100 m: 1,263 stops, diameter 98, clustering 0.099.
- **Numbers, direction:**
    - 2,687 arcs; 8 strongly connected pieces, the largest with 1,957 of the 1,964 stops.
    - 31 communities, NMI 0.84 with the undirected 34.
    - Mean journey 44.1 min in the direction of travel, against 32.3 min undirected; 34.9 min with walking.

**11 · Why Poisson, not binomial?**

![Slide 11](../deck/previews/slide-11.jpg)

- **When:** "why Poisson?", "isn't the degree binomial?"
- **Numbers:**
    - p = 0.0012834, λ = (n − 1)p = 2m/n = 2.519.
    - The largest difference is 0.00015.
    - Variances: hypergeometric 2.514, binomial 2.516, Poisson 2.519.

**12 · Stub matching: theory against 20,000 runs**

![Slide 12](../deck/previews/slide-12.jpg)

- **When:** "what is ν?", "where do the loop counts come from?"
- **Numbers:**
    - ν = Σk(k − 1)/Σk = 9,364/4,948 = 1.89.
    - Loops: 0.946 in theory, 0.942 simulated. Double links: 0.895 and 0.889.
    - Simple: 15.9% in theory, 16.1% simulated.

**13 · What's next: walking links and commuting zones**

![Slide 13](../deck/previews/slide-13.jpg)

- **When:** "have you included walking?", "what about commuting?"
- **Numbers, walking:**
    - Walks of up to 10 min: 25 communities, Q 0.870, NMI 0.79 with the bus-only ones.
    - Walks of up to 5 min: 34 communities, NMI 0.80.
- **Numbers, commuting:**
    - Bus commuting (2011) gives 5 zones. On the bus graph they score Q 0.70, between 5 k-means regions (0.61) and Louvain forced to 5 (0.75).
    - On the commuting graph itself they are weak (Q 0.11), because the flows converge on the city centre.

**14 · What's next: the quotient graph**

![Slide 14](../deck/previews/slide-14.jpg)

- **When:** "what about the quotient graph?"
- **Numbers:**
    - 34 vertices, 61 edges.
    - The self-loops keep Q exactly (0.9207).
    - The city centre is the hub (betweenness 0.40).
    - Every merge lowers Q (the best changes it by −0.00008).

**15 · What's next: comparing splits**

![Slide 15](../deck/previews/slide-15.jpg)

- **When:** "how do the official areas compare?", "how alike are the colour lines and the communities?"
- **Numbers:**
    - Districts keep 97% of links inside but score only 0.64, because chance alone puts 33% inside.
    - MSOAs: 0.76 (83 areas).
    - Colour lines against communities: NMI 0.57, ARI 0.19.

**16 · What's next: random failures**

![Slide 16](../deck/previews/slide-16.jpg)

- **When:** "how robust is it?", "what if a stop closes?"
- **Numbers:**
    - The network halves after 14% of stops fail, against 28% for the rewired copies (theory: 28.2%).
    - f_c = 0.47, from κ = 2.89.
    - Targeted: removing 2% of stops by degree, or 9% by betweenness, halves it.

**17 · Do the communities follow where people work?**

![Slide 17](../deck/previews/slide-17.jpg)

- **When:** "do the communities follow where people work?"
- **Numbers:**
    - 36 destinations: the census workplace zones with at least 750 commuters.
    - Their catchments score Q 0.84, against 0.87 for 36 k-means regions and 0.92 for the 34 communities.
    - NMI with the communities: 0.69 for the catchments, 0.76 for k-means.

**18 · Which links matter?**

![Slide 18](../deck/previews/slide-18.jpg)

- **When:** "which links matter most?"
- **Numbers:**
    - By travel time, the busiest link carries 22% of shortest paths, against 2% in G(n, m) and 4–5% in the configuration models.
    - By road distance (the map), Pryzm to Victoria Centre carries 26%, the next city-centre links 16–17%, and each link from the station through the Meadows to Trent Bridge 13–14%.

**19 · P-space is a small world**

![Slide 19](../deck/previews/slide-19.jpg)

- **When:** "is it a small world?", "what about changing between routes?"
- **Numbers:**
    - L-space: paths 4.3 × random and clustering 29 × random, so not a small world.
    - P-space (101,762 links; each route a clique): paths 1.37 × random and clustering 16 ×, a small world, with 1.68 changes on average.

**20 · References**

![Slide 20](../deck/previews/slide-20.jpg)

- **When:** "where does that come from?"
- Their details were checked online on 6 December (section 9). You still need to check each one yourself.

## 4. Numbers to know

**The data and the graph**

- NCT timetable (GTFS) downloaded 23 Nov 2026; service day Wednesday 25 Nov 2026: 4,966 trips on 95 routes.
- 2,414 stop points are served; 1,848 share their name with another. Median distance to the nearest same-name point **36.7 m** (middle half 19–66 m).
- Same-name points within 35 m merged: **1,964 stops**. Consecutive stops on a trip joined: **2,474 links**.
- Mean degree 2m/n = **2.52**, largest 10. Degree 2: **67.4%** (1,323 stops); degree 1: 0.6%; degree 3: 18.7%. Variance of the degrees 0.94.
- Poisson with mean 2.52: degree 0 **8.1%**, degree 1 20.3%, degree 2 **25.6%**.
- One direction only: **2,261 links (91%)**; 213 both ways. As arcs: 2,687, in 8 strongly connected pieces, the largest with 1,957 stops.
- Rounded minutes: **20%** of links showed 0 s; after smoothing **0.3%** are under 10 s; median speed 21 km/h.
- Walking links: **16,334**, up to 10 minutes (800 m) along OpenStreetMap paths.
- Mean journey: **32.3 min** (slide 3); 44.1 min in the direction of travel (backup 10), 34.9 min with walking (no waiting).

**Paths and betweenness**

- Mean shortest path: **34.2 stops, 32.3 min, 13.7 km** (undirected, no waiting).
- Diameter: **102 stops** (Loughborough Endowed Schools to Miners Welfare, county route 747); **102 min, 63.7 km** (Loughborough to Fernwood, near Newark).
- Betweenness by travel time: Western Blvd, Bluecoat School **0.255**; Valley Rd 0.224; Western Blvd, Chalfont Drive 0.223; Trent Bridge **0.188**.
- Busiest stops: Woodborough Rd by Victoria Centre **999 buses a day**, Forest Rd 702, Victoria Centre J1 696; betweenness **0.02 or less**. Top ring-road stop: 65 buses a day.
- Spearman with buses a day **0.25**; with the first look's ranking 0.91; with distance from the centre −0.12. Gini 0.70. 155 stops have betweenness 0.
- Edge betweenness: top link **22%** of shortest paths by time (random 2%, 4–5%). By road distance, Pryzm to Victoria Centre 26%.

**Random graphs**

- G(n, m): n = 1,964, m = 2,474, p = m/C(n, 2) = 0.0012834. 179 pieces; the largest holds 90% of stops. Expected stops with no links: 158.
- Σk² = 14,312, so ⟨k²⟩ = 7.29; **ν = Σk(k − 1)/Σk = 1.89**; κ = ⟨k²⟩/⟨k⟩ = 2.89.
- Stub matching: self-loops **0.946** (simulated 0.942), double links **0.895** (0.889), P(simple) e^(−ν/2−ν²/4) = **0.159** (0.161), from 20,000 runs. Variances 0.943 and 0.887, close to the means, as a Poisson count needs.
- P-space: ν = 143.5, so P(simple) ≈ 10^(−2,268).
- Edge swaps: 10 swaps per link (24,740 per sample), 10 samples. Estimate: an original link survives t swaps per link with chance at most e^(−2t); measured 14.0% after one swap per link, against e^(−2) = 13.5%. networkx favours no graph by more than 0.22%.

**Real against random** (real / G(n, m) / configuration)

- Mean path: 34.2 / 7.9 / 10.8 stops; 32.3 / 7.0 / 9.8–9.9 min. Diameter: 102 / 19 / 24–26.
- Clustering: 0.028 / 0.0010 / 0.0004–0.0007 (transitivity 0.035). Triangles: 54, against estimates of 2.7 and 1.1.
- Top link: 22% / 2% / 4–5%.
- Algebraic connectivity: 0.0008 / 0.050 / 0.032–0.033.
- Random failures to halve: **14%** (14.1%) / 30% / **28%**; theory 28.2%. Collapse f_c = 1 − 1/(κ − 1) = **0.47**.
- Targeted: highest degree first 2.3% (random 11–13%); highest betweenness first 9.4% (16–17%).
- Tram test (not in the talk): the halving point rises from 14.0% to 16.3–17.4%.
- P-space: 101,762 links; **1.68 changes** on average, at most 4; paths 1.37 × random, clustering 16 × random. Against route shuffles: 1.38 ×, 1.23 ×.

**Communities**

- Louvain: **34 communities, Q = 0.921**; Leiden 35, Q = 0.925; agreement NMI 0.91. Louvain levels in one run: 1,964 → 775 → 291 → 86 → 36 → 34.
- Random graphs: Q **0.719** (G(n, m)) and **0.781** (configuration); Louvain and Leiden disagree there (NMI 0.53–0.58).
- Walking links: 25 communities, Q 0.870, NMI 0.79. Directed check: 31 communities, NMI 0.84.
- Colour lines: 15 colours + "no colour" (505 stops) = 16 parts. **Q 0.768**; k-means 16 **0.858**; Louvain 16 **0.900**. Links inside 87.3% (chance 10.5%); communities 95.6% (3.6%).
- **NMI 0.57**, ARI 0.19. 12 of 15 colours have 5+ stops in each of 3+ communities; 22 of 34 communities have 5+ stops on each of 2+ lines; orange touches 10 communities. **313** links join two lines, **108** join two communities (4.4%).
- Each uncoloured route its own class: 37 parts, Q 0.803. Weighted by buses a day: colour lines 0.810, weighted communities 0.904, k-means 16 0.792.
- Commuting zones (2011, 32,899 bus commuters between 84 MSOAs): 5 zones, **Q 0.697**; k-means 5 **0.606**; Louvain 5 **0.747**. NMI with communities 0.47, with colour lines 0.34. On the commuting graph itself: Q 0.107.
- Workplace catchments (36 destinations, zones with 750+ commuters): **Q 0.836**; k-means 36 0.872; NMI with the communities 0.69 against 0.76.
- Districts (7): Q 0.637 (97% of links inside, 33% by chance). MSOAs (83): Q 0.759.
- Quotient graph: 34 vertices, 61 edges, Q kept exactly (0.9207); city centre betweenness 0.40. Four areas hang on a single link: Newark and Balderton, East Leake and Stanford on Soar, Calverton, Southwell.

## 5. The maths, step by step

Each result is proved here, proved in the answers sheet (note number given), or cited. Estimates are labelled.

### 5.1 Degrees and the Poisson distribution

- **Handshake lemma.** Every link has two ends, and adding up the degrees counts each end once, so Σ kᵢ = 2m. Hence ⟨k⟩ = 2m/n = 4,948/1,964 = 2.52.
- **One stop's degree in a random graph.** In G(n, p) each of the other n − 1 stops is linked to it with chance p, independently, so its degree is Binomial(n − 1, p). In G(n, m) it is hypergeometric (m pairs drawn from C(n, 2), of which n − 1 touch the stop), which is closer still.
- **The Poisson limit** (proof). Put p = λ/(n − 1) and let n grow:
    - C(n − 1, k)/(n − 1)^k → 1/k!, since there are k factors each close to n − 1, divided by k!;
    - (1 − λ/(n − 1))^(n − 1 − k) → e^(−λ).
    - So the binomial probability tends to p_k = e^(−λ) λ^k / k!.
- With λ = 2.52: p₀ = e^(−2.52) = 0.080, p₁ = λp₀ = 0.203, p₂ = (λ/2)p₁ = 0.256. Nottingham: 0%, 0.6%, 67.4%.
- **Expected stops with no links** (proof). Each stop has none with chance (1 − p)^(n − 1) = 0.080. By linearity of expectation, the expected number is n × 0.080 = 158.
- **Under-dispersion.** A Poisson's variance equals its mean, 2.52. Nottingham's degrees have mean 2.52 and variance 0.94: squeezed onto 2.

### 5.2 Shortest paths, the diameter and betweenness

- d(s, t) is the length of a shortest path: Dijkstra's algorithm with travel times, breadth-first search in stops. Mean path L = the average of d(s, t) over pairs; diameter D = the largest.
- **Betweenness** (Freeman 1977): b(v) = Σ over pairs s, t of other stops of σ_st(v)/σ_st, divided by C(n − 1, 2), the number of such pairs. σ_st counts shortest s–t paths, σ_st(v) those through v. Each pair adds at most 1, so b(v) lies between 0 and 1. With travel times, ties are rare, so b(v) is about the share of pairs whose quickest route passes through v.
- **Worked example.** In a path a–b–c–d–e, the middle vertex c lies on the shortest paths of the 4 pairs with one end on each side, out of C(4, 2) = 6 pairs of other vertices, so b(c) = 4/6 = 0.67.
- **Brandes' algorithm** (Brandes 2001): one shortest-path search from each source s, then add the shares backwards along the search tree. Time of order nm + n² log n.
- **Spearman's ρ** is the ordinary (Pearson) correlation of the two rankings, where tied stops share the average of their ranks:

  ρ = Σ (Rᵢ − R̄)(Sᵢ − S̄) / √( Σ (Rᵢ − R̄)² · Σ (Sᵢ − S̄)² ).

  **The shortcut, and why it needs no ties** (proof). Without ties each ranking is 1, …, n, so Σ (Rᵢ − R̄)² = Σ (Sᵢ − S̄)² = n(n² − 1)/12. With dᵢ = Rᵢ − Sᵢ,

  Σ dᵢ² = Σ (Rᵢ − R̄)² + Σ (Sᵢ − S̄)² − 2 Σ (Rᵢ − R̄)(Sᵢ − S̄) = n(n² − 1)/6 − 2 Σ (Rᵢ − R̄)(Sᵢ − S̄),

  so ρ = 1 − 6 Σ dᵢ² / (n(n² − 1)). With ties, the averaged ranks have a smaller spread than 1, …, n, so the shortcut is wrong. Here 155 stops tie at betweenness 0, so the deck uses the ordinary correlation of the average ranks.
- **Gini** of betweenness: G = Σᵢ (2i − n − 1) x₍ᵢ₎ / (n Σ x), with x sorted from smallest to largest. 0 = all equal; near 1 = a few stops carry everything. Nottingham: 0.70.

### 5.3 G(n, m)

- Uniform over all graphs with n vertices and m edges: choose m of the C(n, 2) pairs at random. Every sample has Σk = 2m, so the mean degree is exactly 2.52 (5.1). G(n, p) joins each pair independently with chance p, so m varies.
- **Giant component.** For Poisson degrees ⟨k²⟩ = λ + λ², so ν = ⟨k²⟩/⟨k⟩ − 1 = λ (5.4), and Molloy and Reed's condition ν > 1 (5.6) becomes ⟨k⟩ > 1. Here 2.52 > 1, and the largest piece holds 90% of stops.
- **Triangles** (proof in G(n, p)). Each of the C(n, 3) triples is a triangle with chance p³, so by linearity E[T] = C(n, 3) p³ ≈ (np)³/6 = ⟨k⟩³/6 = 2.7. In G(n, m) this is an **estimate**. Nottingham has 54.
- **Clustering**, **estimate**: two neighbours of a stop are linked only by chance, p ≈ ⟨k⟩/n = 0.0013 (simulated 0.0010).
- **Typical distance**, **estimate**: the stops within d links grow like ⟨k⟩^d, so about ln n / ln⟨k⟩ = ln 1,964 / ln 2.52 ≈ 8.2 links reach everyone (simulated mean 7.9).

### 5.4 The configuration model by stub matching

Give stop v k_v stubs (2m = 4,948 in total) and pair the stubs uniformly at random. Every stop keeps exactly k_v link ends, so every degree is kept. Proofs in notes 5 and 7.

- **Number of pairings:** (2m − 1)(2m − 3) ⋯ 3 · 1. The first stub has 2m − 1 possible partners, the next unpaired stub 2m − 3, and so on.
- **Self-loops, exact mean.** By symmetry a given pair of stubs is matched together with chance 1/(2m − 1). Stop v has C(k_v, 2) pairs of its own stubs, so E[loops] = Σ_v C(k_v, 2)/(2m − 1) = 4,682/4,947 = 0.946. A self-loop uses two of v's stubs, so it adds 2 to v's degree.
- **Double links, exact mean.** Choose 2 stubs at u and 2 at v: there are 2 ways to pair them across, and a given 2 pairs are both matched with chance 1/((2m − 1)(2m − 3)). So E[double links] = Σ_{u<v} 2 C(k_u, 2) C(k_v, 2) / ((2m − 1)(2m − 3)) = 0.895.
- **ν, the mean excess degree.** Follow a random link to its end: a stop of degree k is reached with chance k p_k / ⟨k⟩ (k times as often as a stop of degree 1), and it has k − 1 links onwards. So the mean is ν = Σ k(k − 1) p_k / ⟨k⟩ = ⟨k²⟩/⟨k⟩ − 1 = 7.29/2.52 − 1 = 1.89. For large n the two means above are ν/2 and ν²/4.
- **The friendship paradox** (proof). The mean degree of the stop at the end of a random link is ⟨k²⟩/⟨k⟩ = ⟨k⟩ + Var(k)/⟨k⟩ ≥ ⟨k⟩: neighbours have more links on average.
- **Poisson limit** (cited: van der Hofstad 2017, ch. 7). For large n, with bounded ⟨k²⟩, the numbers of loops and double links tend to independent Poisson variables with means ν/2 and ν²/4. So P(simple) → e^(−ν/2 − ν²/4) = e^(−1.841) = 0.159. Simulated: 0.161, with variances 0.943 and 0.887, close to the means.
- **Rejection gives exactly uniform simple graphs** (proof). Fix a simple graph G with the right degrees. A pairing gives G exactly when, at every stop v, its k_v stubs are handed one each to its k_v links: k_v! ways at each stop, and different choices give different pairings, because every link at v goes to a different neighbour. So exactly Π_v k_v! pairings give G, the same number for every simple G. All pairings are equally likely, so all simple graphs are too. Deleting the loops and double links instead would change the degrees.

### 5.5 The edge-swap Markov chain

A step picks two links a–b and c–d at random and rewires them to a–d and c–b. If that makes a loop or a double link, the swap is skipped. Each of a, b, c, d loses one link and gains one, so degrees never change. The states are the simple graphs with Nottingham's degrees, a finite set. Full proofs in note 5.

- **The uniform distribution is stationary** (proof). If a swap turns G into G′, the swap back turns G′ into G, and both graphs have the same m links, so P(G → G′) = P(G′ → G). With π(G) = 1/N for all N graphs, Σ_G π(G) P(G → G′) = (1/N) Σ_G P(G′ → G) = 1/N = π(G′).
- **Aperiodic** (proof). The chain can return to a graph in 2 steps (a swap and the swap back) and in 3 steps ({ab, cd} → {ad, cb} → {ac, bd} → {ab, cd}, for two links with no other links among a, b, c, d, which every graph here has). gcd(2, 3) = 1.
- **Irreducible** (proof, the idea behind the Havel–Hakimi test). Take v, the stop of largest degree, and S, the k_v stops that come next in a fixed order by degree. From any graph, swaps can make v's neighbours exactly S, one swap at a time; then set v aside and repeat on the rest. So every graph can be swapped into one fixed graph G*, and since a swap can always be undone, any graph can reach any other.
- **Convergence** (cited: Norris 1997, Theorem 1.8.3). A finite chain that is irreducible and aperiodic tends to its stationary distribution from any start. So the swaps sample uniformly in the long run.
- **The software** (proof in note 5). networkx counts only the swaps that go ahead. That chain favours a graph G in proportion to 1 − r(G), its chance of a successful swap. For these degrees 0.0019 ≤ r(G) ≤ 0.0041 for every graph, so no graph is favoured by more than 0.22%.
- **How many swaps**, **estimate**. A swap picks 2 of the m links, so a given original link is untouched after tm swaps with chance (1 − 2/m)^(tm) ≤ e^(−2t). With 10 swaps per link, e^(−20) ≈ 2 × 10⁻⁹. Measured: 14.0% of links untouched after one swap per link, against e^(−2) = 13.5%.

### 5.6 Random failures: percolation by generating functions

G₀(x) = Σ p_k x^k and G₁(x) = G₀′(x)/G₀′(1), the generating function of the excess degree. Keep each stop with chance q = 1 − f. Let u be the chance that a link does not lead to the giant component. Then (Callaway et al. 2000)

u = 1 − q + q G₁(u), and the giant component's share is S = q [1 − G₀(u)].

- **Collapse.** The giant component vanishes when q G₁′(1) = 1. Since G₁′(1) = Σ k(k − 1)p_k / ⟨k⟩ = ν = κ − 1, the critical q is 1/(κ − 1), so f_c = 1 − 1/(κ − 1) = 1 − 1/1.89 = 0.47 (Cohen et al. 2000).
- **Halving.** Solving for S = ½ gives f = 28.2%. The rewired copies halve at 28.1–28.2%; the real network at 14.1%.
- **Molloy and Reed** (1995): a giant component exists exactly when Σ k(k − 2) p_k > 0, that is ⟨k²⟩ > 2⟨k⟩, κ > 2, or ν > 1. Branching-process view: each link explored leads to ν new links on average, so the exploration grows when ν > 1.

### 5.7 Algebraic connectivity

- The Laplacian is L = D − A. For any vector x, xᵀLx = Σ over links ij of (xᵢ − xⱼ)² (proof: expand, using that stop i appears in kᵢ links).
- **λ₂ = 0 exactly when the graph is disconnected** (proof). xᵀLx = 0 only when x is constant along every link, so constant on each piece. So 0 has one independent eigenvector per piece, and λ₂ = 0 exactly when there are two or more pieces.
- **Small λ₂ means close to falling apart** (proof of one direction). λ₂ is the minimum of xᵀLx / xᵀx over x orthogonal to (1, …, 1): write x in L's orthonormal eigenvectors (the spectral theorem), and the quotient is a weighted average of the eigenvalues other than the first. Split the stops into A and B and take x = 1/|A| on A and −1/|B| on B: then λ₂ ≤ e(A, B) · n / (|A||B|), where e(A, B) is the number of links across. Few links across a cut force λ₂ to be small.
- Real 0.0008, G(n, m) 0.050, configuration 0.032–0.033 (largest piece).

### 5.8 Modularity, Louvain and the quotient graph

- **Two forms of Q** (proof in note 9). Q = (1/2m) Σᵢⱼ [Aᵢⱼ − kᵢkⱼ/2m] δ(cᵢ, cⱼ). Inside community c, Σ Aᵢⱼ = 2l_c (each inside link counted twice) and Σ kᵢkⱼ = d_c², so Q = Σ_c [ l_c/m − (d_c/2m)² ]: the share of links inside minus the share expected if the links were rewired keeping the degrees.
- **Example.** Two triangles joined by one link: m = 7, each triangle has l = 3, d = 7, so Q = 2 (3/7 − 1/4) = 0.357.
- **Louvain** (Blondel et al. 2008):
    1. Move single stops to the neighbouring community with the largest gain in Q until no move helps. Moving a lone stop i into C gains ΔQ = k_{i,C}/m − k_i d_C/(2m²), where k_{i,C} is its number of links into C (proof in note 12).
    2. Collapse each community into one vertex (the quotient graph, with self-loops), and repeat.
- **Resolution.** Q_γ = Σ_c [ l_c/m − γ (d_c/2m)² ]; γ < 1 gives fewer, bigger communities. That is how Louvain is forced to 16 or 5 communities.
- **Leiden** (Traag et al. 2019) adds a refinement step that guarantees connected communities.
- **The quotient graph keeps Q** (proof). Vertex c has a self-loop of weight l_c, which counts twice in its strength, so its strength is 2l_c + Σ_d e_cd = d_c. The total weight is Σ_c l_c + Σ_{c<d} e_cd = m. With every quotient vertex in its own community, Q = Σ_c [ l_c/m − (d_c/2m)² ], the same sum.
- **Merge gain and the resolution limit** (proof). Merging c and d gives l = l_c + l_d + e_cd and d = d_c + d_d, so ΔQ = e_cd/m − [(d_c + d_d)² − d_c² − d_d²]/(4m²) = e_cd/m − d_c d_d/(2m²). With one link and d_c = d_d = d, merging helps when d² < 2m = 4,948, that is d < 70, about 28 stops each. The threshold depends on the whole network's m: Fortunato and Barthélemy's resolution limit.

### 5.9 Comparing two splits: NMI and ARI

- NMI(X, Y) = 2 I(X; Y) / (H(X) + H(Y)) (Danon et al. 2005), with H the entropy of a split's group sizes and I the mutual information. 1: identical splits; 0: independent.
- ARI (Hubert and Arabie 1985): the share of pairs of stops that both splits put together, or both put apart, corrected so that chance scores 0 and identical splits score 1.
- **Why few parts score low** (proof). With K parts, the shares x_c = d_c/2m add up to 1, so by Cauchy–Schwarz Σ x_c² ≥ 1/K, and Q ≤ 1 − 1/K. Uneven parts push the chance term higher still: the 7 districts could reach 0.857, but Nottingham city is half the network, so chance alone puts 33% inside and Q = 0.64. So splits are compared at the same number of parts.

### 5.10 Waiting time (for the plan)

- **Mean wait** (proof by length-biased sampling). Arrive at a random time. A gap of length H is landed in with chance proportional to H, and inside it the mean wait is H/2. So E[W] = E[H · H/2] / E[H] = E[H²] / (2E[H]).
- Since E[H²] = Var(H) + E[H]², E[W] = E[H]/2 + Var(H)/(2E[H]) ≥ E[H]/2: regular buses give half the gap, and any irregularity adds to it (the inspection paradox). Completely random buses (exponential gaps, E[H²] = 2E[H]²) give the whole mean gap.
- Example: gaps alternating 5 and 15 minutes give 125/20 = 6.25 minutes, not 5.

## 6. Question bank

*Written from your flight notes.* The questions you are likely to get are about why the graph is the way it is, why you looked at something, and "have you looked at...?". Every answer is written to be said out loud: a clear first sentence, one number, and a backup slide where there is one. The drill episode reads them in this order.

### Why the graph looks the way it does

**Q1. Why do most stops have exactly two neighbours?**

A stop sits on a road, so a bus arrives from the stop before and leaves to the stop after. Only junctions, termini and interchanges have more. So 67% of stops have two neighbours, and the degrees have a variance of only 0.94, against 2.52 for the Poisson degrees of a random graph with the same links.

**Q2. Why does the random graph have stops with no links at all?**

In G(n, m) the 2,474 links land on random pairs, so some stops get none by chance: about 8%, or 158 stops. A real stop exists because a bus calls there, so it always has a link. That is why the random graph is a baseline to compare with, not a model of a bus network.

**Q3. Why is the diameter so long?**

Because the network is chains along roads. The diameter, 102 stops, joins the far ends of two long routes: Loughborough Endowed Schools on route 1, and Miners Welfare on county route 747. It depends on those outlying routes, so the average shortest path, 34.2 stops or about 32 minutes, is the more robust number.

**Q4. Why do the ring road and Trent Bridge carry so many shortest paths?**

The outer ring road, the A6514, is the quick way between suburbs that avoids the centre, and Trent Bridge is the main way over the river to the south. A quarter of all shortest paths pass through Western Boulevard, and a fifth over Trent Bridge. There is also a catch: routes end at different city-centre stops that no bus joins, so in the bus-only graph some paths go round by the ring road. From Clifton Library, Victoria Centre W1 is 24 stops away but J1 is 43. The walking layer will fix that.

**Q5. Why are the busiest stops not the most central?**

Betweenness counts where shortest paths could go; buses a day count where NCT runs its buses. With no waiting time, a link with 65 buses a day counts as fast as one with 1,000, which flatters the ring road. So the rank correlation is only 0.25. Adding waiting times is next, and should pull betweenness towards the busy corridors.

**Q6. Why are the real paths so much longer than in random graphs?**

As an estimate: in a random graph the number of stops within d links grows exponentially, by a factor of about 2.5 at each step in G(n, m), or ν = 1.9 with the same degrees, so 8 to 11 links reach everyone. Along roads it grows like a line, or like the area of a map, so paths grow more like the square root of n, about 44. Hence 34.2 stops, against 7.9 and 10.8.

**Q7. Why does Nottingham have far more triangles than chance?**

Buses loop round at termini, in estates and at park and ride sites, and each loop closes triangles: Clifton's Lark Hill, Arnold High Street, Queens Drive Park and Ride. Nottingham has 54 triangles, where a random graph would have about 3, or about 1 with the same degrees. Clustering is 0.028, against 0.001 or less.

**Q8. Why does the real network fall apart faster under random failures?**

It halves after 14% of stops fail, against 28% for random graphs with exactly the same degrees. Same degrees, so the cause is the wiring: links follow roads in corridors joined at a few points, so there are few ways round a failure. The two-neighbour chains are not the reason; they are no longer than in the rewired copies.

**Q9. Why do random graphs also have high modularity?**

Sparse graphs, with a mean degree of 2.52, can always be cut into chunks with few links between them, even at random. The best split of a random graph reaches 0.72 to 0.78. That is why I compare Q with random graphs, and with other splits of the same size, and never read 0.92 on its own.

**Q10. Why don't the communities follow NCT's colour lines?**

A colour line is a corridor brand: it runs out from the centre through several areas. A community is an area. Orange, routes 34 to 36, has stops in 10 communities. So with 16 parts the colour lines score 0.77, below plain distance at 0.86 and Louvain at 0.90.

**Q11. Why is the city centre not the most central place?**

Betweenness has almost no relation with distance from the centre: the rank correlation is minus 0.12. Most routes start or end in the centre, at different stops that no bus joins, so the centre is a set of termini rather than one through junction. The walking layer joins those stops up, which is why it comes first.

### Why I did it this way

**Q12. Why treat the network as undirected, when 91% of links are one way?**

The talk asks about shape: which stops are joined. Most one-way links are one side of a road: for half of them the buses back run between the same-name stops across the road, and for 80% between stops within 150 metres. I checked the directed version: 31 communities, agreeing with the 34 at an NMI of 0.84, and the same corridors at the top of betweenness. Direction matters for journey times, 44 minutes against 32, and that is next.

**Q13. Why merge stops with the same name within 35 metres?**

A passenger thinks of both sides of a road as one place. 35 metres is about the median distance from a stop point to its nearest point with the same name, 36.7 metres, so it joins stops that face each other and keeps staggered ones apart. Unmerged, a two-way road is two strands, so triangles almost vanish, with clustering 0.007. From 35 to 200 metres the diameter stays 102 stops.

**Q14. Why weight the links by scheduled minutes, and why smooth them?**

Shortest paths should follow travel time, not the number of stops. The timetable gives whole minutes, so 20% of links came out as zero seconds. I spread each trip's minutes along the road distance, which leaves 0.3% under ten seconds, and a median speed of 21 km an hour.

**Q15. Why compare with random graphs at all?**

To know which features are special. A random graph with the same size, or with the same degrees, shows what you would get by chance from those ingredients. Anything that still differs comes from where the links go, which for buses means geography.

**Q16. Why G(n, m) and not G(n, p)?**

G(n, m) has exactly the same number of links as Nottingham, so the mean degree is exactly 2.52 in every sample. Differences then come from where the links go, not from how many there are. For large n the two models behave almost the same.

**Q17. Why two versions of the configuration model?**

They check each other. Stub matching has exact theory, but it can make self-loops and double links, so I keep only the simple graphs, about one in six. Edge swaps always stay simple, and because each swap is as likely as the swap back they sample uniformly in the long run. Their results agree: a mean path of 10.8 stops either way.

**Q18. Why compare with a Poisson distribution, not a binomial?**

The degree really is binomial, but with 1,963 possible neighbours, each with a chance of 0.0013, it is the same as the Poisson with the same mean to within 0.0002. The Poisson needs one number, the mean, and it is what the theory uses.

**Q19. Why Spearman's rank correlation and not Pearson's?**

Betweenness and buses a day are both very skewed: a few stops carry most of the paths, or most of the buses. Pearson's correlation would be driven by those few stops. Ranks treat every stop equally, and tied stops, like the 155 with betweenness zero, share the average rank.

**Q20. Why Louvain, and not Girvan and Newman's method?**

Girvan and Newman cut the most-between link and recompute betweenness after every cut, which is slow, and it does not maximise Q directly. Louvain maximises Q fast and is the standard. As a check, Leiden, which guarantees connected communities, finds 35 communities with Q 0.925, and agrees with Louvain at an NMI of 0.91.

**Q21. Why compare with NCT's colour lines?**

They are the operator's own grouping of its routes, public in the colour codes of the timetable file. So they give a real-world split to test the communities against, and a practical question: does the branding follow the network's structure?

**Q22. Why compare splits at the same number of parts?**

Q depends on the number and size of the parts: a few big parts score lower, because more links fall inside them by chance. With K parts Q is at most 1 − 1/K. So I compare each real-world split with Louvain and k-means forced to the same number of parts. With 16 parts that is 0.90 and 0.86, against 0.77 for the colour lines.

**Q23. Why stops as vertices, rather than routes?**

Stops are where people get on and off, so the stop graph, L-space, is the physical network. The route graph, P-space, answers a different question: how many changes a journey needs. That is 1.68 on average, so route to route it is a small world.

**Q24. Why one weekday?**

A weekday carries the main service, and the stop-to-stop links barely change from one weekday to the next. Wednesday the twenty-fifth of November is a normal term-time day. Time of day and weekends come with the waiting times, which are next.

**Q25. Why 2011 census data, not 2021?**

Census 2021 was taken during a lockdown, so the ONS advises care with its travel-to-work data. 2011 is the latest normal picture of commuting.

### Have you looked at...?

**Q26. Have you included walking between stops?**

Yes, it is built: 16,334 walking links between stops up to ten minutes apart, measured along OpenStreetMap paths. In first results neighbouring communities merge, from 34 to 25, and respecting the direction of travel, walking across the road cuts the mean journey from 44 to 35 minutes. Adding it fully is the first next step.

**Q27. Have you looked at waiting and transfer times?**

Not yet; it is next. If the gaps between buses are H, the expected wait is the mean of H squared over twice the mean of H: half the gap if the buses are regular, and more the more irregular they are. That will penalise thinly served links like the ring road.

**Q28. Have you looked at the tram?**

Not in the talk. Walking comes first, because it touches every stop, while the tram adds one corridor. An early test did add the NET tram: it raised the point where random failures halve the network from 14% to about 17%. It could come back as a further layer.

**Q29. Have you looked at other operators, like trentbarton?**

Not yet. The open timetable has NCT plus some county and Centrebus routes, so trentbarton is missing, which matters for places like Stapleford. The national Bus Open Data Service has every operator, and adding it would mainly change the outer parts of the network.

**Q30. Have you looked at the directed version?**

As a check, yes. Directed Louvain gives 31 communities, which agree with the undirected 34 at an NMI of 0.84, and directed betweenness picks out the same corridors. The maths in the talk is about the undirected graph; direction belongs with journey times, which are next.

**Q31. Have you looked at what happens if a stop or a road closes?**

For random failures, yes: half the network is cut off after 14% of stops fail, against 28% for random graphs. Removing the highest-degree stops halves it after only 2%, and the highest-betweenness stops after 9%. Closing real corridors, like Trent Bridge or the ring road, is next.

**Q32. Have you looked at passenger numbers?**

There are no public passenger counts by stop, so I use buses a day for the supply, and the 2011 census commuting flows for the demand. Comparing the two is part of the next step on communities.

**Q33. Have you looked at where people commute or work?**

Yes, as first results. Bus commuting between census areas gives five zones. On the bus graph they score 0.70, between plain distance and Louvain with five parts, but on the commuting graph itself they are weak, because the flows converge on the city centre. The catchments of the 36 main workplace zones score 0.84, against 0.92 for the communities.

**Q34. Have you tried other community methods?**

Leiden agrees with Louvain, at an NMI of 0.91. Weighting the links by buses a day gives 32 communities with a weighted Q of 0.90. And k-means on the stops' coordinates gives the plain-distance baseline. Other families, such as spectral methods, would be a further comparison.

**Q35. Have you compared Nottingham with other cities?**

Not yet. Von Ferber and colleagues compared several cities' public transport networks with these same stop-to-stop and route-to-route measures, so the same comparison would place Nottingham among them.

**Q36. Have you proved the results you use?**

The ones the talk relies on are written out in my notes: the expected numbers of loops and double links, that rejection gives uniform graphs, that the swap chain reaches every graph with the right degrees, and that the quotient graph keeps Q exactly. The Poisson limit I cite, from van der Hofstad's book. Writing them up properly is the last next step.

### What it means

**Q37. What does this mean for NCT?**

Two things. Stops with high betweenness but few buses, like the ring road, are where a closure hurts the most journeys. And the 108 links between communities, 4% of all links, are where journeys between areas must go, so they are natural places for interchanges. Four areas hang on a single link in this timetable.

**Q38. Could the communities make the buses more efficient?**

They show the network's natural areas and the few links between them, not its efficiency: that needs passenger demand and costs. They could define the areas for a design with trunk routes between areas and local routes inside them. A measurable next step is the share of bus commuters whose journeys stay inside one community.

**Q39. What is the most surprising result?**

That the central stops are not the busy ones. A quarter of all quickest journeys pass through one ring-road stop with 65 buses a day, while the busiest stop, with 999 buses a day, carries almost none.

**Q40. What is the main limitation?**

There is no waiting or transfer time, so changing buses is free and thinly served links look too good. And it is one weekday of one operator's timetable. So the results are about the network's structure, not yet about passengers' journeys.

**Q41. What did you do beyond what your supervisor asked?**

I checked the stub-matching theory against twenty thousand simulations, fixed the rounded timetable times, and measured the merge distance from the data. I tested the communities against NCT's colour lines and the census commuting zones, and scored every split against plain distance with the same number of parts. And I checked that direction does not change the findings.

**Q42. Why does this matter outside the dissertation?**

It shows where the network is vulnerable, and that the branding does not follow the network's structure. The same methods work for any network: finding the bottlenecks and the natural groups in IT systems, supply chains or customer data.

## 7. Self-test and exercises

### 7.1 Quick recall (answers in section 4)

1. How many stops, links and trips? What merge rule gives the stops?
2. What share of stops have degree 2, and what does Poisson give?
3. The diameter in stops, minutes and km, and its two ends?
4. The mean shortest path in stops and minutes?
5. The betweenness of the top ring-road stop and of Trent Bridge?
6. Buses a day and betweenness at the busiest stop? The Spearman correlation?
7. ν, and the expected self-loops and double links?
8. P(simple): theory and simulation?
9. Mean path and diameter in G(n, m) and the configuration model?
10. Share of stops removed to halve the network: real, rewired, theory?
11. Average number of changes in P-space?
12. Q of the communities, and the best Q in random graphs?
13. Q of the colour lines, k-means with 16 parts, and Louvain with 16?
14. Q of the commuting zones, k-means with 5, and Louvain with 5?
15. NMI between the colour lines and the communities? Links joining two lines against two communities?

### 7.2 Exercises on paper

1. Show that the mean degree is 2m/n, and compute it for Nottingham.
2. With λ = 2.52, compute p₀, p₁ and p₂ for Poisson(λ), and compare with 0%, 0.6% and 67.4%.
3. A graph has degrees 3, 3, 2, 2, 2, 2, 1, 1. Compute m, ν, the exact expected numbers of self-loops and double links under stub matching, and the Poisson estimate of P(simple).
4. Compute Q for two triangles joined by one link, and for a path of six vertices split into two halves of three.
5. Compute the normalised betweenness of each vertex of a path with five vertices.
6. Prove that the quotient graph, with every vertex on its own, has the same Q as the original partition.
7. Using κ = 2.89, compute the collapse point f_c. What is ν?
8. Two communities with the same total degree d are joined by one link in a network with m = 2,474. For which d does merging them increase Q?
9. With m = 2,474 links and 10m swaps, estimate how many original links survive untouched.
10. Buses come with gaps alternating 5 and 15 minutes. Find the mean wait, and compare with regular buses every 10 minutes.
11. Show that without ties Spearman's ρ equals 1 − 6Σd²/(n(n² − 1)). Why does this fail with ties?
12. Show that a split into K parts has Q ≤ 1 − 1/K. What is the bound for the 7 districts, and why is their Q only 0.64?

### 7.3 Answers to the exercises

1. Each link adds 1 to the degree of each of its two ends, so Σk = 2m and ⟨k⟩ = 2m/n = 4,948/1,964 = 2.52.
2. p₀ = e^(−2.52) = 0.080, p₁ = 0.203, p₂ = 0.256. Real: 0%, 0.6%, 67.4%.
3. Σk = 16, so m = 8. Σk(k − 1) = 6 + 6 + 2 + 2 + 2 + 2 + 0 + 0 = 20, so ν = 20/16 = 1.25. Exact E[loops] = Σ C(k, 2)/(2m − 1) = 10/15 = 0.67 (ν/2 = 0.625). Exact E[double links]: the C(k, 2) are 3, 3, 1, 1, 1, 1, 0, 0, so Σ_{u<v} C(k_u, 2) C(k_v, 2) = (10² − 22)/2 = 39, and E = 2 × 39/(15 × 13) = 0.40 (ν²/4 = 0.39). P(simple) ≈ e^(−0.625 − 0.39) = 0.36 (rough for so small a graph).
4. Triangles: 2 × (3/7 − (7/14)²) = 0.357. Path of six (m = 5): each half has 2 links and total degree 1 + 2 + 2 = 5, so Q = 2 × (2/5 − (5/10)²) = 0.30.
5. For a–b–c–d–e there are C(4, 2) = 6 pairs of other vertices. b(a) = b(e) = 0; b(b) = b(d) = 3/6 = 0.5 (a with c, d, e); b(c) = 4/6 = 0.67.
6. See section 5.8: the self-loop gives l_c inside and counts twice in the strength, so the strength is d_c; the total weight is m; the terms match.
7. f_c = 1 − 1/(κ − 1) = 1 − 1/1.89 = 0.47. ν = κ − 1 = 1.89.
8. ΔQ = 1/m − d²/(2m²) > 0 when d² < 2m = 4,948, so d < 70.3: about 28 stops each at degree 2.52.
9. e^(−20) ≈ 2 × 10⁻⁹ per link (an estimate), so about 2,474 × 2 × 10⁻⁹ ≈ 5 × 10⁻⁶ links: none.
10. E[H] = 10, E[H²] = (25 + 225)/2 = 125, so the mean wait is 125/20 = 6.25 min, against 5 min for regular buses.
11. See section 5.2. Without ties both rankings are 1, …, n, with Σ(R − R̄)² = n(n² − 1)/12; expanding Σd² = Σ((R − R̄) − (S − S̄))² gives the formula. With ties the averaged ranks have a smaller sum of squares, so the n(n² − 1)/12 step is wrong.
12. The shares x_c = d_c/2m add up to 1, so Σ x_c² ≥ 1/K (Cauchy–Schwarz, or the variance of the x_c is at least 0), and Q ≤ Σ l_c/m − 1/K ≤ 1 − 1/K. Districts: 1 − 1/7 = 0.857. Their parts are very uneven (Nottingham city is half the network), so the chance term is 0.33, not 1/7, and Q = 0.97 − 0.33 = 0.64.

## 8. Caveats to say before you are asked

- No waiting or transfer time: changing buses is free in the model.
- Stop points with the same name within 35 m are one stop. Poles further apart stay separate: Trent Bridge's two poles are 43 m apart, one for each direction.
- Census flows are from 2011; the 2021 census was taken during a lockdown.
- Stops are placed in census areas by the nearest population-weighted centre, not by boundaries.
- Modularity is high for any sparse spatial graph, so every Q is compared with random graphs or with geographic splits of the same size.
- The timetable marks every time as approximate, so times between timing points are estimates.
- The colour names describe the timetable's colour codes; they are not NCT's official line names.
- The timetable is NCT's open feed, with some county and Centrebus routes; trentbarton and the tram are not in it.
- One weekday's timetable, Wednesday 25 November 2026: no evenings-only or weekend view yet.
- networkx's edge swaps are uniform to within 0.22%, not exactly (section 5.5).

## 9. References to check

Claude checked each reference's details online on 6 December: authors, year, title, journal, volume and pages, against a publisher or index record. That confirms each one exists and is cited correctly. It is not a reading of the papers, so **you still need to check every reference yourself** (NTU's rules). The table of what was checked, with links, is at the end of `Flight notes - answers.md`.

On the slides (slide 20):

- Blondel et al. (2008)
- Callaway et al. (2000)
- Cohen et al. (2000)
- Danon et al. (2005): check the author order against the published PDF
- Erdős and Rényi (1959)
- Fortunato and Barthélemy (2007)
- Fosdick et al. (2018)
- Freeman (1977)
- Girvan and Newman (2002)
- Hubert and Arabie (1985)
- Leicht and Newman (2008)
- Molloy and Reed (1995)
- Newman and Girvan (2004)
- Traag et al. (2019)
- van der Hofstad (2017)
- von Ferber et al. (2009)
- Watts and Strogatz (1998)

Full details are in `presentation/outline - 9 slides.md`.

In this pack, but not on the slides. Cite them only after checking them yourself:

- Brandes, U. (2001) 'A faster algorithm for betweenness centrality', *Journal of Mathematical Sociology*, 25(2), pp. 163–177. Details checked online. (Section 5.2)
- Norris, J. R. (1997) *Markov Chains*. Cambridge: Cambridge University Press. Theorem 1.8.3, the convergence theorem. **Only partly checked:** the book is standard, but the theorem's number was confirmed only through Aldous and Fill's notes, which cite it. Check the statement in the book. (Section 5.5)
