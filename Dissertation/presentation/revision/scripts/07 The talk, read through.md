# Episode 7: The talk, read through

*Slides 1 to 9, read from the speaker notes, so you can hear how the talk flows. About 10 minutes. Listen once, then try saying each slide yourself before George does.*

**Emma:** Episode seven: the talk itself, for the nine-slide deck. George reads the script from your speaker notes, slide by slide, the way you might deliver it. On the day you'll be pointing at figures too, so you'll take a little longer than he does; that's why the timings leave thirty seconds in hand.

**Emma:** A good way to use this episode: the second time through, pause after I announce each slide, say it yourself, then play George's version.

**Emma:** Slide one: the title. About twenty-five seconds.

**George:** Every weekday Nottingham City Transport runs about 5,000 bus trips on 95 routes. I turn the timetable into a graph and ask two questions. Which of its features are special, compared with random graphs? And do its communities follow NCT's colour lines?

**George:** First a high-level look at the network, then the maths, then two results and what comes next.

**Emma:** Slide two: from a bus timetable to a weighted graph. A minute and ten seconds.

**George:** The data is NCT's open timetable for one weekday: 4,966 trips on 95 routes, in NCT's own colours.

**George:** A vertex is a stop. The two sides of a road usually share a name, so points with the same name within 35 metres are one stop. 35 metres is about the median distance from a point to its nearest same-name point, so facing stops merge and staggered ones stay apart. That gives 1,964 stops: Woodborough Road's two poles, 18 metres apart, become one stop with 999 buses a day.

**George:** An edge joins consecutive stops on any trip: 2,474 links. 91% are served one way only, mostly because the two sides of a road are separate stops. I treat links as undirected: the questions are about which stops are joined, and a directed check gives almost the same communities. That's backup slide ten.

**George:** Each link is weighted by its scheduled minutes, spread along the road, so shortest paths follow travel time.

**George:** The 16,334 walking links, between stops up to ten minutes apart on foot, are built; adding them is the next step.

**Emma:** Slide three: long chains along roads. A minute and ten seconds.

**George:** A stop's degree is its number of neighbours. 67% of stops have exactly two: you arrive from one stop and leave to the next. So the network is long chains along roads, joined at junctions.

**George:** The orange line is a random graph with the same number of stops and links, the Erdős–Rényi graph. Its degrees are Poisson with mean 2.52: only a quarter of stops would have two neighbours, and 8% would have none, which a bus network cannot have.

**George:** Why Poisson and not binomial? In a random graph each stop links to each of the other 1,963 stops with a small chance p, so its degree is binomial. With n large and p small that tends to the Poisson with the same mean; here they differ by at most 0.0002.

**George:** Right: the diameter, the longest shortest path, is 102 stops, from Loughborough to Miners Welfare. An average shortest path is 34.2 stops, about 32 minutes without waiting: Clifton Library to Arnold High Street, for example, is 35 stops.

**Emma:** Slide four: two corridors carry the shortest paths. A minute and five seconds.

**George:** Which stops matter for getting around? Betweenness: for every pair of other stops, take the shortest paths between them by travel time, and count the share that pass through v. Dividing by the number of pairs makes it a share from 0 to 1.

**George:** A toy example: five stops on a road. The middle stop C lies on the paths from A to D, A to E, B to D and B to E: 4 of the 6 pairs, so the betweenness of C is 4 over 6. An end stop scores zero.

**George:** In Nottingham two corridors stand out: the outer ring road, the A6514, the dark arc to the north-west and north of the centre; and the Trent Bridge crossing. A quarter of all shortest paths pass through Western Boulevard on the ring road, and a fifth over Trent Bridge.

**George:** The ring road is the quick way between suburbs that avoids the centre; Trent Bridge is the main way over the river to the south. Close either and many journeys get longer.

**Emma:** Slide five: the central stops are not the busy stops. Fifty-five seconds.

**George:** Are these the busy stops? No. The busiest, Woodborough Road by Victoria Centre, has 999 buses a day but betweenness of only 0.02. The top ring-road stop has 65 buses a day and 0.26.

**George:** Across all stops I use Spearman's rank correlation: the ordinary correlation of the two rankings, with tied stops sharing the average of their ranks. It is 0.25, a weak relation.

**George:** It is robust: with the first look's whole-minute times the ranking hardly changes, at 0.91.

**George:** Why: betweenness counts where shortest paths could go; buses a day count where NCT runs buses. With no waiting time, a link with 65 buses a day counts as fast as one with 1,000. Waiting times are next. For an operator, high betweenness with few buses marks a weak point.

**Emma:** Slide six: three ways to make a random Nottingham. This is the maths slide. A minute and a half.

**George:** To know which features are special I need random graphs to compare with. Three of them.

**George:** Erdős–Rényi G(n, m): every graph with 1,964 stops and 2,474 links is equally likely. m is fixed, so the degrees add up to twice m and the mean degree is exactly 2.52.

**George:** The configuration model keeps every stop's own degree. Stub matching: cut each link into two stubs, 4,948 of them, and pair them at random. A stub can pair with one of its own stop, a self-loop, which counts 2 towards the degree, so degrees are kept but the graph may not be simple. The numbers of self-loops and double links are about Poisson, with means nu over 2 and nu squared over 4, from van der Hofstad, chapter 7, where nu is 1.89. So about 16% of tries are simple: 0.159 in theory, 0.161 in 20,000 runs. I keep only those.

**George:** Edge swaps: take two links, from a to b and from c to d, and rewire them as a to d and c to b, skipping any swap that makes a loop or a double link. Each swap is as likely as the swap back, and swaps can turn any simple graph with these degrees into any other, so in the long run all are equally likely. 10 swaps per link, 10 samples of each model.

**Emma:** Slide seven: longer paths and far more triangles than chance. One minute.

**George:** Now the real network against them. Mean shortest path: 34.2 stops, against 7.9 in G(n, m) and 10.8 with the same degrees: up to 4.3 times longer.

**George:** Why, as a rough estimate: in a random graph the number of stops within d links grows like 2.52 to the power d, so about 8 links reach everyone. Along roads it grows like d, or d squared on a map, so paths grow more like the square root of n.

**George:** Clustering: of the pairs of a stop's neighbours, the share that are linked themselves. Real 0.028, random 0.0004 to 0.001: 30 to 80 times more. Nottingham has 54 triangles, against about 3, or 1 with the same degrees, expected by chance: mostly loops in estates and town centres, such as Clifton's Lark Hill or Arnold High Street.

**George:** Same degrees, different behaviour: the difference is geography.

**Emma:** Slide eight: real communities, but not NCT's colour lines. A minute and a half.

**George:** Communities are groups of stops with many links inside and few between. Modularity Q scores a split: the share of links inside the groups, minus the share expected by chance with the same degrees. 96% of links lie inside the 34 communities, against 3.6% by chance: Q = 0.92. A random graph's best split reaches only 0.72 to 0.78, so these communities are real.

**George:** Louvain finds them: every stop starts alone; move a stop into a neighbour's community whenever Q rises. When no move helps, squash each community into one vertex and repeat: 1,964 stops, then 775 groups, 291, 86, 36 and 34.

**George:** It builds on Girvan and Newman, 2002, who cut the links with the highest betweenness, and Newman and Girvan, 2004, who introduced Q. Leiden, 2019, also guarantees connected communities.

**George:** Do the communities follow NCT's colour lines? Give each stop its busiest route's colour and score the colours as a split: Q = 0.77, worse than plain distance clusters with the same 16 parts, at 0.86, and Louvain forced to 16, at 0.90. A colour line is long and crosses many areas, so it gets cut up. The colours group routes by corridor; the communities are areas.

**Emma:** Slide nine: what it shows, and what comes next. Forty-five seconds.

**George:** Three things to take home. One: the buses are long chains along roads, far from random graphs with the same size or degrees; the difference is geography. Two: shortest paths squeeze through the ring road and Trent Bridge, which are not the busy stops. Three: the communities are real and geographic, and NCT's colour lines do not follow them.

**George:** For an operator, high-betweenness stops with few buses, and the 108 links between communities, are where a closure would hurt most.

**George:** Next: the walking layer, waiting times, the quotient graph and commuting zones, comparing splits, random failures, and the proofs. Thank you.

**Emma:** And that's the talk: nine slides in about nine and a half minutes. Next, and last: the question drill.
