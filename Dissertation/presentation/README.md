# Presentation material

**The deck for Monday 7 December is `Nottingham buses against random graphs - 9 slides.pptx`**. It is a PowerPoint file with 9 talk slides and 11 backups, plus speaker notes and timings. It was rebuilt on 6 December from the student's flight notes, with every formula in LaTeX. Pictures of every slide are in `deck/previews/`. `outline - 9 slides.md` has each slide's message, when to use each backup, the likely questions, and the references with what Claude checked online. `revision/Flight notes - answers.md` answers each flight-note question, with the maths. Before the talk, add your name and your supervisor's to slide 1 and check every reference. For revision, `revision/` has a podcast, a video that answers every flight note, and a phone-sized pack with the likely questions (see `revision/README.md`). The rest of this folder is from before the latest supervisor meeting.

The oral presentation is in week 20 (7–11 December 2026). The 29 November meeting set it at 10 minutes plus 2–3 minutes of questions, with this structure: background (project, network, dataset), progress so far (the graph and its computations), next stages.

| File | What it is |
| --- | --- |
| `Nottingham buses against random graphs - 9 slides.pptx` | **The deck (6 Dec).** Slides 1–9 are the 10-minute talk: the cover, the weighted graph, three first-look slides (chains and distance, betweenness, central against busy), the maths of three random graphs, real against random, communities against NCT's colour lines, and the take-home with next steps. Slides 10–20 are backups: merging and direction, Poisson against binomial, stub matching and ν, four "what's next" slides (walking and commuting, the quotient graph, comparing splits, random failures), workplaces, edge betweenness, P-space and the references |
| `deck/` | How the deck is built (`README.md`, `build_deck.js`, `make_assets.py`, `equations.js` with every formula in LaTeX, `make_equations.js` to typeset them), the figures and formula pictures it uses (`assets/`) and a picture of every slide (`previews/`) |
| `outline - 9 slides.md` | **The plan behind the deck:** each slide's message, figure and numbers, when to use each backup, a short script, likely questions, and the references with what was checked online |
| `revision/` | **Revision for the talk (5–6 Dec):** a podcast in eight episodes (MP3s in `revision/podcast/`, 1 hour 53 minutes in all, ending with a question drill); a video that answers all 24 flight notes with the maths on screen (`revision/video/Flight notes explained.mp4`, with chapters and subtitles); the written answers (`revision/Flight notes - answers.md`); and `Revision pack.pdf`, sized for a phone: every slide with a picture and what to say, the numbers, the maths step by step, 42 likely questions with model answers, exercises, caveats and references. `revision/README.md` lists every episode and chapter |
| `../Meeting follow-up - graph computations (2026-11-29).md` | Which two graphs to focus on, what to say, likely questions, and a timed running order |
| `../outputs/network_metrics/fig_edge_betweenness.png` | Focus graph A: edge betweenness by road distance. The busiest link, Pryzm to Victoria Centre W1, is on 26% of all shortest paths |
| `../outputs/network_metrics/fig_communities.png` | Focus graph B: network communities against NCT's colour corridors (modularity) |
| `../outputs/network_metrics/fig_walking_effect.png`, `fig_diameter.png` | Backup slides for questions |
| `talk_notes.md` | Notes written for the first-look slide deck (23 November) |
| `slide_previews/` | PNG images of the 10-slide deck made on 23 November (first-look results) |
| `talk_deck_source/` | That deck's source: `deck.json`, `deck.css` and one HTML file per slide (with speaker notes in each slide's `<aside>`) |

## About the 23 November slide deck

It was built as a Claude Slides artifact, at https://claude.ai/artifact/6igpMMiMjd4dLfVax92mTU. That link is private to the Claude account that made it. Open it there to download it as PowerPoint or PDF (Share › Export).

The slides refer to images by upload ID. They map to files in `../outputs/talk_figures/` as follows:

| ID in the slide HTML | File |
| --- | --- |
| 48e3e5b9332cbc8b171fc09909bc6730 | cover_network.png |
| 62e2ff833acfcbe35604f57e21d28d15 | map_routes.png |
| 5c26576ff2eb8f66a6ef6d1b544d0780 | map_betweenness.png |
| ea63240d30082d41d6a3ccab0732df85 | scatter_busy_vs_betweenness.png |
| ff23c83be5194dea8a99167aef1e6fdc | bars_degree.png |
| b56e7c6d758e6ef41531cb3b95ea4aad | bars_changes.png |
| 92fda565a18802e042134bf8d43f367c | robustness.png |
| 1506372d4e7afbae707d88d64cc44283 | eq_betweenness.png |
| b06e472cc580fa740859e6e21d3581bd | eq_subgraph.png |
| 781896a17eae6af90ea3c9003e43a010 | eq_genfun.png |
| 293e53ab8d56c4ad6d7375430c36806c | eq_giant.png |
| e2819ed10539828753d19b28738f5da1 | eq_fc.png |

The deck predates the meeting follow-up. For the new structure, build slides around the two focus graphs above rather than reusing it as is.
