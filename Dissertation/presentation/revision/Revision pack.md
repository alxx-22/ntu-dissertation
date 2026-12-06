# Revision pack for Monday's talk

**Nottingham's bus network against random graphs** · Monday 7 December 2026 · 10 minutes plus 2–3 minutes of questions

*Updated on 6 December for the 9-slide deck and your flight notes.* This pack goes with the podcast in `podcast/`. It has:

- every slide, with a picture and what to say;
- the numbers to know;
- the maths, step by step;
- the likely questions, with model answers (the drill episode reads these);
- exercises to do on paper;
- the caveats and references.

Every number comes from the deck, its speaker notes and the `summary.md` files in `outputs/`. Your flight notes are answered one by one, with the maths in LaTeX, in `Flight notes - answers.md`, next to this pack.

## 1. Before Monday

- [ ] Put your name and your supervisor's on slide 1 of `presentation/Nottingham buses against random graphs - 9 slides.pptx`.
- [ ] Check every reference (section 9).
- [ ] Open the deck in PowerPoint and look at every slide. The pictures in this pack come from LibreOffice, which can wrap text slightly differently.
- [ ] Say the talk out loud once against a stopwatch. Aim for 9:30.
- [ ] Take the deck on a USB stick as well as online.

The podcast episodes:

- **Episodes 7 and 8 are new for the 9-slide deck:** the talk read through, and the question drill.
- **Episodes 1–6 were recorded for the 7-slide deck.** Their content is still right, but they use the old slide numbers (the table at the top of `Flight notes - answers.md` converts them). They also still mention the tram and the January dates, which the plan no longer has.

## 2. A plan for Sunday evening and Monday morning

| When | What |
| --- | --- |
| Sunday evening | Read `Flight notes - answers.md`. Notes 1, 3, 5, 7, 16 and 23 are the ones most likely to come up |
| Sunday evening | Episode 8, the question drill (about 25 minutes). Tick the questions you missed in section 6 and read their answers |
| Sunday evening | Go through section 3 against the deck, then say the talk once against a stopwatch |
| Monday morning | Episode 7, the talk read through (about 9 minutes). Then sections 3 and 8 once more |

## 3. The talk, slide by slide

**1 · Nottingham's bus network against random graphs · 0:25**

![Slide 1](../deck/previews/slide-01.jpg)

- **Say:** I turn NCT's timetable into a graph and ask which of its features are special against random graphs, and whether its communities follow NCT's colour lines.
- **Numbers:** 4,966 trips on 95 routes, Wednesday 25 November 2026.

**2 · From a bus timetable to a weighted graph · 1:10**

![Slide 2](../deck/previews/slide-02.jpg)

- **Say:**
    - A vertex is a stop: points with the same name within 200 m are merged.
    - A link joins consecutive stops on a trip.
    - Links are weighted by scheduled minutes, smoothed along the road.
    - The walking links are built and come next.
- **Numbers:**
    - 1,496 stops.
    - 1,911 links, 60% served one way only (treated as undirected; backup 10).
    - Links under 10 s: 26% → 0.3%.
    - 10,088 walking links of up to 10 minutes (800 m).

**3 · Long chains along roads · 1:10**

![Slide 3](../deck/previews/slide-03.jpg)

- **Say:**
    - 63% of stops have two neighbours: chains along roads.
    - A random graph's degrees are binomial, which is Poisson in the limit.
    - The longest shortest path is 102 stops.
- **Numbers:**
    - Mean degree 2.55, at most 9.
    - Poisson: 25% of stops with two neighbours, 8% with none.
    - The binomial and the Poisson differ by at most 0.0002.
    - Diameter 102 stops, Loughborough to Miners Welfare.
    - Mean shortest path 33.5 stops, 29.9 min.

**4 · Two corridors carry the shortest paths · 1:05**

![Slide 4](../deck/previews/slide-04.jpg)

- **Say:**
    - Betweenness is the share of shortest paths through a stop. In the toy example, b(C) = 4/6.
    - The outer ring road (the A6514) and Trent Bridge each carry about a quarter.
- **Numbers:**
    - Western Blvd 0.254, Trent Bridge 0.251, Valley Rd 0.236.
    - 1,116,765 pairs of other stops, so 0.25 is about 283,000 pairs.

**5 · The central stops are not the busy stops · 0:55**

![Slide 5](../deck/previews/slide-05.jpg)

- **Say:**
    - Rank the stops by betweenness and by buses a day: Spearman's ρ is 0.33.
    - With no waiting time, a quiet link is as fast as a busy one.
- **Numbers:**
    - ρ = 0.33 with buses a day, 0.91 with the first look, −0.09 with distance from the centre.
    - The busiest stops have 1,140 buses a day and betweenness 0.02–0.04.
    - The top ring-road stop has 0.25 with 65 buses a day.

**6 · Three ways to make a random Nottingham (the maths) · 1:30**

![Slide 6](../deck/previews/slide-06.jpg)

- **Say:**
    - G(n, m) keeps the size.
    - The configuration model keeps every degree, built in one of two ways:
        - stub matching, which makes loops and double links in Poisson numbers;
        - edge swaps, a symmetric chain, so it samples uniformly.
- **Numbers:**
    - 3,822 stubs; ν = 1.95.
    - Loops: 0.97 expected. Double links: 0.95 expected.
    - P(simple) = 0.146 (20,000 runs: 0.148).
    - 10 swaps per link; 10 samples of each model.

**7 · Longer paths and far more triangles than chance · 1:00**

![Slide 7](../deck/previews/slide-07.jpg)

- **Say:**
    - Paths up to 4.5 times longer, and a hundred times more triangles, than random graphs with the same size or degrees.
    - The difference is geography.
- **Numbers:**
    - Mean path 33.5 stops, against 7.5 (G(n, m)) and 9.9 (same degrees). Theory: ln n / ln⟨k⟩ ≈ 7.8.
    - Clustering 0.107 against 0.001.
    - 143 triangles, against 2.8 and 1.2 expected.
    - Clifton Library to Arnold High Street: 34 stops.

**8 · Real communities, but not NCT's colour lines · 1:30**

![Slide 8](../deck/previews/slide-08.jpg)

- **Say:**
    - Q is the links inside the groups minus the links expected inside by chance.
    - Louvain's 34 communities score 0.93, above any random graph.
    - NCT's colour lines score 0.75, below plain distance.
- **Numbers:**
    - 96.2% of links inside, against 3.5% by chance.
    - Random graphs: 0.71–0.77.
    - With 16 parts: Louvain 0.91, k-means 0.85, colour lines 0.75.
    - Louvain's levels: 1,496 → 576 → 217 → 74 → 37.

**9 · What it shows, and what comes next · 0:45**

![Slide 9](../deck/previews/slide-09.jpg)

- **Say:**
    - Three take-home points.
    - For an operator: high-betweenness stops with few buses, and the 72 links between communities.
    - Then six next steps, with no dates.
- **Next:**
    1. The walking layer.
    2. Waiting and transfer times.
    3. Communities, further: the quotient graph, the commuting zones, the directed case.
    4. Comparing splits (NMI, ARI).
    5. Random failures.
    6. Proofs.

The timings total 9:30, so there are 30 seconds in hand.

### The backup slides

Show one only when a question calls for it. In the slide show, type its number and press Enter to jump there.

**10 · Two modelling choices: merging stops, and direction**

![Slide 10](../deck/previews/slide-10.jpg)

- **When:** "why merge stops?", "why undirected, when 60% of links are one way?"
- **Numbers, merging:**
    - No merging: 2,414 stops, diameter 111, clustering 0.007.
    - Also merging any stops within 100 m: 1,172 stops, clustering 0.111.
- **Numbers, direction:**
    - Directed: 2,670 arcs, in 3 strongly connected pieces (the largest has 1,494 stops).
    - 30 communities, Q_d 0.916, NMI 0.85 with the undirected ones.
    - Mean journey 39.3 min directed, against 29.9 min undirected.

**11 · Why Poisson, not binomial?**

![Slide 11](../deck/previews/slide-11.jpg)

- **When:** "why Poisson?", "isn't the degree binomial?"
- **Numbers:**
    - p = 0.0017089, λ = (n − 1)p = 2.555.
    - The largest difference is 0.0002.
    - Variances: hypergeometric 2.547, binomial 2.550, Poisson 2.555.

**12 · Stub matching: theory against 20,000 runs**

![Slide 12](../deck/previews/slide-12.jpg)

- **When:** "what is ν?", "where do the loop counts come from?", "what about a directed version?"
- **Numbers:**
    - ν = 7,444 / 3,822 = 1.95.
    - Loops: 0.97 in theory and in the simulations. Double links: 0.95.
    - Simple: 14.6% in theory, 14.8% simulated.
    - Directed: Σ k_in k_out / m = 2.04 loops expected.

**13 · What's next: walking links and commuting zones**

![Slide 13](../deck/previews/slide-13.jpg)

- **When:** "have you included walking?", "what about commuting?"
- **Numbers, walking:**
    - Walks of up to 10 min: 22 communities, Q 0.853, NMI 0.79 with the bus-only ones.
    - Walks of up to 5 min: 35 communities, NMI 0.84.
- **Numbers, commuting:**
    - Bus commuting (2011) gives 5 zones, which are weak (Q 0.11 on the commuting graph).
    - NMI 0.52 with 5 bus communities.

**14 · What's next: the quotient graph**

![Slide 14](../deck/previews/slide-14.jpg)

- **When:** "what about the quotient graph?"
- **Numbers:**
    - 34 vertices, 54 edges.
    - The self-loops keep Q exactly (0.9274).
    - The city centre is the hub (betweenness 0.39).
    - Every merge lowers Q.

**15 · What's next: comparing splits**

![Slide 15](../deck/previews/slide-15.jpg)

- **When:** "how do the official areas compare?", "how alike are the colour lines and the communities?"
- **Numbers:**
    - Districts keep 97% of links inside but score only 0.64, because chance alone puts 33% inside.
    - MSOAs: 0.76 (83 areas).
    - Colour lines against communities: NMI 0.58, ARI 0.20.

**16 · What's next: random failures**

![Slide 16](../deck/previews/slide-16.jpg)

- **When:** "how robust is it?", "what if a stop closes?"
- **Numbers:**
    - The network halves after 11% of stops fail, against 29% for the rewired copies (theory: 29%).
    - f_c = 0.49, from κ = 2.95.
    - Targeted: removing 3% of stops by degree, or 5% by betweenness, halves it.

**17 · Do the communities follow where people work?**

![Slide 17](../deck/previews/slide-17.jpg)

- **When:** "do the communities follow where people work?"
- **Numbers:**
    - 36 destinations: the census workplace zones with at least 750 commuters.
    - Their catchments score Q 0.83, against 0.87 for 36 k-means regions and 0.93 for the 34 communities.
    - NMI with the communities: 0.73 for the catchments, 0.74 for k-means.

**18 · Which links matter?**

![Slide 18](../deck/previews/slide-18.jpg)

- **When:** "which links matter most?"
- **Numbers:**
    - By travel time, the busiest link carries 23% of shortest paths, against 3% in G(n, m) and 5–6% in the configuration models.
    - By road distance (the map), each of the four links from Victoria Centre to Trent Bridge carries a quarter.

**19 · P-space is a small world**

![Slide 19](../deck/previews/slide-19.jpg)

- **When:** "is it a small world?", "what about changing between routes?"
- **Numbers:**
    - L-space: paths 4.4 × random and clustering 100 × random, so not a small world.
    - P-space (60,116 links; each route a clique): paths 1.36 × random and clustering 16 ×, a small world, with 1.67 changes on average.

**20 · References**

![Slide 20](../deck/previews/slide-20.jpg)

- **When:** "where does that come from?"
- Their details were checked online on 6 December (section 9). You still need to check each one yourself.

## 4. Numbers to know

**The data and the graph**

- NCT timetable (GTFS) downloaded 23 Nov 2026; service day Wednesday 25 Nov 2026: 4,966 trips on 95 routes.
- Same-name stop points within 200 m merged: **1,496 stops**. Consecutive stops on a trip joined: **1,911 links** (2,670 one-way links in the directed graph).
- Mean degree 2m/n = **2.55**, largest 9. Degree 2: **63%** (943 stops); degree 1: 1.1%; degree 3: 23.6%.
- Poisson with mean 2.55: degree 0 **8%**, degree 1 20%, degree 2 **25%**.
- One direction only: **1,152 links (60%)**; reciprocity 0.57. 1,494 of 1,496 stops in one strongly connected piece.
- Rounded minutes: **26%** of links showed 0 s; after smoothing **0.3%** under 10 s; median speed 21 km/h.
- Walking links: 10,088, up to 10 minutes (800 m) along OpenStreetMap paths.
- Mean journey: 29.9 min either direction (slide 3); 39 min in the direction of travel (backup 10), 34 min with walking (no waiting).

**Paths and betweenness**

- Mean shortest path: **33.5 stops, 29.9 min, 13.2 km** (undirected, no waiting).
- Diameter: **102 stops** (Loughborough Endowed Schools to Miners Welfare); **97 min, 61.6 km** (Loughborough to Fernwood, near Newark). 121 stops without the two county routes. The old 88 min used rounded times.
- Betweenness by travel time: Western Blvd **0.254**, Trent Bridge **0.251**, Valley Rd 0.236, Cricket Ground 0.225.
- Busiest stops (Forest Recreation Ground, Huntingdon Street, Woodborough Road): **1,140 buses a day**, betweenness **0.043, 0.025, 0.024**. Top ring-road stop: 65 buses a day.
- Spearman with buses a day **0.33**; with the first look's ranking 0.91. Gini 0.68.
- Edge betweenness: top link **23%** of shortest paths by time (random 3%, 5–6%). By road distance, the four Victoria Centre to Trent Bridge links carry 25–27% each.

**Random graphs**

- G(n, m): n = 1,496, m = 1,911. About 130 pieces; the largest holds 90% of stops.
- ⟨k²⟩ = 7.53; **ν = Σk(k−1)/Σk = 1.948**; κ = ⟨k²⟩/⟨k⟩ = 2.95.
- Stub matching: self-loops ν/2 = **0.974** (simulated 0.969), double links ν²/4 = **0.948** (0.948), P(simple) e^(−ν/2−ν²/4) = **0.146** (0.148), from 20,000 runs. Variances 0.962 and 0.952.
- P-space: ν ≈ 111, so P(simple) ≈ 10^(−1,369).
- Edge swaps: 10m swaps per sample, 10 samples; original links survive as e^(−2t) for t swaps per link.

**Real against random** (real / G(n, m) / configuration)

- Mean path: 33.5 / 7.5 / 9.9 stops; 29.9 / 6.4 / 8.6 min. Diameter: 102 / 18 / 22.
- Clustering: 0.107 / 0.001 / 0.001. Top link: 23% / 3% / 5–6%.
- Algebraic connectivity: 0.0008 / 0.060 / 0.041–0.045.
- Random failures to halve: **11%** (10.8%) / 31% / **29%**; theory 29.1%. Collapse f_c = 1 − 1/(κ − 1) = 0.49.
- Targeted: highest degree first 3% (random 11–13%); highest betweenness first 5% (16–18%).
- Tram test: halving point 10.8% → 12.6–14.7%.
- P-space: 60,116 links; **1.67 changes** on average, at most 4; paths 1.36 × random, clustering 16 × random. Against route shuffles: 1.37 ×, 1.24 ×.

**Communities**

- Louvain: **34 communities, Q = 0.927**; Leiden 37, Q = 0.929; agreement NMI 0.89. Louvain levels in one run: 1,496 → 576 → 217 → 74 → 37.
- Random graphs: Q **0.711** (G(n, m)) and **0.767** (configuration, ± 0.002); Louvain and Leiden disagree there (NMI 0.53–0.59).
- Walking links: 22 communities, Q 0.853, NMI 0.79. Directed: Q 0.916.
- Colour lines: 15 colours + "no colour" (393 stops) = 16 parts. **Q 0.746**; k-means 16 **0.853**; Louvain 16 **0.908**. Links inside 85.3% (chance 10.7%); communities 96.2% (3.5%).
- **NMI 0.58**, ARI 0.20. 12 of 15 colours in 3+ communities; 21 of 34 communities hold 2+ lines; **280** links join two lines, **72** join two communities.
- Each uncoloured route its own class: 36 parts, Q 0.784. Weighted by buses a day: colour lines 0.803, weighted communities 0.904, k-means 16 0.790.
- Commuting zones (2011, 32,899 bus commuters between 84 MSOAs): 5 zones, **Q 0.696**; k-means 5 **0.602**; Louvain 5 **0.771**. NMI with communities 0.48, with colour lines 0.33.
- Workplace catchments (36 destinations, zones with 750+ commuters; 34 get stops): **Q 0.831**; k-means 36 0.874; NMI 0.73 vs 0.74.
- Districts (7): Q 0.637 (97% of links inside, 33% by chance). MSOAs (83): Q 0.758.
- Quotient graph: 34 vertices, 54 edges, Q kept exactly (0.9274); city centre betweenness 0.39.

## 5. The maths, step by step

### 5.1 Degrees and the Poisson distribution

Every link has two ends, so Σ kᵢ = 2m and the mean degree is ⟨k⟩ = 2m/n = 2 × 1,911 / 1,496 = 2.55.

In G(n, m) a given vertex is touched by each of the m edges with probability about 2/n. Its degree is a sum of many rare events: Binomial(m, 2/n). As n → ∞ with 2m/n = λ fixed, Binomial → Poisson(λ):

p_k = e^(−λ) λ^k / k!, so p₀ = e^(−2.555) = 0.078, p₁ = λp₀ = 0.199, p₂ = (λ/2)p₁ = 0.254.

Expected isolated stops: n p₀ ≈ 1,496 × 0.078 ≈ 116.

### 5.2 Shortest paths, the diameter and betweenness

- d(i, j) is the length of a shortest path: Dijkstra's algorithm with travel times, breadth-first search in stops. Mean path L = average of d(i, j) over pairs; diameter D = max d(i, j).
- Betweenness: b(v) = Σ over s ≠ v ≠ t of σ_st(v)/σ_st, divided by (n − 1)(n − 2)/2, the number of pairs of other vertices. σ_st counts shortest s–t paths, σ_st(v) those through v. With travel times ties are rare, so b(v) is about the share of pairs whose quickest route passes through v.
- Brandes' algorithm: one shortest-path search from each source s, then accumulate dependencies backwards: δ_s(v) = Σ over w with v a predecessor of w of (σ_sv/σ_sw)(1 + δ_s(w)), and b(v) = Σ_s δ_s(v). Cost O(nm) unweighted, O(nm + n² log n) weighted.
- Spearman's ρ = 1 − 6 Σ dᵢ² / (n(n² − 1)), with dᵢ the difference in ranks. Gini G = Σᵢ (2i − n − 1) x₍ᵢ₎ / (n Σ x), with x sorted.
- Worked example: in a path a–b–c–d–e, the middle vertex c lies on the shortest paths of the 4 pairs with one end on each side, out of C(4, 2) = 6 pairs of other vertices, so b(c) = 4/6 = 0.67.

### 5.3 G(n, m)

Uniform over all graphs with n vertices and m edges. (G(n, p) joins each pair independently with probability p, so m varies; for large n they behave alike with p = m / C(n, 2).) For mean degree above 1 there is a giant component. Typical distances grow like ln n / ln⟨k⟩ = ln 1,496 / ln 2.55 ≈ 7.8 (simulated 7.5). Clustering is about ⟨k⟩/n ≈ 0.002, because two neighbours of a vertex are joined only by chance.

### 5.4 The configuration model by stub matching

Give vertex i kᵢ stubs (2m = 3,822 in total) and pair the stubs uniformly at random.

- **Self-loops.** Vertex i has C(kᵢ, 2) = kᵢ(kᵢ − 1)/2 pairs of its own stubs, and a given pair of stubs is matched with probability 1/(2m − 1). So E[loops] = Σᵢ kᵢ(kᵢ − 1)/2 / (2m − 1) ≈ ½ Σ k(k − 1) / Σ k = ν/2.
- **Double links.** Choose 2 stubs at i and 2 at j; there are 2 ways to pair them across, each with probability about 1/(2m)². Summing over pairs i < j gives E[double links] ≈ ¼ (Σ k(k − 1) / 2m)² = ν²/4.
- **ν, the mean excess degree.** Follow a random link: the vertex at its end has degree k with probability k p_k/⟨k⟩, so it has on average Σ k(k − 1) p_k / ⟨k⟩ = (⟨k²⟩ − ⟨k⟩)/⟨k⟩ = (7.53 − 2.555)/2.555 = 1.95 further links.
- **Poisson limit.** For large n (with bounded ⟨k²⟩) the numbers of loops and double links converge to independent Poisson variables with means ν/2 and ν²/4 (van der Hofstad 2017, ch. 7). So P(simple) → e^(−ν/2 − ν²/4) = e^(−1.922) = 0.146. Simulated: 0.148; variances equal to the means, as Poisson requires.
- **Exactly uniform simple graphs.** Keep only simple outcomes (rejection, about 1 in 7 succeed). Every simple graph with these degrees arises from exactly Πᵢ kᵢ! stub matchings (permute each vertex's stubs), so the kept graphs are uniform. Deleting loops and double links instead would change the degrees and bias the sample.

### 5.5 The edge-swap Markov chain

A step picks two edges a–b and c–d at random and proposes a–d and c–b. If that makes a loop or a double link, it stays put. Degrees never change.

- **Symmetric:** P(G → G′) = P(G′ → G), because the reverse swap is chosen with the same probability. So the transition matrix is doubly stochastic, and the uniform distribution π satisfies πP = π: each graph receives exactly as much probability as it sends.
- **Converges:** any two simple graphs with the same degrees are joined by a sequence of swaps (irreducible), and rejections give self-loops in the chain (aperiodic). So the chain converges to uniform. (Find where this is proved, for example in Fosdick et al. 2018, before you write it up.)
- **How many swaps:** each swap touches 2 of the m edges, so after tm swaps a given original edge is untouched with probability (1 − 2/m)^(tm) ≈ e^(−2t). With 10m swaps, e^(−20) ≈ 2 × 10⁻⁹.

### 5.6 Random failures: percolation by generating functions

G₀(x) = Σ p_k x^k and G₁(x) = G₀′(x)/G₀′(1), the generating function of the excess degree. Keep each vertex with probability φ. Let u be the probability that a link does not lead to the giant component:

u = 1 − φ + φ G₁(u), and the giant component's share is S = φ [1 − G₀(u)].

The giant component vanishes when φ G₁′(1) = 1. Since G₁′(1) = ν, φ_c = 1/ν = ⟨k⟩/(⟨k²⟩ − ⟨k⟩) = 1/(κ − 1), so f_c = 1 − 1/(κ − 1) = 1 − 1/1.95 = 0.49. Solving for S halving gives 29.1% removed; the rewired copies give 28.9–29.1%, the real network 10.8%.

**Molloy and Reed:** a giant component exists exactly when Σ k(k − 2) p_k > 0, that is ⟨k²⟩ > 2⟨k⟩, κ > 2, or ν > 1. Branching-process view: each link explored leads to ν new links on average, so exploration grows when ν > 1.

### 5.7 Algebraic connectivity

The Laplacian is L = D − A. Its smallest eigenvalue is 0; the second smallest, λ₂, is 0 exactly when the graph is disconnected and is small when a few links cut it in two. Real 0.0008, random 0.04–0.06 (largest piece).

### 5.8 Modularity, Louvain and the quotient graph

- Q = Σ_c [ l_c/m − (d_c/2m)² ] = (1/2m) Σᵢⱼ [Aᵢⱼ − kᵢkⱼ/2m] δ(cᵢ, cⱼ): links inside minus the share expected if the links were rewired keeping the degrees.
- Two triangles joined by one link: m = 7, each triangle l = 3, d = 7, so Q = 2 (3/7 − 1/4) = 0.357.
- **Louvain:** (1) move single vertices to the neighbouring community with the largest gain in Q until no move helps; (2) collapse each community into one vertex (the quotient graph, with self-loops); repeat. The resolution parameter γ in Q_γ = Σ_c [ l_c/m − γ (d_c/2m)² ] gives fewer, bigger communities when γ < 1; that is how Louvain is forced to 16 or 5 communities.
- **Leiden** adds a refinement step that guarantees well-connected communities.
- **The quotient graph keeps Q.** Vertex c has a self-loop of weight l_c, which counts twice in its strength, so its strength is d_c; the total weight is still m. With every quotient vertex in its own community, Q = Σ_c [ l_c/m − (d_c/2m)² ], the same sum.
- **Merge gain and the resolution limit.** Merging communities c and d changes Q by ΔQ = e_cd/m − d_c d_d/(2m²), where e_cd is the number of links between them. With one link and d_c = d_d = d, merging helps when d² < 2m = 3,822, that is d < 62, about 24 stops each. The threshold depends on the whole network's m: Fortunato and Barthélemy's resolution limit.

### 5.9 Comparing two splits: NMI and ARI

- NMI(X, Y) = 2 I(X; Y) / (H(X) + H(Y)), with H the entropy of a split's group sizes and I the mutual information. 1: identical splits; 0: independent.
- ARI: the share of pairs of stops that both splits put together, or both put apart, corrected so that chance scores 0 and identical splits score 1.
- Q depends on the number and sizes of the parts (the chance term Σ (d_c/2m)² grows when parts are few and big), so splits are compared at the same number of parts.

### 5.10 Waiting time (for the plan)

Arrive at a random time. A gap of length H is landed in with probability proportional to H, and inside it the mean wait is H/2. So E[wait] = E[H · H/2] / E[H] = E[H²] / (2E[H]), which is H/2 for regular buses and more otherwise (the inspection paradox). Example: gaps alternating 5 and 15 minutes give 125/20 = 6.25 minutes, not 5.

## 6. Question bank

*Rewritten on 6 December from your flight notes.* The questions you are likely to get are about why the graph is the way it is, why you looked at something, and "have you looked at...?". Trivia and derivations on the spot are less likely, so they are gone. Every answer is written to be said out loud: a clear first sentence, one number, and a backup slide where there is one. The drill episode reads them in this order.

### Why the graph looks the way it does

**Q1. Why do most stops have exactly two neighbours?**

A stop sits on a road, so a bus arrives from the stop before and leaves to the stop after. Only junctions, termini and interchanges have more. So 63% of stops have two neighbours, and the degrees have a variance of only 1.0, against 2.55 for the Poisson degrees of a random graph with the same links.

**Q2. Why does the random graph have stops with no links at all?**

In G(n, m) the 1,911 links land on random pairs, so some stops get none by chance: about 8%, or 116 stops. A real stop exists because a bus calls there, so it always has a link. That is why the random graph is a baseline to compare with, not a model of a bus network.

**Q3. Why is the diameter so long?**

Because the network is chains along roads. The diameter, 102 stops, joins the far ends of two long routes: Loughborough Endowed Schools on route 1, and Miners Welfare on county route 747. It depends on those outlying routes, so the average shortest path, 33.5 stops or about thirty minutes, is the more robust number.

**Q4. Why do the ring road and Trent Bridge carry so many shortest paths?**

The outer ring road, the A6514, is the quick way between suburbs that avoids the centre, and Trent Bridge is the main way over the river to the south. About a quarter of all shortest paths pass through each. There is also a catch: routes end at different city-centre stops that no bus joins, so in the bus-only graph paths go round by the ring road. The walking layer will fix that.

**Q5. Why are the busiest stops not the most central?**

Betweenness counts where shortest paths could go; buses a day count where NCT runs its buses. With no waiting time, a link with 65 buses a day counts as fast as one with 1,000, which flatters the ring road. So the rank correlation is only 0.33. Adding waiting times is next, and should pull betweenness towards the busy corridors.

**Q6. Why are the real paths so much longer than in random graphs?**

In a random graph the number of stops within d links grows exponentially, by a factor of about nu, 1.95, at each step, so 8 to 10 links reach everyone. Along roads it grows like a line, or like the area of a map, so paths grow more like the square root of n. Hence 33.5 stops, against 7.5 and 9.9.

**Q7. Why does Nottingham have a hundred times more triangles than chance?**

Buses loop round at termini, town-centre one-way systems and park and ride sites, and each loop closes triangles: Arnold High Street, the Rise Park terminus, Queens Drive. Nottingham has 143 triangles, where a random graph would have about 3, or about 1 with the same degrees. Clustering is 0.107, against 0.001.

**Q8. Why does the real network fall apart faster under random failures?**

It halves after 11% of stops fail, against 29% for random graphs with exactly the same degrees. Same degrees, so the cause is the wiring: links follow roads in corridors joined at a few points, so there are few ways round a failure. The two-neighbour chains are not the reason; they are no longer than in the rewired copies.

**Q9. Why do random graphs also have high modularity?**

Sparse graphs, with a mean degree of 2.55, can always be cut into chunks with few links between them, even at random. The best split of a random graph reaches 0.71 to 0.77. That is why I compare Q with random graphs, and with other splits of the same size, and never read 0.93 on its own.

**Q10. Why don't the communities follow NCT's colour lines?**

A colour line is a corridor brand: it runs out from the centre through several areas, and lines that share a road get merged. A community is an area. Orange, routes 34 to 36, has stops in 9 communities. So with 16 parts the colour lines score 0.75, below plain distance at 0.85 and Louvain at 0.91.

**Q11. Why is the city centre not the most central place?**

Betweenness has no relation with distance from the centre: the rank correlation is minus 0.09. Most routes start or end in the centre, at different stops that no bus joins, so the centre is a set of termini rather than one through junction. With walking links, the centre's stops join up into one community.

### Why I did it this way

**Q12. Why treat the network as undirected, when 60% of links are one way?**

The talk asks about shape: which stops are joined. One-way links come from one-way streets and loops, so they still join the same area. I checked the directed version: 30 communities with a directed Q of 0.916, close to the undirected ones, and directed betweenness picks the same two corridors. Direction matters for journey times: 39 minutes against 30.

**Q13. Why merge stops with the same name within 200 metres?**

A passenger thinks of both sides of a road as one place. Unmerged, a two-way road becomes two one-way strands, so triangles vanish, with clustering 0.007, and paths get longer. Matching names keeps different boarding points apart, like Bulwell bus station's stands. Merging any stops within 100 metres as well changes little.

**Q14. Why weight the links by scheduled minutes, and why smooth them?**

Shortest paths should follow travel time, not the number of stops. The timetable gives whole minutes, so 26% of links came out as zero seconds. I spread each trip's minutes along the road distance, which leaves 0.3% under ten seconds, and a median speed of 21 km an hour.

**Q15. Why compare with random graphs at all?**

To know which features are special. A random graph with the same size, or with the same degrees, shows what you would get by chance from those ingredients. Anything that still differs comes from where the links go, which for buses means geography.

**Q16. Why G(n, m) and not G(n, p)?**

G(n, m) has exactly the same number of links as Nottingham, so the mean degree is exactly 2.55 in every sample. Differences then come from where the links go, not from how many there are. For large n the two models behave almost the same.

**Q17. Why two versions of the configuration model?**

They check each other. Stub matching has exact theory, but it can make self-loops and double links, so I keep only the simple graphs, about one in seven. Edge swaps always stay simple, and because the chain is symmetric they sample uniformly in the long run. Their results agree on every measure.

**Q18. Why compare with a Poisson distribution, not a binomial?**

The degree really is binomial, but with 1,495 possible neighbours, each with a chance of 0.0017, it is indistinguishable from the Poisson with the same mean: they differ by at most 0.0002. The Poisson needs one number, the mean, and it is what the theory uses.

**Q19. Why Spearman's rank correlation and not Pearson's?**

Betweenness and buses a day are both very skewed: a few stops carry most of the paths, or most of the buses. Pearson's correlation would be driven by those few stops. Ranks treat every stop equally, and only ask whether the two orders agree.

**Q20. Why Louvain, and not Girvan and Newman's method?**

Girvan and Newman cut the most-between link and recompute betweenness after every cut, which is slow, and it does not maximise Q directly. Louvain maximises Q fast and is the standard. As a check, Leiden, which guarantees connected communities, finds 37 communities with Q 0.929, and agrees with Louvain at an NMI of 0.89.

**Q21. Why compare with NCT's colour lines?**

They are the operator's own grouping of its routes, public in the colour codes of the timetable file. So they give a real-world split to test the communities against, and a practical question: does the branding follow the network's structure?

**Q22. Why compare splits at the same number of parts?**

Q depends on the number and size of the parts: a few big parts score lower, because more links fall inside them by chance. So I compare each real-world split with Louvain and k-means forced to the same number of parts. With 16 parts that is 0.91 and 0.85, against 0.75 for the colour lines.

**Q23. Why stops as vertices, rather than routes?**

Stops are where people get on and off, so the stop graph, L-space, is the physical network. The route graph, P-space, answers a different question: how many changes a journey needs. That is 1.67 on average, so route to route it is a small world.

**Q24. Why one weekday?**

A weekday carries the main service, and the stop-to-stop links barely change from one weekday to the next. Wednesday the twenty-fifth of November is a normal term-time day. Time of day and weekends come with the waiting times, which are next.

**Q25. Why 2011 census data, not 2021?**

Census 2021 was taken during a lockdown, so the ONS advises care with its travel-to-work data. 2011 is the latest normal picture of commuting.

### Have you looked at...?

**Q26. Have you included walking between stops?**

Yes, it is built: 10,088 walking links between stops up to ten minutes apart, measured along OpenStreetMap paths. In first results the mean journey drops from 39 to 34 minutes, and neighbouring communities merge, from 34 to 22. Adding it fully is the first next step.

**Q27. Have you looked at waiting and transfer times?**

Not yet; it is next. If buses come every H minutes, the expected wait is the mean of H squared over twice the mean of H: half the gap if the buses are regular, the whole gap if they are random. That will penalise thinly served links like the ring road.

**Q28. Have you looked at the tram?**

Not in the talk. Walking comes first, because it touches every stop, while the tram adds one corridor. An early test did add the NET tram: it raised the point where random failures halve the network from 10.8% to between 12.6 and 14.7%. It could come back as a further layer.

**Q29. Have you looked at other operators, like trentbarton?**

Not yet. The open timetable has NCT plus some county and Centrebus routes, so trentbarton is missing, which matters for places like Stapleford. The national Bus Open Data Service has every operator, and adding it would mainly change the outer parts of the network.

**Q30. Have you looked at the directed version?**

As a check, yes. Directed Louvain gives 30 communities with Q 0.916, and an NMI of 0.85 with the undirected ones, and directed betweenness picks out the same corridors. A directed configuration model, pairing out-stubs with in-stubs, is next.

**Q31. Have you looked at what happens if a stop or a road closes?**

For random failures, yes: half the network is cut off after 11% of stops fail, against 29% for random graphs. Removing the highest-degree stops halves it after only 3%, and the highest-betweenness stops after 5%. Closing real corridors, like Trent Bridge or the ring road, is next.

**Q32. Have you looked at passenger numbers?**

There are no public passenger counts by stop, so I use buses a day for the supply, and the 2011 census commuting flows for the demand. Comparing the two is part of the next step on communities.

**Q33. Have you looked at where people commute or work?**

Yes, as first results. Bus commuting between census areas gives five zones, but they are weak, Q 0.11, because the flows converge on the city centre. The catchments of the 36 main workplace zones score Q 0.83 on the bus graph, against 0.93 for the communities.

**Q34. Have you tried other community methods?**

Leiden agrees with Louvain, at an NMI of 0.89. Weighting the links by buses a day gives Q 0.90, with 34 communities. And k-means on the stops' coordinates gives the plain-distance baseline. Other families, such as spectral methods, would be a further comparison.

**Q35. Have you compared Nottingham with other cities?**

Not yet. Von Ferber and colleagues compared several cities' public transport networks with these same stop-to-stop and route-to-route measures, so the same comparison would place Nottingham among them.

**Q36. Have you proved the results you use?**

Not yet: the proofs are the last next step. They are the Poisson limit for the loop counts, the swap chain reaching every graph with the right degrees, and the quotient graph keeping Q exactly, which is a short calculation.

### What it means

**Q37. What does this mean for NCT?**

Two things. Stops with high betweenness but few buses, like the ring road, are where a closure hurts the most journeys. And the 72 links between communities, 4% of all links, are where journeys between areas must go, so they are natural places for interchanges. Five areas hang on a single link in this timetable.

**Q38. Could the communities make the buses more efficient?**

They show the network's natural areas and the few links between them, not its efficiency: that needs passenger demand and costs. They could define the areas for a design with trunk routes between areas and local routes inside them. A measurable next step is the share of bus commuters whose journeys stay inside one community.

**Q39. What is the most surprising result?**

That the central stops are not the busy ones. A quarter of all quickest journeys run along the ring road, at 65 buses a day, while the busiest stops, at 1,140 buses a day, carry almost none.

**Q40. What is the main limitation?**

There is no waiting or transfer time, so changing buses is free and thinly served links look too good. And it is one weekday of one operator's timetable. So the results are about the network's structure, not yet about passengers' journeys.

**Q41. What did you do beyond what your supervisor asked?**

I checked the stub-matching theory against twenty thousand simulations, and fixed the rounded timetable times. I tested the communities against NCT's colour lines and the census commuting zones, and scored every split against plain distance with the same number of parts. And I checked that direction does not change the findings.

**Q42. Why does this matter outside the dissertation?**

It shows where the network is vulnerable, and that the branding does not follow the network's structure. The same methods work for any network: finding the bottlenecks and the natural groups in IT systems, supply chains or customer data.

## 7. Self-test and exercises

### 7.1 Quick recall (answers in section 4)

1. How many stops, links and trips?
2. What share of stops have degree 2, and what does Poisson give?
3. The diameter in stops, minutes and km, and its two ends?
4. The mean shortest path in stops and minutes?
5. The betweenness of the top ring-road stop and of Trent Bridge?
6. Buses a day and betweenness at the busiest stops? The Spearman correlation?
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
2. With λ = 2.55, compute p₀, p₁ and p₂ for Poisson(λ), and compare with 0%, 1.1% and 63%.
3. A graph has degrees 3, 3, 2, 2, 2, 2, 1, 1. Compute m, ν, the exact expected number of self-loops under stub matching, and the Poisson estimates of the expected double links and P(simple).
4. Compute Q for two triangles joined by one link, and for a path of six vertices split into two halves of three.
5. Compute the normalised betweenness of each vertex of a path with five vertices.
6. Prove that the quotient graph, with every vertex on its own, has the same Q as the original partition.
7. Using κ = 2.95, compute the collapse point f_c. What is ν?
8. Two communities with the same total degree d are joined by one link in a network with m = 1,911. For which d does merging them increase Q?
9. With m = 1,911 links and 10m swaps, estimate how many original links survive untouched.
10. Buses come with gaps alternating 5 and 15 minutes. Find the mean wait, and compare with regular buses every 10 minutes.

### 7.3 Answers to the exercises

1. Each link adds 1 to the degree of each of its two ends, so Σk = 2m and ⟨k⟩ = 2m/n = 3,822/1,496 = 2.55.
2. p₀ = e^(−2.55) = 0.078, p₁ = 0.199, p₂ = 0.254. Real: 0%, 1.1%, 63%.
3. Σk = 16, so m = 8. Σk(k − 1) = 6 + 6 + 2 + 2 + 2 + 2 + 0 + 0 = 20, so ν = 20/16 = 1.25. Exact E[loops] = Σ C(k, 2)/(2m − 1) = 10/15 = 0.67 (the large-n formula ν/2 gives 0.625). E[double links] ≈ ν²/4 = 0.39. P(simple) ≈ e^(−0.625 − 0.39) = 0.36 (rough for so small a graph).
4. Triangles: 2 × (3/7 − (7/14)²) = 0.357. Path of six (m = 5): each half has 2 links and total degree 1 + 2 + 2 = 5, so Q = 2 × (2/5 − (5/10)²) = 0.30.
5. For a–b–c–d–e there are C(4, 2) = 6 pairs of other vertices. b(a) = b(e) = 0; b(b) = b(d) = 3/6 = 0.5 (a with c, d, e); b(c) = 4/6 = 0.67.
6. See section 5.8: the self-loop gives l_c inside and counts twice in the strength, so the strength is d_c; the total weight is m; the terms match.
7. f_c = 1 − 1/(κ − 1) = 1 − 1/1.95 = 0.49. ν = κ − 1 = 1.95.
8. ΔQ = 1/m − d²/(2m²) > 0 when d² < 2m = 3,822, so d < 61.8: about 24 stops each at degree 2.55.
9. e^(−20) ≈ 2 × 10⁻⁹ per link, so about 1,911 × 2 × 10⁻⁹ ≈ 4 × 10⁻⁶ links: none.
10. E[H] = 10, E[H²] = (25 + 225)/2 = 125, so the mean wait is 125/20 = 6.25 min, against 5 min for regular buses.

## 8. Caveats to say before you are asked

- No waiting or transfer time: changing buses is free in the model.
- Census flows are from 2011; the 2021 census was taken during a lockdown.
- Stops are placed in census areas by the nearest population-weighted centre, not by boundaries.
- Modularity is high for any sparse spatial graph, so every Q is compared with random graphs or with geographic splits of the same size.
- The timetable marks every time as approximate, so times between timing points are estimates.
- The colour names describe the timetable's colour codes; they are not NCT's official line names.
- The timetable is NCT's open feed, with some county and Centrebus routes; trentbarton and the tram are not in it.
- One weekday's timetable, Wednesday 25 November 2026: no evenings-only or weekend view yet.

## 9. References to check

Claude checked each reference's details online on 6 December: authors, year, title, journal, volume and pages, against a publisher or index record. That confirms each one exists and is cited correctly. It is not a reading of the papers, so **you still need to check every reference yourself** (NTU's rules). The table of what was checked, with links, is at the end of `Flight notes - answers.md`.

On the slides (slide 20):

- Blondel et al. (2008)
- Cohen et al. (2000), added on 6 December
- Danon et al. (2005): check the author order against the published PDF
- Erdős and Rényi (1959)
- Fortunato and Barthélemy (2007)
- Fosdick et al. (2018)
- Freeman (1977)
- Girvan and Newman (2002), added on 6 December
- Leicht and Newman (2008), added on 6 December
- Molloy and Reed (1995)
- Newman and Girvan (2004)
- Traag et al. (2019)
- van der Hofstad (2017)
- von Ferber et al. (2009)
- Watts and Strogatz (1998)

Full details are in `presentation/outline - 9 slides.md`.

In this pack, but not on the slides. Their details were also checked online; cite them only after checking them yourself:

- Brandes, U. (2001) 'A faster algorithm for betweenness centrality', *Journal of Mathematical Sociology*, 25(2), pp. 163–177. (Section 5.2)
- Callaway, D. S., Newman, M. E. J., Strogatz, S. H. and Watts, D. J. (2000) 'Network robustness and fragility: percolation on random graphs', *Physical Review Letters*, 85, pp. 5468–5471. (The generating-function method in section 5.6)
