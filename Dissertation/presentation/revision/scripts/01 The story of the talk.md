# Episode 1: The story of the talk

*The whole talk in one go: the two questions, the nine slides and their timings, and the eleven backups. About 8 minutes.*

**Emma:** Hello, and welcome to your revision podcast for Monday's talk. I'm Emma.

**George:** And I'm George. Over the next few episodes we'll go through your nine slides, the maths behind each one, and the questions you're most likely to be asked. Episode seven is the talk itself, read through. The last episode is a quiz: Emma asks a question, you get a few seconds to answer in your head, and then you hear a model answer.

**Emma:** Let's start with the set-up. The talk is on Monday the seventh of December, for the final-year project module. Ten minutes, then two or three minutes of questions.

**George:** It also helps to know how it's marked. The grading grid has three columns. Presentation: the structure, the pace, how much is on each slide, and the references. Mathematical content: your understanding, material beyond the taught course, and initiative beyond what your supervisor suggested. And future direction: clear next steps.

**Emma:** So what is the project actually about?

**George:** Nottingham's buses, seen as a complex network. Nottingham City Transport publishes its timetable as open data, in a standard format called GTFS. You took the timetable for one ordinary weekday, Wednesday the twenty-fifth of November: 4,966 bus trips on 95 routes.

**Emma:** And you turn the timetable into a graph.

**George:** Right. Every stop becomes a vertex, and two stops are joined by an edge if some bus goes from one straight to the other. Stop points with the same name within 35 metres count as one stop, so the two sides of a road are one place. That gives 1,964 stops and 2,474 links. Once it's a graph you can measure it: how long its paths are, which stops those paths squeeze through, and how it splits into communities.

**Emma:** But a number on its own doesn't tell you much. If I say the average shortest path is 34.2 stops, is that long or short?

**George:** That's exactly the problem, and it's the idea that runs through the whole talk. To know whether a feature is special, you compare the real network with random graphs. One kind keeps only the size: the same number of stops and links, wired at random. Another kind keeps every stop's number of links, its degree, and wires those at random. If the real network still differs from both, the difference must come from where the links go. For a bus network, that means geography.

**Emma:** And there's a second question as well.

**George:** Yes. NCT brands its routes with colours. For example, routes five to eleven all share one green. And the network has natural communities: groups of stops that are linked to each other much more than to the rest. So, do the network's communities follow NCT's colour lines? That's the climax of the talk.

**Emma:** Let's walk through the nine slides, with their timings.

**George:** Slide one is the title, about twenty-five seconds. You set up the two questions: which features are special against random graphs, and do the communities follow the colour lines.

**Emma:** Slide two.

**George:** From a bus timetable to a weighted graph, a minute and ten seconds. Four big numbers: 1,964 stops, 2,474 links, weights in minutes, and 16,334 walking links, which are built and come next. Thirty-five metres is about the median distance from a stop point to its nearest point with the same name. And 91% of links are served one way only, mostly because the two sides of a road are separate stops, so the links are treated as undirected.

**Emma:** Slide three.

**George:** Long chains along roads, a minute and ten. 67% of stops have exactly two neighbours, against about a quarter in a random graph, whose degrees are Poisson. Then the diameter: 102 stops, from Loughborough to Miners Welfare. An average shortest path is 34.2 stops, about 32 minutes without waiting.

**Emma:** Slide four.

**George:** Two corridors carry the shortest paths, a minute and five. Betweenness is the share of shortest paths that pass through a stop. A quarter of them pass through Western Boulevard on the outer ring road, and a fifth over Trent Bridge.

**Emma:** Slide five.

**George:** The central stops are not the busy stops, fifty-five seconds. The busiest stop, Woodborough Road by Victoria Centre, has 999 buses a day but betweenness of only 0.02. Across all stops, Spearman's rank correlation between betweenness and buses a day is only 0.25.

**Emma:** Slide six is the maths slide.

**George:** A minute and a half on the random graph models: Erdős–Rényi, and two ways of building the configuration model, stub matching and edge swaps. There's a lovely check on this slide: theory predicts that 15.9% of stub matchings come out with no loops at all, and twenty thousand simulations give 16.1%.

**Emma:** Slide seven.

**George:** Real against random, one minute. Paths up to 4.3 times longer than in random graphs, and 30 to 80 times more clustering. Same degrees, different behaviour: the difference is geography.

**Emma:** Slide eight is the climax.

**George:** Communities, a minute and a half. The network's own 34 communities score a modularity of 0.92, well above anything random graphs reach, which is 0.72 to 0.78. So they are real. But NCT's colour lines score only 0.77, below plain distance clusters with the same sixteen parts, which score 0.86. The colours group routes by corridor; the communities are areas.

**Emma:** And slide nine.

**George:** Forty-five seconds: three take-home points, a line for an operator, and six next steps, with no dates. The walking layer, waiting and transfer times, communities further, comparing splits, random failures and closures, and the proofs.

**Emma:** That all adds up to nine and a half minutes, which leaves thirty seconds in hand.

**George:** And you'll want that. Most people speed up when they're nervous, so the timings in the speaker notes are worth practising with.

**Emma:** After slide nine there are eleven backup slides.

**George:** Slides ten to twenty. You only show one if a question needs it. In PowerPoint's slide show, you can type the slide number and press Enter to jump straight to it. Ten is the two modelling choices, merging stops and direction. Eleven is Poisson against binomial. Twelve is stub matching and nu. Thirteen is walking and commuting, as next steps. Fourteen is the quotient graph. Fifteen is every split scored on the same graph. Sixteen is random failures. Seventeen is the workplaces. Eighteen is which links matter. Nineteen is P-space. And twenty is the references.

**Emma:** That list is worth learning. If someone asks why the graph is undirected, you can say, I have a slide on that, and jump to slide ten.

**George:** It's a strong move in questions. It shows you've thought about the question before they asked it.

**Emma:** One quick summary before the next episode?

**George:** In one sentence: compared with random graphs, Nottingham's bus network is long, clustered and squeezed through a few corridors because of geography, and its communities are real and geographic, but they don't follow NCT's colour lines.

**Emma:** Next time: the graph itself, the diameter, and betweenness.
