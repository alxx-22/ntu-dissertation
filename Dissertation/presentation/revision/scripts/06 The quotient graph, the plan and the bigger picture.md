# Episode 6: The quotient graph, the plan and the bigger picture

*Slide 7 and backup 8: the quotient graph and why it keeps Q, the resolution limit, the plan and its maths, the caveats to say out loud, why the work matters, and how to handle questions. About 10 minutes.*

**Emma:** Episode six. We'll cover the quotient graph, which is your first backup slide, then the plan on slide seven, and finish with how to handle the questions.

**George:** The quotient graph first, because it was on your supervisor's list. If they ask about it, jump to slide eight.

**Emma:** What is it?

**George:** Take the communities, and turn each one into a single vertex. Two community vertices are joined by an edge whose weight is the number of bus links between them. And each community gets a self-loop, holding the links inside it. For Nottingham that's 34 vertices and 54 edges between them.

**Emma:** And the key fact is that it keeps Q.

**George:** Exactly. Here's why. In the quotient graph, the self-loop of community c has weight l c, the number of links inside it. A self-loop counts twice towards a vertex's strength, because both of its ends are at that vertex, so the strength of vertex c is exactly d c, the total degree of the stops in c. And the total weight of the quotient graph is still m. Now put every quotient vertex in its own community and compute Q. Each vertex contributes its self-loop over m, minus its strength over two m, squared. That's l c over m, minus d c over two m, squared: exactly the same terms as the original partition. So Q is the same: 0.9274.

**Emma:** What else does the quotient graph show?

**George:** Two things. The city centre is the hub: its betweenness in the quotient graph is 0.39. And merging any two neighbouring communities would lower Q, so the partition is a local optimum. In fact, the quotient graph is exactly the step Louvain repeats: phase two of each round collapses the communities into a quotient graph and starts again.

**Emma:** And the merge gain leads to the resolution limit.

**George:** If you merge communities c and d, Q changes by e c d over m, minus d c times d d, over two m squared, where e c d is the number of links between them. Merging helps whenever e c d is bigger than d c times d d over two m. Notice that the whole network's size, m, is in there.

**Emma:** Why does that matter?

**George:** Take two communities joined by a single link, each with total degree d. Merging them raises Q whenever d squared is less than two m. Here two m is 3,822, so d has to be below about 62. That's roughly two groups of about 24 stops each. Modularity would merge them, even if they're obviously separate on the map. So modularity can't see communities below a certain size, and that size depends on the whole network. That's the resolution limit, from Fortunato and Barthélemy.

**Emma:** And that's one of the proofs in your plan.

**George:** Yes. Let's go through slide seven's plan.

**Emma:** December to January: the tram.

**George:** Add the NET tram as a second layer: a multilayer network, with the bus layer, the tram layer, and walking links between them. Two questions: how many journeys get faster, and how much more robust is it? An earlier test already raised the halving point under random failures from 10.8% to between 12.6 and 14.7%.

**Emma:** January: time of day and waiting times.

**George:** At the moment, changing buses is free, which is the biggest simplification. The plan is to add waiting time. If buses come exactly every H minutes, and you turn up at a random time, you wait H over two on average. But if the gaps vary, the average wait is the expected value of H squared, over two times the expected value of H, which is longer.

**Emma:** Why longer?

**George:** It's the inspection paradox: you're more likely to turn up during a long gap than a short one, simply because long gaps take up more of the clock. And time of day matters too: morning-peak trips are scheduled 22% longer than evening ones, and Sunday has only 42% of the weekday trips.

**Emma:** January to February: proofs.

**George:** Write up the proofs behind the results: why the loop counts in stub matching are Poisson, why the swap chain samples uniformly, why the quotient graph keeps Q, and the resolution limit. That's the mathematical core of the dissertation.

**Emma:** And February.

**George:** Weight the workplace destinations by how many people work there, and build the hierarchy of quotient graphs: Louvain's levels give a whole ladder, from 1,496 stops down to 34 communities.

**Emma:** Then the deadlines.

**George:** The poster is due on the fifth of March, and the dissertation on the fourteenth of April.

**Emma:** Now the caveats. Which ones should you say out loud, before anyone asks?

**George:** Four. One: there's no waiting or transfer time, so changing buses is free in the model. Two: the census flows are from 2011, because the 2021 census was taken in lockdown. Three: stops are placed in census areas by the nearest area centre, not by the boundaries. Four: modularity is high for any sparse spatial graph, which is why every Q is compared with random graphs or with geographic splits of the same size.

**Emma:** And the timetable itself?

**George:** Worth knowing: the feed marks every time as approximate. Times between the main timing points are estimates, which is another reason to smooth them. Live bus positions from the government's Bus Open Data Service would give real running times. That would need you to register for an account, so it's a later step.

**Emma:** Now the bigger picture. Why does any of this matter?

**George:** Three angles. Resilience: the network funnels a quarter of its shortest paths through the Trent Bridge corridor and the ring road, so a closure there hurts far more than at a busy city-centre stop. That's directly useful for planning diversions and roadworks. Service design: the branding doesn't match the network's natural structure, which is useful input for how lines and maps are organised. And data quality: the rounded times would have made a quarter of the network free to travel, so any journey-time analysis built on the raw feed would be off.

**Emma:** And beyond buses?

**George:** The method transfers. Comparing a network with random graphs that keep its size or its degrees, finding the links that everything depends on, and testing whether a business's own grouping matches the real structure: that works for IT systems, supply chains, or customer networks just as well.

**Emma:** Finally, how to handle the questions.

**George:** Five tips. First, listen to the whole question, and pause for a second before answering. Second, answer in one sentence first, then give one supporting number. Third, if you have a backup slide on it, say so, and jump to it by typing its number and pressing Enter. Fourth, if a question points at a weakness, agree with what's true and say what you'll do about it: for example, waiting times are in the plan for January. And fifth, if you don't know, say so, and say how you'd find out. That counts in your favour.

**Emma:** And the very last thing?

**George:** Slow down. Ten minutes is short, and the nine and a half minutes of timings in the notes already leave you thirty seconds. Take a breath between slides.

**Emma:** Next episode: the talk itself, read through slide by slide, so you can hear how it flows.
