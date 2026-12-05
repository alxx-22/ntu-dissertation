# Episode 4: Real against random

*Slide 5, with backups 13, 14 and 15: paths, clustering, the busiest link, algebraic connectivity, random failures and the percolation theory behind them, and P-space as a small world. About 10 minutes.*

**Emma:** Episode four: the real network against the random graphs. Slide five, plus the backups behind it.

**George:** The battery figure on slide five shows the real network as a black line, and ten samples from each random model as dots: G n m, the configuration model by swaps, and the configuration model by stub matching. The message is that on every measure, the real network is far from all of them.

**Emma:** Paths first.

**George:** The mean shortest path is 33.5 stops in the real network, 7.5 in G n m and 9.9 in the configuration model. In minutes it's 29.9, against 6.4 and 8.6. The diameter is 102 stops, against 18 and 22. So paths are three and a half to four and a half times longer than random.

**Emma:** Why so long?

**George:** Geography. A real link joins two stops that are next to each other on a road. To cross the city, you have to pass through every stop in between. In a random graph, any link can jump anywhere, so there are shortcuts everywhere, and you can get from anywhere to anywhere in a few steps.

**Emma:** Clustering next. Remind me what it measures.

**George:** For a stop, look at all the pairs of its neighbours, and ask what share of those pairs are themselves linked. That's its clustering. Average it over all the stops. The real network has 0.107. The random graphs have about 0.001. So about a hundred times higher.

**Emma:** Why is it so low in random graphs?

**George:** In G n m, the chance that two of your neighbours are also linked is just the chance that any two stops are linked, which is about the mean degree over n: 2.55 over 1,496, which is tiny. Triangles are vanishingly rare in large sparse random graphs.

**Emma:** And where do the real network's triangles come from?

**George:** From how routes overlap. For example, one route stops at A, B and C, while another goes from A straight to C, skipping B. That makes a triangle. Junctions where routes split and rejoin do the same. Geography makes neighbours of neighbours likely to be neighbours.

**Emma:** The battery also has the busiest link.

**George:** By travel time, one link carries 23% of all shortest paths. In random graphs the busiest link carries only 3% for G n m, and 5 to 6% for the configuration models. That's the corridor effect again: the real network funnels its paths through a few links.

**Emma:** Which links are they?

**George:** That's backup slide thirteen. By road distance, each of the four links from Victoria Centre down to Trent Bridge carries about a quarter of all shortest paths. Everything between north and south has to cross the river.

**Emma:** There's one more measure that's easy to be asked about: algebraic connectivity.

**George:** Take the graph Laplacian: the degree matrix minus the adjacency matrix. Its smallest eigenvalue is always zero. The second smallest is the algebraic connectivity. It's zero exactly when the graph is disconnected, and when it's small, there is a cheap cut: you can split the network into two big pieces by removing only a few links.

**Emma:** And here?

**George:** 0.0008 for the real network, against about 0.04 to 0.06 for the random graphs, measured on their largest piece. So fifty to seventy-five times smaller. The real network is close to being cut in two, which fits the river crossing and the long chains.

**Emma:** Now robustness, which is the most striking result on slide five.

**George:** Remove stops at random, as if they failed, and keep track of the largest connected piece. The real network's largest piece halves after just 11% of stops are removed. For the random graphs it takes 31% for G n m and 29% for the configuration models.

**Emma:** And there's theory that predicts the 29%.

**George:** Yes, and it's lovely maths. Let p k be the share of stops with degree k. Define the generating function G zero of x, the sum of p k times x to the k. Then G one of x is G zero dash of x over G zero dash of one. G one describes what you find when you follow a random link: the number of other links at the stop you reach.

**Emma:** And then the failures.

**George:** Keep each stop with probability phi. Let u be the probability that following a random link does not lead to the giant piece. That happens in two ways. Either the stop at the end has failed, with probability one minus phi. Or it survived, but none of its other links lead to the giant piece, which has probability phi times G one of u. So u equals one minus phi, plus phi times G one of u. Solve that for u, and the giant piece holds a share S equal to phi times one minus G zero of u.

**Emma:** And when does the giant piece disappear completely?

**George:** When phi times G one dash of one drops below one. G one dash of one is exactly nu, the mean excess degree from the last episode: 1.95. So the critical phi is one over nu, about 0.51. The network collapses completely after about 49% of stops fail. On slide fifteen that's written with kappa, the mean of k squared over the mean of k, which is 2.95: the collapse point is one minus one over kappa minus one, which is 0.49.

**Emma:** That connects to the Molloy and Reed result.

**George:** Molloy and Reed's criterion: a random graph with a given degree sequence has a giant component exactly when the sum of k times k minus two, times p k, is positive. That's the same as the mean of k squared being more than twice the mean of k, or kappa above two, or nu above one. The intuition is a branching process: if each link you follow leads on average to more than one new link, the exploration grows and grows, and you get a giant piece.

**Emma:** So the theory says 29% to halve the network.

**George:** For random graphs with exactly Nottingham's degrees, theory says 29.1%. The rewired copies give 28.9% and 29.1%. Spot on. The real network: 10.8%.

**Emma:** And the conclusion?

**George:** The degrees are the same, so the degrees aren't the cause. The difference is the wiring, which means geography. Real links follow roads, in corridors joined at a few points, so there are few independent ways round a failure. And it's not the chains of two-neighbour stops: those are no longer than in the rewired copies.

**Emma:** What about targeted attacks?

**George:** Remove the highest-degree stops first, and the real network halves after just 3%, against 11 to 13% for the random graphs. Remove the highest-betweenness stops first, and it's 5%, against 16 to 18%.

**Emma:** And the tram would help.

**George:** An earlier test added the tram from OpenStreetMap, and the halving point rose from 10.8% to between 12.6 and 14.7%. That's why the tram is the planned second layer.

**Emma:** Now the last line on slide five: P-space is a small world.

**George:** P-space joins two stops whenever one route serves both. Every route becomes a clique, where all its stops are joined to each other, which gives 60,116 links. Now a path of k links means k minus one changes of bus.

**Emma:** And the numbers?

**George:** On average a journey needs 1.67 changes, and never more than four. Against random graphs, P-space paths are only 1.36 times longer, while clustering is 16 times higher. Short paths and high clustering together is the Watts and Strogatz definition of a small world.

**Emma:** So stop to stop it's a large world, and route to route it's a small world.

**George:** Exactly, and that's take-home point three. Backup fourteen also compares P-space with random route assignments that keep every route's length: paths 1.37 times, clustering 1.24 times.

**Emma:** There's a trap question here, isn't there? The small-world coefficient.

**George:** Yes. Sigma is the clustering ratio divided by the path-length ratio, real over random. In L-space, stop to stop, the first look got sigma equal to 26, which sounds like a strong small world. But it's big only because a random graph's clustering is almost zero, while the real paths are four and a half times longer than random. So stop to stop it is not a small world. Route to route, it is.

**Emma:** Recap of slide five?

**George:** Paths 3.4 to 4.5 times longer than random, and the diameter 102 against 18 to 22. Clustering about a hundred times higher. One link carries 23% of shortest paths, against 3 to 6%. Algebraic connectivity fifty times smaller. Half the network cut off after 11% of random failures, against 29%, which theory predicts exactly for random graphs with these degrees. Same degrees, different behaviour: the difference is geography. And in P-space, it's a small world: 1.67 changes on average.

**Emma:** Next episode: communities, colour lines and commuting zones.
