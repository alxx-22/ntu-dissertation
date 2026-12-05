# Revision pack for Monday's talk

**Nottingham's bus network against random graphs** · Monday 7 December 2026 · 10 minutes plus 2–3 minutes of questions

This pack goes with the eight podcast episodes in `podcast/`. It has every slide with a picture and what to say, the numbers to know, the maths step by step, every likely question with a model answer (the quiz episode reads these), exercises to do on paper, and the caveats and references. Every number comes from the deck, its speaker notes and the `summary.md` files in `outputs/`.

## 1. Before you fly

Download these to your phone while you still have a connection:

- [ ] The eight MP3s in `presentation/revision/podcast/` (1 hour 41 minutes in total; any music or podcast app plays them offline).
- [ ] This PDF.
- [ ] The deck, `presentation/Nottingham buses against random graphs - 7 slides.pptx`. The PowerPoint app opens it offline, speaker notes included; section 3 of this pack also has a picture of every slide.

Also take headphones, and a pen and paper for the exercises in section 7.

## 2. The four-hour flight plan

| Time | What |
| --- | --- |
| 0:00–0:45 | Episodes 1–3: the story, the graph and betweenness, the maths (33 min). Then look through section 3 |
| 0:45–1:25 | Episodes 4–6: real against random, communities, the plan (32 min). Then skim section 4 |
| 1:25–2:05 | Section 5 with a pen: redo the derivations yourself. Then the exercises in section 7 |
| 2:05–2:35 | Episode 8, the question drill (26 min). Tick the questions you got wrong in section 6 |
| 2:35–3:00 | Re-read the answers you ticked. Play episode 8 again if there were many |
| 3:00–3:45 | Episode 7, the talk read through (10 min). Then go through section 3 slide by slide, saying each one in your head against a stopwatch |
| 3:45–4:00 | Rest. Read sections 3 and 8 once more |

## 3. The talk, slide by slide

**1 · Title and question · 0:30**

![Slide 1](../deck/previews/slide-01.jpg)

- **Say:** a timetable is a graph; random graphs show which of its features are special; do its communities follow NCT's colour lines?
- **Numbers:** 4,966 trips on 95 routes, Wednesday 25 November 2026.

**2 · Nottingham's buses as a graph · 1:30**

![Slide 2](../deck/previews/slide-02.jpg)

- **Say:** stops are vertices and consecutive stops are edges. Most stops have two neighbours: chains along roads, unlike the Poisson degrees of a random graph.
- **Numbers:** 1,496 stops; 1,911 links; mean degree 2.55 (most 9); 63% have degree 2 (Poisson 25%, and 8% with none); 60% of links one way; links under 10 s: 26% → 0.3%.

**3 · Long paths, and two corridors that carry them · 1:30**

![Slide 3](../deck/previews/slide-03.jpg)

- **Say:** the diameter is 102 stops. A quarter of all shortest paths go through the ring road and through Trent Bridge. Central is not busy.
- **Numbers:** mean path 33.5 stops, 29.9 min; Western Blvd 0.254, Trent Bridge 0.251; busiest stops 0.02–0.04 at 1,140 buses a day; Spearman 0.33.

**4 · Random graphs to compare with (the maths) · 1:30**

![Slide 4](../deck/previews/slide-04.jpg)

- **Say:** G(n, m) keeps only the size; the configuration model keeps every degree, built by stub matching or by edge swaps.
- **Numbers:** ν = 1.95; self-loops ν/2, double links ν²/4; P(simple) 0.146 in theory, 0.148 in 20,000 runs; 10m swaps a sample, 10 samples.

**5 · Long, clustered and fragile, unlike random graphs · 1:30**

![Slide 5](../deck/previews/slide-05.jpg)

- **Say:** far from random on every measure; same degrees, so the difference is geography. Route to route it is a small world.
- **Numbers:** paths 33.5 against 7.5 and 9.9 stops; diameter 102 against 18 and 22; clustering 0.107 against 0.001; top link 23% against 3–6%; halves at 11% against 29% (theory 29%); 1.67 changes.

**6 · Real communities, but not NCT's colour lines · 2:15**

![Slide 6](../deck/previews/slide-06.jpg)

- **Say:** the communities are real (0.93 against 0.71–0.77 for random graphs). NCT's colour lines and the commuting zones fit worse than plain distance.
- **Numbers:** 16 parts: Louvain 0.91, k-means 0.85, colour lines 0.75. 5 parts: Louvain 0.77, commuting zones 0.70, k-means 0.60. 34 parts: 0.93, 0.87, catchments 0.83. NMI 0.58; 280 links join two lines, 72 two communities.

**7 · What it shows, and what comes next · 0:45**

![Slide 7](../deck/previews/slide-07.jpg)

- **Say:** (1) long chains whose paths squeeze through a few corridors; (2) communities real and geographic; (3) route to route, a small world. Then the plan.
- **Numbers:** tram Dec–Jan; waiting times January; proofs Jan–Feb; destinations weighted by jobs February; poster 5 March; dissertation 14 April.

Total 9:30, so 30 seconds in hand.

### The backup slides

Show one only when a question calls for it. In the slide show, type its number and press Enter to jump there.

**8 · Communities and the quotient graph**

![Slide 8](../deck/previews/slide-08.jpg)

- **When:** "are the communities real?", "what is the quotient graph?"
- **Numbers:** Q 0.93 for Louvain's 34 communities (Leiden 0.93 with 37; NMI 0.89 between them), against 0.71–0.77 in random graphs, where the two methods disagree (NMI 0.53–0.59). Quotient graph: 34 vertices, 54 edges; self-loops keep Q exactly (0.9274); the city centre is the hub; every merge lowers Q.

**9 · Regions around workplaces**

![Slide 9](../deck/previews/slide-09.jpg)

- **When:** "do the communities follow where people work?"
- **Numbers:** 36 destinations, the census workplace zones with at least 750 commuters. Their catchments score Q 0.83, against 0.87 for 36 k-means regions and 0.93 for the 34 communities; NMI with the communities 0.73, k-means 0.74.

**10 · Every split, scored on the same graph**

![Slide 10](../deck/previews/slide-10.jpg)

- **When:** "is that comparison fair?", "what about districts or census areas?"
- **Numbers:** districts keep 97% of links inside but score only 0.64, because Nottingham city is half the network, so chance alone puts 33% inside. The pale bars, 0.71 and 0.77, are the best splits found in random graphs; the colour lines (0.75) fall in that range.

**11 · Central is not busy**

![Slide 11](../deck/previews/slide-11.jpg)

- **When:** "are the busiest stops the most central?"
- **Numbers:** Spearman 0.33. The three busiest stops (1,140 buses a day) have betweenness 0.02–0.04; the top ring-road stop has 0.25 with 65 buses a day. With no waiting time, a link with 65 buses a day is as fast as one with 1,000.

**12 · From timetable to weighted graph**

![Slide 12](../deck/previews/slide-12.jpg)

- **When:** "how are the links weighted?", "what about walking?"
- **Numbers:** 1,496 stops, 1,911 bus links (2,670 one-way), 10,088 walking links of up to 10 minutes (800 m). 26% of links showed 0 s; smoothing leaves 0.3% under 10 s. The mean journey here, 39 min by bus and 34 min with walking, follows the direction of travel, which is why it is longer than slide 3's 29.9 min (either direction).

**13 · Which links matter?**

![Slide 13](../deck/previews/slide-13.jpg)

- **When:** "which links matter most?"
- **Numbers:** by travel time the busiest link carries 23% of shortest paths, against 3% in G(n, m) and 5–6% in the configuration models. By road distance (the map), each of the four links from Victoria Centre to Trent Bridge carries a quarter.

**14 · P-space is a small world**

![Slide 14](../deck/previews/slide-14.jpg)

- **When:** "is it a small world?", "what about changing between routes?"
- **Numbers:** L-space: paths 4.4 × random and clustering 100 × random, so not a small world. P-space (60,116 links; each route a clique): paths 1.36 × and clustering 16 ×, a small world, with 1.67 changes on average. Against random route assignments that keep each route's length: 1.37 × and 1.24 ×.

**15 · Random failures: real against theory**

![Slide 15](../deck/previews/slide-15.jpg)

- **When:** "how robust is it?", "where does the 29% come from?"
- **Numbers:** halves after 11% of stops fail, against about 29% for the rewired copies, which is what configuration-model theory predicts from κ = 2.95; in theory the giant component is gone at f_c = 1 − 1/(κ − 1) = 0.49.

**16 · References**

![Slide 16](../deck/previews/slide-16.jpg)

- **When:** "where does that come from?" None is checked yet (section 9).

## 4. Numbers to know

**The data and the graph**

- NCT timetable (GTFS) downloaded 23 Nov 2026; service day Wednesday 25 Nov 2026: 4,966 trips on 95 routes.
- Same-name stop points within 200 m merged: **1,496 stops**. Consecutive stops on a trip joined: **1,911 links** (2,670 one-way links in the directed graph).
- Mean degree 2m/n = **2.55**, largest 9. Degree 2: **63%** (943 stops); degree 1: 1.1%; degree 3: 23.6%.
- Poisson with mean 2.55: degree 0 **8%**, degree 1 20%, degree 2 **25%**.
- One direction only: **1,152 links (60%)**; reciprocity 0.57. 1,494 of 1,496 stops in one strongly connected piece.
- Rounded minutes: **26%** of links showed 0 s; after smoothing **0.3%** under 10 s; median speed 21 km/h.
- Walking links: 10,088, up to 10 minutes (800 m) along OpenStreetMap paths.
- Mean journey: 29.9 min either direction (slide 3); 39 min in the direction of travel (backup 12), 34 min with walking (no waiting).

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

The quiz episode reads these questions and answers in this order. The answers are written to be said out loud.

### Slide 2: the graph

**Q1. What is a vertex and what is an edge in your graph?**

A vertex is a bus stop, with the two sides of a road merged into one stop. An edge joins two stops that are consecutive on at least one trip. That gives 1,496 stops and 1,911 links. This is called L-space.

**Q2. Why merge stops within 200 metres?**

The timetable has a separate point for each side of the road and each stand. Unmerged, one place becomes several vertices and paths look longer than they are. Merging points with the same name within 200 metres joins them without joining different places. I checked two other rules, merging everything within 100 metres and not merging at all: the exact top ten changes, but every time it is led by stops on the corridor from the city centre over Trent Bridge.

**Q3. Why do 63% of stops have exactly two neighbours, and what would a random graph give?**

A stop along a road has one stop before it and one after it, so the network is long chains along roads with a few junctions. A random graph with the same number of links has Poisson degrees with mean 2.55: only about 25% of stops with two neighbours, 20% with one, and 8% with none.

**Q4. Where does the Poisson distribution come from?**

In a random graph with m links, each link touches a given stop with probability about two over n. So a stop's degree is a count of many rare events, which is binomial with many trials and a small probability. In the limit that becomes Poisson, with mean two m over n, which is 2.55.

**Q5. Why did you have to fix the timetable times?**

The timetable gives whole minutes, so when stops are close together the minutes often don't change, and 26% of links came out as zero seconds. I spread each trip's minutes along the road distance between its stops. That leaves 0.3% of links under ten seconds, and a median speed of 21 kilometres an hour.

**Q6. Why treat the network as undirected when 60% of links are one way?**

For communities and paths between areas, direction changes little: directed modularity is 0.916 against 0.927, and 1,494 of the 1,496 stops can all reach each other in the directed graph. The directed results are in the analysis as checks.

**Q7. How did you count buses a day at a stop?**

As half the buses on its links, because each bus passing through uses two of them, one arriving and one leaving. That gives 1,140 buses a day at the busiest stops.

### Slide 3: paths and betweenness

**Q8. Define betweenness, and how did you normalise it?**

For a stop v, add up over all pairs of other stops the share of their shortest paths that pass through v. Divide by the number of pairs of other stops, n minus one times n minus two over two, so it is a share between zero and one. With travel times, it is about the share of pairs whose quickest route passes through v.

**Q9. Why do the ring road and Trent Bridge have the highest betweenness?**

The ring road, Western Boulevard and Valley Road, is the quick way between suburbs that avoids the centre. Trent Bridge is the main way over the river, so journeys between the north and the south cross there. Each carries about a quarter of all shortest paths.

**Q10. Why are the busiest stops not the most central?**

Betweenness counts where shortest paths could go; buses a day counts where NCT runs buses. With no waiting time in the model, a link with 65 buses a day is as fast as one with a thousand. So the busiest stops, at 1,140 buses a day, have only 0.02 to 0.04, and the rank correlation is 0.33. Adding waiting times would push the thinly served ring road down.

**Q11. What is the diameter, and why does it end at Loughborough?**

The diameter is the longest of all the shortest paths: 102 stops, from Loughborough Endowed Schools at the far end of route 1 to Miners Welfare at the end of county route 747. It is set by one extreme pair, so it depends on the outlying county routes; the average path, 33.5 stops, is the more robust number.

**Q12. Why is your betweenness ranking different from your first look?**

The first look used the timetable's whole minutes, so a quarter of links took zero seconds, and it put Trent Bridge first at 0.27. With the smoothed times the rankings agree closely, a Spearman correlation of 0.91, but the ring road edges ahead, 0.254 against 0.251.

**Q13. How do you compute betweenness efficiently?**

With Brandes' algorithm: one shortest-path search from each stop, then pass the credit for each path back through the search tree. That costs about n times m operations, plus a log factor with weights, instead of n cubed.

### Slide 4: random graphs

**Q14. Why G(n, m) rather than G(n, p)?**

G(n, m) matches the number of links exactly, so any difference from the real network comes from how the links are placed, not how many there are. For large n the two models behave almost the same.

**Q15. Why compare with the configuration model as well?**

Because G(n, m) has different degrees: Poisson instead of 63% degree two. The configuration model keeps every stop's degree exactly, so anything that still differs, like path length, clustering or robustness, comes from where the links go, which here means geography.

**Q16. Why does stub matching create self-loops, and how many do you expect?**

Pairing half-edges at random can join two half-edges of the same stop. A stop of degree k has k times k minus one over two pairs of its own half-edges, each matched with probability about one over two m. Summing gives nu over two, about 0.97 here, where nu is the sum of k times k minus one, over the sum of k.

**Q17. What is nu, and why does it matter?**

Nu is the mean excess degree: follow a random link, and nu is the average number of further links at the stop you reach. Here it is 1.95. It sets the expected self-loops, nu over two, and double links, nu squared over four, and it is also the threshold for a giant component: one exists when nu is above one.

**Q18. Why is the probability of a simple graph e to the minus nu over two minus nu squared over four?**

For large graphs, the numbers of self-loops and double links behave like independent Poisson variables with those means. The chance that a Poisson variable is zero is e to the minus its mean, so multiply the two. Here that is 0.146, and twenty thousand simulations gave 0.148, with variances equal to the means, as Poisson requires.

**Q19. Why is the swap chain's long-run distribution uniform?**

A swap and its reverse are chosen with the same probability, so the chain is symmetric. A symmetric transition matrix keeps the uniform distribution fixed. The swaps can reach every simple graph with these degrees, and rejections stop it cycling, so it converges to uniform.

**Q20. How did you choose the number of swaps?**

Ten swaps per link, ten m in total, the usual rule of thumb. As a check, after t swaps per link an original link survives with probability about e to the minus two t, and the simulations followed that curve. With ten per link, essentially no original link survives.

**Q21. Why can't you use stub matching in P-space?**

In P-space every route is a clique, so the degrees are huge and nu is about 111. Then the chance of a simple graph is about one in ten to the power of 1,369. You would never get one, so only swaps work.

**Q22. How do you get exactly uniform simple graphs from stub matching?**

Throw away any matching with a loop and try again; about one in seven succeeds. Every simple graph comes from the same number of matchings, the product of the degree factorials, so the graphs you keep are exactly uniform. They agree with the swap chain on every measure.

### Slide 5: real against random

**Q23. Is your network a small world?**

Stop to stop, no: paths are 3.4 to 4.5 times longer than random. The small-world coefficient, sigma, comes out at 26, but only because random clustering is almost zero. Route to route, in P-space, yes: 1.67 changes on average, paths 1.36 times random and clustering 16 times random.

**Q24. Why is the clustering about a hundred times higher than random?**

In a random graph two neighbours of a stop are linked only by chance, about the mean degree over n, which is tiny. In the real network routes overlap: one route stops at A, B and C, another goes straight from A to C, and that makes a triangle. Geography makes neighbours of neighbours likely to be neighbours.

**Q25. Why is the real network so much more fragile than the theory says?**

The theory, and the rewired copies, have exactly the same degrees and halve at 29%. The real network halves at 11%. Same degrees, so the cause is the wiring: links follow roads in corridors joined at a few points, so there are few ways round a failure. The chains of two-neighbour stops are not the reason; they are no longer than in the rewired copies.

**Q26. What does the percolation theory say?**

Using generating functions, keep each stop with probability phi. The chance u that a link does not lead to the giant piece satisfies u equals one minus phi plus phi times G one of u, and the giant piece is phi times one minus G zero of u. It collapses when phi drops to one over nu, so after removing about 49%, and it halves at about 29% for these degrees.

**Q27. Is ten samples from each random model enough?**

Yes, because the spread across samples is tiny compared with the gap to the real network. For example, Louvain gives Q of 0.767 plus or minus 0.002 on the configuration graphs, against 0.927 on the real one.

**Q28. What does the algebraic connectivity tell you?**

It is the second-smallest eigenvalue of the graph Laplacian, and it is small when a few links can cut the network in two. The real network has 0.0008, against 0.04 to 0.06 for random graphs: fifty to seventy-five times smaller, which fits the river crossing and the long chains.

### Slide 6: communities, colour lines and commuting zones

**Q29. What is modularity?**

Q is the share of links inside the parts, minus the share you would expect inside by chance if the links were rewired keeping every degree. For each part, that is the links inside over m, minus its total degree over two m, squared, summed over the parts.

**Q30. Why is Q so high, even for random graphs?**

Sparse graphs always have high modularity: with a mean degree of 2.55 you can cut a network into chunks with few links between them, even at random. That is why the benchmark is the best Q in random graphs, 0.71 to 0.77, not zero. The real network's 0.93 is far above it.

**Q31. Why Louvain, and do the communities depend on the method?**

Louvain is fast and standard. Leiden, which guarantees well-connected communities, finds 37 communities with Q of 0.929, and the two agree at an NMI of 0.89. On random graphs they disagree, at about 0.55, because there is no real structure to find.

**Q32. How did you give a stop a colour, and isn't "no colour" unfair?**

Each stop takes the colour of the route that calls there most often, from the colour codes in the timetable file. 393 stops have no colour: county, Centrebus and some NCT routes. Giving each uncoloured route its own class instead gives 36 parts and Q of 0.78, still below plain distance at 0.87.

**Q33. Why compare splits at the same number of parts?**

Because Q depends on the number and size of the parts: a few big parts always score lower, since the chance term grows. So each real-world split is compared with Louvain and k-means forced to the same number of parts. With 16 parts: Louvain 0.91, k-means 0.85, colour lines 0.75.

**Q34. What is NMI?**

Normalised mutual information: how much knowing a stop's group in one split tells you about its group in the other. It is twice the mutual information over the sum of the two entropies. One means identical, zero means unrelated. Colour lines against communities: 0.58.

**Q35. What are the commuting zones, and why use 2011 data?**

Louvain on the 2011 census flows of bus commuters between census areas gives five zones, and each stop takes the zone of its nearest area centre. On the bus graph they score 0.70, between five k-means regions at 0.60 and five Louvain communities at 0.77. 2011, because the 2021 census was taken in lockdown, and the ONS advises care with its travel-to-work data.

**Q36. Why not use travel times as weights for modularity?**

Modularity reads a weight as the strength of a tie, so minutes would make slow links count as strong ones. So the communities are found unweighted. Weighted by buses a day as a check, the colour lines score 0.80 against 0.90 for communities found on that weighted graph: the busiest links run inside lines.

**Q37. What is the quotient graph, and why does it keep Q?**

Each community becomes one vertex, links between communities become weighted edges, and a self-loop holds the links inside. The self-loop counts twice, so each vertex's strength is its community's total degree, and the total weight is still m. So every term in Q is unchanged: 0.9274.

**Q38. What is the resolution limit?**

Merging two communities raises Q when the links between them exceed the product of their total degrees over two m. Because m is the whole network's size, in a big network modularity merges small communities even when they are clearly separate. Here, two groups of about 24 stops joined by one link would be merged.

**Q39. Do walking links change the communities?**

They merge neighbouring ones: with ten-minute walks there are 22 communities instead of 34, Q of 0.85, and an NMI of 0.79 with the bus-only communities. The city centre becomes one community.

### General questions

**Q40. What is the biggest limitation?**

There is no waiting or transfer time, so changing buses is free in the model. That flatters thinly served links like the ring road. Adding waiting time, the expected value of the headway squared over twice the mean headway, is the plan for January.

**Q41. What will the tram add, and how will you measure it?**

The NET tram becomes a second layer, with walking links between tram and bus stops. I'll measure how many journeys get faster, and the robustness: an earlier test raised the halving point under random failures from 10.8% to between 12.6 and 14.7%.

**Q42. What did you do beyond what your supervisor asked?**

Checking the stub-matching theory against twenty thousand simulations, fixing the rounded timetable times, using NCT's colour lines and the census commuting zones as real-world splits, scoring every split against plain distance with the same number of parts, and building commuter destinations from official census workplace data.

**Q43. Why does this matter outside the dissertation?**

It shows where the network is vulnerable: a quarter of shortest paths go through the Trent Bridge corridor and the ring road, which matters for diversions and roadworks. It shows the branding doesn't match the network's structure. And the same methods work for any network, from IT systems to supply chains.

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

## 9. References to check

None of these has been checked against the original by Claude. Check authors, year, title, journal and pages before Monday.

On the slides (slide 16): Blondel et al. (2008); Danon et al. (2005); Erdős and Rényi (1959); Fortunato and Barthélemy (2007); Fosdick et al. (2018); Freeman (1977); Molloy and Reed (1995); Newman and Girvan (2004); Traag et al. (2019); van der Hofstad (2017); von Ferber et al. (2009); Watts and Strogatz (1998). Full details are in `presentation/outline - 7 slides.md`.

Mentioned in this pack but not on the slides. Only cite them after checking them yourself:

- Brandes, U. (2001) 'A faster algorithm for betweenness centrality', *Journal of Mathematical Sociology*, 25(2), pp. 163–177. (Section 5.2)
- Callaway, D. S., Newman, M. E. J., Strogatz, S. H. and Watts, D. J. (2000) 'Network robustness and fragility: percolation on random graphs', *Physical Review Letters*, 85, 5468. (The generating-function method in section 5.6)
