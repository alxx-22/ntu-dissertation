# Talk notes: first results for the 7–11 Dec presentation

**Superseded by `outline - 9 slides.md` and the 9-slide deck.** This was the first plan, kept for its ideas; its numbers match the deck.

> The finished deck (10 slides, with speaker notes) is at https://claude.ai/artifact/6igpMMiMjd4dLfVax92mTU. It puts the maths slide before the results, and the take-home messages have a slide of their own.

10 minutes + 5 minutes of questions. The brief asks for: topic → research questions/aims → investigations so far → results and interpretation → future work. Numbers below come from `summary.md` (Wed 25 Nov 2026 timetable).

## Suggested slides (about 9)

1. **Title.** "Nottingham's bus network as a complex network: structure, centrality and resilience." Name, supervisor, date.
2. **Why Nottingham's buses?** Use `fig2_network_route_colours.png`. NCT runs **4,966 trips on 95 routes** on a weekday (4,059 on Saturday, 2,106 on Sunday). The colour-coded corridors radiate from the city centre. Networks give a mathematical language for "which stops matter" and "how fragile is it?". Nottingham isn't covered by the main GB study (de Regt et al. 2019).
3. **Research questions.** (1) What kind of network is it, and is it a small world? (2) Which stops and links are most central, and do busy stops coincide with structurally critical ones? (3) How robust is it to random failures vs targeted attacks, and does random-graph theory predict this? (4) Next: communities vs NCT's colour corridors; adding the tram; time of day.
4. **From timetable to graph.** GTFS timetable → stops merged (both sides of the road = one node) → **L-space** (consecutive stops linked), **P-space** (stops linked if one bus serves both), **C-space** (routes linked if they share a stop). Draw a tiny 2-route example by hand to show all three.
5. **Result 1: two views of "small world".** Use `fig3_degree_distributions.png` plus a mini-table.
   - L-space: **1,964 stops, 2,474 links**, mean degree **2.52**. **67% of stops have exactly 2 neighbours**, so the network is long chains, nothing like a Poisson/Erdős–Rényi graph.
   - Average path **34.2 stops vs 7.9** for a random graph of the same size. The stop-level network is spatial and branching, **not** a small world. (The small-world coefficient σ is misleading here, because random clustering is tiny.)
   - P-space: an average journey needs **1.68 changes**, and clustering is **0.87**. As a *route* network, it **is** a small world.
6. **Result 2: busy ≠ critical.** Use `fig1_network_betweenness.png` and `fig4_centrality_agreement.png`.
   - The highest betweenness is on the **outer ring road (A6514)** in the north-west (Western Blvd, Valley Rd, Radford Road) and the **Trent Bridge crossing**, with the Meadows stops (Popham Street) between the station and the river.
   - The **busiest** stops (Woodborough Rd, **999 buses/day**; Forest Rd, 702; Victoria Centre J1, 696) have low betweenness. Rank correlation between buses/day and betweenness is only **0.25**.
   - Betweenness is very concentrated: Gini **0.70**.
   - *Robustness check:* under other stop-merging rules the diameter and mean path hardly change (backup 10).
7. **Result 3: fragility, theory vs reality.** Use `fig5_robustness.png`.
   - Random failures: the connected network halves after removing **14%** of stops. Targeted: **2%** (highest degree first) or **9%** (highest betweenness first).
   - Configuration-model theory says **28%** (complete collapse at f_c = 1 − 1/(κ − 1) = **0.47**, κ = ⟨k²⟩/⟨k⟩ = 2.89). A randomly rewired copy of the same network matches the theory (**28%**). So the gap is caused by the network's **spatial, chain-like structure**, not by the theory being wrong.
8. **The maths (one slide).** Generating functions G₀, G₁ → giant-component equation u = 1 − φ + φG₁(u), S = φ(1 − G₀(u)). Molloy–Reed criterion. Matrix functions: communicability e^A, linked to Linear Systems' matrix exponentials. Say this is what Chapter 3 will develop.
9. **Next steps and summary.** Add the **NET tram** as a second layer (how much redundancy does it add?); other operators via BODS; **communities vs NCT colour corridors** (NMI/ARI); **closure scenarios** (city centre, Trent crossings); **time of day** (Sunday network = 42% of weekday trips); spectral robustness (λ₂). Timeline to April. End with the three take-home messages.

## Take-home messages (for the last slide)
1. Stop to stop, Nottingham's bus network is a spatial chain-and-branch network, not a small world. Route to route, it is a small world (≤ 4 changes).
2. The structurally critical places are the river-crossing corridor, not the busiest city-centre stops.
3. The real network is about twice as fragile to random failures as random-graph theory predicts, because of its spatial structure.

## Likely questions, with short answers
- **Why merge stops?** The two sides of a road are separate stops in the data, but they're the same place for a passenger. Points with the same name within 35 m (about the median gap between such points) are one stop; other radii give the same diameter and mean path (backup 10).
- **Why isn't the city centre the most central?** Most routes are radial and *terminate* in the centre, so terminal stops are endpoints, not through-points. I haven't added walking transfers between nearby centre stops yet; that's a planned refinement and may raise the centre's role.
- **Is betweenness meaningful without passenger data?** It measures structural importance under shortest paths, not demand. The literature warns it predicts traffic only partly (Gao et al. 2013; this reference is not checked). I plan to validate against DfT bus counts.
- **Why does the theory fail?** It assumes random wiring with no space. The rewired null shows the theory is accurate for that, so the difference measures the effect of geography.
- **Limitations:** one operator's feed (NCT plus a few county-tendered routes), no tram yet, a single weekday, timetables rather than ridership.
