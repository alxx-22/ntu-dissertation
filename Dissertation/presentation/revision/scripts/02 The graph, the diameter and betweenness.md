# Episode 2: The graph, the diameter and betweenness

*Slides 2 and 3: how the timetable becomes a graph, degrees against Poisson, the weights, shortest paths, the diameter and betweenness. About 11 minutes.*

**Emma:** Episode two: the graph itself, and the first measures. That's slides two and three.

**George:** Let's start at the very beginning: how does a timetable become a graph?

**Emma:** Go on then. What's a vertex?

**George:** A vertex is a stop. But there's a catch. The timetable has a separate point for each side of the road, and sometimes for each stand at a busy stop. If you kept them all, one place would turn into several vertices, and paths would look longer than they really are. So points with the same name within 200 metres are merged into one stop. That gives 1,496 stops.

**Emma:** And the edges?

**George:** Two stops are joined if they're consecutive on at least one trip. So if a bus goes from stop A straight to stop B, there's a link between A and B. That gives 1,911 links. This way of building the graph is called L-space, and we'll meet its partner, P-space, later on.

**Emma:** Then the degree of a stop is just its number of neighbours.

**George:** Yes. And the mean degree has a neat formula. Every link has two ends, so if you add up all the degrees you count every link twice. The total degree is two m, where m is the number of links. Divide by n, the number of stops: two times 1,911, over 1,496, which is 2.55. The largest degree is 9.

**Emma:** And the striking number on slide two is 63%.

**George:** 63% of stops have exactly two neighbours. Think about a stop halfway along a road: there's one stop before it and one after it. So most of the network is long chains along roads, joined at a few junctions.

**Emma:** And the comparison on the chart is a random graph.

**George:** Right: G n m, a random graph with the same number of stops and links. Its degrees follow a Poisson distribution with mean 2.55. That gives only about a quarter of stops with two neighbours, a fifth with one, and 8% with none at all.

**Emma:** Where does the Poisson come from? That's a likely question.

**George:** Pick one stop. Each of the 1,911 links is placed at random, and any one link has about a two in n chance of touching your stop, because it has two ends. So your stop's degree counts how many of a large number of links happen to land on it, each with a small probability. That's a binomial distribution with many trials and a small success probability, and in that limit the binomial becomes Poisson, with mean lambda equal to two m over n.

**Emma:** And the formula?

**George:** The probability of degree k is e to the minus lambda, times lambda to the k, over k factorial. With lambda equal to 2.55, the probability of degree zero is e to the minus 2.55, about 0.078. Multiply by lambda to get degree one: about 0.20. Then multiply by lambda over two to get degree two: about 0.25.

**Emma:** So about 8% of a random graph's stops would have no links at all.

**George:** About 116 stops, sitting on their own. That's one reason a random graph with this many links falls apart into about 130 separate pieces, while the real network is in one piece.

**Emma:** The fourth number on slide two is 60%.

**George:** 1,152 of the 1,911 links, which is 60%, are served in one direction only. That comes from one-way streets and from loops, where buses go out one way and come back another. In the directed graph the reciprocity is 0.57: that's the share of directed links, A to B, whose reverse, B to A, also exists.

**Emma:** But the talk treats the network as undirected.

**George:** Yes, and that's a fair simplification. Directed modularity barely changes: 0.916 against 0.927. And in the directed graph, 1,494 of the 1,496 stops can all reach each other. The other two are departure stands on Parliament Street.

**Emma:** Then there's the paragraph on weights. Why does that matter?

**George:** Your supervisor's first note was about weights. For anything to do with distance, each bus link gets its scheduled travel time. But the timetable only gives whole minutes, so when two stops are close together, the minutes often don't change, and 26% of links came out as zero seconds.

**Emma:** Which would make a quarter of the network free to travel along.

**George:** Exactly. So you spread each trip's minutes along the road distance between its stops. After that, only 0.3% of links are under ten seconds, and the median speed is 21 kilometres an hour, which is believable for a city bus.

**Emma:** And the walking links?

**George:** Stops up to ten minutes apart on foot, which is 800 metres at 80 metres a minute, measured along real paths from OpenStreetMap. There are 10,088 of them. They matter for the journey times and the walking checks, but the main graph on the slides is buses only.

**Emma:** One more thing on weights: the travel times are used for distances, not for communities.

**George:** Right, and we'll come back to that in the communities episode. Now slide three. Shortest paths first.

**Emma:** How do you find a shortest path when the links have travel times?

**George:** Dijkstra's algorithm. Start from one stop, and repeatedly settle the nearest stop you haven't settled yet, updating its neighbours' distances as you go. Counting stops instead of minutes, it's just a breadth-first search.

**Emma:** And the average over all pairs of stops?

**George:** 33.5 stops, or 29.9 minutes, or 13.2 kilometres. That's ignoring waiting time, which matters, and we'll come back to it.

**Emma:** Then the diameter.

**George:** The diameter is the longest of all the shortest paths. Find the shortest path between every pair of stops, then take the biggest. Here it's 102 stops, from Loughborough Endowed Schools, at the far end of route 1, to Miners Welfare, at the end of county route 747. In kilometres and minutes the longest path goes from Loughborough to Fernwood, near Newark: 61.6 kilometres and 97 minutes.

**Emma:** I've seen 88 minutes in older notes.

**George:** That was the first look, with the rounded whole minutes. With the smoothed times it's 97. The 102 stops doesn't change, because counting stops ignores the weights.

**Emma:** Is the diameter a stable measure?

**George:** Not very, and it's good to know why. It's a maximum, so it's set by one extreme pair of stops. If you take out the two county routes, the diameter actually grows, to 121 stops, because those routes were shortcuts between outer branches. Averages barely move. So the mean path is the more robust number, and the diameter is the more vivid one.

**Emma:** Now betweenness. Define it for me.

**George:** For a stop v, look at every pair of other stops, s and t. Count the shortest paths from s to t, call that sigma s t, and count how many of them pass through v, call that sigma s t of v. The betweenness of v is the sum, over all pairs, of sigma s t of v over sigma s t.

**Emma:** And then you normalise it.

**George:** Divide by the number of pairs of other stops, which is n minus one, times n minus two, over two. Then betweenness is a share between zero and one. With travel times, two routes almost never take exactly the same time, so most pairs have just one shortest path. In practice, b of v is the share of all pairs of stops whose quickest route passes through v.

**Emma:** And the result?

**George:** Two corridors stand out, each at about 0.25. The outer ring road: Western Boulevard is top at 0.254, and Valley Road has 0.236. And Trent Bridge, at 0.251. So about a quarter of all the quickest routes between pairs of stops pass through each of them.

**Emma:** Why those two?

**George:** The ring road is the quick way between suburbs that avoids the city centre. And Trent Bridge is the main way over the river. Anything between the north and the south of the network has to cross the Trent somewhere.

**Emma:** And then the punchline: central is not busy.

**George:** The three busiest stops, Forest Recreation Ground, Huntingdon Street and Woodborough Road, have 1,140 buses a day each. But their betweenness is only 0.02 to 0.04. Meanwhile the top ring-road stop has just 65 buses a day. Across all stops, the rank correlation between betweenness and buses a day is only 0.33.

**Emma:** Explain the rank correlation in one breath.

**George:** Spearman's correlation: rank the stops by betweenness, rank them again by buses a day, and correlate the two rankings. One means the same order, zero means no relation. 0.33 is weak.

**Emma:** So why aren't the busiest stops central?

**George:** Because the two measures answer different questions. Betweenness counts where shortest paths could go. Buses a day counts where NCT actually runs its buses. And with no waiting time in the model, a link with 65 buses a day counts as just as fast as one with a thousand.

**Emma:** That sounds like a weakness someone might point out.

**George:** It is, so say it first. It flatters the thinly served ring road. Adding waiting times is in the plan for January, and it would push the ring road down.

**Emma:** And the first look put Trent Bridge on top.

**George:** Yes, at 0.27, with the whole minutes. With the corrected times the rankings still agree closely, a Spearman correlation of 0.91, but the ring road edges just ahead.

**Emma:** Is betweenness spread evenly?

**George:** Far from it. The Gini coefficient is 0.68, so a small number of stops carry most of the shortest paths.

**Emma:** And how do you actually compute betweenness for 1,496 stops?

**George:** The obvious way, finding all shortest paths between all pairs and counting, is slow. Brandes' algorithm does one shortest-path search from each stop, then works backwards through that search, passing each stop's share of credit back to the stops before it. The cost is roughly n times m, plus a log factor with weights, instead of n cubed.

**Emma:** One last detail. How do you count buses a day at a stop?

**George:** Half the buses on its links. Each bus passing through a stop uses two of its links, one arriving and one leaving, so adding up the links counts each bus twice. The first look forgot to halve, which gave 2,280 for the busiest stops. The right number is 1,140.

**Emma:** Let's recap slides two and three.

**George:** Stops are vertices, consecutive stops are edges: 1,496 and 1,911. Mean degree 2.55, and 63% of stops have exactly two neighbours, against a quarter for Poisson. 60% of links are one way. Times are smoothed, because a quarter of links showed zero seconds. The diameter is 102 stops, and an average shortest path is 33.5 stops. Betweenness puts the ring road and Trent Bridge at about a quarter each, and the busiest stops at only 0.02 to 0.04. Central is not busy.

**Emma:** Next episode: the maths slide. Random graphs.
