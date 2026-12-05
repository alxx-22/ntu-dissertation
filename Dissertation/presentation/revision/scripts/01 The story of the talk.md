# Episode 1: The story of the talk

*The whole talk in one go: the question, the seven slides and their timings, and the backups. About 7 minutes.*

**Emma:** Hello, and welcome to your revision podcast for Monday's talk. I'm Emma.

**George:** And I'm George. Over the next few episodes we'll go through your seven slides, the maths behind each one, and the questions you're most likely to be asked. The last episode is a quiz: Emma asks a question, you get a few seconds to answer in your head, and then you hear a model answer.

**Emma:** Let's start with the set-up. The talk is on Monday the seventh of December, for the final-year project module. Ten minutes, then two or three minutes of questions, in front of a small group and two lecturers. Your supervisor asked for seven slides.

**George:** It also helps to know how it's marked. The grading grid has three columns. Presentation: the structure, the pace, how much is on each slide, and the references. Mathematical content: your understanding, material beyond the taught course, and initiative beyond what your supervisor suggested. And future direction: specific, measurable goals and a plan.

**Emma:** So what is the project actually about?

**George:** Nottingham's buses, seen as a complex network. Nottingham City Transport publishes its timetable as open data, in a standard format called GTFS. You took the timetable for one ordinary weekday, Wednesday the twenty-fifth of November: 4,966 bus trips on 95 routes.

**Emma:** And you turn the timetable into a graph.

**George:** Right. Every stop becomes a vertex, and two stops are joined by an edge if some bus goes from one straight to the other. That gives 1,496 stops and 1,911 links. Once it's a graph you can measure it: how long its paths are, which stops those paths squeeze through, and how it splits into communities.

**Emma:** But a number on its own doesn't tell you much. If I say the average shortest path is 33.5 stops, is that long or short?

**George:** That's exactly the problem, and it's the idea that runs through the whole talk. To know whether a feature is special, you compare the real network with random graphs. One kind keeps only the size: the same number of stops and links, wired at random. Another kind keeps every stop's number of links, its degree, and wires those at random. If the real network still differs from both, the difference must come from where the links go. For a bus network, that means geography.

**Emma:** And there's a second question as well.

**George:** Yes. NCT brands its routes with colours. For example, routes five to eleven all share one green. And the network has natural communities: groups of stops that are linked to each other much more than to the rest. So, do the network's communities follow NCT's colour lines? That's the climax of the talk.

**Emma:** Let's walk through the seven slides, with their timings.

**George:** Slide one is the title, about thirty seconds. You set up the question: a timetable is a graph, random graphs tell you which of its features are special, and the colour lines give you a real-world split to test.

**Emma:** Slide two.

**George:** The graph itself, a minute and a half. The route map, and four big numbers: 1,496 stops, 1,911 links, an average of 2.55 neighbours per stop, and 60% of links served in one direction only. Then a chart: 63% of stops have exactly two neighbours, against only about a quarter in a random graph.

**Emma:** Slide three.

**George:** First measures, a minute and a half. The diameter, which is the longest of all the shortest paths: 102 stops. And betweenness: two corridors, the outer ring road and Trent Bridge, each carry about a quarter of all shortest paths. The punchline is that central is not busy. The busiest stops in the city have almost no betweenness.

**Emma:** Slide four is the maths slide.

**George:** A minute and a half on the random graph models: Erdős–Rényi, and two ways of building the configuration model, stub matching and edge swaps. There's a lovely check on this slide: theory predicts that 14.6% of stub matchings come out with no loops at all, and twenty thousand simulations give 14.8%.

**Emma:** Slide five.

**George:** Real against random, a minute and a half. On every measure the real network is far from both random models. Its paths are three and a half to four and a half times longer, its clustering is about a hundred times higher, and it's much more fragile: half the network is cut off after 11% of stops fail at random, against 29% for random graphs with the same degrees.

**Emma:** Slide six is the longest one.

**George:** Two and a quarter minutes, on communities. The network's own communities score a modularity of 0.93, well above anything random graphs reach, so they are real. But NCT's colour lines score only 0.75, which is below plain distance clusters with the same number of parts. The census bus-commuting zones score 0.70. So the communities follow geography, not the branding.

**Emma:** And slide seven.

**George:** Forty-five seconds: three take-home points, then a dated plan. One: stop to stop, the network is long chains whose shortest paths squeeze through a few corridors, and the difference from random graphs is geography. Two: its communities are real and geographic, and neither the colour lines nor the commuting zones fit the network as well as plain distance. Three: route to route, it's a small world, with 1.67 changes of bus on average.

**Emma:** That all adds up to nine and a half minutes, which leaves thirty seconds in hand.

**George:** And you'll want that. Most people speed up when they're nervous, so the timings in the speaker notes are worth practising with.

**Emma:** After slide seven there are nine backup slides.

**George:** Slides eight to sixteen. You only show one if a question needs it. In PowerPoint's slide show, you can type the slide number and press Enter to jump straight to it. Slide eight is the quotient graph, nine is the workplace destinations, ten is every split scored on the same graph, eleven is betweenness against buses a day, twelve is the weights, thirteen is which links matter, fourteen is P-space, fifteen is random failures, and sixteen is the references.

**Emma:** That list is worth learning. If someone asks about the commuting data, you can say, I have a slide on that, and jump to it.

**George:** It's a strong move in questions. It shows you've thought about the question before they asked it.

**Emma:** One quick summary before the next episode?

**George:** In one sentence: compared with random graphs, Nottingham's bus network is long, clustered and fragile because of geography, and its communities are real and geographic, but they don't follow NCT's colour lines.

**Emma:** Next time: the graph itself, the diameter, and betweenness.
