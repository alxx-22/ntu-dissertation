# Handover: final-year maths work with Claude (NTU, 2026–27)

**Start here.** This repo holds everything that Claude Code sessions on the student's PC produced for their university work between 23 and 30 November 2026: the dissertation workspace, all the 2026–27 module material, and the notes and conversation log behind them. It was packed on 2 December 2026 so the work can continue in Claude Code cloud sessions without the PC.

Read `CLAUDE.md` first (who the student is, how they like to work, how to run the code), then this file, then `Dissertation/Meeting follow-up - graph computations (2026-11-29).md` for the latest analysis.

## 1. Status

Add a dated line at the end of every work session: what changed, which files, and what is next.

- **30 Nov 2026 (PC):** teaching doc finished and reordered so it reads top to bottom (graph, what it shows, why, the maths, then a link to the code). Word and PDF copies re-exported. Walking-coverage and per-stop bus-count bugs fixed (section 3).
- **2 Dec 2026 (PC):** everything packed into this repo for cloud sessions. Added `CLAUDE.md`, this file, `Dissertation/requirements-linux.txt`, Markdown versions of the two docs in `Dissertation/docs/`, and `_context/`. No analysis has changed since 30 Nov. **Next:** the oral presentation in the week of 7–11 December (section 5).
- **3 Dec 2026 (cloud):** first cloud session. Built `Dissertation/.venv` with Python 3.13.18 (the PC used 3.12). Every pin in `requirements-linux.txt` installed as written; three indirect packages came one patch newer (fonttools, packaging, texttable). Re-ran `data_audit.py` into `/tmp/check/data_audit`. Both CSVs are byte-identical to `outputs/data_audit/`. In `audit.json` every number matches; only the order of exact ties differs in the two example top-5 lists, because `sort_values` has no tie-break and the order of ties depends on the machine. As an extra check, `network_metrics.py` (13 s here) reproduces every value in `results.json`; two differ in the 16th significant figure. Its CSVs match to rounding except for three things: the order of tied rows, the main-route label of 12 links where two same-coloured routes tie on buses a day, and the eigenvector row of `centrality_spearman.csv`, which was already known to vary. Found two things to fix. First, the code blocks in the teaching doc's Markdown appendix lost their line breaks in conversion; the Word file still has them. Second, Arial is missing on Linux, so figures redrawn here would use the wider DejaVu Sans; adding Liberation Sans to the font list in `talk_figures.py` fixes that. `outputs/` is unchanged. **Next:** the student picks the first task; the presentation is in week 20 (7–11 Dec).
- **3 Dec 2026 (PC):** added `_context/session_transcript_97147852.zip`, the complete raw transcript of the PC session (section 2). No analysis has changed.
- **3 Dec 2026 (cloud, session 2):** wrote `_context/timeline.md`, a day-by-day timeline of the PC session parsed from the raw transcript, checked against section 3. Typed up the latest supervisor notes as `Dissertation/Supervisor meeting notes - presentation.md` (verbatim, task list, status) and planned a 7-slide talk in `Dissertation/presentation/outline - 7 slides.md`. New code: `network_build.py`, which fixes the timetable's whole-minute times (26% of links had 0 s), `null_models.py`, `communities.py` and `presentation_figures.py`. They write to `outputs/null_models/`, `outputs/communities/` and `outputs/presentation_figures/`; existing outputs are unchanged. Headline results: the real network against 10 G(n, m) and 10 edge-swap graphs gives mean path 33.5 against 7.5 and 9.9 stops, and random failures halve it at 11% against 31% and 29%. The stub-matching loop counts match the Poisson theory (P(simple) 0.148 against 0.146). Louvain and Leiden agree (NMI 0.89). Districts Q 0.64, k-means regions Q 0.87, communities Q 0.93. Bus-commuting communities are weak (Q 0.11) but follow the bus network more than plain geography does. `talk_figures.py` now falls back to Liberation Sans where Arial is missing; the PC output is unchanged. **Open:** the student to confirm the readings of "on one space two space", the quotient-graph weighting and the choice of regions (section 2 of the notes file); then build the quotient graph. **Next:** the student picks the slide format, then build the 7 slides for Mon 7 Dec. The remote branch `claude/beautiful-knuth-etjai5` (fully merged) could not be deleted from the cloud; delete it on GitHub.
- **3 Dec 2026 (cloud, session 2, part 2):** acted on the student's answers to the three open notes. (1) "One space two space" is still open, but both readings now have numbers: stub matching's loops on one stop and through two stops (L-space: 0.97 and 0.95 a graph), or the null models redone in P-space with the new `null_models_pspace.py` (P-space is a small world, with 1.67 changes on average, paths 1.36 × random and clustering 16 × random; stub matching fails there, P(simple) ≈ 10^−1,369). (2) The quotient graph, with link counts as weights, via the new `quotient_graph.py`: Q is kept exactly (0.927373), the city centre is the hub, and every merge lowers Q. (3) Regions around commuter destinations: the new `osm_extract.py` and `target_regions.py` choose 64 destinations in 41 zones from OpenStreetMap (16 of the 20 biggest 2011 workplace areas have one within 1 km). Their travel-time catchments score Q 0.862 against 0.880 for k-means and 0.927 for the communities (NMI with the communities 0.74, k-means 0.75). New outputs: `outputs/null_models_pspace/`, `outputs/quotient_graph/`, `outputs/osm_extract/`, `outputs/target_regions/`. Updated: the notes file (sections 2, 5 and the new 6), the outline (slides 3, 4, 6 and 7, questions, references) and `Dissertation/README.md`. **Open:** the student to choose the reading of "one space two space", check the destination list (`outputs/target_regions/commuter_targets.csv`) and pick the slide format. **Next:** build the 7 slides for Mon 7 Dec.
- **4 Dec 2026 (cloud, session 2, part 3):** acted on the student's three answers. (1) "One space two space": recommended reading A, stub matching's self-loops and double links (the 1-cycles and 2-cycles), which is slide 3; reading B (P-space) is backup slide 9. (2) PowerPoint: built `Dissertation/presentation/Nottingham buses against random graphs - 7 slides.pptx`, with 7 talk slides, 4 backups and speaker notes with timings. The build scripts are `presentation/deck/build_deck.js` and `make_assets.py`, and every slide has a picture in `presentation/deck/previews/`. (3) Commuter destinations from official data. The new `get_census_workplaces.py` downloads the ONS 2011 Census workplace zones, their classification and table WP703EW into `data/raw/census_workplace_2011/`. The new `workplace_regions.py` makes every zone with at least 750 commuters a destination: 36 destinations from 55 zones, led by QMC and University Park, ng2, the city-centre offices and City Hospital. Their catchments score Q 0.83, against 0.87 for k-means and 0.93 for the communities; NMI with the communities is 0.73 against 0.74 for k-means, and the same holds for every threshold from 500 to 1,500. Results are in `outputs/workplace_regions/`. The OpenStreetMap version stays in `outputs/target_regions/` as a check (NMI 0.71 between the two). Checked the deck's numbers against the outputs and fixed one wrong footer: the edge-betweenness map uses road distance, while the comparison with random graphs uses minutes. Pinned `pillow` and `requests` in `requirements-linux.txt`; both were already installed. Updated the notes file (sections 2, 5, 6a and 6c, and the new section 7), the outline, `Dissertation/README.md` and `presentation/README.md`. **Open:** the student to add their name and the supervisor's on slide 1, check every reference (none verified), and open the deck in PowerPoint to check the layout, since the previews come from LibreOffice. **Next:** rehearse for Mon 7 Dec; after the talk, the NET tram as a second layer.
- **4 Dec 2026 (cloud, session 2, part 4):** the student asked for the first-run basics at the start of the talk, then NCT's colour lines against the communities and the commuting zones. (1) New `Dissertation/code/colour_lines.py` (results in `outputs/colour_lines/`): each stop takes the colour of its busiest route, giving 16 classes (15 colours and "no colour"). On the bus graph they score Q 0.75, against 0.85 for 16 k-means regions and 0.91 for Louvain forced to 16; NMI with the communities 0.58. 12 of the 15 colours spread over 3 or more communities, and 280 links join two lines against 72 between communities. The 2011 bus-commuting zones score 0.70, between 5 k-means regions (0.60) and Louvain forced to 5 (0.77). (2) New `code/basics_figures.py` (results in `outputs/basics/`) redoes the first-run basics with the smoothed times. The diameter in minutes becomes 97 (was 88). Betweenness now puts the ring road (Western Blvd 0.254) level with Trent Bridge (0.251), and the busiest stops are not central (Spearman 0.33 with buses a day). `talk_figures.py` gained an optional `label_stops` argument for the betweenness map; with no argument it draws the same figure as before. (3) Rebuilt the deck: slides 1–7 are the talk (cover, the graph, diameter and betweenness, the random-graph maths, real against random, communities against colour lines and commuting zones, plan; 9:30 in total) and slides 8–16 are backups, with the quotient graph (backup 8) as the first swap-in because it was on the supervisor's list. Slides 2, 6 and 10 have native charts. Rewrote `presentation/outline - 7 slides.md` around a menu of parts; updated `presentation/deck/` (build script, assets, previews `slide-01.jpg` to `slide-16.jpg`, README), `presentation/README.md`, `Dissertation/README.md`, and the notes file (new section 8). Added Freeman (1977) and Danon et al. (2005) to the references; neither is verified. **Open:** name and supervisor on slide 1; check all 16 slides in PowerPoint (the previews come from LibreOffice); check every reference; decide whether to swap the quotient graph in. **Next:** rehearse for Mon 7 Dec.
- **5 Dec 2026 (cloud, session 2, part 5):** the student flies home on 6 Dec (four hours) and asked for offline revision for the talk, such as a podcast. Made `Dissertation/presentation/revision/`. (1) A podcast of eight MP3 episodes, 1 hour 41 minutes in all, with two British voices (Emma asks, George explains): the story of the talk, the graph and betweenness, the random-graph maths, real against random, communities and colour lines, the quotient graph and the plan, the talk read through, and a drill of 43 questions with a six-second pause before each model answer. The new `make_podcast.py` renders the scripts in `scripts/` with the offline Kokoro-82M voice model (model files not in the repo; the folder's README says where to get them); slices of the audio were checked by transcribing them back with Whisper. (2) `Revision pack.md`, printed by the new `make_pdf.py` as a phone-sized `Revision pack.pdf` (43 pages): a flight plan, every slide with a picture and what to say, the numbers, the maths step by step, the question bank the drill reads, exercises with answers, caveats and references. The pack adds two references not on the slides, Brandes (2001) and Callaway et al. (2000); none is verified. Checking the answers found one overstatement, copied from the teaching doc: under other stop-merging rules the top ten betweenness stops do change, but stops on the corridor from the city centre over Trent Bridge lead every time (`outputs/first_look/summary.md`). Fixed in the pack's Q2 and in the teaching doc's Markdown; its Word and PDF copies still have the old sentence. Updated `Dissertation/README.md` and `presentation/README.md`. No analysis or slide has changed. **Open:** as in part 4 (name and supervisor on slide 1, check the deck in PowerPoint, check every reference); hiding backups 8–16 was offered and not yet chosen. **Next:** revise on the flight; the talk on Mon 7 Dec.
- **5 Dec 2026 (cloud, session 2, part 6):** the student found the podcast's voices flat ("basic TTS") and asked for more emotion. Re-recorded all eight episodes with Kyutai's Pocket TTS, a newer offline voice model that runs on a CPU: Emma is now the voice `anna`, George is `stuart_bell`. In tests their pitch varies about twice as much as the old Kokoro voices' (a spread of 4.4 and 6.0 semitones, against 2.1 and 3.2). `Dissertation/presentation/revision/make_podcast.py` was rewritten for it. Numbers are now turned into words first, because the new model does not do it. Every line has a fixed seed and is cached, so a re-render only remakes changed lines. Four lines are made at once, and a line that is far too long, too short or stalls is retaken. All eight episodes took about 20 minutes. Every line was transcribed back with Whisper and compared with the script: about 99% of characters match, and the rest are mostly spelling and number formats. Four faulty lines were retaken by hand. Numbers with repeated zeros are now read "zero point zero zero one", because the voice added an extra "nought". The episodes still total 1 hour 41 minutes, so the pack, its flight plan and the PDF needed no change; the lengths are updated in the folder's README. Licences and credits are in that README and in each MP3's comment tag. The Kokoro version is in git history at `7b28f68`. No analysis or slide has changed. **Open:** as in part 5. **Next:** revise on the flight; the talk on Mon 7 Dec.

## 2. Key files

| File | What it is |
| --- | --- |
| `Dissertation/Dissertation plan - transport networks.md` | The original plan (23 Nov): datasets, research questions, literature, maths menu, analyses, timeline, references |
| `Dissertation/docs/Nottingham transport networks - research guide.md` | Research guide built around the marking grid (24 Nov): dataset audit, layer tests, hypotheses H1–H10, maths topics, algorithms, about 110 references, plan to April |
| `Dissertation/Meeting follow-up - graph computations (2026-11-29).md` | Results of the supervisor's requests, what to focus on in the talk, next steps (section 4) and the step-1 result (section 7) |
| `Dissertation/docs/Teaching doc - the graphs and the maths behind them.md` | The 30 Nov teaching doc: 14 figures explained with their maths, every dataset with example rows, a quick reference with likely questions, and a code appendix (A1–A9). The student learned the material from this, so keep its notation |
| `Dissertation/Supervisor meeting notes - presentation.md` | **The latest supervisor meeting (after 29 Nov), the backbone of the 7 Dec talk:** the notes word for word, best readings of the unclear bits, the 13 tasks with status, the 3 Dec results (sections 5 and 6), the 4 Dec official destinations and slides (section 7), and the first-run basics redone with smoothed times plus NCT's colour lines against the communities and commuting zones (section 8) |
| `Dissertation/presentation/Nottingham buses against random graphs - 7 slides.pptx` | **The deck for Mon 7 Dec (built 4 Dec, rebuilt the same day):** 7 talk slides plus 9 backups, with speaker notes and timings. Three slides have native PowerPoint charts that read `outputs/basics/results.json` and `outputs/colour_lines/results.json`. A picture of every slide is in `presentation/deck/previews/`; how to rebuild it is in `presentation/deck/README.md` |
| `Dissertation/presentation/outline - 7 slides.md` | The plan behind the deck: the menu of parts (which are in the talk, which are backups, and how to swap one in), each slide's message, figure and numbers, a short script, likely questions with answers, and the references to check |
| `Dissertation/presentation/revision/` | **Revision for the 7 Dec talk (5 Dec):** the podcast (`podcast/`, eight MP3s, 1 hour 41 minutes, ending with a 43-question drill), `Revision pack.pdf` (sized for a phone; printed from `Revision pack.md`), the episode scripts and the two build scripts. Its `README.md` lists the episodes and how to rebuild them |
| `Dissertation/outputs/null_models/`, `outputs/communities/` | 3 Dec results: the real network against ER and configuration-model graphs, and the community analyses. Each has a `summary.md` |
| `Dissertation/outputs/null_models_pspace/`, `outputs/quotient_graph/`, `outputs/target_regions/` | 3 Dec, part 2: the P-space comparison, the quotient graph, and the first regions around commuter destinations, picked from OpenStreetMap (now a check only). Each has a `summary.md` |
| `Dissertation/outputs/workplace_regions/`, `data/raw/census_workplace_2011/` | 4 Dec: the commuter destinations from official ONS 2011 Census workplace zones, and their catchments against the communities (`summary.md`). The data folder's README gives the sources and licence |
| `Dissertation/outputs/basics/`, `outputs/colour_lines/` | 4 Dec, part 4: the first-run basics redone with the smoothed times (degrees against Poisson, diameter, betweenness by travel time, with a new map), and NCT's colour lines scored as a partition against the communities, k-means, the workplace catchments and the bus-commuting zones. Each has a `summary.md` |
| `Dissertation/presentation/` | The 7 Dec deck and its outline (above), plus the talk notes and source of the 23 Nov deck (out of date) |
| `Dissertation/outputs/` | Every figure and table, one folder per script |
| `Dissertation/code/` | `nottnet.py` (shared library) and one script per analysis. Run order is in `Dissertation/README.md` |
| `2026-27/*/_question-map.md` | For each module, every seminar or exercise question mapped to the lecture-note pages that answer it |
| `_context/session_transcript_97147852.zip` | The complete raw transcript of the PC session (23–30 Nov, 5,282 lines of JSON): every message, tool call and tool output, plus the larger outputs it saved separately in `tool-results/`. The Word and PDF exports of the two Claude Docs are left out; the final versions are in `Dissertation/docs/`. To search it, unzip it outside the repo: `python -m zipfile -e _context/session_transcript_97147852.zip /tmp/transcript`. `_context/session-log-2026-11-23-to-30.md` is the readable version |

## 3. What has been done

| Date | Work | Where |
| --- | --- | --- |
| 23 Nov | Downloaded every 2026–27 NOW module file and the Linear Systems lecture slides; extracted the text and indexed each module | `2026-27/` |
| 23 Nov | Built a question map for each module: seminar or exercise question to the lecture-note pages to read | `2026-27/*/_question-map.md` |
| 23 Nov | Dissertation plan: Nottingham public transport as a complex network | `Dissertation/Dissertation plan - transport networks.md` |
| 23 Nov | Python 3.12 set up; NCT's open GTFS timetable downloaded; first-look analysis (L-, P- and C-space, small world, centrality, robustness) | `code/first_look.py`, `outputs/first_look/` |
| 23 Nov | A 10-slide deck for the December talk. The student later said they hadn't wanted slides made | `presentation/` |
| 24 Nov | Research guide; data audit; tests of four candidate second datasets (NET tram recommended) | `docs/`, `code/data_audit.py`, `code/layer_tests.py` |
| 29 Nov | Supervisor-meeting follow-up: directed and undirected graphs weighted by road distance, 10-minute walking links over OpenStreetMap, edge betweenness, diameters, strongly connected components, modularity, centralities | `code/network_metrics.py`, `code/network_figures.py`, `outputs/network_metrics/` |
| 29 Nov | Next step 1: full, NCT-only and core networks compared, with a sweep of the buses-a-day cut-off | `code/service_sensitivity.py`, `outputs/service_sensitivity/`, follow-up note section 7 |
| 30 Nov | Teaching doc with code appendix. Fixed a walking-snap bug (coverage now 98.9%, 10,088 walking pairs) and the first look's doubled per-stop bus counts (busiest stops 1,140 buses a day, not 2,280; Figure 8 redrawn) | `docs/`, `code/first_look.py`, `code/talk_figures.py` |

## 4. The dissertation in numbers

- **Data:** NCT GTFS downloaded 23 Nov 2026. The weekday studied is Wednesday 25 November 2026: 4,966 trips on 95 routes. Stop points with the same name within 200 m are merged, giving 1,496 stops, 1,911 undirected links and 2,670 directed links.
- **First look:**
  - Mean degree 2.55, and 63% of stops have degree 2.
  - The average shortest path is 33.5 stops, against 7.5 in a random graph, so it is not a small world.
  - Route to route, a journey needs 1.67 changes on average and never more than 4.
  - The highest betweenness is on the corridor from the centre to Trent Bridge. The busiest stops are not the most central (Spearman 0.29).
  - Random failures halve the giant component at 11% of stops removed, against 29% predicted by configuration-model theory (a rewired copy matches the theory at 28.7%). A targeted attack on high-degree stops does it at 3%.
- **Data audit:**
  - Every timing-point flag is 0, so times between timing points are interpolated.
  - Morning-peak trips are scheduled 22% longer than evening ones.
  - There are 260 vehicle blocks.
  - Chains of degree-2 stops are no longer than in rewired copies, so they do not explain the fragility.
- **Layer tests:**
  - Adding the NET tram (from OpenStreetMap) raises the 50% breakdown point from 10.8% to 12.6–14.7%. It is the recommended second layer.
  - DfT traffic counts agree with timetable bus numbers (Spearman 0.75) but not with slow-downs (about 0). Studying traffic needs live bus positions from the Bus Open Data Service (BODS).
  - Census 2011 bus commuting predicts frequency only weakly (0.24 against 0.20 for betweenness).
  - IMD 2025: no daytime gradient, but in deprived areas more of the weekday service survives on Sunday (Spearman 0.27).
- **Meeting follow-up (29 Nov):**
  - Reciprocity is 0.57 (43% of links are one-way).
  - The largest strongly connected component holds 1,494 of 1,496 stops. The other two are departure stands at Parliament Street (P3 and P5).
  - The diameter is 102 stops, 61.6 km by road or 88 minutes (route 1 at Loughborough to route 747).
  - About a quarter of all shortest paths (edge betweenness 0.25–0.27) use the Victoria Centre and Meadows to Trent Bridge links.
  - 98.9% of residents live within a 10-minute walk of a stop (81.1% within 5 minutes). Walking links barely change centrality (Spearman 0.87 between bus-only and bus-plus-walk betweenness).
  - Leiden finds 32 communities. Modularity Q is 0.93 unweighted, against 0.78 for rewired copies, and the communities agree with NCT's colour corridors at NMI 0.65.
  - Eigenvector centrality localises on the city centre (most scores are near zero; IPR 0.11), so it is not used. Its rank correlations change slightly from run to run for the same reason.
- **Step 1 (which services count):**
  - The full network (1,496 stops), NCT only (1,411; drops routes 747 and 833) and the core network (NCT links with at least 10 buses a day, 1,311 stops) all have the same four corridor links at the top of edge betweenness.
  - Trent Bridge stays in the top 3, Q stays at 0.93 (rewired 0.78–0.79), NMI with the colours rises to 0.68 in the core, and coverage stays at 98.4–98.9%.
  - Only the diameter is fragile: 102 stops in the full network, 121 without the two county routes.
  - Above about 40 buses a day the network breaks apart.
  - Suggested main network: the core, with the full network as a sensitivity check. This has not yet been agreed with the supervisor.
  - `network_metrics.py` has the flags `--operators` and `--min-link-buses` to build each version.
- **4 Dec, with the smoothed times** (`outputs/basics/`, `outputs/colour_lines/`; these replace the numbers above where they differ):
  - The diameter in minutes is 97, not 88 (the whole minutes made 26% of links 0 s). In stops (102) and km (61.6) it is unchanged.
  - Betweenness by travel time: the ring road (Western Boulevard 0.254, Valley Road 0.236) now ties with Trent Bridge (0.251). The busiest stops have 0.02–0.04; Spearman with buses a day is 0.33.
  - NCT's colour lines as a partition: Q 0.75 unweighted (the 0.80 of 29 Nov was weighted by buses a day), below k-means with the same 16 parts (0.85) and Louvain forced to 16 (0.91). NMI with the unweighted Louvain communities 0.58 (the 0.65 of 29 Nov was with the weighted Leiden ones).
  - The 2011 bus-commuting zones score Q 0.70, between 5 k-means regions (0.60) and Louvain forced to 5 (0.77).

## 5. Deadlines and open questions

| When | What |
| --- | --- |
| **7–11 Dec 2026 (week 20)** | Oral presentation. The latest supervisor meeting set it at 10 minutes plus 2–3 minutes of questions (the handbook says 10 plus 5), structured as background, progress and next stages |
| 14:30 Fri 5 Mar 2027 | Poster (showcase Wednesday 10 March) |
| 14:30 Wed 14 Apr 2027 | Dissertation: 60% of the module is mathematical content, 10% report quality. Typically 40–50 pages, with 3–6 pages of conclusions |
| 14:30 Tue 20 Apr 2027 | Portfolio |

- **For the talk:** the deck is `Dissertation/presentation/Nottingham buses against random graphs - 7 slides.pptx`, built on 4 Dec in PowerPoint at the student's request. Rebuilt later on 4 Dec: slides 1–7 are the talk, 8–16 backups. The student still has to add their name and the supervisor's on slide 1 and check every reference on slide 16. The outline next to it has likely questions with answers, and the teaching doc's section 11 has more. The 23 Nov deck is out of date; don't reuse it.
- **Open question:** the student mentioned a 60-page dissertation, but the handbook suggests 40–50 pages. A comment asking about this is waiting in the online research guide.
- **Open question:** whether to keep county routes and school-time extensions. They set the diameter and the periphery.
- **Marking:** learning outcome MLO6 needs synthesis across modules, plus ethics, sustainability and EDI. The other modules' material is in `2026-27/`.

## 6. Next steps (suggested, not started)

From section 4 of the follow-up note, with step 1 done:

1. Add waiting time to bus and walking journeys (half the headway, or E[H²]/(2E[H]) at each boarding).
2. Build networks by time of day and for Sunday (Sunday has 42% of weekday trips).
3. Find the Trent minimum cut (max-flow min-cut) to back the corridor finding with a theorem.
4. Check the communities are stable: repeated Leiden runs, a resolution sweep and a stochastic block model.
5. Build a null-model ladder for robustness (hypothesis H1): rewire keeping degrees, then degree pairs, then geography.
6. Add the NET tram as a second layer, with its frequencies.
7. Compare edge betweenness with demand (census commuting flows or live bus data).
8. Register for BODS and record live bus positions. The student has to create that account.
9. Write up the definitions and proofs: diameter, strongly connected components (Tarjan's algorithm), modularity and its null model, Brandes' algorithm for edge betweenness.

New ideas from step 1: treat the buses-a-day cut-off as a percolation control parameter (needs a finer sweep from 20 to 80), and explain eigenvector localisation (Martin, Zhang and Newman 2014, *Physical Review E* 90, 052808; check the reference before citing). The research guide's plan to April (its section 8) sets the longer timetable.

## 7. Online items (private to the original Claude account)

- Research guide (Claude Doc): https://claude.ai/artifact/S1HACj9mywj7YHVv299ddS
- Teaching doc (Claude Doc), "Nottingham bus network: the graphs and the maths behind them": https://claude.ai/artifact/B6qusERsBVQKFS9ifoBcKi
- First-look slide deck (Claude Slides): https://claude.ai/artifact/6igpMMiMjd4dLfVax92mTU. Its slide source is in `Dissertation/presentation/talk_deck_source/`, and `presentation/README.md` maps its image IDs to files.

Other accounts cannot open these links unless the owner shares them. The copies in `Dissertation/docs/` match the 30 Nov versions; the `.md` files are the working copies.

## 8. Not in this repo

- `Dissertation/.venv/`: the Windows Python environment. Rebuild it from the requirements files.
- The student's NTU OneDrive has the same material in `Claude University workspace/` and `Dissertation - Transport networks/` (synced on 30 Nov).

## 9. Lessons that save time

- igraph 1.0: use `community_leiden(objective_function=...)`, and `eigenvector_centrality()` takes no `directed` argument on undirected graphs.
- The public Overpass API was often overloaded. Geofabrik extracts read with `osmium` were reliable (the Nottinghamshire extract is in `data/raw/osm_geofabrik/`).
- ONS's ArcGIS map services need a token. Get the centroid files through data.gov.uk instead, which links to CSV downloads on `alpha-ons-geoportal.hub.arcgis.com`.
- Exporting a Claude Doc to Word drops its in-page links. They were restored by adding bookmarks at the target headings and `w:hyperlink w:anchor` runs in `word/document.xml`; the PDF export keeps them.
- NTU's AI guidance says not to upload NTU documents to AI tools other than Copilot and Adobe's. The student was advised to check with the module leader how that applies; keep this repo private.
