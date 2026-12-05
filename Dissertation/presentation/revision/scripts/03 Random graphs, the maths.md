# Episode 3: Random graphs, the maths

*Slide 4: Erdős–Rényi G(n, m), the configuration model by stub matching (loops, double links and the Poisson limit) and by edge swaps (why the chain is uniform, how many swaps). About 12 minutes.*

**Emma:** Episode three, the maths slide. Random graphs to compare with.

**George:** This is where most of the mathematical content marks come from, so it's worth knowing it properly. Let's start with why we need random graphs at all.

**Emma:** Because a number on its own means nothing.

**George:** Exactly. A random graph is a null model: you keep some features of the real network and randomise everything else. If the real network differs from the random ones, the difference must come from the part you randomised. You use two models, and each one keeps a different amount.

**Emma:** The first one is Erdős–Rényi.

**George:** G n m. You take n vertices and m edges, and choose one graph uniformly at random from all the graphs with exactly n vertices and m edges. Here n is 1,496 stops and m is 1,911 links. So it keeps only the size, and therefore the mean degree, 2.55.

**Emma:** Why G n m and not G n p? That's on the likely questions list.

**George:** In G n p, each possible pair of vertices is joined independently with probability p, so the number of edges varies from sample to sample. G n m fixes the number of edges exactly, so any difference from the real network comes from how the links are placed, not how many there are. For large n the two behave almost the same.

**Emma:** What does G n m look like at this size?

**George:** It has Poisson degrees, which we covered last time. Because the mean degree, 2.55, is above one, there's a giant component, holding about 90% of the stops, but the graph falls into about 130 pieces in total. And its paths are short. In a random graph the typical distance grows like the log of n, over the log of the mean degree. Log of 1,496 over log of 2.55 is about 7.8, and the simulations give 7.5. The real network: 33.5.

**Emma:** So G n m is very different from the real network. But it also has completely different degrees.

**George:** That's the key point, and it's why you need the second model. The real network has 63% of stops with degree two. A Poisson graph doesn't. So when the real network differs from G n m, some of that could just be the degrees. The configuration model keeps every stop's degree exactly, and randomises only who is joined to whom.

**Emma:** And there are two ways to build it. Stub matching first.

**George:** Cut every link in half. Each stop with degree k gets k half-edges, called stubs. There are two m stubs in total, so 3,822 here. Now pair the stubs up completely at random, and every pair becomes a link. Every stop keeps exactly its degree.

**Emma:** What can go wrong?

**George:** Two things. A stub can be paired with another stub on the same stop, which makes a self-loop: a loop on one stop. Or two stops can end up joined twice, which is a double link. That's a loop through two stops. A real bus network has neither.

**Emma:** How many self-loops should you expect?

**George:** This is a nice calculation. Take a stop with degree k. It has k times k minus one over two pairs of its own stubs. Any particular pair of stubs ends up matched together with probability one over two m minus one, because the first stub's partner is equally likely to be any of the other two m minus one stubs. So the expected number of self-loops is the sum, over all stops, of k times k minus one over two, divided by two m minus one.

**Emma:** And that simplifies.

**George:** For large m, two m minus one is about two m, which is the sum of all the degrees. So the expected number of self-loops is about a half, times the sum of k times k minus one, over the sum of k. That ratio is called nu. So the expected number of self-loops is nu over two.

**Emma:** What does nu actually mean?

**George:** Follow a random link to the stop at its end. Nu is the average number of other links you find there: the mean excess degree. It's the sum of k times k minus one, over the sum of k. You can also write it as the mean of k squared, minus the mean of k, all over the mean of k. Here the mean of k squared is 7.53, so nu is 7.53 minus 2.55, over 2.55, which is 1.95.

**Emma:** And the double links?

**George:** The same idea, done for pairs of stops: choose two stubs on one stop and two on another, count the ways they can pair across, and multiply by the chance that both pairs get matched. It comes out at nu squared over four.

**Emma:** So here: 0.97 self-loops and 0.95 double links on average.

**George:** Yes. And then the deeper result: for large graphs, the number of self-loops and the number of double links behave like independent Poisson variables, with means nu over two and nu squared over four. That's in van der Hofstad's book, chapter seven. For a Poisson variable, the probability of zero is e to the minus the mean. So the probability that a stub matching gives a simple graph, with no loops of either kind, is e to the minus nu over two, times e to the minus nu squared over four.

**Emma:** Which here is 14.6%.

**George:** e to the minus 1.92, which is 0.146. And then you checked it: twenty thousand simulated matchings. Mean self-loops 0.969, against 0.974 from theory. Mean double links 0.948, against 0.948. And simple graphs 14.8% of the time, against 14.6%.

**Emma:** And there's one more detail that's easy to miss.

**George:** The variances. In the simulations, the variance of the number of self-loops was 0.962 and of double links 0.952, almost exactly equal to the means. Mean equal to variance is the fingerprint of a Poisson distribution. That's a nice thing to mention if you get a question on this slide.

**Emma:** So how do you actually get a simple random graph from stub matching?

**George:** Rejection. Keep matching until you get one with no loops, which takes about seven tries on average. And here's the elegant part: the graphs you keep are exactly uniform over all simple graphs with these degrees. Every simple graph comes from the same number of stub matchings, namely the product of k factorial over all the stops, because you can shuffle each stop's stubs among themselves and get the same graph.

**Emma:** Why not just delete the loops and double links?

**George:** Then some stops lose links, so the degrees change, and the graphs you get are no longer uniform. Rejection keeps everything exact.

**Emma:** And the slide mentions P-space.

**George:** In P-space, two stops are joined whenever one route serves both, so the degrees are huge, and nu is about 111. Plug that in, and the chance of a simple graph is about one in ten to the power of 1,369. You would never see one. So in P-space only the second method works.

**Emma:** Which is edge swaps.

**George:** Start from the real network. Pick two links at random, say a to b and c to d. Swap their ends, so you get a to d and c to b. If that would create a self-loop or a double link, reject the swap and keep the graph as it was. Every stop keeps its degree, because each stop loses one link and gains one.

**Emma:** And you repeat that many times.

**George:** It's a Markov chain on the set of all simple graphs with these degrees. The key fact is that the chain is symmetric: the chance of moving from graph G to graph G prime is the same as moving back, because the reverse swap, picking a to d and c to b and swapping back, is chosen with exactly the same probability.

**Emma:** And why does symmetric mean uniform?

**George:** If the transition matrix is symmetric, its columns sum to one as well as its rows. Then the uniform distribution doesn't change after a step: every graph receives exactly as much probability as it sends out. So uniform is a stationary distribution. Add two more facts: swaps can get from any simple graph with these degrees to any other, which is a known result, and rejected swaps let the chain stay put, so it doesn't cycle. Then the chain converges to the uniform distribution.

**Emma:** How many swaps is enough?

**George:** The rule of thumb is ten swaps for every link, so ten m in total. And you can check it. Each swap touches two of the m links, so after t swaps per link, the chance that a particular original link has never been touched is about e to the minus two t. You measured that decay in the simulations. With ten swaps per link that's e to the minus twenty: essentially none of the original links survive.

**Emma:** And you take ten samples.

**George:** Ten graphs from each model, and every test runs on all of them. Ten is enough because the spread across samples is tiny compared with the gap to the real network. For example, Louvain's modularity is 0.767, plus or minus 0.002, on the configuration graphs, against 0.927 on the real one.

**Emma:** And the two ways of building the configuration model agree?

**George:** On every measure. The exactly uniform graphs from stub matching with rejection, and the graphs from the swap chain, give the same path lengths, the same diameter, the same modularity. That's a check that the chain has mixed.

**Emma:** One more practical detail. How do random graphs get travel times?

**George:** They have no timetable, so the real link times are shuffled at random onto their edges. Then the minutes are comparable: same times, placed at random.

**Emma:** Let's recap the maths slide.

**George:** G n m keeps only the size. The configuration model keeps every degree. Stub matching makes self-loops and double links, which are approximately Poisson with means nu over two and nu squared over four, where nu is the sum of k times k minus one, over the sum of k, which is 1.95 here. So a simple graph turns up 14.6% of the time, and twenty thousand simulations give 14.8%. Edge swaps keep the degrees, and the chain is symmetric, so it samples uniformly. Ten m swaps per sample, ten samples.

**Emma:** Next episode: what happens when you put the real network next to these random graphs.
