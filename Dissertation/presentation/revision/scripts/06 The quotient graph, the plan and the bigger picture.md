# Episode 6: The quotient graph, the plan and the bigger picture

*Backup 14 and slide 9: the quotient graph and why it keeps Q, the resolution limit, the six next steps and the maths behind them, the caveats to say out loud, why the work matters, and how to handle questions. About 9 minutes.*

**Emma:** Episode six. We'll cover the quotient graph, then the six next steps on slide nine, and finish with how to handle the questions.

**George:** The quotient graph first, because it was on your supervisor's list. If they ask about it, jump to backup slide fourteen.

**Emma:** What is it?

**George:** Take the communities, and turn each one into a single vertex. Two community vertices are joined by an edge whose weight is the number of bus links between them. And each community gets a self-loop, holding the links inside it. For Nottingham that's 34 vertices and 61 edges between them.

**Emma:** And the key fact is that it keeps Q.

**George:** Exactly, and here's the proof. In the quotient graph, the self-loop of community c has weight l c, the number of links inside it. A self-loop counts twice towards a vertex's strength, because both of its ends are at that vertex. So the strength of vertex c is twice l c, plus its links to other communities, which is exactly d c, the total degree of the stops in c. And the total weight of the quotient graph is still m. Now put every quotient vertex in its own community and compute Q. Each vertex contributes its self-loop over m, minus its strength over two m, squared. That's l c over m, minus d c over two m, squared: exactly the same terms as the original partition. So Q is the same: 0.9207.

**Emma:** What else does the quotient graph show?

**George:** Two things. The city centre is the hub: its betweenness in the quotient graph is 0.40. And merging any two neighbouring communities would lower Q, so the split is a local optimum. The best possible merge would change Q by minus 0.00008. And the quotient graph is exactly the step Louvain repeats: phase two of each round collapses the communities into a quotient graph and starts again.

**Emma:** And the merge gain leads to the resolution limit.

**George:** If you merge communities c and d, the links inside become l c plus l d plus e c d, where e c d is the number of links between them, and the total degree becomes d c plus d d. Work it through, and Q changes by e c d over m, minus d c times d d, over two m squared. So merging helps whenever e c d is bigger than d c times d d over two m: the number of links you'd expect between them by chance. Notice that the whole network's size, m, is in there.

**Emma:** Why does that matter?

**George:** Take two communities joined by a single link, each with total degree d. Merging them raises Q whenever d squared is less than two m. Here two m is 4,948, so d has to be below about 70. That's roughly two groups of about 28 stops each. Modularity would merge them, even if they're obviously separate on the map. So modularity can't see communities below a certain size, and that size depends on the whole network. That's the resolution limit, from Fortunato and Barthélemy.

**Emma:** Does it bite in Nottingham?

**George:** There's a nice example. The smallest community is a second Arnold one: 18 stops, with total degree 42. It has one link to Arnold, which has total degree 160. Merging would help only with more than 42 times 160, over 4,948, links between them: about 1.4. One link isn't enough, so it stays separate, even though 42 is below 70. Its big neighbour is what saves it.

**Emma:** Now slide nine: what comes next. Six steps, with no dates.

**George:** One: the walking layer. The 16,334 walking links are built. Adding them fully means journeys, betweenness and communities on the two-layer network. It also fixes the city-centre problem, where routes end at different stops that no bus joins.

**Emma:** Two.

**George:** Waiting and transfer times. At the moment, changing buses is free, which is the biggest simplification. Here's the maths. If the gaps between buses are H minutes and you turn up at a random time, you land in a gap with a chance proportional to its length, and then wait half of it on average. So the expected wait is the mean of H squared, over twice the mean of H.

**Emma:** And what does that tell you?

**George:** The mean of H squared is the variance plus the mean squared. So the expected wait is half the mean gap, plus the variance over twice the mean. Regular buses: you wait half the gap. Irregular buses: longer. And if buses come completely at random, you wait the whole mean gap. That's the inspection paradox: you're more likely to turn up during a long gap, simply because long gaps take up more of the clock.

**Emma:** Any real examples?

**George:** Turpin Avenue to Newton Road has 12 buses an hour from two routes that bunch together, so you wait 4.1 minutes on average, against 2.5 if they were evenly spaced. And the top ring-road stop has about one bus every half hour each way, which means about a fifteen-minute average wait. Adding that will pull betweenness off the ring road and onto the busy corridors.

**Emma:** Three.

**George:** Communities, further: the quotient graph, the census commuting zones, and the directed case. Direction belongs with journey times, so it comes in here, as part of the next step, not in the talk's maths.

**Emma:** Four.

**George:** Comparing splits: NMI and the adjusted Rand index, as a proper part of the method, so you can say how far two splits agree, not just how well each scores.

**Emma:** Five.

**George:** Random failures and closures: targeted closures of real corridors, like Trent Bridge and the ring road, compared with the theory, and whether walking links make the network more robust.

**Emma:** And six.

**George:** Proofs. The ones the talk relies on are already written out in the answers sheet: the expected numbers of loops and double links, rejection giving uniform graphs, the swap chain reaching every graph, the quotient graph keeping Q, and the merge gain. The Poisson limit is cited, from van der Hofstad's book, and the convergence theorem from Norris's book. The next step is writing them up properly for the dissertation.

**Emma:** Now the caveats. Which ones should you say out loud, before anyone asks?

**George:** Four. One: there's no waiting or transfer time, so changing buses is free in the model. Two: the census flows are from 2011, because the 2021 census was taken in lockdown. Three: stops are placed in census areas by the nearest area centre, not by the boundaries. Four: modularity is high for any sparse spatial graph, which is why every Q is compared with random graphs or with geographic splits of the same size.

**Emma:** And the timetable itself?

**George:** Worth knowing: the feed marks every time as approximate. Times between the main timing points are estimates, which is another reason to smooth them. And it's NCT's open feed, with some county and Centrebus routes, so trentbarton isn't in it. Live bus positions from the government's Bus Open Data Service would give real running times. That would need you to register for an account, so it's a later step.

**Emma:** Now the bigger picture. Why does any of this matter?

**George:** Three angles. Resilience: a quarter of all shortest paths pass through one ring-road stop, and a fifth over Trent Bridge, so a closure there hurts far more than at a busy city-centre stop. That's directly useful for planning diversions and roadworks. Service design: the branding doesn't match the network's natural areas, and the 108 links between communities are where interchanges could go. And data quality: the rounded times would have made a fifth of the links free to travel along, so any journey-time analysis built on the raw feed would be off.

**Emma:** And beyond buses?

**George:** The method transfers. Comparing a network with random graphs that keep its size or its degrees, finding the links that everything depends on, and testing whether a business's own grouping matches the real structure: that works for IT systems, supply chains, or customer networks just as well.

**Emma:** Finally, how to handle the questions.

**George:** Five tips. First, listen to the whole question, and pause for a second before answering. Second, answer in one sentence first, then give one supporting number. Third, if you have a backup slide on it, say so, and jump to it by typing its number and pressing Enter. Fourth, if a question points at a weakness, agree with what's true and say what comes next: for example, waiting times are the second next step. And fifth, if you don't know, say so, and say how you'd find out. That counts in your favour.

**Emma:** And the very last thing?

**George:** Slow down. Ten minutes is short, and the nine and a half minutes of timings in the notes already leave you thirty seconds. Take a breath between slides.

**Emma:** Next episode: the talk itself, read through slide by slide, so you can hear how it flows.
