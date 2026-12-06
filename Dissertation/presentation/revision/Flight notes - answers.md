# Your flight notes, answered

*Written 6 December 2026, the day before the talk.* Each of your notes is quoted below, with:

- **Short answer:** the answer in a sentence or two;
- **The maths:** step by step;
- **In Nottingham:** the real examples;
- **In the deck:** where it is.

**How the maths is backed up.**

- All the maths is about the **undirected** graph: a link joins two stops, whichever way the buses run. Direction comes in only as a reason, a numerical check or a next step.
- Every step is either **proved** here or **cited** to a published result in the table at the end.
- Rough approximations are labelled **estimate**.

The deck is `../Nottingham buses against random graphs - 9 slides.pptx`. Your notes used the old 7-slide numbering, so this table maps old slides to new ones:

| Old slide (your notes) | Now |
| --- | --- |
| 2 The graph | 2 (timetable to weighted graph) and 3 (long chains along roads) |
| 3 Diameter and betweenness | 3 (diameter), 4 (betweenness), 5 (central is not busy, with Spearman) |
| 4 Random graphs | 6 |
| 5 Real against random | 7 (random failures moved to backup 16, as next) |
| 6 Communities and colour lines | 8 (commuting and walking moved to backup 13, as next) |
| 7 Take-home and plan | 9 (no dates; walking replaces the tram) |
| Backup 10 (every split) | 15, labelled WHAT'S NEXT |
| Backup 12 (weights close-up) | Merged into slide 2 |
| — | New backups: 10 (merging and direction), 11 (Poisson against binomial), 12 (stub matching and ν) |

Formulas below are LaTeX. They render on GitHub, and the deck's versions are in `../deck/equations.js`.

---

## 1. "If 91% of links are one way then why undirected not directed"

**Short answer.** Undirected is the right model for what the talk asks: which stops are joined, how clustered they are, and which areas they form. I ran the directed version as a check, and it gives the same corridors and almost the same communities. Direction matters for journey times, and those are a next step.

**Why so many links are one way.**

- A link joins two stops that a bus serves one after the other. It is one way if buses run it in one direction only.
- Mostly, the two directions use poles more than 35 m apart (staggered stops, wide roads). Each side of the road is then its own stop and carries one direction. I checked each of the 2,261 one-way links:
  - for half of them (50%), the buses back run between the same-name stops on the other side of the road;
  - for 80%, the buses back run between stops within 150 m of each end, and for 96% within 250 m.
- So "one way" mostly means "the buses back run along the other side of the road", not "you can't get back".

**Why the talk's questions don't need direction.**

- They are about shape. A one-way link still joins the same two places, and the area a stop belongs to doesn't depend on which way the bus goes.
- The undirected models come with exact, proved theory, which the talk uses:
  - the handshake lemma and Poisson degrees (notes 6 and 23);
  - ν and the loop counts (note 7);
  - the swap chain (note 5);
  - modularity and Louvain (notes 9 and 12).

**The check, in numbers.** I scored the network again respecting direction, as 2,687 one-way arcs:

| Check | Undirected (the talk) | Respecting direction |
| --- | --- | --- |
| Links | 2,474 | 2,687 arcs: 213 links run both ways (426 arcs) and 2,261 one way |
| Connected | 1 piece | 8 strongly connected pieces; the largest holds 1,957 of the 1,964 stops |
| Communities (Louvain) | 34, Q = 0.92 | 31, agreeing with the 34 at NMI 0.84 (note 10) |
| Top betweenness | Ring road (Western Blvd, Valley Rd, Radford Road) and Trent Bridge | The same corridors: 5 of the top 10 stops are the same. City-centre stops on one-way loops (Maid Marian Way, Pryzm) move up |
| Mean journey, no waiting | 32.3 min | 44.1 min (34.9 with walking links) |

**Where direction does matter: journey times.**

- Following the direction of travel adds about 12 minutes to an average journey: 44.1 against 32.3.
- That is mostly because the return trip uses the other side of the road. Once you can walk across, the mean is 34.9.
- This belongs with waiting times, in the journey-time part of the project (next).

**In the deck.**

- Slide 2 gives the 91%.
- Backup 10 has this table, without a formula.
- The directed check uses directed modularity from Leicht and Newman (2008).

---

## 2. "Why merge 35 metres same name, I understand how it helps for shortest path and weights at choke areas like Trent Bridge"

**Short answer.** A passenger thinks of "the stop" as one place, whichever side of the road they stand on. So two poles count as one stop if they have the same name and are within 35 m.

35 m is about the median distance from a pole to its nearest same-name pole (36.7 m). It joins the pairs that face each other across a road, and keeps apart the ones that are staggered or further away.

**Why "same name".**

- Operators name a stop after the place. The two sides of a road share a name; different boarding points have different names.
  - Bulwell Bus Station's stands A–H have different names, so they stay separate stops.
  - Two roads close together are not joined.
- Merging by distance alone would glue those together.

**Why 35 m: the measurement.**

1. On the study day 2,414 poles are served, and 1,848 of them share their name with another served pole.
2. For each of those, I measured the distance to the nearest pole with the same name.
3. The median is 36.7 m, and the middle half lies between 19 and 66 m.
4. So half the poles have a same-name partner within about 35 m: the distance across a road. The rule uses that.

**Example.** Woodborough Road has three poles. Two are 18 m apart and become one stop, with 999 buses a day. The third is 58 m away and stays separate.

**How the merge works.** "Within 35 m" is applied in chains (union–find). If pole A is within 35 m of B, and B within 35 m of C, all three become one stop.

**What merging changes.** Without it, a two-way road is two parallel strands that meet only at the ends:

| | No merging | 35 m (used) |
| --- | --- | --- |
| Stops | 2,414 | 1,964 |
| Links | 2,708 | 2,474 |
| Triangles | 14 | 54 |
| Clustering | 0.007 | 0.028 |
| Diameter (stops) | 111 | 102 |
| Mean path (stops) | 37.1 | 34.2 |

Two things happen once both sides of a road are one stop:

- a journey can change between routes there, so paths get shorter;
- loops close, so triangles appear.

**Trent Bridge.**

- The two Victoria Embankment poles are 43 m apart, so they stay two stops, one for each direction (401 and 403 buses a day).
- The crossing still stands out: the busier pole has b = 0.19, a fifth of all shortest paths.
- So the Trent Bridge result doesn't depend on merging there.
- The Crown on Western Boulevard is the same: two poles 45 m apart.

**It is robust.** The same graph built with other rules:

| Rule | Stops | Links | Diameter | Mean path | Clustering |
| --- | --- | --- | --- | --- | --- |
| Same name within 35 m (used) | 1,964 | 2,474 | 102 | 34.2 | 0.028 |
| No merging | 2,414 | 2,708 | 111 | 37.1 | 0.007 |
| Same name within 50 m | 1,815 | 2,325 | 102 | 34.0 | 0.041 |
| Same name within 100 m | 1,588 | 2,036 | 102 | 33.9 | 0.079 |
| Same name within 200 m | 1,496 | 1,911 | 102 | 33.5 | 0.107 |
| Same name within 35 m, plus any poles within 100 m | 1,263 | 1,581 | 98 | 30.6 | 0.099 |

- Once facing poles are joined, the diameter (98–102 stops) and the mean path (31–34 stops) hardly move.
- Clustering grows with the radius, because merging closes loops. But every version is far above random graphs, which have about 0.001 (note 8).

**In the deck.**

- Slide 2 says "points with the same name within 35 m, about the median gap between such points, are one stop".
- Backup 10 has the table and the median.
- The numbers come from `code/merge_radius.py`; see `outputs/merge_radius/summary.md`.

---

## 3. "Where is the ring road, more context on that"

**Short answer.** It is the A6514, Nottingham's outer ring road, about 3–4 km from the centre.

- It starts at the A52 near the Queen's Medical Centre in the west.
- It runs north along Middleton Boulevard and Western Boulevard, then east along Valley Road towards the A60 Mansfield Road.
- It lets you go between suburbs without passing through the city centre.

**In Nottingham.** The top stops by betweenness (by travel time):

| Stop | Betweenness | Buses a day | km from centre |
| --- | --- | --- | --- |
| Western Blvd, Bluecoat School | 0.255 | 65 | 3.2 |
| Valley Rd, Edwards Lane | 0.224 | 69 | 3.9 |
| Western Blvd, Chalfont Drive | 0.223 | 58 | 3.0 |
| Aspley Gardens, Newlyn Drive, Radford Road, Western Blvd Nuthall Rd, Newport Drive | 0.215–0.222 | 29–65 | 3.1–3.4 |
| Trent Bridge, Victoria Embankment | 0.188 | 401 | 1.7 |
| Western Blvd, The Crown | 0.186 | 125 | 2.8 |

All but Trent Bridge are 2.8–3.9 km out, on or beside the north-west arc of the ring road.

**Which buses run along it.**

- At Western Blvd, Bluecoat School, the 65 buses a day are routes 53 (30), 54 (14), 55 (13), A2 (7) and 53B (1). These run along the ring road.
- Busier routes cross it. Route 28 (the pink line) makes 191 of the 249 calls at The Crown's two poles.

**Why it carries so many shortest paths.**

- Take a journey from the south-west (Clifton, Beeston) to the north (Bulwell, Arnold, Bestwood). The ring road avoids the slow centre, with its many stops.
- There is also a catch in the bus-only graph. Routes end at different city-centre stands, and stands with different names (Victoria Centre J1, W1, …) are different stops with no bus link between them.
  - From Clifton Library, Victoria Centre W1 is 24 stops (23 minutes) straight in via Queens Drive.
  - Victoria Centre J1 is 43 stops (39 minutes), because the quickest bus-only path goes round the ring road.
  - In real life you would walk between the stands in a couple of minutes. This is why the walking layer comes next.
- With no waiting time (note 22), the ring road counts as just as fast as a corridor with a bus every minute, though it has only 65 buses a day (about one every half hour each way).

**In the deck.**

- Slide 4's map labels "Outer ring road (A6514)".
- The text says Western Blvd is on the ring road, 3 km north-west of the centre.

Sources for the road: the A6514 Trunk Road (A52 to A60) (Detrunking) Order 2003, [legislation.gov.uk](https://legislation.gov.uk/uksi/2003/1122/schedule/made), and OpenStreetMap's tagging of Western Boulevard as A6514, [openstreetmap.org](https://www.openstreetmap.org/way/30015428/history/21). I did not find a source naming Middleton Boulevard as A6514 outright; Nottingham City Council treats it as part of the ring road scheme.

---

## 4. "Maths behind the formula on slide 3" (betweenness)

**Short answer.** Betweenness is the share of all quickest journeys between other stops that pass through a stop.

**The formula** (Freeman 1977):

```math
b(v)=\frac{1}{\binom{n-1}{2}}\sum_{\substack{s<t\\ s,t\neq v}}\frac{\sigma_{st}(v)}{\sigma_{st}}
```

**Step by step.**

1. **Pick a pair** of stops $s$ and $t$, neither of them $v$.
2. $\sigma_{st}$ is the number of shortest paths from $s$ to $t$, and $\sigma_{st}(v)$ is how many of them pass through $v$.
3. The ratio $\sigma_{st}(v)/\sigma_{st}$ is $v$'s share of that pair.
   - If there are two equally short routes and one passes $v$, $v$ gets $\tfrac12$.
   - With weights in minutes ties are rare, so the share is almost always 0 or 1.
4. **Add up over all pairs.** There are $\binom{n-1}{2}$ pairs that don't include $v$.
5. **Divide by that number of pairs.** Each pair adds at most 1, so this puts $b(v)$ between 0 and 1. Stops, and networks, of different sizes can then be compared.

**Toy example (on slide 4).** Five stops on a road, A–B–C–D–E.

- The pairs not involving C are AB, AD, AE, BD, BE and DE: $\binom{4}{2} = 6$ pairs.
- C lies on the paths A–D, A–E, B–D and B–E: 4 of them.
- So $b(C) = 4/6$.
- An end stop (A or E) lies on no path between two others, so $b = 0$.

**In Nottingham.**

- $n = 1{,}964$, so there are $\binom{1963}{2} = 1{,}925{,}703$ pairs of other stops.
- Western Blvd's $b = 0.255$ means the quickest journeys of about 491,000 of those pairs pass through it.
- 155 stops have $b = 0$: no quickest journey between two other stops passes through them.
  - A stop with one neighbour always has $b = 0$, because a path through it would have to arrive and leave by the same link.

**How it is computed.**

- igraph runs a shortest-path search (Dijkstra's algorithm, by minutes) from every stop.
- It then adds up the shares backwards along each search tree. This is Brandes's algorithm.
- It takes time of order $nm + n^2\log n$, instead of the $n^3$ of checking every pair separately (Brandes 2001).

If you want to cite it: Brandes, U. (2001) 'A faster algorithm for betweenness centrality', *Journal of Mathematical Sociology*, 25(2), pp. 163–177. I checked these details online, but it is not on the slides, and you should check it yourself before using it.

**In the deck.**

- Slide 4 has the formula in LaTeX, a line defining each symbol, and the toy example.
- It cites Freeman (1977) for the idea.

---

## 5. "A lot more explaining on configuration model stub matching and edge swaps"

**Short answer.** Both build random graphs in which **every stop keeps its own degree**.

- **Stub matching** is the textbook model, with exact theory. But it can make loops and double links, so those tries are thrown away.
- **Edge swaps** always give a simple graph. Run long enough, every simple graph with these degrees comes up equally often.

Both facts are proved below.

**Stub matching, step by step.**

1. Cut every link in half. Each half is a *stub*. Stop $v$ gets $k_v$ stubs, and there are $2m = 4{,}948$ in all.
2. Pair the stubs up uniformly at random.
   - There are $(2m-1)(2m-3)\cdots 3\cdot 1$ pairings.
   - Proof: the first stub has $2m-1$ possible partners. The next unpaired stub then has $2m-3$, and so on.
3. Each pair becomes a link. Every stop still has exactly $k_v$ link ends, so **every degree is kept**.
4. The catch: two stubs of the same stop can pair up, giving a **self-loop**. Two stops can also be joined twice, giving a **double link**. A bus network has neither.
5. The fix: if the result is not simple, throw it away and redo.

**Proof: after rejection, every simple graph with these degrees is equally likely.**

- Fix a simple graph $G$ with the right degrees.
- A pairing gives $G$ exactly when, at every stop $v$, its $k_v$ stubs are handed out one each to its $k_v$ links.
  - There are $k_v!$ ways to do that at $v$, chosen separately at each stop.
  - Different choices give different pairings, because $G$ has no loops or double links: every link at $v$ goes to a different neighbour.
- So exactly $\prod_v k_v!$ pairings give $G$. That number is the same for every simple $G$.
- All pairings are equally likely, so all simple graphs are too. $\blacksquare$

**In Nottingham:** in 20,000 tries, 16.1% were simple. The theory says 15.9% (note 7).

**Edge swaps, step by step.**

1. Start from the real network.
2. Pick two links at random, $a$–$b$ and $c$–$d$.
3. Rewire them to $a$–$d$ and $c$–$b$:

   ```math
   \{a,b\},\{c,d\}\;\longrightarrow\;\{a,d\},\{c,b\}
   ```

   Each of $a, b, c, d$ loses one link and gains one, so **every degree is kept**.
4. If the new links would make a loop or a double link, don't make the swap.
5. Repeat. I did 10 swaps per link, so 24,740 swaps per sample, for 10 samples.

**Proof: in the long run, the swaps give every simple graph with these degrees equally often.**

Treat each swap as one step of a Markov chain. Its states are the simple graphs with Nottingham's degrees, a finite set.

The convergence theorem (Norris 1997, Theorem 1.8.3) says: if a finite chain is *irreducible* and *aperiodic*, then from any start, the chance of being in each state tends to the chain's stationary distribution. So three facts are needed.

1. **The uniform distribution is stationary.**
   - If a swap turns $G$ into $G'$, the swap back turns $G'$ into $G$.
   - Both graphs have the same $m$ links, so the two swaps are proposed with the same chance: $P(G\to G') = P(G'\to G)$.
   - Then, with $\pi(G) = 1/N$ for all $N$ graphs,

     ```math
     \sum_G \pi(G)\,P(G\to G')=\frac1N\sum_G P(G'\to G)=\frac1N=\pi(G').
     ```

2. **The chain is aperiodic.** The chain can return to any graph in 2 steps and in 3 steps, and $\gcd(2,3)=1$.
   - **2 steps:** a swap, then the swap back.
   - **3 steps:** take two links $a$–$b$ and $c$–$d$ with no other links among $a, b, c, d$. The three ways of pairing up $a, b, c, d$ follow each other in a cycle:

     ```math
     \{ab,cd\}\to\{ad,cb\}\to\{ac,bd\}\to\{ab,cd\}.
     ```

   - Every graph has such a pair. The stops $a$, $b$ and their neighbours number at most 22 (the largest degree is 10), so their links number at most $22\times 10 = 220$. That leaves plenty of the 2,474 links for $c$–$d$.

3. **The chain is irreducible: swaps can turn any simple graph with these degrees into any other.**
   - Order the stops by degree, largest first, breaking ties by a fixed rule. Let $v$ be the first stop, and $S$ the $k_v$ stops after it in the order.
   - **From any $G$, swaps can make $v$'s neighbours exactly $S$.**
     - If they aren't yet, pick $u$ joined to $v$ but not in $S$, and $w$ in $S$ but not joined to $v$. Then $k_w \ge k_u$, because $w$ comes earlier in the order.
     - There is a stop $x$ joined to $w$ but not to $u$, with $x \ne u$.
       - Suppose not. Then every neighbour of $w$ other than $u$ is a neighbour of $u$.
       - $u$ is also joined to $v$, which is not a neighbour of $w$.
       - If $u$ and $w$ are joined, then $u$'s neighbours include $w$ too, and $k_u \ge (k_w-1)+1+1$. If not, $k_u \ge k_w+1$.
       - Either way $k_u > k_w$, which contradicts $k_w \ge k_u$.
     - Swap $\{v,u\},\{w,x\} \to \{v,w\},\{u,x\}$.
       - There is no loop, since $v \ne w$ and $u \ne x$.
       - There is no double link, since $v, w$ and $u, x$ were not joined before.
       - $v$ now has one more neighbour in $S$. Repeat until its neighbours are exactly $S$.
   - **Now set $v$ aside.**
     - The rest is a simple graph whose degrees are fixed by the original degrees alone: each stop in $S$ has lost one.
     - By the same argument on fewer stops (induction), swaps that don't touch $v$ turn it into one fixed graph.
   - So every $G$ can be swapped into the same graph $G^*$.
   - A swap can always be undone by a swap, so for any two graphs, $G \to G^* \to H$. $\blacksquare$
   - This is the idea behind the Havel–Hakimi test for degree sequences.

**A fine point about the software (proved).**

- networkx's `double_edge_swap` counts only the swaps that go ahead. A step is never "stay where you are".
- Such a chain favours each graph $G$ in proportion to $1-r(G)$, its chance of a successful swap.
  - Proof: its steps are $Q(G,G') = P(G\to G')/(1-r(G))$. The weights $w(G) = 1-r(G)$ then satisfy $w(G)\,Q(G,G') = P(G\to G') = P(G'\to G) = w(G')\,Q(G',G)$. Summing over $G$ shows $w$ is stationary.
- **Counting the failed proposals:**
  - Those where the two links share a stop depend only on the degrees: they give $2(2\sum k^2-\sum k)/(2m)^2 = 0.0019$.
  - Those that would make a double link add at most $2\sum k(k-1)^2/(2m)^2 = 0.0022$. This bound counts the paths of three links through the two chosen links, and uses $xy \le (x^2+y^2)/2$.
- So $0.0019 \le r(G) \le 0.0041$ for **every** simple graph with these degrees, and no graph is favoured by more than 0.22%. For the real network, $r = 0.0033$.
- Counting failed swaps as "stay" steps would make it exactly uniform.

**How many swaps is enough?** There is no exact answer for this graph, so there are two checks.

- **Estimate.** A swap picks 2 of the $m$ links, so a link survives $t$ swaps per link with chance about $(1-2/m)^{tm} \le e^{-2t}$.
  - At $t = 10$ that is $e^{-20} \approx 2\times 10^{-9}$.
  - Measured: 14.0% of the original links are left after one swap per link, against $e^{-2} = 13.5\%$.
- The swap samples agree with the exact stub-matching samples: mean path 10.80 against 10.77, diameter 25.5 against 24.0.

**Why both models?** They check each other, so the comparison doesn't depend on how the random graphs were made.

- In P-space (stops joined when one route serves both) only swaps work.
- There $\nu = 143.5$, so stub matching essentially never gives a simple graph: $P \approx 10^{-2{,}268}$ (backup 19).

**In the deck.**

- Slide 6 has a picture of each model, the formulas and these steps, and cites Fosdick et al. (2018) for the methods.
- Backup 12 has the loop counts.

---

## 6. "Erdős–Rényi: how does mean degree stay the same, and how does the degree distribution look for that graph"

**Short answer.**

- In G(n, m) the number of links is fixed at $m = 2{,}474$. So the degrees always add up to $2m$, and the mean is exactly $2m/n = 2.52$ in *every* sample, not just on average.
- One stop's degree is almost exactly Poisson with mean 2.52. It is bell-shaped around 2, and 8% of stops have no links at all.

**Proof: why the mean is fixed.**

1. **The handshake lemma.** Every link has two ends, and adding up the degrees counts every end once:

   ```math
   \sum_v k_v = 2m .
   ```

2. In G(n, m) you choose exactly $m = 2{,}474$ of the $\binom{n}{2}$ possible pairs, so $\sum_v k_v = 4{,}948$ in every sample. Hence

   ```math
   \langle k\rangle=\frac{2m}{n}=\frac{4948}{1964}=2.519\ \text{exactly}.
   ```

3. In the other version, G(n, p), each pair is a link with chance $p$ independently, so $m$ itself is random.
   - The mean degree is then 2.52 only on average, and it varies a little from sample to sample.
   - Using G(n, m) means the random graphs have exactly as many links as Nottingham, so any difference comes from *where* the links go.

**The shape of the distribution.**

- In G(n, p) a stop is linked to each of the other $n-1 = 1{,}963$ stops with chance $p = m/\binom{n}{2} = 0.00128$. So its degree is Binomial$(n-1, p)$.
- In G(n, m) it is hypergeometric: how many of the $m$ chosen pairs fall among the stop's $n-1$ pairs.
- Both are within 0.0003 of the Poisson with $\lambda = 2.52$ (note 23):

| Neighbours $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random graph (Poisson 2.52) | 8.1% | 20.3% | 25.6% | 21.5% | 13.5% | 6.8% | 2.9% | 1.5% |
| Nottingham | 0% | 0.6% | **67.4%** | 18.7% | 9.6% | 1.8% | 1.0% | 0.9% |

**A good extra point.** A Poisson distribution has variance equal to its mean, here 2.52.

- Nottingham's degrees have the same mean, 2.52, but variance only 0.94.
- The ratio $\text{variance}/\text{mean} = 0.37$ (the *index of dispersion*) is far below the Poisson's 1.
- So the real degrees are *under-dispersed*: squeezed onto 2, because a bus stop sits on a road, with one stop before it and one after.
- The random graph spreads the same links much more unevenly. It has about 158 stops with no links at all.
  - Proof: each stop has no links with chance $(1-p)^{n-1} = 0.080$. Adding up over the $n$ stops (linearity of expectation) gives $1964 \times 0.080 = 158$.

**In the deck.** Slide 3's chart (real against Poisson) and slide 6's first column.

---

## 7. "More explanation on ν and the maths behind it"

**Short answer.** Arrive at a stop by following a random link. ν is the average number of *other* links that stop has: how many new stops one more step reaches. Here ν = 1.89.

**Step by step.**

1. **A link is more likely to lead to a busy junction than to a quiet stop.**

   ```math
   P(\text{arrive at a stop with } k \text{ links})=\frac{k\,p_k}{\langle k\rangle}.
   ```

   Proof:
   - There are $2m$ link ends. The $n\,p_k$ stops with $k$ links own $k\,n\,p_k$ of them.
   - So a random link end belongs to such a stop with chance $k\,n\,p_k/2m = k\,p_k/\langle k\rangle$, since $2m = n\langle k\rangle$.

2. **The mean degree of the stop you arrive at** is therefore

   ```math
   \sum_k k\cdot\frac{k\,p_k}{\langle k\rangle}=\frac{\langle k^2\rangle}{\langle k\rangle}=\frac{14312}{4948}=2.89 .
   ```

   This is *bigger* than the mean degree, 2.52: the friendship paradox (your friends have more friends than you do, on average). It can never be smaller, because

   ```math
   \frac{\langle k^2\rangle}{\langle k\rangle}-\langle k\rangle=\frac{\langle k^2\rangle-\langle k\rangle^2}{\langle k\rangle}=\frac{\operatorname{Var}(k)}{\langle k\rangle}\ \ge 0 .
   ```

   Here that is $0.94/2.52 = 0.37$.

3. **One of those links is the one you came in on**, so the number of *onward* links is one less:

   ```math
   \nu=\frac{\langle k^2\rangle}{\langle k\rangle}-1=\frac{\sum_v k_v(k_v-1)}{\sum_v k_v}=\frac{9364}{4948}=1.89 .
   ```

**Why it matters.**

- **ν is the branching factor of a search.** Each step outwards multiplies the frontier by about ν.
  - **Estimate:** in a random graph with these degrees, about $\langle k\rangle\nu^{d-1}$ stops are exactly $d$ links away.
  - For $d = 10$ that is about 784, and about 1,660 stops (85% of all of them) are within 10 links.
  - From Victoria Centre W1 the real network reaches only 244 stops within 10 links, and 1,835 within 40. That is geography.
- **The giant component.** For a random graph with given degrees, a giant connected piece exists when $\nu > 1$, and not when $\nu < 1$ (Molloy and Reed 1995). Here $\nu = 1.89$.
- **The loop counts.** ν also sets how many self-loops and double links stub matching makes (note 5):

  ```math
  \mathbb{E}[\text{self-loops}]=\sum_v\frac{\binom{k_v}{2}}{2m-1}=0.946\approx\frac{\nu}{2},\qquad
  \mathbb{E}[\text{double links}]=\sum_{u<v}\frac{2\binom{k_u}{2}\binom{k_v}{2}}{(2m-1)(2m-3)}=0.895\approx\frac{\nu^2}{4}.
  ```

  - **Proof for self-loops.**
    - In a uniform pairing, a given stub's partner is equally likely to be any of the other $2m-1$ stubs, by symmetry.
    - So each of the $\binom{k_v}{2}$ pairs of $v$'s own stubs is matched with chance $1/(2m-1)$.
    - Adding up the chances gives the expected count (linearity of expectation).
  - **Proof for double links.**
    - A double link between $u$ and $v$ needs two stubs of $u$ (in $\binom{k_u}{2}$ ways), two stubs of $v$ (in $\binom{k_v}{2}$ ways), and one of the 2 ways to pair the two with the two.
    - Two given pairs are both matched with chance $\frac{1}{2m-1}\cdot\frac{1}{2m-3}$. Given the first pair, the other $2m-2$ stubs are again a uniform pairing.
    - Then use linearity again.
  - **The approximations:** $\sum_{u<v}\binom{k_u}{2}\binom{k_v}{2}\approx\frac12\big(\sum_v\binom{k_v}{2}\big)^2$ and $(2m-1)(2m-3)\approx(2m)^2$ give $\nu/2$ and $\nu^2/4$.
  - **Cited:** for large $n$ both counts are Poisson, and independent (van der Hofstad 2017, ch. 7). So

    ```math
    P(\text{simple})\approx e^{-\nu/2-\nu^2/4}=e^{-0.946-0.895}=0.159 .
    ```

  - In 20,000 runs there were 0.942 loops and 0.889 double links on average, and 16.1% of runs were simple.
  - The simulated variances (0.943 and 0.887) are close to the means, as a Poisson count's should be.

**In the deck.**

- Slide 6 has the ν formula and the loop counts.
- Backup 12 has the derivation, as the mean "excess degree" of a stop reached along a link.

---

## 8. "More maths on slide 5, with real examples from the dataset and real-world context" (real against random)

**Short answer.**

- Random graphs spread out exponentially; a road network spreads out like a map. So real paths are 3.2–4.3 times longer.
- Bus routes loop round at termini and town centres, so there are 20–50 times more triangles than chance gives.

**Path length, step by step.**

1. **Estimate (random graph).** Within $d$ links of a stop there are about $\langle k\rangle^d$ stops. Setting $\langle k\rangle^d = n$ gives

   ```math
   \ell_{\text{random}}\approx\frac{\ln n}{\ln\langle k\rangle}=\frac{\ln 1964}{\ln 2.519}\approx 8.2 .
   ```

   The measured value is 7.9.

2. **Estimate (configuration model).** About $\langle k\rangle\nu^{\ell-1}$ stops are $\ell$ links away (note 7). Setting that equal to $n$ gives

   ```math
   \ell\approx\frac{\ln(n/\langle k\rangle)}{\ln\nu}+1\approx 11.4 .
   ```

   The measured value is 10.8.

3. **Estimate (a map).** Along a road the number of stops within $d$ links grows like $d$, and across a map like $d^2$. So typical distances grow like $\sqrt n\approx 44$, not like $\ln n$. The real mean is 34.2.

**In Nottingham.**

- **Example journeys:**

  | From | To | Stops |
  | --- | --- | --- |
  | Clifton Library | Arnold High Street (ASDA) | 35 |
  | Beeston Interchange | Arnold High Street | 34 |
  | Bulwell Bus Station | Carlton Square | 42 |

- The median distance between two stops is 33 stops; the middle 80% of pairs are 14–55 stops apart.
- **The diameter is 102 stops**, from Loughborough Endowed Schools to Miners Welfare.
  - The longest journey by time is 102 minutes (63.7 km), from Loughborough Endowed Schools to Fernwood.
  - In random graphs with the same size or degrees, the diameter is about 19–26.
- In real-world terms, a random network would be like every stop having express links to far-off places. Buses instead call at every stop along a road.

**Clustering and triangles.**

- **Clustering** is the share of the pairs of a stop's neighbours that are linked themselves (Watts and Strogatz 1998):

  ```math
  C=\frac1n\sum_i\frac{t_i}{\binom{k_i}{2}} .
  ```

- **In G(n, p)** two neighbours are linked with chance $p = 0.0013$, independently of everything else, so a stop's expected clustering is exactly $p$.
  - networkx counts stops with fewer than 2 neighbours as 0, and 28% of a random graph's stops are like that.
  - So the average is about $0.72 \times 0.0013 = 0.0009$; measured, 0.00097.
- **Estimate, with the real degrees:** $C\approx \nu^2/(n\langle k\rangle) = 0.0007$. Measured: 0.0007 (stub matching) and 0.0004 (swaps).
- **Nottingham has 0.028, 30 to 80 times more.**
- **Expected triangles.**
  - In G(n, p) each of the $\binom{n}{3}$ triples of stops is a triangle with chance $p^3$, so (linearity of expectation)

    ```math
    \mathbb{E}[T]=\binom{n}{3}p^3=2.7\approx\tfrac16\langle k\rangle^3 .
    ```

  - **Estimate, with the real degrees:** $\nu^3/6 = 1.1$.
  - **Nottingham has 54.**
- **Where they come from** (real examples):
  - **A block of four estate stops all joined to each other, giving 4 triangles:** Lark Hill Village, Bransdale Road, Clifton Lane The Dip and Clifton Pastures, in Clifton.
  - **A town-centre one-way system:** Arnold Front Street, High Street ASDA and Croft Road.
  - **A park and ride turning area:** Queens Drive Clifton Bridge North, Queens Drive P+R and B&Q Warehouse.
  - **A market-square loop:** Bingham Market Place, Langar Road and the White Lion.
  - **Junctions:** Canning Circus (Derby Road and Ilkeston Road) with Cathedral; Forest Road, Huntingdon Street and Forest Recreation Ground.

**In the deck.** Slide 7 has:

- the two charts;
- the formulas for $\ell$ and $C$, with the random-graph values labelled as estimates;
- the Clifton–Arnold example;
- the triangle examples.

Random failures moved to "what's next" (backup 16), as you asked.

---

## 9. "More maths and real-world comparable context on slide 6" (communities)

**Short answer.** Modularity Q measures how much more a split keeps links inside its groups than chance would.

- Nottingham's 34 communities keep 95.6% of links inside, where chance gives 3.6%.
- They are recognisable places: Clifton, Bulwell, West Bridgford, Beeston, Arnold, Bingham and so on.

**The maths, step by step.**

1. **The definition** (Newman and Girvan 2004):

   ```math
   Q=\frac{1}{2m}\sum_{i,j}\left[A_{ij}-\frac{k_ik_j}{2m}\right]\delta(c_i,c_j).
   ```

   - $A_{ij}$ is 1 if stops $i$ and $j$ are linked.
   - $k_ik_j/2m$ is about how many links stub matching would put between them: each of $i$'s $k_i$ stubs meets one of $j$'s $k_j$ stubs with chance about $1/2m$.
   - $\delta(c_i,c_j)$ is 1 if they are in the same community.

2. **Community by community.** For a community $c$, let:
   - $l_c$ be the number of links inside it;
   - $d_c$ be its stops' degrees added up.

   Inside $c$, $\sum_{i,j\in c}A_{ij} = 2l_c$ (each inside link counted from both ends) and $\sum_{i,j\in c}k_ik_j = d_c^2$. So

   ```math
   Q=\sum_c\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^2\right].
   ```

3. Reading it:
   - $l_c/m$ is the share of links inside $c$;
   - $(d_c/2m)^2$ is the chance that both ends of a link land in $c$ if link ends are placed at random.
4. Over all 34 communities: $0.956 - 0.036 = 0.920$.

**A worked community: Clifton.**

- Clifton has 99 stops, $l_c = 136$ links inside and 9 links leaving.
  - Each inside link gives 2 ends and each leaving link 1, so $d_c = 2\times 136 + 9 = 281$.
- So

  ```math
  Q_{\text{Clifton}}=\frac{136}{2474}-\left(\frac{281}{4948}\right)^2=0.0550-0.0032=0.0517 .
  ```

- The city centre: 107 stops, 143 links inside, 18 leaving.
- Newark on Trent and Balderton: 56 stops, 1 link leaving.

**Is 0.92 impressive?** Sparse spatial graphs always score high, so I compare like with like.

- The best split of a random graph with the same size or degrees reaches only 0.72–0.78, so these communities are real.
- With the same 16 parts: Louvain gets 0.90, plain-distance clusters 0.86, and NCT's colour lines 0.77.

**Real-world comparison: the colour lines.**

- A colour line is a *corridor brand*. For example, orange (routes 34–36) has stops in 10 communities.
- A community is an *area*. Clifton is served by four colour lines (navy at 44 of its stops, grey 17, sea blue 10, green 6), plus 22 stops on uncoloured routes.
- The communities match how people would name parts of Nottingham, while the colours match how NCT sells its routes.

**One more piece of maths (beyond the course): the resolution limit.**

- Merging two communities $c$ and $d$, joined by $e_{cd}$ links, changes Q by

  ```math
  \Delta Q=\frac{e_{cd}}{m}-\frac{d_c\,d_d}{2m^2}.
  ```

  Proof:
  - The $e_{cd}$ links between them become inside links, adding $e_{cd}/m$.
  - The chance term $(d_c/2m)^2 + (d_d/2m)^2$ becomes $((d_c+d_d)/2m)^2$, which is larger by $2d_cd_d/(2m)^2 = d_cd_d/2m^2$.
- So a merge raises Q exactly when $d_c\,d_d < 2m\,e_{cd}$.
- With one link between them, $2m\,e_{cd} = 4{,}948$.
  - Two equal communities, each with $d < \sqrt{4948} \approx 70$ (about 28 stops), would always be merged, however separate they look.
  - The threshold depends on the size $m$ of the whole network. This is Fortunato and Barthélemy's resolution limit (2007).
- **Our smallest community** is a second, small Arnold community: 18 stops, $d = 42$. It has one link to Arnold ($d = 160$) and one to Sherwood ($d = 203$).
  - Merging with Arnold: $42 \times 160 = 6{,}720 > 4{,}948$, so $\Delta Q = -0.00015$.
  - Merging with Sherwood: $\Delta Q = -0.00029$.
  - It survives because its neighbours are big.

**In the deck.** Slide 8 has:

- the Q formula with each symbol defined;
- 95.6% against 3.6%;
- how Louvain works (note 12);
- the literature strip (note 20);
- the chart at 16 parts.

---

## 10. "Label NMI and Rand index as what's happening next"

**Done.** Slide 9's next list has "Comparing splits: how far two splits agree: NMI and the adjusted Rand index". Backup 15 is labelled WHAT'S NEXT · COMPARING SPLITS.

**What they are, in case you're asked.** Both measure how far two splits of the same stops agree.

- **NMI** (normalised mutual information) asks: if I know a stop's community, how much do I learn about its colour line?

  ```math
  \mathrm{NMI}(X,Y)=\frac{2\,I(X;Y)}{H(X)+H(Y)},\qquad H(X)=-\sum_x p_x\log p_x,\qquad I(X;Y)=\sum_{x,y}p_{xy}\log\frac{p_{xy}}{p_x\,p_y}.
  ```

  It is 1 for identical splits and 0 for unrelated ones (Danon et al. 2005).

- **The adjusted Rand index (ARI)** looks at every *pair* of stops. Two splits agree on a pair if both put it together or both put it apart.
  - The Rand index is the share of pairs they agree on.
  - "Adjusted" subtracts the agreement expected by chance (Hubert and Arabie 1985). Let $n_{xy}$ be the number of stops in group $x$ of one split and group $y$ of the other, and $a_x$, $b_y$ the group sizes. Then

    ```math
    \mathrm{ARI}=\frac{\sum_{x,y}\binom{n_{xy}}{2}-E}{\tfrac12\big[\sum_x\binom{a_x}{2}+\sum_y\binom{b_y}{2}\big]-E},\qquad E=\frac{\sum_x\binom{a_x}{2}\sum_y\binom{b_y}{2}}{\binom{n}{2}}.
    ```

  - 0 means "no better than chance" and 1 means identical.
- **First values:** NCT's colour lines against the communities give NMI 0.57 and ARI 0.19. There is some agreement, but they are clearly different splits.

---

## 11. "Formulas need to be in LaTeX"

**Done.** Every formula in the deck is typeset with KaTeX, which uses the same fonts and layout as LaTeX. There are 22 formulas across the talk and the backups.

- The LaTeX source of each is in `../deck/equations.js`.
- It pastes straight into the report inside `\[ ... \]`.
- In PowerPoint you can paste it via Insert › Equation › LaTeX if you want an editable copy.

---

## 12. "Explain how Louvain works in real world examples"

**Short answer.** Louvain (Blondel et al. 2008) is a greedy "join the neighbours if it helps" method, repeated at bigger and bigger scales. It is like sorting streets into delivery rounds, then rounds into depots.

**Phase 1: local moves, step by step.**

1. Every stop starts in its own community.
2. Take a stop $i$ and try moving it into each neighbour's community $C$. Say $i$ has $k_i$ links, $k_{i,C}$ of them into $C$. The move changes Q by

   ```math
   \Delta Q=\frac{k_{i,C}}{m}-\frac{k_i\,d_C}{2m^2}.
   ```

   - **Proof:** this is the merge formula of note 9, with $i$ on its own as one community ($d = k_i$) and $e = k_{i,C}$ links to $C$.
   - The first term is the reward: links that become inside links.
   - The second is the cost: how many such links you'd expect anyway, since big communities attract links by chance.
3. Make the move with the biggest positive $\Delta Q$; if none is positive, stay.
4. Sweep through all the stops again and again until no move helps.

**A Nottingham example** ($m = 2{,}474$).

- A stop in the middle of the Clifton estate has 2 links, both to stops in a growing Clifton group with, say, $d_C = 50$:

  ```math
  \Delta Q=\frac{2}{2474}-\frac{2\times 50}{2\times 2474^2}=0.000808-0.000008=0.000800>0 ,
  ```

  so it joins. Stop by stop, a whole road joins up.
- Now take a stop with one link to a small group ($d = 50$) and one link to a big group ($d = 200$).
  - Joining the small one gives $0.000396$.
  - Joining the big one gives $0.000372$.
  - So it joins the small one: joining a big group is "less surprising", so it is worth less.

**Phase 2: zoom out.**

- Squash each community into one vertex. Links inside become a self-loop, and links between communities become weighted links.
- The squashed graph has exactly the same Q (proved in note 19), so phase 1 on it keeps raising the same Q.
- Repeat phase 1 on this smaller graph. Whole estates now join neighbouring estates if that raises Q.

**In Nottingham.**

- In one run: 1,964 stops, then 775 groups, then 291, 86, 36 and 34.
- The best of 20 runs ends at 34 communities, Q = 0.92.
- The order of the sweep is random, so different runs can differ slightly. That is why I take the best of 20.
- Leiden (Traag et al. 2019) finds 35 communities, also Q = 0.92, agreeing with Louvain at NMI 0.91.

**The real-world analogy.** A parcel firm assigns each street to the round it shares most roads with, but avoids overloading big rounds. Then it groups rounds into depots the same way.

**In the deck.** Slide 8 has a "How Louvain works" box with the 1,964 → 775 → 291 → 86 → 36 → 34 levels.

---

## 13. "Have we included walking distance and times between stops? If not we should, and label it as coming next rather than tram"

**Short answer.** Yes, it is built, and partly used. It is the first "next" item, and the tram has been dropped from the plan.

**What exists.**

- 16,334 walking links between stops up to 10 minutes apart on foot.
- They are measured along OpenStreetMap paths, not straight lines, at 4.8 km/h (80 m a minute, so 10 minutes = 800 m).
- 14,020 of them join stops that no bus link joins.

**First results.**

| Check | Bus only | With walking |
| --- | --- | --- |
| Mean journey respecting direction (no waiting) | 44.1 min | 34.9 min |
| Betweenness ranking | — | Spearman 0.81 with bus only; walking carries 6.1% of the shortest-path load |
| Communities (walks up to 10 min) | 34, Q 0.92 | 25, Q 0.87, NMI 0.79 |
| Communities (walks up to 5 min) | 34 | 34, NMI 0.80 |

**Coverage.** 81% of people live within 400 m of a stop and 98.9% within 800 m. The median walk to a stop is 249 m.

**Why it comes first.**

- It fixes the city-centre problem: routes end at different central stops, which in the bus-only graph are not joined (note 3).
- It touches every part of the network, whereas the tram would add one corridor.

**In the deck.**

- Slide 2 lists the 16,334 walking links as "built, and the next layer to add".
- Slide 9's first next step is "The walking layer: 16,334 walking links: journeys, betweenness, communities".
- Backup 13 shows the first community results.

---

## 14. "Does Louvain and most of slide 6 depend on the graph being directional vs undirectional?"

**Short answer.** The talk's maths doesn't use direction at all. Every formula on slide 8 (Q, $\Delta Q$, Louvain) is about the undirected graph. Taking direction into account would be a different model, so I ran it as a check, and the communities hardly change.

**Why so little changes.**

- Directed modularity (Leicht and Newman 2008) changes only the "expected by chance" part. It uses each stop's links out at one end and links in at the other, instead of its total links.
- If every link ran both ways, the two versions would agree exactly.
- Here 1,690 of the 1,964 stops (86%) have as many links in as out.
- A one-way link nearly always joins two stops of the same area, so it counts as "inside" either way.

**The check.** Directed Louvain finds 31 communities. They agree with the undirected 34 at NMI 0.84:

- 19 of the 34 communities come out at least 90% the same;
- 78% of stops sit in the directed community that best matches their undirected one.

**In the deck.** Backup 10, and the "if asked" line in slide 8's notes.

---

## 15. "Label commuting and the walking layer in communities (episode 5 content) and slide 10 as what's next"

**Done.**

- Commuting and walking moved off the talk's community slide.
- Backup 13 is now WHAT'S NEXT · COMMUNITIES WITH WALKING AND COMMUTING.
- Old backup 10 (every split scored on one graph) is now backup 15, WHAT'S NEXT · COMPARING SPLITS.
- Slide 9 lists both under "Communities, further" and "Comparing splits".
- Podcast episode 5 presents them as next steps too.

---

## 16. "What do these communities actually show? Could we make the buses more efficient by routing within communities? Efficiency of routes, grouping of buses? Slide 12 should be a main slide..."

**Short answer.**

- The communities show the network's **natural service areas**, and the **few links that tie them together**.
- They don't measure efficiency on their own: that needs passenger demand and costs, which the timetable doesn't have.
- They do point to where to look.

**What they show.**

1. **Areas, not lines.** Each community is a part of Nottingham whose stops are linked mostly to each other (Clifton, Bulwell, West Bridgford...).
   - NCT's colour lines are corridors that cross several areas. Orange (routes 34–36) touches 10 communities.
   - Both are sensible: radial lines get people into town, while communities describe local movement.
2. **The links between areas: 108 of 2,474 (4.4%).** Every journey between two areas must use one of these.
   - Some areas hang on a **single** link in this timetable: Newark on Trent and Balderton, East Leake and Stanford on Soar, Calverton, and Southwell.
   - A roadworks closure there cuts the area off from the rest of the bus network.
   - Caveat: the feed holds NCT plus some county and Centrebus routes. trentbarton (for example to Stapleford) is not in it.
3. **Where an interchange could go.** The stops at the ends of between-community links are natural transfer points between local and cross-town services.

**Could routing within communities be more efficient?** That is a real design idea in transport planning: trunk routes between areas, with local feeder loops inside each area. Our communities could define the areas. But to say it would be *more efficient*, you need:

- **demand:** where people actually travel;
- **cost:** buses and drivers needed.

The census commuting flows are a start. A measurable next step: the share of bus commuters' journeys that stay inside one community, against those that cross a boundary, and how many changes those need.

**The analytics angle.**

- Communities are like customer segments found from behaviour rather than from the brand's own categories.
- High-betweenness, low-service stops are like single points of failure in a system architecture.
- The talk's operator line puts it as: "stops with high betweenness but few buses, and the 108 links between communities, are where a closure hurts most and where interchanges could go."

**On the restructure you asked for.**

- Old backup 12 (the weighted close-up) is now part of slide 2.
- The old slides 2 and 3 became four high-level first-look slides:
  - 2: from timetable to weighted graph;
  - 3: long chains along roads, with the diameter;
  - 4: two corridors (betweenness);
  - 5: the central stops are not the busy stops.
- Rank correlation has its own slide (5), as you chose, so it isn't squeezed in.
- The talk is 9 slides, with timings adding up to 9:30.

---

## 17. "Add random failures to what's next"

**Done, fully moved.**

- Slide 9 lists "Random failures and closures: how fast the network falls apart, against theory".
- Backup 16 is WHAT'S NEXT · RANDOM FAILURES.

**What backup 16 shows.**

- **The real network halves after 14% of stops fail at random** (the average of 30 runs). Halving means the largest connected piece falls to half the stops.
- **Random graphs with the same degrees halve at 28%.**
  - That is the swap samples, and also the theory (Callaway et al. 2000).
  - Remove each stop with chance $f$, keeping it with chance $q = 1-f$. Write $G_0(x)=\sum_k p_kx^k$ and $G_1(x)=G_0'(x)/G_0'(1)$. The share of all stops in the largest piece is then

    ```math
    S=q\,\bigl[1-G_0(u)\bigr],\qquad u=1-q+q\,G_1(u),
    ```

    where $u$ is the smallest solution in $[0,1]$. With Nottingham's degrees, $S = \tfrac12$ at $f = 28.2\%$.
- **G(n, m) halves at 30%.**
- **The collapse point.** A stop reached along a link has on average ν onward links (note 7), and after random removal $q\nu$ of them survive. So the search keeps growing while $q\nu > 1$ (Molloy and Reed's criterion on the thinned graph). That gives

  ```math
  f_c=1-\frac{1}{\nu}=1-\frac{1}{\kappa-1},\qquad \kappa=\frac{\langle k^2\rangle}{\langle k\rangle}=2.89,\qquad f_c=0.47 ,
  ```

  which is Cohen et al. (2000).
- **Why the real network is weaker.** The degrees are the same, so the cause is the wiring.
  - Real links follow roads, in corridors joined at a few points, so there are few ways round a failure.
  - It is not the chains of two-neighbour stops: they are no longer than in the rewired copies (2.01 against 2.16 stops on average).

**What's next there:**

- targeted closures: removing 2% of stops by degree, or 9% by betweenness, halves the network;
- real corridor closures, such as Trent Bridge or the ring road;
- whether walking links make it more robust.

---

## 18. "Configuration model: does this assume undirected? If directed, how does it change? If undirected, won't self-loops technically change the degree?"

**Short answer.**

- Yes, the version in the talk is undirected, like all the talk's maths.
- A directed version exists, and is a next step (below).
- Self-loops: no, a self-loop doesn't change the degree, *if* you count degree as link ends. But it does reduce the number of distinct neighbours, which is why I only keep simple graphs.

**Self-loops and degree.**

- In the configuration model a stop's degree is its number of stubs (link ends).
- A self-loop uses *two* of the same stop's stubs, so it adds 2 to that stop's degree. That is why the adjacency matrix has $A_{vv} = 2$: then $\sum_j A_{vj} = k_v$ still holds.
- So stub matching keeps every degree exactly (note 5).

But your instinct is right:

- If "degree" means "how many different stops am I joined to", a self-loop gives the stop nothing, and a double link counts one neighbour twice.
- If you simply *delete* the loops and double links (the "erased" configuration model), degrees *do* change.
  - Each erased loop takes 2 from its stop.
  - Each double link collapsed to one link takes 1 from each end.
- That is why I **reject** non-simple graphs and redo them. Note 5 proves that the kept graphs have exactly the real degrees and are all equally likely.

**The directed version (next, not in the talk).**

- Each stop has in-stubs and out-stubs, and each out-stub is paired with a random in-stub. That keeps every stop's links in and links out.
- A Nottingham subtlety:
  - 213 of the 2,474 links run both ways.
  - A directed configuration model would scatter those two-way pairs at random, so almost no link would come out two-way.
  - A fairer directed random model keeps two-way links two-way: it randomises the 213 two-way links and the 2,261 one-way links separately.

**In the deck.** Backup 12 has the undirected loop counts. Slide 6's notes have an "if asked about direction" line.

---

## 19. "Should we prioritise the quotient graph over slide 6?"

**Your answer settled it.** The quotient graph is built *from* the communities, so it has to come after them. It is in "what's next" (slide 9, under "Communities, further") and on backup 14.

**What it adds, in case you're asked.**

- Each of the 34 communities becomes one vertex.
- Two communities are joined by a link weighted by the number of bus links between them, $e_{cd}$. Each community has a self-loop of weight $l_c$ for its inside links.
- The 108 bus links between communities become 61 weighted links. The quotient graph has mean degree 3.6 and diameter 6.

**Proof that it has exactly the same modularity, 0.92.**

- A vertex's strength is $2l_c + \sum_{d\ne c}e_{cd}$, since the self-loop counts twice. That is $d_c$: each inside link has both ends in $c$, and each leaving link one.
- The total weight is $\sum_c l_c + \sum_{c<d}e_{cd} = m$: every link is counted once.
- So, with each vertex in its own group, the quotient graph's Q is $\sum_c\left[l_c/m - (d_c/2m)^2\right]$, the same sum as before. $\blacksquare$

**What else it shows.**

- The city centre is its hub, with betweenness 0.40.
- Merging any two neighbouring communities would lower Q: the best merge changes Q by $-0.00008$. So the split can't be improved by merging two communities.
- It is the step Louvain repeats at each level (note 12).

---

## 20. "A very, very high-level literature review of Louvain, then Newman and Girvan"

**Done, as a strip of four cards on slide 8:**

| Year | Who | What |
| --- | --- | --- |
| 2002 | Girvan and Newman | Find communities by repeatedly cutting the link with the highest betweenness |
| 2004 | Newman and Girvan | Modularity Q, to score a split and choose where to stop cutting |
| 2008 | Blondel et al. (Louvain) | Maximise Q fast, greedily, at growing scales |
| 2019 | Traag et al. (Leiden) | Fixes Louvain's flaw: it can return disconnected communities |

The side branches, in case you're asked:

- **Fortunato and Barthélemy (2007):** Q cannot see small communities in big networks, the resolution limit (note 9).
- **Leicht and Newman (2008):** directed modularity, used only for the direction check (notes 1 and 14).

I checked all six references' details online (table at the end).

---

## 21. "We don't need date timelines on the what's next"

**Done.** Slide 9 lists six next steps with no dates:

1. The walking layer.
2. Waiting and transfer times.
3. Communities, further: the quotient graph, census commuting zones and the directed case.
4. Comparing splits (NMI and ARI).
5. Random failures and closures.
6. Proofs, written up for the report: the Poisson loop counts, the swap chain, the quotient graph's Q.

The deadlines (poster 5 March, dissertation 14 April) are still in `HANDOVER.md`.

---

## 22. "Why is there no waiting or transfer time? Never mind, I see it's in the plan for January"

**Right.** It is the second "next" step, now without the date.

**The maths you'd use (worth knowing for questions).** If the gaps between buses are $H$ minutes and you turn up at a random time, your expected wait is

```math
\mathbb{E}[W]=\frac{\mathbb{E}[H^2]}{2\,\mathbb{E}[H]}=\frac{\mathbb{E}[H]}{2}\left(1+\mathrm{CV}^2\right),
```

where $\mathrm{CV}$ is the coefficient of variation of the gaps (standard deviation over mean).

**Proof.**

1. Over a long day, a gap of length $h$ covers a share of the time proportional to $h$.
2. So the gap you land in has length $h$ with chance proportional to $h\,f(h)$, where $f$ is the distribution of gap lengths. Normalised, that is $h\,f(h)/\mathbb{E}[H]$. Long gaps are over-represented: you are more likely to arrive during one.
3. Inside the gap you arrive at a uniform time, so you wait $h/2$ on average.
4. Hence $\mathbb{E}[W]=\sum_h \frac{h\,f(h)}{\mathbb{E}[H]}\cdot\frac h2=\frac{\mathbb{E}[H^2]}{2\mathbb{E}[H]}$.
5. Using $\mathbb{E}[H^2]=\operatorname{Var}(H)+\mathbb{E}[H]^2$ gives the second form. $\blacksquare$

**What it means.**

- **Perfectly regular buses** ($\mathrm{CV} = 0$): you wait half the gap.
- **Completely random buses** (Poisson arrivals, so exponential gaps, whose standard deviation equals their mean: $\mathrm{CV} = 1$): you wait the *whole* average gap. This is the waiting-time (inspection) paradox.

**In Nottingham** (from the timetable):

| Link | Buses an hour | Mean gap | CV | Expected wait | Wait if evenly spaced |
| --- | --- | --- | --- | --- | --- |
| Turpin Ave → Newton Rd (2 routes) | 12 | 4.97 min | 0.81 | 4.1 min | 2.5 min |
| Forest Rd → Huntingdon St (14 routes) | 35.8 | 1.68 min | 0.45 | 1.0 min | 0.84 min |

- On the first link two routes bunch together, so you wait 1.64 times as long as you would with even spacing.
- On busy links the median ratio is 1.09.
- The top ring-road stop has 65 buses a day in both directions together: about one every half hour each way, so a 15-minute average wait.
- Adding waits will pull betweenness towards the busy corridors.

---

## 23. "Explain to me, and add somewhere on the deck, why we use Poisson and not binomial"

**Short answer.**

- The degree in a random graph *is* binomial in G(n, p), and hypergeometric in G(n, m).
- With 1,963 possible neighbours, each with a tiny chance, it is indistinguishable from the Poisson with the same mean. They differ by at most 0.00015.
- The Poisson needs only one number, the mean.

**Proof of the limit, step by step.**

1. In G(n, p), a given stop is linked to each of the other $n-1$ stops independently with chance $p$. So its degree is binomial:

   ```math
   P(k)=\binom{n-1}{k}p^k(1-p)^{n-1-k}.
   ```

2. Keep the mean fixed, $\lambda = (n-1)p = 2.519$, and let $n$ grow, so $p = \lambda/(n-1)$ shrinks.
3. Three pieces each tend to something simple:
   - $\binom{n-1}{k}\,p^k = \dfrac{(n-1)(n-2)\cdots(n-k)}{k!}\cdot\dfrac{\lambda^k}{(n-1)^k}\to\dfrac{\lambda^k}{k!}$, because each of the $k$ factors over $n-1$ tends to 1;
   - $(1-p)^{n-1} = \left(1-\dfrac{\lambda}{n-1}\right)^{n-1}\to e^{-\lambda}$, the definition of $e^{-\lambda}$ as a limit;
   - $(1-p)^{-k}\to 1$, because $p\to 0$.
4. So

   ```math
   \binom{n-1}{k}\Big(\frac{\lambda}{n-1}\Big)^{k}\Big(1-\frac{\lambda}{n-1}\Big)^{n-1-k}\;\longrightarrow\;e^{-\lambda}\frac{\lambda^k}{k!}.
   ```

   This is the "law of small numbers": many independent rare chances add up to a Poisson.

**How close is it here?** With $n = 1{,}964$ and $p = 0.0012834$:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Binomial | 0.0804 | 0.2028 | 0.2556 | 0.2147 | 0.1352 | 0.0681 | 0.0285 | 0.0103 |
| Poisson | 0.0805 | 0.2028 | 0.2555 | 0.2146 | 0.1351 | 0.0681 | 0.0286 | 0.0103 |

- The largest difference is 0.00015.
- The exact G(n, m) law (hypergeometric) differs from the binomial by at most 0.00012.
- The variances are 2.514 (hypergeometric), 2.516 (binomial) and 2.519 (Poisson).

**Why say Poisson:**

1. One parameter: the mean, $2m/n$.
2. It is what the literature calls this graph: the "Poisson random graph".
3. The theory (branching, the giant component, path lengths) is cleanest in the Poisson limit.
4. Neither binomial nor Poisson is exact for G(n, m) anyway, and Poisson is the common limit of all three.
5. It gives a quick test. Poisson variance equals the mean, and Nottingham's variance is 0.94 against a mean of 2.52 (note 6).

**In the deck.**

- Slide 3 has a "Why Poisson, not binomial?" card with the formula.
- Backup 11 has the limit, the table and these reasons.

---

## 24. "Adjust the question list big time: they'll ask why the graph is how it is, why I looked into something, and 'have you looked into...', not trivia or proofs"

**Done.** Section 6 of `Revision pack.md` is rebuilt around the questions they will really ask: why the graph is the way it is, why you chose each method or check, and "have you looked at...?". That covers things in the plan, things deliberately left out, and things not yet considered.

- There are 42 questions in four groups.
- The counts of stops and links went, and so did derivations to perform on the spot.
- Each answer is 2–4 sentences you can say out loud, pointing to a backup slide where there is one.
- The question drill (podcast episode 8) is recorded from this bank.

---

## References: what I checked online

I checked each reference's details by web search on 6 December, against the publisher's or an index's record: authors, year, title, journal, volume and pages. That confirms each one exists and is cited correctly. **It is not a reading of the papers, and NTU's rules still need you to check every reference yourself.**

| Reference | Matches a publisher or index record? | Where I checked | Note |
| --- | --- | --- | --- |
| Blondel et al. (2008), *J. Stat. Mech.* P10008 | Yes | [arXiv 0803.0476](https://arxiv.org/abs/0803.0476) | |
| Brandes (2001), *J. Math. Sociol.* 25(2), 163–177 | Yes | [BibSonomy](https://www.bibsonomy.org/bibtex/1dff547c1a86412c8f3742aab68f7a243/dbenz) | Only in this file (note 4), not on the slides |
| Callaway, Newman, Strogatz and Watts (2000), 'Network robustness and fragility: percolation on random graphs', *Phys. Rev. Lett.* 85(25), 5468–5471 | Yes | [arXiv cond-mat/0007300](https://arxiv.org/abs/cond-mat/0007300) | On backup 16: the 28% |
| Cohen et al. (2000), *Phys. Rev. Lett.* 85(21), 4626–4628 | Yes | [arXiv cond-mat/0007048](https://arxiv.org/abs/cond-mat/0007048) | On backup 16 and the references slide |
| Danon et al. (2005), *J. Stat. Mech.* P09008 | Yes | [arXiv cond-mat/0505245](https://arxiv.org/abs/cond-mat/0505245) | arXiv orders the authors Danon, Duch, Díaz-Guilera, Arenas; journal-style citations (and the deck) use Danon, Díaz-Guilera, Duch, Arenas. Check the published PDF |
| Erdős and Rényi (1959), *Publ. Math. Debrecen* 6, 290–297 | Yes | [Publicationes Mathematicae](https://publi.math.unideb.hu/paper/2769) | Issue 3–4 |
| Fortunato and Barthélemy (2007), *PNAS* 104(1), 36–41 | Yes | [PMC1765466](https://pmc.ncbi.nlm.nih.gov/articles/PMC1765466) | Online December 2006 |
| Fosdick et al. (2018), *SIAM Review* 60(2), 315–355 | Yes | [arXiv 1608.00607](https://arxiv.org/abs/1608.00607v3) | |
| Freeman (1977), *Sociometry* 40(1), 35–41 | Yes | [BibSonomy](https://bibsonomy.org/bibtex/17ff13dc1fa197ed99dadeb6e23cf070b) | |
| Girvan and Newman (2002), *PNAS* 99(12), 7821–7826 | Yes | [PMC122977](https://pmc.ncbi.nlm.nih.gov/articles/PMC122977) | On slide 8 |
| Hubert and Arabie (1985), 'Comparing partitions', *J. Classification* 2(1), 193–218 | Yes | [doi 10.1007/BF01908075](https://doi.org/10.1007/BF01908075) | On backup 15: the adjusted Rand index |
| Leicht and Newman (2008), *Phys. Rev. Lett.* 100, 118703 | Yes | [arXiv 0709.4500](https://ar5iv.arxiv.org/html/0709.4500) | On backup 10: the directed check only |
| Molloy and Reed (1995), *Random Struct. Algorithms* 6(2–3), 161–180 | Yes | [researchr](https://researchr.org/publication/MolloyR95a/bibtex) | |
| Newman and Girvan (2004), *Phys. Rev. E* 69, 026113 | Yes | [arXiv cond-mat/0308217](https://arxiv.org/abs/cond-mat/0308217) | |
| Norris (1997), *Markov Chains*, Cambridge University Press, Theorem 1.8.3 | **Only partly.** The book is standard. Aldous and Fill's notes cite its Theorem 1.8.3 as the convergence theorem | [Aldous and Fill, ch. 2](https://www.stat.berkeley.edu/users/aldous/RWG/Book_Ralph/Ch2.S1.html) | Only in this file (note 5). **Check the theorem's statement in the book.** Your MATH30421 notes define irreducible chains but don't prove this theorem |
| Traag et al. (2019), *Sci. Rep.* 9, 5233 | Yes | [PMC6435756](https://pmc.ncbi.nlm.nih.gov/articles/PMC6435756) | |
| van der Hofstad (2017), *Random Graphs and Complex Networks*, Vol. 1, CUP, ch. 7 (the configuration model) | Yes | [Cambridge](https://www.cambridge.org/core/books/random-graphs-and-complex-networks/AA6578462E56868A874B083E082C9FE7) | The hardback came out on 22 December 2016; the copyright year is 2017. 2017 is fine; some lists give 2016. Cited for the Poisson loop counts |
| von Ferber et al. (2009), *Eur. Phys. J. B* 68, 261–275 | Yes | [EconPapers](https://econpapers.repec.org/RePEc:spr:eurphb:v:68:y:2009:i:2:p:261-275) | |
| Watts and Strogatz (1998), *Nature* 393, 440–442 | Yes | [Springer](https://link.springer.com/article/10.1038/30918) | |

- "Havel–Hakimi" in note 5 names the idea behind the proof; no reference is cited for it.
- The ring-road facts in note 3 come from [legislation.gov.uk](https://legislation.gov.uk/uksi/2003/1122/schedule/made) and [OpenStreetMap](https://www.openstreetmap.org/way/30015428/history/21).

Every number in this file comes from the scripts in `code/` and their outputs in `outputs/`. The swap-chain bound (note 5) and the percolation value (note 17) were computed on 6 December from the saved graph, `outputs/network_metrics/bus_undirected.graphml`.
