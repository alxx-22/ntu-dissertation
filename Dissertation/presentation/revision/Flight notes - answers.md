# Your flight notes, answered

*Written 6 December 2026, the day before the talk.* Each of your notes is quoted below, with:

- **Short answer:** the answer in a sentence or two;
- **The maths:** step by step;
- **In Nottingham:** the real examples;
- **In the deck:** what changed.

The deck is now `../Nottingham buses against random graphs - 9 slides.pptx`. Your notes used the old 7-slide numbering, so this table maps old slides to new ones:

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

Formulas below are LaTeX. They render on GitHub, and the same LaTeX is in `../deck/equations.js`.

---

## 1. "If 60% of links are one way then why undirected not directed"

**Short answer.** Undirected is the right choice for what the talk asks, and I checked the directed version: it gives the same corridors and the same communities. Direction matters for journey times, and the talk says so.

**Why the talk's questions don't need direction.**

- The talk asks about *shape*: which stops are joined, how clustered they are, and which groups they form.
- A one-way link still joins the same two stops. Most one-way links come from one-way streets, town-centre loops and terminus loops. There a bus goes out along one street and comes back along a nearby one.
- So the area is the same either way; only the order of the stops differs.

**The maths: directed modularity reduces to the undirected one when every link is two-way.**

1. Directed modularity (Leicht and Newman 2008) is

   ```math
   Q_d=\frac{1}{m_d}\sum_{i,j}\left[A_{ij}-\frac{k_i^{\text{out}}\,k_j^{\text{in}}}{m_d}\right]\delta(c_i,c_j).
   ```

2. Now suppose every link runs both ways.
   - Then $A$ is symmetric and $k^{\text{out}} = k^{\text{in}} = k$.
   - There are $m_d = 2m$ arcs.
3. Substituting gives

   ```math
   Q_d=\frac{1}{2m}\sum_{i,j}\left[A_{ij}-\frac{k_i k_j}{2m}\right]\delta(c_i,c_j)=Q.
   ```

4. So any gap between $Q_d$ and $Q$ comes only from the one-way links. Here that gap is small.

**In Nottingham.**

| Check | Undirected (the talk) | Directed |
| --- | --- | --- |
| Links | 1,911 | 2,670 arcs: 759 two-way pairs and 1,152 one-way arcs (60% of links) |
| Connected | 1 piece | 3 strongly connected pieces; the largest has 1,494 of the 1,496 stops |
| Communities | Q = 0.927, 34 communities | $Q_d$ = 0.916, 30 communities, NMI 0.85 with the undirected ones |
| The undirected communities, scored the other way | — | $Q_d$ = 0.913 |
| NCT's colour lines, 16 parts | Q = 0.746 | $Q_d$ = 0.764: still last, behind distance clusters (0.859) and Louvain (0.900). *New check, 6 Dec* |
| Betweenness, top stops | Western Blvd 0.254, Trent Bridge 0.251 | Trent Bridge 0.255, Western Blvd 0.227, Valley Rd 0.211. Spearman 0.79 with undirected; 15 of the top 20 the same. *New check, 6 Dec* |
| Mean journey (no waiting) | 29.9 min | 39.3 min |

Where direction does matter is journey times. One-way loops add about 9 minutes to an average journey, because you can't ride a loop backwards. That belongs with waiting times in the journey-time part of the project.

**Two more reasons to use undirected:**

- The random-graph models (G(n, m), the configuration model) and Louvain are standard and well understood in undirected form.
- The directed versions (see note 18) are a step further, and they are on the "next" list.

**In the deck.**

- Slide 2 says "undirected, though 60% are served one way only (backup)".
- Backup 10 puts the direction table and $Q_d$ side by side with the merging rule.

---

## 2. "Why merge 200 metres same name, I understand how it helps for shortest path and weights at choke areas like Trent Bridge"

**Short answer.** A passenger thinks of "the stop" as one place, whichever side of the road they stand on. Merging makes a vertex a *place*, not a pole. The rule is deliberately cautious: the names must match and the stops must be within 200 m.

**Why "same name".**

- Operators name a stop after the place. The two sides of a road share a name; different boarding points have different names.
  - Bulwell Bus Station's stands A–H stay as separate stops.
  - Two unrelated parallel roads 100 m apart are not joined.
- Merging by distance alone would glue such things together.

**Why 200 m.**

- 200 m is wide enough to catch the two sides of a road even where the stops are staggered or on a dual carriageway.
- It is small enough never to join two different places that share a name. A "Church Street" in two villages is kilometres apart.

**What goes wrong without merging.** A two-way road becomes two parallel one-way strands that meet only at the ends. So:

- the stop count jumps from 1,496 to 2,414;
- triangles almost vanish (clustering 0.007 against 0.107), because the two strands never close a triangle;
- paths get longer (diameter 111 stops against 102);
- at a junction like Trent Bridge, betweenness is split across four poles instead of counted once for the place.

**It is robust.**

| Rule | Stops | Links | Diameter | Mean path | Clustering |
| --- | --- | --- | --- | --- | --- |
| Same name within 200 m (used) | 1,496 | 1,911 | 102 | 33.5 | 0.107 |
| No merging | 2,414 | 2,708 | 111 | 37.1 | 0.007 |
| Same name within 200 m, and any stops within 100 m | 1,172 | 1,435 | 97 | 30.5 | 0.111 |

The leading corridor, from the city centre over Trent Bridge, leads betweenness under every rule.

**In the deck.** This table is on backup 10. Slide 2 says "points with the same name within 200 m are one stop, so both sides of a road count once".

---

## 3. "Where is the ring road, more context on that"

**Short answer.** It is the A6514, Nottingham's outer ring road. It runs about 3–4 km from the centre, from the A52 near the Queen's Medical Centre in the west, north along Middleton Boulevard and Western Boulevard, then east along Valley Road towards the A60 Mansfield Road. It lets you go between suburbs without passing through the city centre.

**In Nottingham.** The top betweenness stops by travel time are these:

| Stop | Betweenness | Buses a day | km from centre |
| --- | --- | --- | --- |
| Western Blvd, Bluecoat School | 0.254 | 65 | 3.2 |
| Western Blvd, The Crown | 0.254 | 249 | 2.8 |
| Trent Bridge, Victoria Embankment | 0.251 | 804 | 1.7 |
| Valley Rd, Hucknall Rd | 0.236 | 69 | 3.8 |
| Western Blvd, Chalfont Drive | 0.226 | 58 | 3.0 |
| Aspley Gardens, Radford Road, Newport Drive, Valley Rd Futurist, Whatton Rise | 0.20–0.22 | 32–69 | 3.1–3.8 |

**Which buses run along it.**

- In the timetable, the ring-road stops are served mainly by NCT routes 53, 54 and 55 (and A2), which run along the ring road. Between them they make about 40, 28 and 13 trips a day past Western Boulevard.
- Busier routes cross it, such as the pink route 28 at The Crown.

**Why it carries so many shortest paths.** Take a journey from the south-west (Clifton, Beeston) to the north (Bulwell, Arnold, Bestwood). Going via the ring road avoids the centre, which is slow and has many stops. There is also a catch in the bus-only graph:

- Routes from the south end at city-centre stops that are not linked by bus to the northern routes' stops.
- So in the bus-only graph, even Clifton to Victoria Centre goes round the ring road (37 stops).
- In real life you would walk 5–10 minutes across the centre.
- This is exactly why the walking layer comes next.

The second, waiting, effect is in note 22. With no waiting time, the 65-bus-a-day ring road counts as just as fast as a 1,000-bus-a-day corridor.

**In the deck.**

- Slide 4's map now labels "Outer ring road (A6514)".
- The text says Western Blvd is on the ring road, 3 km north-west of the centre.

Sources for the road: the A6514 Trunk Road (A52 to A60) (Detrunking) Order 2003, [legislation.gov.uk](https://legislation.gov.uk/uksi/2003/1122/schedule/made), and OpenStreetMap's tagging of Western Boulevard as A6514, [openstreetmap.org](https://www.openstreetmap.org/way/30015428/history/21). I did not find a source naming Middleton Boulevard as A6514 outright; Nottingham City Council treats it as part of the ring road scheme.

---

## 4. "Maths behind the formula on slide 3" (betweenness)

**Short answer.** Betweenness is the share of all quickest journeys between other stops that pass through a stop.

**The formula.**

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
5. **Divide by that number of pairs.** This turns the count into a share between 0 and 1, so stops (and networks) of different sizes can be compared.

**Toy example (now on slide 4).** Five stops on a road, A–B–C–D–E.

- The pairs not involving C are AB, AD, AE, BD, BE and DE: $\binom{4}{2} = 6$ pairs.
- C lies on the paths A–D, A–E, B–D and B–E: 4 of them.
- So $b(C) = 4/6$.
- An end stop (A or E) lies on no path between two others, so $b = 0$.

**In Nottingham.**

- $n = 1{,}496$, so there are $\binom{1495}{2} = 1{,}116{,}765$ pairs of other stops.
- Western Blvd's $b = 0.254$ means the quickest journeys of about 283,000 of those pairs pass through it.

**How it is computed.**

- igraph runs a shortest-path search (Dijkstra's algorithm, by minutes) from every stop.
- It then adds up the shares backwards along each search tree. This is Brandes's algorithm.
- It takes time of order $nm + n^2\log n$, instead of the $n^3$ of checking every pair separately.

If you want to cite it: Brandes, U. (2001) 'A faster algorithm for betweenness centrality', *Journal of Mathematical Sociology*, 25(2), pp. 163–177. I checked these details online ([Wikipedia's entry](https://en.wikipedia.org/wiki/Brandes%27_algorithm), [BibSonomy](https://www.bibsonomy.org/bibtex/1dff547c1a86412c8f3742aab68f7a243/dbenz)), but it is not on the slides, and you should check it yourself before using it.

**In the deck.**

- Slide 4 has the formula in LaTeX, a line defining each symbol, and the toy example.
- The original idea is Freeman (1977).

---

## 5. "A lot more explaining on configuration model stub matching and edge swaps"

**Short answer.** Both build random graphs in which **every stop keeps its own degree**. Stub matching is the textbook model, with exact theory, but it can make loops and double links. Edge swaps always give a simple graph, and sample them all equally in the long run.

**Stub matching, step by step.**

1. Cut every link in half. Each half is a *stub*. Stop $v$ gets $k_v$ stubs; in all there are $2m = 3{,}822$.
2. Shuffle the stubs and pair them up at random. Every pairing is equally likely, and there are $(2m-1)(2m-3)\cdots 3\cdot 1$ of them.
3. Each pair becomes a link. Every stop still has exactly $k_v$ link ends, so **every degree is kept**.
4. The catch: two stubs of the same stop can pair up, giving a **self-loop**. Two stops can also be joined twice, giving a **double link**. A bus network has neither.
5. The fix: if the result is not simple, throw it away and redo. That keeps only simple graphs, and every simple graph with these degrees is equally likely. In 20,000 runs, 14.8% were simple; the theory says 14.6% (note 7 for the maths).

**Edge swaps, step by step.**

1. Start from the real network.
2. Pick two links at random, $a$–$b$ and $c$–$d$.
3. Rewire them to $a$–$d$ and $c$–$b$:

   ```math
   \{a,b\},\{c,d\}\;\longrightarrow\;\{a,d\},\{c,b\}
   ```

   Each of $a, b, c, d$ loses one link and gains one, so **every degree is kept**.
4. If the new links would make a loop or a double link, skip this swap.
5. Repeat many times. I did 10 swaps per link, so 19,110 swaps per sample.

**Why the swaps sample every simple graph equally (the Markov chain argument).**

- Each swap is a step of a Markov chain on the set of simple graphs with these degrees.
- A swap and the swap that undoes it are equally likely, $P(G\to G') = P(G'\to G)$, so the transition matrix is symmetric.
- A symmetric chain has the uniform distribution as a stationary distribution.
- So, run long enough (and the chain can reach every such graph from every other, which is known for simple graphs), every simple graph with these degrees is equally likely.
- That is the same target as stub matching with rejection, reached by a different road.
- Fosdick et al. (2018) set out which version to use when.

**Why both models?** They check each other.

- Their results agree closely: mean path 9.92 (swaps) against 9.94 (stubs), and clustering 0.0013 against 0.0008.
- So the comparison doesn't depend on how the random graphs were made.
- In P-space only swaps work, because there $\nu = 111$ and stub matching essentially never gives a simple graph ($P \approx 10^{-1369}$).

**In the deck.** Slide 6, with a picture of each model, the formulas and these steps; more on backup 12.

---

## 6. "Erdős–Rényi: how does mean degree stay the same, and how does the degree distribution look for that graph"

**Short answer.**

- In G(n, m) the number of links is fixed at $m$, so the degrees always add up to $2m$. The mean is therefore $2m/n$ in *every* sample, not just on average.
- One stop's degree is binomial, very close to Poisson with mean 2.55. It is bell-shaped around 2, with 8% of stops having no links at all.

**The maths: why the mean is fixed.**

1. Every link has two ends, so adding up all the degrees counts every link twice (the handshake lemma):

   ```math
   \sum_v k_v = 2m .
   ```

2. In G(n, m) you choose exactly $m = 1{,}911$ of the $\binom{n}{2}$ possible pairs, so $\sum_v k_v = 3{,}822$ in every sample. Hence

   ```math
   \langle k\rangle=\frac{2m}{n}=\frac{3822}{1496}=2.555\ \text{exactly}.
   ```

3. In the other version, G(n, p), each pair is a link with chance $p$ independently, so $m$ itself is random. The mean degree is then $2.555$ only on average, and it varies a little from sample to sample. Using G(n, m) means the random graphs have exactly the same number of links as Nottingham. Any difference then comes from *where* the links go.

**The maths: the shape of the distribution.**

- A given stop is linked to each of the other $n-1 = 1{,}495$ stops with chance $p = m/\binom{n}{2} = 0.0017$.
- So its degree is Binomial$(n-1, p)$, which is almost exactly Poisson with $\lambda = 2.555$ (note 23):

| Neighbours $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random graph (Poisson 2.555) | 7.8% | 19.9% | 25.4% | 21.6% | 13.8% | 7.0% | 3.0% | 1.6% |
| Nottingham | 0% | 1.1% | **63.0%** | 23.6% | 7.8% | 2.3% | 1.1% | 1.1% |

**A good extra point.** A Poisson distribution has variance equal to its mean, here 2.55.

- Nottingham's degrees have the same mean, 2.55, but variance only 1.00.
- The ratio $\text{variance}/\text{mean} = 0.39$ (the *index of dispersion*) is far below the Poisson's 1.
- So the real degrees are *under-dispersed*: squeezed onto 2, because a bus stop sits on a road with one stop before it and one after.
- The random graph spreads the same links much more unevenly, including 116 stops (8% of 1,496) with no links at all.

**In the deck.** Slide 3's chart (real against Poisson) and slide 6's first column.

---

## 7. "More explanation on ν and the maths behind it"

**Short answer.** Arrive at a stop by following a random link. ν is the average number of *other* links that stop has: how many new stops one more step reaches. Here ν = 1.95.

**Step by step.**

1. **A link is more likely to lead to a busy junction than to a quiet stop.** A stop with $k$ links is the end of $k$ link ends. So the chance that a random link end belongs to a stop with $k$ links is proportional to $k\,p_k$:

   ```math
   P(\text{arrive at a stop with } k \text{ links})=\frac{k\,p_k}{\langle k\rangle}.
   ```

2. **The mean degree of the stop you arrive at** is therefore

   ```math
   \sum_k k\cdot\frac{k\,p_k}{\langle k\rangle}=\frac{\langle k^2\rangle}{\langle k\rangle}=2.95,
   ```

   which is *bigger* than the mean degree 2.55. This is the friendship paradox: your friends have more friends than you do, on average.

3. **One of those links is the one you came in on**, so the number of *onward* links is one less:

   ```math
   \nu=\frac{\langle k^2\rangle}{\langle k\rangle}-1=\frac{\sum_v k_v(k_v-1)}{\sum_v k_v}=\frac{7444}{3822}=1.95 .
   ```

**Why it matters.**

- **ν is the branching factor of a search.** Each step outwards multiplies the frontier by about ν.
  - So in a random graph with these degrees the number of stops within $d$ links grows like $2.55\,\nu^{d-1}$.
  - 10 links would in theory reach over 2,000 stops: everyone.
  - From Victoria Centre the real network reaches only 54 stops in 10 links, and 1,044 in 40 links. That is geography.
- **The giant component.** If $\nu > 1$, the search keeps growing and a giant connected piece exists. If $\nu < 1$, it dies out. This is Molloy and Reed's criterion (1995).
- **The loop counts.** ν also sets how many self-loops and double links stub matching makes:

  ```math
  \mathbb{E}[\text{self-loops}]=\sum_v\frac{\binom{k_v}{2}}{2m-1}\approx\frac{\nu}{2}=0.97,\qquad \mathbb{E}[\text{double links}]\approx\frac{\nu^2}{4}=0.95 .
  ```

  - **Self-loops.** Stop $v$ has $\binom{k_v}{2}$ pairs of its own stubs. Each pair is matched with chance $1/(2m-1)$.
  - **Double links.** A double link between $u$ and $v$ needs:
    - two stubs of $u$, in $\binom{k_u}{2}$ ways;
    - two stubs of $v$, in $\binom{k_v}{2}$ ways;
    - one of 2 ways to pair the two with the two;
    - each such pairing has chance about $1/(2m)^2$.

    Adding over pairs of stops gives $\nu^2/4$.
  - For large $n$ both counts are Poisson, and independent (van der Hofstad 2017, ch. 7), so

    ```math
    P(\text{simple})\approx e^{-\nu/2-\nu^2/4}=e^{-0.97-0.95}=0.146 .
    ```

  - 20,000 runs gave 0.97 loops, 0.95 double links and 14.8% simple.

**In the deck.**

- Slide 6 has the ν formula and the loop counts.
- Backup 12 has the derivation and the "arrive along a link" picture.

---

## 8. "More maths on slide 5, with real examples from the dataset and real-world context" (real against random)

**Short answer.**

- Random graphs spread out exponentially; a road network spreads out like a map. So real paths are 3.4–4.5 times longer.
- Bus routes loop round at termini and town centres, so there are far more triangles than chance gives.

**Path length, step by step.**

1. **In a random graph**, the number of stops within $d$ links of a stop grows like $\langle k\rangle^d$. Setting $\langle k\rangle^d = n$ gives

   ```math
   \ell_{\text{random}}\approx\frac{\ln n}{\ln\langle k\rangle}=\frac{\ln 1496}{\ln 2.555}\approx 7.8,
   ```

   and the measured value is 7.5.

2. **With the real degrees** (configuration model), use ν instead (note 7):

   ```math
   \ell\approx\frac{\ln(n/\langle k\rangle)}{\ln\nu}+1\approx 10.6,
   ```

   and the measured value is 9.9.

3. **On a road map**, the number of stops within $d$ links grows like $d$ along a road, or $d^2$ across a map. So paths grow more like $\sqrt{n}\approx 39$, not $\ln n$. The real mean is 33.5.

**In Nottingham.**

- **Example journeys:**

  | From | To | Stops |
  | --- | --- | --- |
  | Clifton Library | Arnold High Street | 34 |
  | Beeston Interchange | Arnold | 33 |
  | Bulwell | Carlton Square | 42 |

- The median distance between two stops is 32 stops; the middle 80% of pairs are 14–55 stops apart.
- **The diameter is 102 stops**, from Loughborough Endowed Schools to Miners Welfare. In a random graph it would be about 18–22.
- In real-world terms, a random network would be like every stop having express links to far-off places. Buses instead call at every stop along a road.

**Clustering and triangles.**

- **Clustering** is the share of the pairs of a stop's neighbours that are linked themselves:

  ```math
  C=\frac1n\sum_i\frac{t_i}{\binom{k_i}{2}} .
  ```

- **In G(n, m)** two neighbours are linked with chance $p = \langle k\rangle/(n-1) = 0.0017$, so $C \approx 0.0017$.
- **With the real degrees**, $C\approx \nu^2/(n\langle k\rangle) = 0.001$.
- **Nottingham has 0.107**, a hundred times more.
- **Expected triangles:** $\binom{n}{3}p^3\approx\langle k\rangle^3/6 = 2.8$ in G(n, m), and $\nu^3/6 = 1.2$ with the real degrees. **Nottingham has 143.**
- **Where they come from** (real examples):
  - **Terminus loops:** Rise Park Bus Terminus, Pine Hill Close and Old Farm Road.
  - **Town-centre one-way systems:** Arnold High Street ASDA, Arnold Croft Road and Arnold Front Street.
  - **Park and ride turning areas:** Queens Drive, Clifton Bridge North, Queens Drive P+R and B&Q Warehouse.
  - **Market squares:** Bingham Market Place, Langar Road and the White Lion.

**In the deck.** Slide 7 now has:

- the two charts;
- the formulas for $\ell$, $C$, the random-graph path length and the expected triangles;
- the Clifton–Arnold example;
- the triangle examples.

Random failures moved to "what's next" (backup 16), as you asked.

---

## 9. "More maths and real-world comparable context on slide 6" (communities)

**Short answer.** Modularity Q measures how much more a split keeps links inside its groups than chance would. Nottingham's 34 communities keep 96.2% of links inside, where chance gives 3.5%. They are recognisable places: Clifton, Bulwell, West Bridgford, Beeston, Arnold, Bingham and so on.

**The maths, step by step.**

1. For a community $c$, let:
   - $l_c$ be the number of links inside it;
   - $d_c$ be its stops' degrees added up (its share of all $2m$ link ends).
2. The share of links inside $c$ is $l_c/m$.
3. If links were placed at random with the same degrees, a link end would land in $c$ with chance $d_c/2m$. So a whole link would fall inside $c$ with chance $(d_c/2m)^2$.
4. Modularity adds up "actual minus expected":

   ```math
   Q=\sum_c\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^2\right].
   ```

5. Over all 34 communities: $0.962 - 0.035 = 0.927$.

**A worked community: Clifton.**

- Clifton has 81 stops, $l_c = 111$ links inside and $d_c = 228$, with only 6 links leaving it.
- So

  ```math
  Q_{\text{Clifton}}=\frac{111}{1911}-\left(\frac{228}{3822}\right)^2=0.0581-0.0036=0.0545 .
  ```

- The city centre: 80 stops, 120 links inside, 10 leaving.
- Newark on Trent: 39 stops, 1 link leaving.

**Is 0.93 impressive?** Sparse spatial graphs always score high, so I compare like with like:

- The best split of a random graph reaches only 0.71–0.77, so these communities are real.
- With the same 16 parts, Louvain gets 0.91, plain-distance clusters 0.85, and NCT's colour lines 0.75.

**Real-world comparison: the colour lines.**

- A colour line is a *corridor brand*. For example, orange (routes 34–36) has stops in 9 communities.
- A community is an *area*. Clifton is served by 5 colour lines.
- The communities match how people would name parts of Nottingham, while the colours match how NCT sells its routes.

**One more piece of maths (beyond the course): the resolution limit.**

- Merging two communities $c$ and $d$, joined by $e_{cd}$ links, changes Q by

  ```math
  \Delta Q=\frac{e_{cd}}{m}-\frac{d_c\,d_d}{2m^2},
  ```

  so the merge raises Q whenever $d_c\,d_d < 2m\,e_{cd}$.
- With one link between them, $2m\,e_{cd} = 3{,}822$. So two equal communities each smaller than $d \approx \sqrt{3822} \approx 62$ (about 25 stops) would always be merged, however separate they look.
- The threshold depends on the size $m$ of the whole network: Fortunato and Barthélemy's resolution limit.
- Our smallest community, Bakersfield/Sneinton (21 stops, $d = 45$, one link out), survives because its neighbour is large.

**In the deck.** Slide 8 has:

- the Q formula with each symbol defined;
- 96.2% against 3.5%;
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
  - "Adjusted" subtracts the agreement expected by chance, so 0 means "no better than chance" and 1 means identical.
- **First values:** NCT's colour lines against the communities give NMI 0.58 and ARI 0.20. There is some agreement, but the colour lines and the communities are clearly different splits.

---

## 11. "Formulas need to be in LaTeX"

**Done.** Every formula in the deck is now typeset with KaTeX, which uses the same fonts and layout as LaTeX. There are 24 formulas across the talk and the backups.

- The LaTeX source of each is in `../deck/equations.js`.
- It pastes straight into the report inside `\[ ... \]`.
- In PowerPoint you can paste it via Insert › Equation › LaTeX if you want an editable copy.

---

## 12. "Explain how Louvain works in real world examples"

**Short answer.** Louvain is a greedy "join the neighbours if it helps" method, repeated at bigger and bigger scales. It is like sorting streets into delivery rounds, then rounds into depots.

**Phase 1: local moves, step by step.**

1. Every stop starts in its own community.
2. Take a stop $i$ and try moving it into each neighbour's community $C$. Moving $i$ (with $k_i$ links, $k_{i,C}$ of them into $C$) changes Q by

   ```math
   \Delta Q=\frac{k_{i,C}}{m}-\frac{k_i\,d_C}{2m^2}.
   ```

   The first term is the reward: links that become inside links. The second is the cost: how many such links you'd expect anyway, since big communities attract links by chance.
3. Make the move with the biggest positive $\Delta Q$; if none is positive, stay.
4. Sweep through all the stops again and again until no move helps.

**A Nottingham example.**

- A stop in the middle of the Clifton estate has 2 links, both to stops in a growing Clifton group with, say, $d_C = 50$:

  ```math
  \Delta Q=\frac{2}{1911}-\frac{2\times 50}{2\times 1911^2}=0.00105-0.00001>0 ,
  ```

  so it joins. Stop by stop, a whole road joins up.
- Now take a stop with one link to a small group ($d = 50$) and one link to a big group ($d = 200$).
  - Joining the small one gives $0.000510$.
  - Joining the big one gives $0.000469$.
  - So it joins the small one: joining a big group is "less surprising", so it is worth less.

**Phase 2: zoom out.**

- Squash each community into one vertex. Links inside become a self-loop, and links between communities become weighted links.
- Then repeat phase 1 on this smaller graph. Whole estates now join neighbouring estates if that raises Q.

**In Nottingham.**

- In one run: 1,496 stops, then 576 groups, then 217, then 74, then 37.
- The best of 20 runs ends at 34 communities, Q = 0.927.
- The order of the sweep is random, so different runs can differ slightly. That is why I take the best of 20.

**The real-world analogy.** A parcel firm assigns each street to the round it shares most roads with, but avoids overloading big rounds. Then it groups rounds into depots the same way.

**In the deck.** Slide 8 has a "How Louvain works" box with the 1,496 → 576 → 217 → 74 → 37 levels.

---

## 13. "Have we included walking distance and times between stops? If not we should, and label it as coming next rather than tram"

**Short answer.** Yes, it is built, and partly used. It is now the first "next" item; the tram has been dropped from the plan.

**What exists.**

- 10,088 walking links between stops up to 10 minutes apart on foot.
- They are measured along OpenStreetMap paths (not straight lines), at 4.8 km/h (80 m a minute, so 10 minutes = 800 m).
- 8,301 of them join stops that no bus link joins.

**First results.**

| Check | Bus only | With walking |
| --- | --- | --- |
| Mean journey, directed (no waiting) | 39.3 min | 34.4 min |
| Betweenness ranking | — | Spearman 0.866 with bus-only; walking carries 4.8% of the shortest-path load |
| Communities (walks up to 10 min) | 34, Q 0.927 | 22, Q 0.853, NMI 0.79; the city centre becomes one community |
| Communities (walks up to 5 min) | 34 | 35, NMI 0.84 |

**Coverage.** 81% of people live within 400 m of a stop and 98.9% within 800 m; the median walk to a stop is 249 m.

**Why it comes first.**

- It fixes the city-centre problem: routes end at different central stops, which in the bus-only graph are not joined (note 3).
- It touches every part of the network, whereas the tram would add one corridor.

**In the deck.**

- Slide 2 shows the walking links (grey, in the close-up) and says "built, and the next layer to add".
- Slide 9's first next step is "The walking layer: 10,088 walking links: journeys, betweenness, communities".
- Backup 13 shows the first community results.

---

## 14. "Does Louvain and most of slide 6 depend on the graph being directional vs undirectional?"

**Short answer.** In principle yes, because modularity's "expected by chance" term changes. In practice hardly at all, and the slide-8 conclusions hold either way.

**Why.**

- Directed modularity compares each arc $i \to j$ with $k_i^{\text{out}}k_j^{\text{in}}/m$ instead of $k_ik_j/2m$.
- When every link is two-way the two are *identical* (note 1).
- Most stops have equal in- and out-degree (all but 189 of 1,496), so the expected terms barely change.
- A one-way link usually joins two stops of the same area, so it is "inside" either way.

**The numbers.**

- Directed Louvain finds 30 communities with $Q_d = 0.916$, against 34 with Q = 0.927. The NMI between the two splits is 0.85.
- The slide-8 comparison under directed modularity (*new, 6 Dec*), at 16 parts:

  | Split | $Q_d$ |
  | --- | --- |
  | Louvain | 0.900 |
  | Distance clusters | 0.859 |
  | Colour lines | 0.764 |

  The same order as undirected (0.908, 0.853, 0.746).

**In the deck.** Backup 10, and the "if asked" line in slide 8's notes.

---

## 15. "Label commuting and the walking layer in communities (episode 5 content) and slide 10 as what's next"

**Done.**

- Commuting and walking moved off the talk's community slide.
- Backup 13 is now WHAT'S NEXT · COMMUNITIES WITH WALKING AND COMMUTING.
- Old backup 10 (every split scored on one graph) is now backup 15, WHAT'S NEXT · COMPARING SPLITS.
- Slide 9 lists both under "Communities, further" and "Comparing splits".
- Note that podcast episode 5 still describes them as part of the talk, because it was recorded for the 7-slide deck.

---

## 16. "What do these communities actually show? Could we make the buses more efficient by routing within communities? Efficiency of routes, grouping of buses? Slide 12 should be a main slide..."

**Short answer.**

- The communities show the network's **natural service areas**, and the **few links that tie them together**.
- They don't measure efficiency on their own: that needs passenger demand and costs, which the timetable doesn't have.
- They do point to where to look.

**What they show.**

1. **Areas, not lines.** Each community is a part of Nottingham whose stops are linked mostly to each other (Clifton, Bulwell, West Bridgford...).
   - NCT's colour lines are corridors that cross several areas. Orange (routes 34–36) touches 9 communities.
   - Both are sensible: radial lines get people into town, while communities describe local movement.
2. **The links between areas: 72 of 1,911 (3.8%).** Every journey between two areas must use one of these.
   - Some areas hang on a **single** link in this timetable: Newark on Trent, East Leake/Stanford on Soar, Stapleford/Bramcote, Mapperley/Bakersfield and Bakersfield/Sneinton.
   - A roadworks closure there cuts the area off from the rest of the bus network.
   - Caveat: the feed holds NCT plus some county and Centrebus routes. trentbarton (for example to Stapleford) is not in it.
3. **Where an interchange could go.** The stops at the ends of between-community links are natural transfer points between local and cross-town services.

**Could routing within communities be more efficient?** That is a real design idea in transport planning: trunk routes between areas, with local feeder loops inside each area. Our communities could define the areas. But to say it would be *more efficient*, you need:

- **demand:** where people actually travel;
- **cost:** buses and drivers needed.

The 2011 census commuting flows are a start. A measurable next step is the share of bus commuters' journeys that stay inside one community, against those that cross a boundary and how many changes those need.

**The analytics angle.**

- Communities are like customer segments found from behaviour rather than from the brand's own categories.
- High-betweenness, low-service stops are like single points of failure in a system architecture.
- The talk's operator line puts it as: "stops with high betweenness but few buses, and the 72 links between communities, are where a closure hurts most and where interchanges could go."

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
- Backup 16 is WHAT'S NEXT · RANDOM FAILURES. It covers:
  - the real network halves after 11% of stops fail, against 29% for random graphs with the same degrees;
  - the theory's collapse point:

    ```math
    f_c=1-\frac{1}{\kappa-1},\qquad \kappa=\frac{\langle k^2\rangle}{\langle k\rangle}=2.95,\qquad f_c=0.49 .
    ```

    This formula is Cohen et al. (2000), built on Molloy and Reed's criterion. I added Cohen et al. to the references and checked its details online.
- What's next there:
  - targeted closures (3% of stops by degree, or 5% by betweenness, halve the network);
  - real corridor closures, such as Trent Bridge or the ring road;
  - whether walking links make it more robust.

---

## 18. "Configuration model: does this assume undirected? If directed, how does it change? If undirected, won't self-loops technically change the degree?"

**Short answer.**

- Yes, the version in the talk is undirected.
- The directed version pairs *out*-stubs with *in*-stubs.
- And no, a self-loop doesn't change the degree, *if* you count degree as link ends. But it does reduce the number of distinct neighbours, which is why we only keep simple graphs.

**Self-loops and degree.**

- In the configuration model a stop's degree is its number of stubs (link ends).
- A self-loop uses *two* of the same stop's stubs, so it adds 2 to that stop's degree. That is why the adjacency matrix has $A_{vv} = 2$.
- So stub matching keeps every degree exactly.

But your instinct is right:

- If "degree" means "how many different stops am I joined to", a self-loop gives the stop nothing, and a double link counts one neighbour twice.
- And if you simply *delete* the loops and double links (the "erased" configuration model), degrees *do* change. Each erased loop takes 2 from its stop, and each collapsed double link takes 1 from each end.
- That is why I **reject** non-simple graphs and redo them. The kept graphs have exactly the real degrees and are all equally likely.

**The directed version.**

1. Each stop has $k^{\text{in}}$ in-stubs and $k^{\text{out}}$ out-stubs, with $m$ of each in all.
2. Pair each out-stub with a random in-stub. All $m!$ pairings are equally likely, and every stop keeps both its in- and out-degree.
3. A self-loop is now an out-stub of $v$ paired with an in-stub of $v$. The expected number is

   ```math
   \mathbb{E}[\text{self-loops}]=\frac{\sum_v k_v^{\text{in}}\,k_v^{\text{out}}}{m},
   ```

   which is 2.04 for Nottingham's 2,670 arcs (against 0.97 undirected).
4. A self-loop adds 1 to the stop's in-degree and 1 to its out-degree.
5. Directed edge swaps: $a\to b$, $c\to d$ become $a\to d$, $c\to b$. They keep every in- and out-degree.

**A Nottingham subtlety (a good "next" point).**

- 759 of the 1,911 links run both ways.
- A directed configuration model would scatter those two-way pairs at random, so almost no link would come out two-way.
- A fairer directed null model keeps two-way links two-way: randomise the 759 two-way links and the 1,152 one-way arcs separately.

**In the deck.** Backup 12 has the directed formula; slide 6's notes have an "if asked about direction" line.

---

## 19. "Should we prioritise the quotient graph over slide 6?"

**Your answer settled it:** the quotient graph is built *from* the communities, so it has to come after them. It is now in "what's next" (slide 9, under "Communities, further") and on backup 14.

**What it adds, in case you're asked.**

- Each of the 34 communities becomes one vertex.
- Two communities are joined by a link weighted by the number of bus links between them, and each has a self-loop for its inside links.
- Each vertex then has strength $d_c$, and the total weight is still $m$. So the quotient graph has *exactly* the same modularity, 0.927.
- The city centre is its hub, with betweenness 0.39.
- Merging any two neighbouring communities would lower Q, so the split is a local optimum.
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
- **Leicht and Newman (2008):** directed modularity (note 1).

I checked all six references' details online (table at the end).

---

## 21. "We don't need date timelines on the what's next"

**Done.** Slide 9 lists six next steps with no dates:

1. The walking layer.
2. Waiting and transfer times.
3. Communities, further: the quotient graph, census commuting zones and the directed case.
4. Comparing splits (NMI and ARI).
5. Random failures and closures.
6. Proofs.

The deadlines (poster 5 March, dissertation 14 April) are still in `HANDOVER.md`.

---

## 22. "Why is there no waiting or transfer time? Never mind, I see it's in the plan for January"

**Right.** It is the second "next" step, now without the date.

**The maths you'd use (worth knowing for questions).**

- If buses come every $H$ minutes and you turn up at a random time, your expected wait is

  ```math
  \mathbb{E}[W]=\frac{\mathbb{E}[H^2]}{2\,\mathbb{E}[H]}=\frac{\mathbb{E}[H]}{2}\left(1+\mathrm{CV}^2\right),
  ```

  where $\mathrm{CV}$ is the coefficient of variation of the gaps.
- **Perfectly regular buses** ($\mathrm{CV} = 0$): you wait half the gap.
- **Completely random buses** (Poisson, $\mathrm{CV} = 1$): you wait the *whole* average gap. This is the waiting-time (inspection) paradox: you are more likely to arrive during a long gap.
- **In Nottingham:**
  - The top ring-road stop has 65 buses a day, both directions together. That is roughly one every half hour each way, so a 15-minute average wait.
  - The busiest city stops have a bus every minute or two.
  - Adding waits will pull betweenness towards the busy corridors.

---

## 23. "Explain to me, and add somewhere on the deck, why we use Poisson and not binomial"

**Short answer.**

- The degree in a random graph *is* binomial: strictly, hypergeometric in G(n, m).
- With 1,495 possible neighbours, each with a tiny chance, it is indistinguishable from the Poisson with the same mean. They differ by at most 0.0002.
- The Poisson needs only one number, the mean.

**The maths, step by step.**

1. In G(n, p), a given stop is linked to each of the other $n-1$ stops independently with chance $p$. So its degree is binomial:

   ```math
   P(k)=\binom{n-1}{k}p^k(1-p)^{n-1-k}.
   ```

2. Keep the mean fixed, $\lambda = (n-1)p = 2.555$, and let $n$ grow, so $p = \lambda/(n-1)$ shrinks.
3. Three pieces each tend to something simple:
   - $\binom{n-1}{k}\,p^k = \dfrac{(n-1)(n-2)\cdots(n-k)}{k!}\cdot\dfrac{\lambda^k}{(n-1)^k}\to\dfrac{\lambda^k}{k!}$, because each of the $k$ factors over $n-1$ tends to 1.
   - $(1-p)^{n-1} = \left(1-\dfrac{\lambda}{n-1}\right)^{n-1}\to e^{-\lambda}$, the definition of $e$.
   - $(1-p)^{-k}\to 1$, because $p\to 0$.
4. So

   ```math
   \binom{n-1}{k}\Big(\frac{\lambda}{n-1}\Big)^{k}\Big(1-\frac{\lambda}{n-1}\Big)^{n-1-k}\;\longrightarrow\;e^{-\lambda}\frac{\lambda^k}{k!}.
   ```

   This is the "law of small numbers": many independent rare chances add up to a Poisson.

**How close is it here?** With $n = 1{,}496$ and $p = 0.0017089$:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Binomial | 0.0775 | 0.1984 | 0.2537 | 0.2162 | 0.1380 | 0.0705 | 0.0300 | 0.0109 |
| Poisson | 0.0777 | 0.1985 | 0.2536 | 0.2160 | 0.1379 | 0.0705 | 0.0300 | 0.0110 |

- The largest difference is 0.0002.
- The exact G(n, m) law (hypergeometric) differs from the binomial by at most 0.00016.
- The variances are 2.547 (hypergeometric), 2.550 (binomial) and 2.555 (Poisson).

**Why say Poisson:**

1. One parameter: the mean, $2m/n$.
2. It is what the literature calls this graph: the "Poisson random graph".
3. The theory (branching, giant component, path lengths) is cleanest in the Poisson limit.
4. Neither binomial nor Poisson is exact for G(n, m) anyway, and Poisson is the common limit of all three.
5. It gives a quick test. Poisson variance equals the mean, and Nottingham's variance is 1.00 against a mean of 2.55 (note 6).

**In the deck.**

- Slide 3 has a "Why Poisson, not binomial?" card with the formula.
- Backup 11 has the limit, the table and these reasons.

---

## 24. "Adjust the question list big time: they'll ask why the graph is how it is, why I looked into something, and 'have you looked into...', not trivia or proofs"

**In progress (6 December).** Section 6 of `Revision pack.md` is being rewritten around three kinds of question:

- why the graph is the way it is;
- why you chose each method or check;
- "have you looked at...?", for things in the plan, things deliberately left out and things not yet considered.

The counts of stops and links go, and so do derivations to perform on the spot. Each answer will be 2–4 sentences you can say out loud, pointing to a backup slide where there is one. The question drill (podcast episode 8) will be re-recorded from the new bank.

---

## References: what I checked online

I checked each reference's details by web search on 6 December, against the publisher's or an index's record: authors, year, title, journal, volume and pages. That confirms each one exists and is cited correctly. **It is not a reading of the papers, and NTU's rules still need you to check every reference yourself.**

| Reference | Matches a publisher or index record? | Where I checked | Note |
| --- | --- | --- | --- |
| Blondel et al. (2008), *J. Stat. Mech.* P10008 | Yes | [arXiv 0803.0476](https://arxiv.org/abs/0803.0476) | |
| Brandes (2001), *J. Math. Sociol.* 25(2), 163–177 | Yes | [BibSonomy](https://www.bibsonomy.org/bibtex/1dff547c1a86412c8f3742aab68f7a243/dbenz) | Only in this file (note 4), not on the slides |
| Cohen et al. (2000), *Phys. Rev. Lett.* 85(21), 4626–4628 | Yes | [arXiv cond-mat/0007048](https://arxiv.org/abs/cond-mat/0007048) | Added to backup 16 and slide 20 |
| Danon et al. (2005), *J. Stat. Mech.* P09008 | Yes | [arXiv cond-mat/0505245](https://arxiv.org/abs/cond-mat/0505245) | arXiv orders the authors Danon, Duch, Díaz-Guilera, Arenas; journal-style citations (and the deck) use Danon, Díaz-Guilera, Duch, Arenas. Check the published PDF |
| Erdős and Rényi (1959), *Publ. Math. Debrecen* 6, 290–297 | Yes | [Publicationes Mathematicae](https://publi.math.unideb.hu/paper/2769) | Issue 3–4 |
| Fortunato and Barthélemy (2007), *PNAS* 104(1), 36–41 | Yes | [PMC1765466](https://pmc.ncbi.nlm.nih.gov/articles/PMC1765466) | Online December 2006 |
| Fosdick et al. (2018), *SIAM Review* 60(2), 315–355 | Yes | [arXiv 1608.00607](https://arxiv.org/abs/1608.00607v3) | |
| Freeman (1977), *Sociometry* 40(1), 35–41 | Yes | [BibSonomy](https://bibsonomy.org/bibtex/17ff13dc1fa197ed99dadeb6e23cf070b) | |
| Girvan and Newman (2002), *PNAS* 99(12), 7821–7826 | Yes | [PMC122977](https://pmc.ncbi.nlm.nih.gov/articles/PMC122977) | New on slide 8 |
| Leicht and Newman (2008), *Phys. Rev. Lett.* 100, 118703 | Yes | [arXiv 0709.4500](https://ar5iv.arxiv.org/html/0709.4500) | New on backup 10 |
| Molloy and Reed (1995), *Random Struct. Algorithms* 6(2–3), 161–180 | Yes | [researchr](https://researchr.org/publication/MolloyR95a/bibtex) | |
| Newman and Girvan (2004), *Phys. Rev. E* 69, 026113 | Yes | [arXiv cond-mat/0308217](https://arxiv.org/abs/cond-mat/0308217) | |
| Traag et al. (2019), *Sci. Rep.* 9, 5233 | Yes | [PMC6435756](https://pmc.ncbi.nlm.nih.gov/articles/PMC6435756) | |
| van der Hofstad (2017), *Random Graphs and Complex Networks*, Vol. 1, CUP | Yes | [Cambridge](https://www.cambridge.org/core/books/random-graphs-and-complex-networks/AA6578462E56868A874B083E082C9FE7) | The hardback came out on 22 December 2016; the copyright year is 2017. 2017 is fine; some lists give 2016 |
| von Ferber et al. (2009), *Eur. Phys. J. B* 68, 261–275 | Yes | [EconPapers](https://econpapers.repec.org/RePEc:spr:eurphb:v:68:y:2009:i:2:p:261-275) | |
| Watts and Strogatz (1998), *Nature* 393, 440–442 | Yes | [Springer](https://link.springer.com/article/10.1038/30918) | |

The ring-road facts in note 3 come from [legislation.gov.uk](https://legislation.gov.uk/uksi/2003/1122/schedule/made) and [OpenStreetMap](https://www.openstreetmap.org/way/30015428/history/21).

The new numbers in this file (directed betweenness, directed Q of the colour lines, degree variance, community counts) were computed on 6 December from the repo's saved graphs, with the same smoothed travel times as the deck.
