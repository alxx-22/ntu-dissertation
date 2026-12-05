# Episode 5: Communities, colour lines and commuting zones

*Slide 6, with backups 8, 9 and 10: modularity, Louvain and Leiden, why random graphs score high too, comparing splits fairly, NMI, NCT's colour lines, the census commuting zones and the workplace catchments. About 13 minutes.*

**Emma:** Episode five: communities. This is slide six, the longest slide and the climax of the talk.

**George:** Let's build it up from the start. A community is a group of stops linked to each other much more than to the rest of the network. The question is how to measure "much more".

**Emma:** With modularity.

**George:** Modularity, Q. For each community c, take the share of all links that lie inside c. Then subtract the share you'd expect inside c by chance. Add that up over the communities. The formula on the slide is Q equals the sum over communities of l c over m, minus d c over two m, all squared.

**Emma:** Unpack the two terms.

**George:** l c is the number of links inside community c, and m is the total number of links, so l c over m is the share of links inside c. d c is the total degree of the stops in c. Now imagine wiring the network at random, keeping every degree. A random link end lands in c with probability d c over two m, because there are two m link ends in total. Both ends land in c with probability d c over two m, squared. So Q is observed minus expected: how much more inward-looking the communities are than chance.

**Emma:** Give me a tiny example.

**George:** Two triangles joined by one link. That's seven links. Each triangle has three links inside, so l over m is three sevenths. Each triangle's degrees add up to seven, so the chance term is seven over fourteen, squared, which is a quarter. Each triangle contributes three sevenths minus a quarter, and there are two of them, so Q is about 0.36.

**Emma:** And how do you find the communities? There are far too many ways to split 1,496 stops to try them all.

**George:** Louvain. Start with every stop in its own community. Phase one: go through the stops, and move each one into whichever neighbour's community increases Q the most, if any move helps. Keep sweeping until no single move helps. Phase two: collapse each community into a single vertex, with a self-loop holding the links inside it. That's the quotient graph from backup slide eight. Then repeat both phases on the smaller graph.

**Emma:** And on Nottingham?

**George:** In one run the levels went 1,496 stops, then 576 groups, then 217, then 74, then 37. Louvain has some randomness, so you take the best of twenty runs: 34 communities, with Q equal to 0.927.

**Emma:** And Leiden?

**George:** Leiden is a fix for Louvain. Louvain can produce communities that are badly connected inside, even disconnected. Leiden adds a refinement step that guarantees well-connected communities. It finds 37 communities with Q equal to 0.929, and it agrees closely with Louvain: an NMI of 0.89. And no community is disconnected under either method.

**Emma:** Now the number that makes it convincing: 0.71 to 0.77.

**George:** That's the best Louvain finds in the random graphs: 0.711 for G n m and 0.767 for the configuration model. The real network's 0.93 is far above that, so the communities are real. And there's a nice extra: on random graphs, Louvain and Leiden disagree, with an NMI of only about 0.55, because there's no real structure to find. On the real network they agree at 0.89.

**Emma:** But hang on, 0.77 is a high modularity for a random graph.

**George:** That's a likely question, so it's good to have the answer ready. Sparse graphs always have high modularity. With a mean degree of only 2.55, you can always cut the network into chunks with very few links between them, even if the wiring is random. That's exactly why you compare with random graphs, and not with zero.

**Emma:** And why aren't the communities found with travel times as weights?

**George:** Because modularity reads a weight as the strength of a tie: a link with weight two counts like two links. If you weighted by minutes, slow links would count as strong ties, which is backwards. So the communities are found unweighted, and buses a day is used as a check.

**Emma:** Now, how do you compare two different splits of the stops?

**George:** Two ways. First, score each split with Q on the same graph. But Q depends on how many parts there are and how big they are. A few big parts always score lower, because the chance term grows. So the fair comparison is at the same number of parts.

**Emma:** Which is what the chart on slide six does.

**George:** For each real-world split, the chart puts three bars side by side, all with the same number of parts: Louvain forced to that many communities, k-means with that many regions, and the real-world split itself. Louvain shows the best the network allows. k-means shows what plain distance gives: it clusters the stops by their map coordinates, ignoring the links. If a real-world split can't beat plain distance, it isn't capturing the network's structure.

**Emma:** And the second way of comparing?

**George:** NMI, normalised mutual information. It asks how much knowing a stop's group in one split tells you about its group in the other. Formally it's two times the mutual information, over the sum of the two entropies. One means the splits are identical, and zero means they're unrelated. You also report the adjusted Rand index, which counts pairs of stops that the two splits put together or apart in the same way, corrected for chance. Zero is chance level and one is identical.

**Emma:** So, NCT's colour lines.

**George:** NCT gives each group of routes a colour, stored in the timetable file. For example routes five to eleven share one green. Each stop takes the colour of the route that calls there most often. That gives fifteen colours, plus a "no colour" class of 393 stops whose main route has no colour: county routes, Centrebus routes, and some NCT ones. Sixteen parts in all.

**Emma:** A small warning about the colour names.

**George:** Yes: the names like green or navy describe the colour codes in the file. They're not NCT's official line names, so don't present them as if they were.

**Emma:** And the result?

**George:** The colour lines score Q equal to 0.75. With the same sixteen parts, plain distance clusters score 0.85, and Louvain forced to sixteen communities scores 0.91. So the colour lines split the network less well than plain distance.

**Emma:** Why?

**George:** The maps on the slide show it. A colour line is long, and it branches across the city. The communities cut it into pieces: 12 of the 15 colours have at least five stops in each of three or more communities. And the other way round, communities are mixed: 21 of the 34 communities hold at least five stops from each of two or more lines. Above all, every line runs into the city centre, so the lines all meet there. 280 links join two different colour lines, against only 72 links between communities.

**Emma:** And the agreement number?

**George:** NMI 0.58, and an adjusted Rand index of 0.20. They agree only partly.

**Emma:** Someone might say the "no colour" class is unfair to the branding.

**George:** Fair point, so you tested it. Give each uncoloured route its own class instead: that makes 36 parts, and Q rises to 0.78. That's still below plain distance with the same number of parts, which scores 0.87.

**Emma:** And what if you weight by buses a day?

**George:** Then the colour lines score 0.80, against 0.90 for the communities found on that weighted graph, and 0.79 for the sixteen k-means regions. The busiest links run inside lines. So the branding fits where the buses actually run better than it fits the shape of the network.

**Emma:** Now the commuting zones.

**George:** From the 2011 census travel-to-work data: flows of bus commuters between neighbourhoods, the census areas called MSOAs. That's 32,899 bus commuters travelling between 84 areas. Louvain on that flow network gives five zones. Each stop takes the zone of its nearest area centre.

**Emma:** And on the bus graph?

**George:** The five commuting zones score 0.70. Five plain distance regions score only 0.60, and Louvain forced to five communities scores 0.77. So bus commuting follows the network better than plain geography does, but it isn't the network's own split.

**Emma:** Why 2011 and not 2021?

**George:** The 2021 census was taken during a lockdown, so the Office for National Statistics advises care with its travel-to-work data.

**Emma:** And the workplace catchments, the first bar group?

**George:** That's backup slide nine. You took official destinations: every census workplace zone with at least 750 commuters, merging zones that touch. That gives 36 destinations, like the Queen's Medical Centre and University Park, City Hospital, the city-centre offices, and the business parks. Each stop then joins the destination it reaches soonest by bus and walking. Two of the destinations, in Loughborough, are no stop's nearest, so 34 of them get stops.

**Emma:** And the score?

**George:** 0.83 for the catchments, against 0.87 for plain distance clusters, and 0.93 for the communities. And the catchments match the communities no better than plain distance does: NMI 0.73 against 0.74. That holds for any threshold from 500 to 1,500 commuters.

**Emma:** And the official areas from your supervisor's list?

**George:** Backup slide ten has every split on one chart. The seven local authority districts keep 97% of links inside, but they still score only 0.64, because Nottingham city alone is half the network, so chance puts a third of links inside anyway. The 83 census areas score 0.76.

**Emma:** Two more checks worth knowing: walking and direction.

**George:** Add walking links of up to ten minutes, and neighbouring communities merge: 22 communities, Q equal to 0.85, and an NMI of 0.79 with the bus-only ones. The city centre becomes one community. And the directed network gives Q equal to 0.916, against 0.927, so direction changes little.

**Emma:** So what's the one-line message of slide six?

**George:** The communities are real, far above random graphs, and they're geographic. Neither NCT's colour lines nor the commuting zones fit the network as well as plain distance. Branding follows the routes out from the centre; the network's structure follows geography.

**Emma:** Next episode: the plan, the backups we haven't covered, and the bigger picture.
