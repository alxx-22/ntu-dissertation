# Episode 5: Communities, colour lines and commuting zones

*Slide 8, with backups 13, 15 and 17: modularity, Louvain and Leiden, why random graphs score high too, comparing splits fairly, NCT's colour lines, and the next steps for communities: the walking layer, the census commuting zones, the workplace catchments and NMI. About 13 minutes.*

**Emma:** Episode five: communities. This is slide eight, the climax of the talk.

**George:** Let's build it up from the start. A community is a group of stops linked to each other much more than to the rest of the network. The question is how to measure "much more".

**Emma:** With modularity.

**George:** Modularity, Q. For each community c, take the share of all links that lie inside c. Then subtract the share you'd expect inside c by chance. Add that up over the communities. The formula on the slide is Q equals the sum over communities of l c over m, minus d c over two m, all squared.

**Emma:** Unpack the two terms.

**George:** l c is the number of links inside community c, and m is the total number of links, so l c over m is the share of links inside c. d c is the total degree of the stops in c. Now imagine wiring the network at random, keeping every degree. A random link end lands in c with probability d c over two m, because there are two m link ends in total. Both ends land in c with probability d c over two m, squared. So Q is observed minus expected: how much more inward-looking the communities are than chance.

**Emma:** Is that the same as the version with the adjacency matrix?

**George:** Yes, and it's a short proof. The matrix version is one over two m, times the sum over pairs of stops in the same community of A i j minus k i k j over two m. Inside community c, the A i j add up to twice l c, because each inside link is counted from both ends. And the k i k j add up to d c squared. Divide by two m, and you get the per-community form.

**Emma:** Give me a tiny example.

**George:** Two triangles joined by one link. That's seven links. Each triangle has three links inside, so l over m is three sevenths. Each triangle's degrees add up to seven, so the chance term is seven over fourteen, squared, which is a quarter. Each triangle contributes three sevenths minus a quarter, and there are two of them, so Q is about 0.36.

**Emma:** And how do you find the communities? There are far too many ways to split 1,964 stops to try them all.

**George:** Louvain. Start with every stop in its own community. Phase one: go through the stops, and move each one into whichever neighbour's community increases Q the most, if any move helps. Keep sweeping until no single move helps. Phase two: collapse each community into a single vertex, with a self-loop holding the links inside it. That's the quotient graph from backup fourteen. Then repeat both phases on the smaller graph.

**Emma:** Is there a formula for the gain from a move?

**George:** Moving a lone stop i into community C changes Q by k i C over m, minus k i times d C, over two m squared, where k i C is the number of i's links into C. So a stop joins the community it has the most links into, unless that community is very big.

**Emma:** And on Nottingham?

**George:** In one run the levels went 1,964 stops, then 775 groups, then 291, then 86, then 36, then 34. Louvain has some randomness, so you take the best of twenty runs: 34 communities, with Q equal to 0.92.

**Emma:** And Leiden?

**George:** Leiden is a fix for Louvain. Louvain can produce communities that are badly connected inside. Leiden adds a refinement step that guarantees well-connected communities. It finds 35 communities with Q equal to 0.925, and it agrees closely with Louvain: an NMI of 0.91.

**Emma:** Now the number that makes it convincing: 0.72 to 0.78.

**George:** That's the best Louvain finds in the random graphs: 0.719 for G(n, m) and 0.781 for the configuration model. The real network's 0.92 is far above that, so the communities are real. And there's a nice extra: on random graphs, Louvain and Leiden disagree, with an NMI of only 0.53 to 0.58, because there's no real structure to find. On the real network they agree at 0.91.

**Emma:** But hang on, 0.78 is a high modularity for a random graph.

**George:** That's a likely question, so it's good to have the answer ready. Sparse graphs always have high modularity. With a mean degree of only 2.52, you can always cut the network into chunks with very few links between them, even if the wiring is random. That's exactly why you compare with random graphs, and not with zero.

**Emma:** And the headline numbers on the slide?

**George:** 95.6% of links lie inside the 34 communities, against 3.6% expected by chance.

**Emma:** And why aren't the communities found with travel times as weights?

**George:** Because modularity reads a weight as the strength of a tie: a link with weight two counts like two links. If you weighted by minutes, slow links would count as strong ties, which is backwards. So the communities are found unweighted, and buses a day is used as a check: that gives 32 communities, with a weighted Q of 0.90.

**Emma:** Does any of this depend on direction?

**George:** The maths on slide eight is all about the undirected graph. As a check, a directed version of Louvain finds 31 communities, which agree with the 34 at an NMI of 0.84, and 19 of the 34 come out at least 90% the same. So the communities hardly depend on direction.

**Emma:** Now, NCT's colour lines.

**George:** NCT gives each group of routes a colour, stored in the timetable file. For example routes five to eleven share one green. Each stop takes the colour of the route that calls there most often. That gives fifteen colours, plus a "no colour" class of 505 stops whose main route has no colour: county routes, Centrebus routes, and some NCT ones. Sixteen parts in all.

**Emma:** A small warning about the colour names.

**George:** Yes: the names like green or navy describe the colour codes in the file. They're not NCT's official line names, so don't present them as if they were.

**Emma:** And the result?

**George:** The colour lines score Q equal to 0.77. With the same sixteen parts, plain distance clusters score 0.86, and Louvain forced to sixteen communities scores 0.90. So the colour lines split the network less well than plain distance.

**Emma:** What's plain distance here?

**George:** k-means on the stops' map coordinates. It ignores the links completely. If a real-world split can't beat plain distance, it isn't capturing the network's structure.

**Emma:** And why compare at the same number of parts?

**George:** Because Q depends on how many parts there are. With K parts, the chance term is at least one over K, by the Cauchy–Schwarz inequality, so Q can be at most one minus one over K. A few big parts always score lower. So the fair comparison is at the same number of parts.

**Emma:** So why do the colour lines do badly?

**George:** The maps on the slide show it. A colour line is a corridor brand: long, and branching across the city. The communities cut it into pieces. Orange, routes 34 to 36, has stops in 10 communities, and 12 of the 15 colours have at least five stops in each of three or more communities. And every line runs into the city centre, so the lines all meet there: 313 links join two different colour lines, against only 108 links between communities.

**Emma:** Someone might say the "no colour" class is unfair to the branding.

**George:** Fair point, so you tested it. Give each uncoloured route its own class instead: that makes 37 parts, and Q rises to 0.80. That's still below plain distance.

**Emma:** And what if you weight by buses a day?

**George:** Then the colour lines score 0.81, against 0.90 for the communities found on that weighted graph, and 0.79 for the sixteen k-means regions. The busiest links run inside lines. So the branding fits where the buses actually run better than it fits the shape of the network.

**Emma:** Now the next steps for communities. They're on backups thirteen, fifteen and seventeen, all labelled what's next.

**George:** First, the walking layer, which is the first next step. Add walking links of up to ten minutes, and neighbouring communities merge: 25 communities instead of 34, with Q equal to 0.87, and an NMI of 0.79 with the bus-only split. With walks of up to five minutes there are 34 communities, at an NMI of 0.80. The next step is the full two-layer network, with journeys and betweenness as well.

**Emma:** Then the commuting zones.

**George:** From the 2011 census travel-to-work data: flows of bus commuters between neighbourhoods, the census areas called MSOAs. That's 32,899 bus commuters travelling between 84 areas. Louvain on that flow network gives five zones. On the bus graph they score 0.70. Five plain distance regions score only 0.61, and Louvain forced to five communities scores 0.75. So bus commuting follows the network better than plain geography does, but it isn't the network's own split.

**Emma:** And on the commuting graph itself?

**George:** The zones are weak there: Q of only 0.11, because the flows all converge on the city centre. Comparing the two properly is part of the next step.

**Emma:** Why 2011 and not 2021?

**George:** The 2021 census was taken during a lockdown, so the Office for National Statistics advises care with its travel-to-work data.

**Emma:** And the workplace catchments?

**George:** That's backup seventeen. You took official destinations: every census workplace zone with at least 750 commuters, merging zones that touch. That gives 36 destinations, like the Queen's Medical Centre and University Park, City Hospital, the city-centre offices, and the business parks. Each stop then joins the destination it reaches soonest.

**Emma:** And the score?

**George:** 0.84 for the catchments, against 0.87 for 36 plain distance clusters, and 0.92 for the communities. And the communities agree more with the plain distance regions than with the catchments: an NMI of 0.76 against 0.69. So the communities are about geography, not destinations.

**Emma:** And comparing splits, on backup fifteen.

**George:** Every split is scored on the same graph. The seven local authority districts keep 97% of links inside, but they still score only 0.64, because Nottingham city alone is half the network, so chance puts a third of links inside anyway. The 83 census areas score 0.76. The next step is to measure how far two splits agree. NMI, normalised mutual information, is two times the mutual information over the sum of the two entropies: one for identical splits, zero for unrelated ones. And the adjusted Rand index counts the pairs of stops that two splits put together or apart, corrected for chance. First values: the colour lines against the communities, an NMI of 0.57, and an adjusted Rand index of 0.19.

**Emma:** So what's the one-line message of slide eight?

**George:** The communities are real, far above random graphs, and they're geographic. NCT's colour lines group routes by corridor, not by area, and fit the network less well than plain distance. Walking, commuting and comparing splits properly are what comes next.

**Emma:** Next episode: the quotient graph, what comes next, and the bigger picture.
