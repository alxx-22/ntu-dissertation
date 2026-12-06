# Episode 3: Random graphs, the maths

*Slide 6, with backups 11 and 12: Erdős–Rényi G(n, m), the configuration model by stub matching (the loop counts, ν and the Poisson limit, and why rejection is uniform) and by edge swaps (why the chain is uniform in the long run, and how many swaps). About 13 minutes.*

**Emma:** Episode three, the maths slide. Random graphs to compare with.

**George:** This is where most of the mathematical content marks come from, so it's worth knowing it properly. Let's start with why we need random graphs at all.

**Emma:** Because a number on its own means nothing.

**George:** Exactly. A random graph is a null model: you keep some features of the real network and randomise everything else. If the real network differs from the random ones, the difference must come from the part you randomised. You use two models, and each one keeps a different amount. And like the bus graph, they're all undirected.

**Emma:** The first one is Erdős–Rényi.

**George:** G(n, m). You take n vertices and m edges, and choose one graph uniformly at random from all the graphs with exactly n vertices and m edges. In other words, choose m of the n choose two possible pairs at random. Here n is 1,964 stops and m is 2,474 links. So it keeps only the size.

**Emma:** And the mean degree comes out exactly the same.

**George:** By the handshake lemma. In every sample the degrees add up to two m, so the mean degree is exactly 2.52, in every single sample, not just on average.

**Emma:** Why G(n, m) and not G(n, p)? That's on the likely questions list.

**George:** In G(n, p), each possible pair of vertices is joined independently with probability p, so the number of edges varies from sample to sample. G(n, m) fixes the number of edges exactly, so any difference from the real network comes from how the links are placed, not how many there are. For large n the two behave almost the same. Strictly, one stop's degree is hypergeometric in G(n, m) and binomial in G(n, p), and both are within a few ten-thousandths of the Poisson.

**Emma:** What does G(n, m) look like at this size?

**George:** Because the mean degree, 2.52, is above one, there's a giant component holding about 90% of the stops, but the graph falls into about 180 pieces in total. And its paths are short. As an estimate: the number of stops within d links grows like 2.52 to the power d, so about log n over log of the mean degree links reach everyone. Log of 1,964 over log of 2.52 is about 8.2, and the simulations give 7.9. The real network: 34.2.

**Emma:** So G(n, m) is very different from the real network. But it also has completely different degrees.

**George:** That's the key point, and it's why you need the second model. The real network has 67% of stops with degree two. A Poisson graph doesn't. So when the real network differs from G(n, m), some of that could just be the degrees. The configuration model keeps every stop's degree exactly, and randomises only who is joined to whom.

**Emma:** And there are two ways to build it. Stub matching first.

**George:** Cut every link in half. Each half is called a stub, and a stop with degree k gets k stubs. There are two m stubs in total, so 4,948 here. Now pair the stubs up completely at random, and every pair becomes a link. Every stop keeps exactly its degree.

**Emma:** How many ways are there to pair them?

**George:** Two m minus one, times two m minus three, and so on, all the way down to one. The first stub has two m minus one possible partners. Then the next unpaired stub has two m minus three, and so on.

**Emma:** What can go wrong?

**George:** Two things. A stub can be paired with another stub on the same stop, which makes a self-loop. Or two stops can end up joined twice, which is a double link. A real bus network has neither.

**Emma:** Doesn't a self-loop change the stop's degree? That was one of the flight notes.

**George:** No, and it's a good point to get right. A self-loop uses two of the stop's own stubs, so it adds two to its degree. The multigraph keeps every degree exactly. If you deleted the loop, the degree would drop by two. That's why you throw the whole try away instead.

**Emma:** How many self-loops should you expect?

**George:** This one is proved exactly. By symmetry, any particular pair of stubs is matched together with probability one over two m minus one, because the first stub's partner is equally likely to be any of the others. A stop with degree k has k times k minus one, over two, pairs of its own stubs. Add up over the stops, and the expected number of self-loops is the sum of k choose two, over two m minus one. Here that's 0.946.

**Emma:** And that simplifies.

**George:** For large m, it's about a half, times the sum of k times k minus one, over the sum of k. That ratio is called nu. So the expected number of self-loops is about nu over two.

**Emma:** What does nu actually mean?

**George:** Follow a random link to the stop at its end. A stop with k links is reached k times as often as a stop with one link, and it has k minus one links onwards. So the mean number of onward links is the sum of k times k minus one, over the sum of k: the mean excess degree. You can also write it as the mean of k squared over the mean of k, minus one. Here the mean of k squared is 7.29, so nu is 7.29 over 2.52, minus one, which is 1.89.

**Emma:** There's a nice extra here.

**George:** The friendship paradox. The stop at the end of a random link has, on average, the mean of k squared over the mean of k links. That's the mean degree plus the variance over the mean. So your neighbours have more links than you, on average.

**Emma:** And the double links?

**George:** The same idea, done for pairs of stops. Choose two stubs on one stop and two on another. There are two ways to pair them across, and both matches happen with probability one over two m minus one, times two m minus three. Add that up over all pairs of stops, and you get 0.895 here, which is about nu squared over four.

**Emma:** Then the deeper result.

**George:** For large graphs, the number of self-loops and the number of double links behave like independent Poisson variables, with means nu over two and nu squared over four. That's a theorem, in van der Hofstad's book, chapter seven, and you cite it. For a Poisson variable, the probability of zero is e to the minus the mean. So the probability that a stub matching gives a simple graph, with no loops of either kind, is e to the minus nu over two, times e to the minus nu squared over four.

**Emma:** Which here is 15.9%.

**George:** e to the minus 1.84, which is 0.159. And then you checked it: twenty thousand simulated matchings. Mean self-loops 0.942, against 0.946 from theory. Mean double links 0.889, against 0.895. And simple graphs 16.1% of the time, against 15.9%.

**Emma:** And there's one more detail that's easy to miss.

**George:** The variances. In the simulations, the variance of the number of self-loops was 0.943, and of double links 0.887, almost exactly equal to the means. Mean equal to variance is the fingerprint of a Poisson distribution. That's a nice thing to mention if you get a question on backup twelve.

**Emma:** So how do you actually get a simple random graph from stub matching?

**George:** Rejection. Keep matching until you get one with no loops, which takes about six tries on average. And here's the elegant part, with a short proof. Fix a simple graph G with the right degrees. A pairing gives G exactly when, at every stop, its k stubs are handed out one each to its k links. That's k factorial ways at each stop, and they all give different pairings, because every link at a stop goes to a different neighbour. So exactly the product of the k factorials pairings give G, and that's the same number for every simple graph. All pairings are equally likely, so all simple graphs are too.

**Emma:** And the slide mentions P-space.

**George:** In P-space, two stops are joined whenever one route serves both, so the degrees are huge, and nu is about 143.5. Plug that in, and the chance of a simple graph is about one in ten to the power of 2,268. You would never see one. So in P-space only the second method works.

**Emma:** Which is edge swaps.

**George:** Start from the real network. Pick two links at random, say from a to b and from c to d. Rewire them as a to d and c to b. If that would create a self-loop or a double link, skip the swap. Every stop keeps its degree, because each of a, b, c and d loses one link and gains one.

**Emma:** And why does that give every graph equally often in the long run?

**George:** Three facts, all proved in the answers sheet, plus one theorem you cite. One: the uniform distribution is stationary. If a swap turns G into G prime, the swap back turns G prime into G, and it's chosen with exactly the same chance, because both graphs have the same m links. With a symmetric chain, every graph receives exactly as much probability as it sends out, so uniform stays uniform.

**Emma:** Two?

**George:** The chain is aperiodic. It can come back to a graph in two steps, a swap and the swap back. And in three steps: take four stops a, b, c and d with two links among them, and swap through the three ways of pairing them up, back to the start. Two and three have no common factor, so the chain doesn't cycle.

**Emma:** And three?

**George:** The chain is irreducible: swaps can turn any simple graph with these degrees into any other. The proof takes the stop with the largest degree, and swaps until its neighbours are a fixed set of stops, one swap at a time. Then it sets that stop aside and repeats on the rest. That's the same idea as the Havel–Hakimi test for degree sequences. So every graph can reach one fixed graph, and since swaps can be undone, any graph can reach any other.

**Emma:** And the theorem?

**George:** The convergence theorem for finite Markov chains, from Norris's book: a chain that is irreducible and aperiodic tends to its stationary distribution from any start. So the swaps sample uniformly in the long run.

**Emma:** And there's a subtlety about the software.

**George:** Yes. networkx counts only the swaps that go ahead, which slightly favours the graphs where swaps succeed more often. Here the share of swaps that fail is between 0.19% and 0.41% for every possible graph, so no graph is favoured by more than 0.22%. You can say exactly how close to uniform it is.

**Emma:** How many swaps is enough?

**George:** Ten swaps for every link, so 24,740 per sample. And as an estimate, each swap touches two of the m links, so after t swaps per link, the chance that a particular original link has never been touched is at most e to the minus two t. With ten swaps per link that's e to the minus twenty: essentially none of the original links survive. You measured it too: after one swap per link, 14% of links were left, against e to the minus two, which is 13.5%.

**Emma:** And you take ten samples.

**George:** Ten graphs from each model, and every test runs on all of them. Ten is enough because the spread across samples is tiny compared with the gap to the real network. And the two ways of building the configuration model agree: a mean path of 10.8 stops either way. That's a check that the swaps have mixed.

**Emma:** One more practical detail. How do random graphs get travel times?

**George:** They have no timetable, so the real link times are shuffled at random onto their edges. Then the minutes are comparable: the same times, placed at random.

**Emma:** Let's recap the maths slide.

**George:** G(n, m) keeps only the size, and the mean degree is exactly 2.52. The configuration model keeps every degree. Stub matching makes self-loops and double links, with exact means 0.946 and 0.895, which are about nu over two and nu squared over four, where nu is 1.89. They're Poisson in the limit, which is a theorem you cite, so a simple graph turns up 15.9% of the time, and twenty thousand simulations give 16.1%. Rejection keeps exactly uniform graphs. Edge swaps are symmetric, aperiodic and irreducible, so they sample uniformly in the long run, and the software's version is within 0.22%. Ten swaps per link, ten samples.

**Emma:** Next episode: what happens when you put the real network next to these random graphs.
