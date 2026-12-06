# Episode 2: The graph, the diameter and betweenness

*Slides 2 to 5: how the timetable becomes a graph, why stops are merged within 35 metres, degrees against Poisson, the weights, shortest paths, the diameter, betweenness and Spearman's rank correlation. About 13 minutes.*

**Emma:** Episode two: the graph itself, and the first measures. That's slides two to five.

**George:** Let's start at the very beginning: how does a timetable become a graph?

**Emma:** Go on then. What's a vertex?

**George:** A vertex is a stop. But there's a catch. The timetable has a separate point, a pole, for each side of the road. If you kept them all, one place would turn into two vertices, and a two-way road would become two one-way strands that only meet at the ends. So poles with the same name within 35 metres are one stop.

**Emma:** Why 35 metres?

**George:** It comes from the data. On the study day 2,414 poles are served, and 1,848 of them share their name with another pole. For each of those, measure the distance to its nearest pole with the same name. The median is 36.7 metres, and the middle half lie between 19 and 66 metres. So 35 metres is about the median: it joins the stops that face each other across a road, and keeps staggered or distant ones apart.

**Emma:** Give me an example.

**George:** Woodborough Road by Victoria Centre has two poles 18 metres apart. They become one stop, with 999 buses a day. A third pole, 58 metres away, stays separate. And Trent Bridge's two poles are 43 metres apart, so they stay two stops, one for each direction.

**Emma:** And why must the names match?

**George:** Because different boarding points have different names, like Bulwell bus station's stands, A to H. Merging by distance alone would glue those together.

**Emma:** Does the radius matter much?

**George:** Less than you'd think. From 35 metres right up to 200 metres, the diameter stays at 102 stops, and the mean path stays between 33.5 and 34.2. Clustering grows with the radius, because merging closes loops. With no merging at all, triangles almost vanish. That's all on backup slide ten.

**Emma:** So that gives 1,964 stops. And the edges?

**George:** Two stops are joined if they're consecutive on at least one trip. So if a bus goes from stop A straight to stop B, there's a link between A and B. That gives 2,474 links. This way of building the graph is called L-space, and we'll meet its partner, P-space, later on.

**Emma:** Then the degree of a stop is just its number of neighbours.

**George:** Yes. And the mean degree has a neat formula. Every link has two ends, so if you add up all the degrees you count every link twice. That's the handshake lemma: the total degree is two m, where m is the number of links. Divide by n, the number of stops: two times 2,474, over 1,964, which is 2.52. The largest degree is 10.

**Emma:** And the striking number on slide three is 67%.

**George:** 67% of stops have exactly two neighbours. Think about a stop halfway along a road: there's one stop before it and one after it. So most of the network is long chains along roads, joined at a few junctions.

**Emma:** And the comparison on the chart is a random graph.

**George:** Right: G(n, m), a random graph with the same number of stops and links. Its degrees are Poisson with mean 2.52. That gives only about a quarter of stops with two neighbours, a fifth with one, and 8% with none at all.

**Emma:** Where does the Poisson come from? That's a likely question.

**George:** In a random graph, each of the other 1,963 stops is linked to your stop with a small chance p, about 0.0013. So your stop's degree counts successes in 1,963 trials, each with a small chance: that's a binomial distribution. Now let n grow while the mean stays fixed, and the binomial tends to the Poisson with the same mean. Here the two differ by at most 0.0002, so on the chart you couldn't tell them apart. That's backup slide eleven.

**Emma:** And the formula?

**George:** The probability of degree k is e to the minus lambda, times lambda to the k, over k factorial. With lambda equal to 2.52, the probability of degree zero is e to the minus 2.52, about 0.080. Multiply by lambda to get degree one: about 0.20. Then multiply by lambda over two to get degree two: about 0.26.

**Emma:** So about 8% of a random graph's stops would have no links at all.

**George:** Each stop has no links with a chance of about 0.08, so adding up over all the stops, by linearity of expectation, you expect about 158 of them. That's one reason a random graph with this many links falls apart into about 180 separate pieces, while the real network is in one piece.

**Emma:** And there's a neat extra point about the variance.

**George:** A Poisson distribution has its variance equal to its mean, 2.52. Nottingham's degrees have the same mean, but a variance of only 0.94. They're squeezed onto two, because a bus stop sits on a road.

**Emma:** The second big number on slide two is 91%.

**George:** 2,261 of the 2,474 links, which is 91%, are served in one direction only. Mostly that's because the two sides of a road are separate stops whenever their poles are more than 35 metres apart, so each side carries one direction. For half of the one-way links, the buses back run between the stops with the same names on the other side of the road. For 80%, they run between stops within 150 metres of each end.

**Emma:** So the talk treats the links as undirected.

**George:** Yes. The questions are about shape: which stops are joined, and which areas they form. And as a check, the directed version finds 31 communities, which agree with the 34 undirected ones at an NMI of 0.84. Direction matters for journey times, and those come next.

**Emma:** Then there's the weights. Why does that matter?

**George:** For anything to do with distance, each bus link gets its scheduled travel time. But the timetable only gives whole minutes. When two stops are close together, the minutes often don't change, so 20% of links came out as zero seconds.

**Emma:** Which would make a fifth of the network free to travel along.

**George:** Exactly. So you spread each trip's minutes along the road distance between its stops. After that, only 0.3% of links are under ten seconds, and the median speed is 21 kilometres an hour, which is believable for a city bus.

**Emma:** And the walking links?

**George:** Stops up to ten minutes apart on foot, which is 800 metres, measured along real paths from OpenStreetMap. There are 16,334 of them. They're built, and adding them is the first next step. The graph on the main slides is buses only.

**Emma:** Now slide three's other half. Shortest paths first.

**George:** With travel times you use Dijkstra's algorithm: start from one stop, and repeatedly settle the nearest stop you haven't settled yet, updating its neighbours as you go. Counting stops instead of minutes, it's just a breadth-first search.

**Emma:** And the average over all pairs of stops?

**George:** 34.2 stops, or 32.3 minutes, or 13.7 kilometres. That's ignoring waiting time, which matters, and we'll come back to it.

**Emma:** Then the diameter.

**George:** The diameter is the longest of all the shortest paths. Find the shortest path between every pair of stops, then take the biggest. Here it's 102 stops, from Loughborough Endowed Schools, at the far end of route 1, to Miners Welfare, at the end of county route 747. In kilometres the longest path goes from Loughborough to Fernwood, near Newark: 63.7 kilometres, which takes about 102 minutes.

**Emma:** Is the diameter a stable measure?

**George:** Not very, and it's good to know why. It's a maximum, so it's set by one extreme pair of stops, here on two outlying routes. Averages barely move when you change the edges of the network. So the mean path is the more robust number, and the diameter is the more vivid one.

**Emma:** Now slide four: betweenness. Define it for me.

**George:** For a stop v, look at every pair of other stops, s and t. Count the shortest paths from s to t, call that sigma s t, and count how many of them pass through v, call that sigma s t of v. Then add up sigma s t of v over sigma s t, over all the pairs.

**Emma:** And then you normalise it.

**George:** Divide by the number of pairs of other stops, which is n minus one, choose two. Here that's 1,925,703 pairs. Each pair adds at most one, so betweenness is a share between zero and one. With travel times, two routes almost never take exactly the same time, so it's the share of all pairs of stops whose quickest route passes through v.

**Emma:** And the toy example on the slide?

**George:** Five stops on a road, A, B, C, D and E. The pairs that don't involve C are six. C lies on the paths from A to D, A to E, B to D and B to E: four of the six. So the betweenness of C is four sixths. An end stop scores zero.

**Emma:** And the result in Nottingham?

**George:** Western Boulevard, on the outer ring road, the A6514, is top at 0.255. That's a quarter of all shortest paths, about 491,000 pairs of stops. Valley Road, further round the ring road, has 0.224. And Trent Bridge has 0.188: a fifth.

**Emma:** Why those two corridors?

**George:** The ring road is the quick way between suburbs that avoids the city centre. And Trent Bridge is the main way over the river: anything between the north and the south of the network has to cross the Trent. There's also a catch. Routes end at different city-centre stops that no bus joins, so in the bus-only graph some paths go round by the ring road instead. The walking layer will fix that.

**Emma:** Now slide five, the punchline: central is not busy.

**George:** The busiest stop, Woodborough Road by Victoria Centre, has 999 buses a day. Forest Road has 702, and Victoria Centre J1 has 696. But their betweenness is 0.02 or less. Meanwhile the top ring-road stop has 65 buses a day and a betweenness of 0.26.

**Emma:** Explain the rank correlation.

**George:** Spearman's correlation. Rank the stops by betweenness, rank them again by buses a day, and take the ordinary correlation of the two rankings. Stops that tie share the average of their ranks. One means the same order, zero means no relation. Here it's 0.25, which is weak.

**Emma:** Why the point about ties?

**George:** Because 155 stops lie on no shortest path at all, so they all tie at zero. The shortcut formula you may know, one minus six times the sum of the squared rank differences, over n times n squared minus one, only holds when there are no ties. With ties you use the correlation of the average ranks, and that's the formula on the slide.

**Emma:** And why ranks at all?

**George:** Both measures are very skewed: a few stops carry most of the paths, or most of the buses. Pearson's correlation would be driven by those few stops. Ranks treat every stop equally.

**Emma:** So why aren't the busiest stops central?

**George:** Because the two measures answer different questions. Betweenness counts where shortest paths could go. Buses a day counts where NCT actually runs its buses. And with no waiting time in the model, a link with 65 buses a day counts as just as fast as one with a thousand.

**Emma:** That sounds like a weakness someone might point out.

**George:** It is, so say it first. It flatters the thinly served ring road. Adding waiting times is the second next step, and it should pull betweenness towards the busy corridors.

**Emma:** Is the ranking robust?

**George:** Yes. With the first look's whole-minute times, the ranking hardly changes: a Spearman correlation of 0.91 between the two. And betweenness has almost no relation with distance from the centre: minus 0.12.

**Emma:** Is betweenness spread evenly?

**George:** Far from it. The Gini coefficient is 0.70, so a small number of stops carry most of the shortest paths.

**Emma:** And how do you actually compute betweenness for 1,964 stops?

**George:** The obvious way, finding all shortest paths between all pairs and counting, is slow. Brandes' algorithm does one shortest-path search from each stop, then works backwards through that search, passing each stop's share of credit back to the stops before it. The cost is roughly n times m, plus n squared log n with weights, instead of n cubed.

**Emma:** Let's recap slides two to five.

**George:** Stops are vertices, consecutive stops are edges: 1,964 and 2,474, with poles of the same name within 35 metres, about the median gap, counted as one stop. Mean degree 2.52, and 67% of stops have exactly two neighbours, against a quarter for Poisson. 91% of links are one way, mostly the two sides of a road, so links are undirected. Times are smoothed, because a fifth of links showed zero seconds. The diameter is 102 stops, and an average shortest path is 34.2 stops. Betweenness puts a quarter of all shortest paths through the ring road and a fifth over Trent Bridge, and the busiest stops at 0.02 or less. Spearman 0.25. Central is not busy.

**Emma:** Next episode: the maths slide. Random graphs.
