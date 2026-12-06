# Episode 4: Real against random

*Slide 7, with backups 16, 18 and 19: paths, clustering and triangles, the busiest link, algebraic connectivity, random failures and the percolation theory behind them, and P-space as a small world. About 11 minutes.*

**Emma:** Episode four: the real network against the random graphs. Slide seven, plus the backups behind it.

**George:** Slide seven has two charts: the mean shortest path and the clustering. The real network is the dark bar, and the grey bars are the means of ten samples from each random model: G(n, m), the configuration model by swaps, and the configuration model by stub matching. The message is that the real network is far from all of them.

**Emma:** Paths first.

**George:** The mean shortest path is 34.2 stops in the real network, 7.9 in G(n, m) and 10.8 in the configuration model. So paths are up to 4.3 times longer than random. In minutes it's 32.3, against 7.0 and about 9.9. And the diameter is 102 stops, against 19 for G(n, m) and 24 to 26 for the configuration models.

**Emma:** Why so long?

**George:** Geography. A real link joins two stops that are next to each other on a road. To cross the city, you have to pass through every stop in between. In a random graph, any link can jump anywhere, so there are shortcuts everywhere.

**Emma:** Can you put a number on that?

**George:** As an estimate, yes. In a random graph the number of stops within d links grows exponentially: by about 2.52 at each step in G(n, m), or by nu, 1.89, with the same degrees. So 8 to 11 links reach everyone. Along roads it grows like d, along a line, or like d squared on a map. Then paths grow more like the square root of n, which is about 44.

**Emma:** Clustering next. Remind me what it measures.

**George:** For a stop, look at all the pairs of its neighbours, and ask what share of those pairs are themselves linked. That's its clustering. Average it over all the stops. The real network has 0.028. The random graphs have 0.001 or less. So 30 to 80 times higher.

**Emma:** Why is it so low in random graphs?

**George:** In G(n, p), two neighbours of your stop are linked only by chance, with probability p, which is about 0.0013. And you can count triangles exactly there: each of the n choose three triples of stops is a triangle with probability p cubed, so the expected number is n choose three, times p cubed. That's about the mean degree cubed, over six: 2.7. For G(n, m) that's an estimate. With the same degrees, the estimate is nu cubed over six: about 1.1.

**Emma:** And Nottingham has?

**George:** 54 triangles. Mostly from buses looping round estates and town centres: Clifton's Lark Hill and Bransdale Road, Arnold High Street and Croft Road, and the Queens Drive park and ride.

**Emma:** The busiest link is on backup eighteen.

**George:** Edge betweenness: the share of all shortest paths that use a link. By travel time, the busiest link carries 22% of all shortest paths. In random graphs the busiest carries only 2% for G(n, m), and 4 to 5% for the configuration models. By road distance, the link from Pryzm to Victoria Centre carries 26%, and each link from the station through the Meadows to Trent Bridge carries 13 to 14%. The real network funnels its paths through a few links.

**Emma:** There's one more measure that's easy to be asked about: algebraic connectivity.

**George:** Take the graph Laplacian: the degree matrix minus the adjacency matrix. For any vector x, x transpose L x is the sum, over the links, of the squared difference of x across each link. So it's zero only when x is constant on each connected piece. That means the smallest eigenvalue is zero, and the second smallest, the algebraic connectivity, is zero exactly when the graph is disconnected. And if a few links cut the network in two, it's forced to be small.

**Emma:** And here?

**George:** 0.0008 for the real network, against 0.050 for G(n, m) and about 0.033 for the configuration models, measured on their largest piece. The real network is much closer to falling apart.

**Emma:** Which brings us to random failures. That's backup sixteen, one of the next steps.

**George:** Remove stops at random, as if they failed, and keep track of the largest connected piece. The real network's largest piece halves after just 14% of stops are removed. For the random graphs it takes 30% for G(n, m) and 28% with the same degrees.

**Emma:** And there's theory that predicts the 28%.

**George:** Yes, and it's lovely maths. Let p k be the share of stops with degree k. Define the generating function G zero of x, the sum of p k times x to the k. Then G one of x is G zero dash of x over G zero dash of one. G one describes what you find when you follow a random link: the number of other links at the stop you reach.

**Emma:** And then the failures.

**George:** Keep each stop with probability q. Let u be the probability that following a random link does not lead to the giant piece. That happens in two ways. Either the stop at the end has failed, with probability one minus q. Or it survived, but none of its other links lead to the giant piece, which has probability q times G one of u. So u equals one minus q, plus q times G one of u. Solve that for u, and the giant piece holds a share equal to q times one minus G zero of u. That's from Callaway and colleagues, in 2000.

**Emma:** And when does the giant piece disappear completely?

**George:** When q times G one dash of one drops below one. G one dash of one is exactly nu, the mean excess degree: 1.89. That's kappa minus one, where kappa is the mean of k squared over the mean of k, which is 2.89. So the collapse point, the share of stops removed, is one minus one over kappa minus one: 0.47. That's Cohen and colleagues, also in 2000, and it's the formula on backup sixteen.

**Emma:** That connects to the Molloy and Reed result.

**George:** Molloy and Reed's criterion: a random graph with a given degree sequence has a giant component exactly when the sum of k times k minus two, times p k, is positive. That's the same as the mean of k squared being more than twice the mean of k, or kappa above two, or nu above one. The intuition is a branching process: if each link you follow leads on average to more than one new link, the exploration grows and grows, and you get a giant piece.

**Emma:** So the theory says 28% to halve the network.

**George:** Solving those equations for the point where half the stops are left in the giant piece gives 28.2%. The rewired copies give 28.1 and 28.2%. Spot on. The real network: 14.1%.

**Emma:** And the conclusion?

**George:** The degrees are the same, so the degrees aren't the cause. The difference is the wiring, which means geography. Real links follow roads, in corridors joined at a few points, so there are few independent ways round a failure. And it's not the chains of two-neighbour stops: those average 2.01 stops in the real network, against 2.16 in the rewired copies.

**Emma:** What about targeted attacks?

**George:** Remove the highest-degree stops first, and the real network halves after just 2%, against 11 to 13% for the random graphs. Remove the highest-betweenness stops first, and it's 9%, against 16 to 17%.

**Emma:** And the tram?

**George:** An early test added the NET tram as an extra layer, and the point where the network halves rose from 14% to about 17%. But the tram isn't in the talk. The walking layer comes first, because it touches every stop. The next step here is closing real corridors, like Trent Bridge or the ring road, and seeing whether walking links make the network more robust.

**Emma:** Now backup nineteen: P-space is a small world.

**George:** P-space joins two stops whenever one route serves both. Every route becomes a clique, where all its stops are joined to each other, which gives 101,762 links. Now a path of k links means k minus one changes of bus.

**Emma:** And the numbers?

**George:** On average a journey needs 1.68 changes, and never more than four. Against random graphs, P-space paths are only 1.37 times longer, while clustering is 16 times higher. Short paths and high clustering together is the Watts and Strogatz definition of a small world.

**Emma:** And stop to stop?

**George:** In L-space the paths are 4.3 times longer than random, and the clustering is 29 times higher. The clustering is high, but the paths are far too long, so it's not a small world. Stop to stop it's a large world, and route to route it's a small world.

**Emma:** Is there a fairer comparison for P-space?

**George:** Yes, on the same slide: random route assignments that keep every route's length. Against those, P-space paths are 1.38 times longer, and clustering is 1.23 times higher.

**Emma:** Recap of slide seven and its backups?

**George:** Paths up to 4.3 times longer than random, and the diameter 102 against 19 to 26. Clustering 30 to 80 times higher, with 54 triangles against estimates of about 3 and 1. One link carries 22% of shortest paths, against 2 to 5%. Algebraic connectivity far smaller. Half the network cut off after 14% of random failures, against 28%, which theory predicts exactly for random graphs with these degrees. Same degrees, different behaviour: the difference is geography. And in P-space, it's a small world: 1.68 changes on average.

**Emma:** Next episode: communities, colour lines and commuting zones.
