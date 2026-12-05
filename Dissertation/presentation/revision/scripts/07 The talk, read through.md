# Episode 7: The talk, read through

*Slides 1 to 7, read from the speaker notes, so you can hear how the talk flows. About 10 minutes. Listen once, then try saying each slide yourself before George does.*

**Emma:** Episode seven: the talk itself. George will read the script from your speaker notes, slide by slide, the way you might deliver it. On the day you'll be pointing at figures too, so you'll take a bit longer than he does. A good way to use this episode: the second time through, pause after I announce each slide, say it yourself in your head, then play George's version.

**Emma:** Slide one: the title. About thirty seconds.

**George:** Every weekday, Nottingham City Transport runs about 5,000 bus trips on 95 routes. Turn the timetable into a graph, and you can measure it: how long its paths are, which stops carry them, and how it splits into communities. To know which of those features are special, you need something to compare with: random graphs that keep only the network's size, or only every stop's number of links. Then one more question: do the network's communities follow the colour lines that NCT brands its routes with?

**Emma:** Slide two: Nottingham's buses as a graph. A minute and a half.

**George:** A vertex is a stop. The two sides of a road count as one stop: points with the same name within 200 metres are merged, which gives 1,496 stops. An edge joins two stops that are consecutive on some trip: 1,911 links. The map shows them in NCT's own route colours, which come back at the end.

**George:** Most stops, 63%, have exactly two neighbours: the network is long chains along roads, with a few junctions, and at most nine neighbours. Compare a random graph with the same number of links, G(n, m). Its degrees are Poisson with mean 2.55, so only a quarter of stops have two neighbours, a fifth have one, and 8% have none at all. That difference drives much of what follows.

**George:** 60% of links, 1,152 of 1,911, are served in one direction only, because of one-way streets and loops. The talk treats the network as undirected; directed modularity changes little.

**George:** For distances, each bus link is weighted by its scheduled time. The timetable only gives whole minutes, so a quarter of links came out as zero seconds. I spread each trip's minutes along the road distance, which leaves 0.3% under ten seconds. Walking links join stops up to ten minutes apart on foot, measured along OpenStreetMap paths.

**Emma:** Slide three: long paths, and two corridors that carry them. A minute and a half.

**George:** On the left, the diameter: the longest of all the shortest paths. It runs 102 stops, from Loughborough on route 1 to Miners Welfare at the end of county route 747. An average shortest path between two stops is 33.5 stops, or about thirty minutes on the bus, ignoring waiting.

**George:** On the right, betweenness. b of v is the share of all shortest paths between other stops that pass through v; here, paths are measured in travel time. Two corridors stand out: the outer ring road, Western Boulevard and Valley Road, and the Trent Bridge crossing. About a quarter of all shortest paths pass through each. The ring road is the quick way between suburbs that avoids the centre; Trent Bridge is the main way over the river.

**George:** These are not the busiest stops. The three busiest, Forest Recreation Ground, Huntingdon Street and Woodborough Road, have 1,140 buses a day each, but a betweenness of only 0.02 to 0.04. Across all stops, the rank correlation with buses a day is only 0.33. Betweenness says where paths could go, not where the buses run.

**Emma:** Slide four: random graphs to compare with. The maths slide. A minute and a half.

**George:** G(n, m) picks one graph from all graphs with n vertices and m edges, each equally likely. It keeps only the size: the same 1,496 stops and 1,911 links. Its degrees are the Poisson line on the previous slide.

**George:** The configuration model keeps every vertex's degree. Stub matching cuts every edge into two half-edges and rejoins the half-edges at random. That can make self-loops, a loop on one stop, and double links, a loop through two stops. For large graphs their numbers are approximately Poisson, with means nu over two and nu squared over four, where nu is the sum of k times k minus one, over the sum of k. Here nu is 1.95, which predicts no loops at all in 14.6% of matchings; twenty thousand simulations give 14.8%.

**George:** The Markov-chain method swaps the ends of two edges, and rejects any swap that makes a loop or a double link. Every degree is kept. The chain is symmetric, so its long-run distribution is uniform over the simple graphs with these degrees. I take ten samples, each after ten m swaps, and run every test on each.

**Emma:** Slide five: long, clustered and fragile, unlike random graphs. A minute and a half.

**George:** Now the measures from slide three, against the random graphs. On every measure, the real network is far from both random models. Mean paths are 33.5 stops, against 7.5 for G(n, m) and 9.9 for the configuration model: three and a half to four and a half times longer. And the diameter is 102, against 18 and 22. Clustering is about a hundred times higher. One link carries 23% of all shortest paths, against 3 to 6% in random graphs.

**George:** Robustness: half the network is cut off after 11% of stops fail at random, against 29% for the rewired copies, and configuration-model theory predicts the rewired value exactly. The degrees are the same, so the difference is geography: the network is long chains along roads.

**George:** Join stops that share a route instead, P-space, and it becomes a small world: 1.67 changes on average, paths close to random, and clustering 16 times higher.

**Emma:** Slide six: real communities, but not NCT's colour lines. Two and a quarter minutes.

**George:** Modularity, Q, is the share of links inside the parts, minus the share you would expect by chance with the same degrees. Louvain finds 34 communities with Q equal to 0.93; the best it finds in random graphs is 0.71 to 0.77, so the communities are real.

**George:** Do they follow NCT's colour lines? NCT gives each group of routes a colour; for example, routes 5 to 11 share one green. Give each stop the colour of the route that calls there most often, and the colours become a split of the stops that I can score on the same graph. On the left, the colour lines. On the right, the communities, each drawn in the colour of its main line.

**George:** They agree only partly: an NMI of 0.58, where one means the same split. The colour lines score Q equal to 0.75: below plain distance clusters with the same 16 parts, at 0.85, and Louvain with 16, at 0.91. The maps show why: a colour line is long and branches across the city, so the communities cut it into pieces, usually three or more, and lines that share roads end up in one community. 280 links join two colour lines, against 72 between communities.

**George:** Commuting zones: Louvain on the 2011 census flows of bus commuters between neighbourhoods gives five zones. On the bus graph they score 0.70: better than five plain distance regions, at 0.60, and below five Louvain communities, at 0.77. Bus commuting follows the network more than plain geography, but it is not the network's own split. The catchments of the big workplaces score 0.83, again below plain distance, at 0.87.

**Emma:** Slide seven: what it shows, and what comes next. Forty-five seconds.

**George:** Three things to remember. One: stop to stop, the network is long chains whose shortest paths squeeze through a few corridors, far from random graphs with the same size or degrees; the difference is geography. Two: its communities are real and geographic, and neither NCT's colour lines nor the commuting zones match them as well as plain distance does. Three: route to route, it is a small world.

**George:** Next: the NET tram as a second layer, then time of day and waiting times. In parallel, writing up the proofs: the Poisson loop counts, why the swap chain samples uniformly, why the quotient graph keeps Q, and the resolution limit. Poster on the fifth of March, dissertation on the fourteenth of April. Thank you. I'm happy to take questions.

**Emma:** And that's the talk. Next, and last: the question drill.
