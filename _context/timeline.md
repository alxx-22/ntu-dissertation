# Timeline of the PC session, 23–30 November 2026

Built on 3 December 2026 from the raw transcript `_context/session_transcript_97147852.zip` (session 97147852, 5,282 JSON lines: 31 user messages, 717 tool calls). Times are UK time; the transcript's UTC equals UK time in winter. PC paths such as `D:\Claude\University\Dissertation\…` are given as repo paths (`Dissertation/…`).

The session ran on four days: Mon 23 Nov 18:36–22:39, Tue 24 Nov 12:18–12:56, Sun 29 Nov 22:24–23:59 and Mon 30 Nov 00:00–00:47. The repo was packed later, on 2 Dec, in a separate PC session that this transcript does not cover.

## Mon 23 November: course material, the plan, the first look and a slide deck

**Asked**
- 18:36: download and index all 2026–27 NOW material (lectures first, then seminar questions), automated, with the student logging in themselves.
- 19:11: "Yes, save them": the Linear Systems lecture slides, which live on the lecturer's public GitHub site.
- 19:28: no summaries, but an index that takes a seminar question straight to the right lecture pages.
- 20:22: a complex-networks dissertation on transport (Nottingham first, London second). Wanted a dataset, literature review, maths background, tests to run and conclusion ideas, with a 60-page split (10 literature, 10 maths, 20 analysis, 10 conclusions).
- 20:45: "Yes, set it up" (Python and a first look at the data). 22:12: "Yes, draft slides", answering Claude's offer.

**Built and ran**
- 18:44–18:54: one in-page zip of every NOW file (343 files, 193 MB, no failures), unpacked and indexed, with text for 329 of 342 files. Files: `_tools/collect-now.js`, `_tools/unpack.ps1`, `_tools/build-index.ps1`, `2026-27/README.md`.
- 19:12–19:23: all 20 Linear Systems decks printed to PDF with headless Edge (13–21 pages each). Files: `_tools/save-ls-slides.ps1`, `2026-27/MATH30451 Linear Systems/29 Lecture Slides (GitHub)/`.
- 19:29–19:48: page text with OCR for scans, then question maps for four modules (645 page links, all checked). Files: `_tools/page-text.ps1`, `pdf-pages.ps1`, `outline.ps1`, `contact-sheet.ps1`, `build-qmap.ps1`, `_tools/qmaps/*.md`, then `2026-27/*/_question-map.md`.
- 20:24–20:35: dataset search and the plan: options A–D, research questions RQ1–RQ5, reading list, maths menu, analyses A1–A11 and a timeline. File: `Dissertation/Dissertation plan - transport networks.md`.
- 20:45–21:00: Python 3.12.10 and a venv; NCT's GTFS feed downloaded (3.6 MB); the library and first-look scripts written and run. Files: `Dissertation/code/nottnet.py`, `code/first_look.py`, `Dissertation/README.md`, `outputs/first_look/`, `talk_notes.md` (a 9-slide outline, now `presentation/talk_notes.md`).
- 22:12–22:39: a 10-slide Claude Slides deck, with `code/talk_figures.py` redrawing the figures at slide size. Files: `outputs/talk_figures/`; the deck source was copied to `presentation/talk_deck_source/` on 29 Nov. The day ended at the usage limit.

**Key results** (Wednesday 25 November 2026 timetable)
- 4,966 trips on 95 routes (Saturday 4,059, Sunday 2,106). L-space: 1,496 stops, 1,911 links, mean degree 2.55, and 63% of stops have degree 2.
- Mean path 33.5 stops (Erdős–Rényi G(n, m) 7.5; degree-preserving rewired 9.95); diameter 102; clustering 0.107; σ = 26. P-space: 1.67 changes of bus on average, never more than 4.
- Top betweenness by time: Trent Bridge 0.27, then the Cricket Ground at 0.24. Busy against betweenness: Spearman 0.29. Gini 0.66.
- 50% breakdown points: random 11.2%, degree attack 3.3%, betweenness attack 5.7% (4.8% recalculated), rewired copy 28.7%, theory 29.1%. κ = 2.95, so f_c = 0.49.

**Decisions and why**
- The student's two links (Network Repository's brain networks and SNAP) had no transport data. NCT's GTFS was chosen because it is open, needs no login and is Nottingham.
- Option A (NCT bus plus NET tram) recommended. Option D (job-linked data) used public proxies only, because HPE data is confidential.
- Stop points with the same name within 200 m are merged into one stop, and the result was checked under two other merging rules.
- σ = 26 is reported honestly: the paths are 4.5 times random, so stop to stop it is not a small world; route to route (P-space) it is.
- Downloads were bundled into one zip after the student asked for automation; they chose "One Save click". The BODS account must be the student's own.

**Bugs found and fixed**
- Unpacking failed on folder names ending in a space (fixed in `unpack.ps1`).
- Word hung on a hidden prompt (Claude stopped its own instance).
- Reveal.js decks printed as one page (print CSS, flattened pages, waited for layout).
- PowerShell 5.1 mangled "→" and "–" in the maps (made ASCII-safe and regenerated).
- Two NCT stops (Kevin Road, Humberston Road) sat at (0, 0); they now take the coordinates of the same-named stop.
- Overlapping map labels (now spaced at least 1.2 km apart); numpy index types rejected by igraph (cast to int).

## Tue 24 November: the research guide, data audit and second-layer tests

**Asked**
- 12:18: no slides were wanted ("I didn't think you were generating something for these"). Instead: a document of literature, maths concepts and algorithms, built around the module's scope and marking scheme, plus whether the data is "just bus stops" or a full timetable, and ideas for layering road traffic on top. "Please do not do your classic Claude thing" of doing only the literal ask.
- 12:54: upload it all to the personal OneDrive.

**Built and ran**
- 12:23–12:53: the research guide (Claude Doc), covering the marking scheme, dataset audit, layer tests, hypotheses H1–H10, maths, algorithms, a reading list and a drawn plan to April. Files: `Dissertation/docs/Nottingham transport networks - research guide.*`.
- 12:26: `code/data_audit.py`, writing to `outputs/data_audit/`.
- 12:37–12:46: open data downloads:
  - DfT traffic counts: `data/raw/dft_traffic/`;
  - census 2011 WU03EW commuting by mode: `data/raw/census_od_2011/`;
  - IMD 2025: `data/raw/imd2025/`;
  - ONS MSOA 2011 and LSOA 2021 population-weighted centroids: `data/raw/ons_geography/`;
  - NET tram routes from OpenStreetMap: `data/raw/osm/`.
- 12:47–12:49: `code/layer_tests.py`, writing to `outputs/layer_tests/`.
- 12:56: 59 files (63 MB) copied to the personal OneDrive, `Documents\Dissertation - Nottingham transport networks`. That copy was never refreshed, so it holds the 24 Nov state.

**Key results**
- Every `timepoint` flag in the feed is 0 (364,465 rows), so all times between timing points are interpolated.
- 27% of directed links are turn-up-and-go (6 or more buses an hour). On stretches shared by several routes, the wait is a median 14% longer than evenly spaced buses would give.
- Morning-peak trips are scheduled a median 22% longer than evening ones (84 trip patterns).
- 260 vehicle blocks; at most 222 trips run at once (15:35); 154 blocks switch routes during the day.
- Chains of degree-2 stops average 1.96 stops, against 1.97 in rewired copies, so chains do not explain the fragility.
- Layer tests:
  - DfT bus counts match the timetable (Spearman 0.75 at 72 count points), but traffic volume does not match slow-downs (−0.08).
  - Census bus commuting: 76 MSOAs, 5,700 flows and 31,905 commuters. Commuter load against buses per day gives 0.24 (betweenness gives 0.20), and a gravity model is fitted.
  - IMD: in deprived areas more of the weekday service survives on Sunday (0.27).
  - Tram: 48 stops; the 50% breakdown point rises from 10.8% to 12.6–14.7%.

**Decisions and why**
- The NET tram is the recommended second layer, because it is the only candidate that changes a main result.
- DfT counts serve as a check only; congestion needs live BODS data, starting in January with the student's own account.
- The marking grid gives content 60% and presentation 10%, and a typical report is 40–50 pages. A comment about the student's 60 pages was left in the online guide.

**Bugs and problems**
- The Overpass API was at capacity, so the tram came from a mirror. The River Trent query failed and was not retried.
- ONS ArcGIS needs a token, so the centroids came through data.gov.uk.
- The Claude Docs export refused three request formats; the direct export worked.

**References**
- The plan marks 6 references as checked online on 23 Nov (✔) and says the rest were "written from memory".
- The guide's reading list has 106 entries; it links the 9 that were checked online and calls the rest "standard references".
- So the recap's claim of "about 110 checked references" overstated it.

## Sun 29 November: the supervisor's requests, step 1 and the teaching doc

**Asked**
- 22:24: the meeting notes, covering:
  - edge betweenness;
  - stops within 10 minutes' walk, measured over road data;
  - edge weights, undirected and directed edges, standard and widest diameter;
  - strongly connected components, modularity and centralities;
  - the talk: 10 minutes plus 2–3 minutes of questions, structured as background, progress and next stages.

  Also wanted: next steps suggested (not run), the graphs to focus on in the talk, and everything uploaded to OneDrive with enough context to hand over.
- 23:05: "Start step 1". 23:30: one teaching doc to learn from "for tomorrow", with every graph, its maths, what it shows and why, and every dataset with example rows.

**Built and ran**
- 22:29: OpenStreetMap Nottinghamshire extract from Geofabrik (38.9 MB) and osmium. Folder: `data/raw/osm_geofabrik/`.
- 22:31–22:37: `code/network_metrics.py` and `code/network_figures.py`, writing to `outputs/network_metrics/` (four figures).
- 22:39: `Dissertation/Meeting follow-up - graph computations (2026-11-29).md`; `presentation/README.md`; deck source and slide previews in `presentation/`.
- 22:40–22:42: a `_handover` pack (memory notes and the transcript zip) and the first `HANDOVER.md`. Copied to the NTU OneDrive: 960 files (238 MB) in `Claude University workspace/` and `Dissertation - Transport networks/`.
- 23:06–23:16: `network_metrics.py` refactored, with the flags `--operators` and `--min-link-buses`, and checked to give unchanged results. New `code/service_sensitivity.py` writes to `outputs/service_sensitivity/`; the follow-up note got its section 7.
- 23:31–23:59: the teaching doc (Claude Doc): outline, example rows from every dataset, sections 1–10 and the start of the code appendix.

**Key results** (all in the follow-up note)
- Directed graph: reciprocity 0.57; 1,494 of 1,496 stops in one strongly connected component, the other two being Parliament St P3 and P5 (departure stands).
- Diameter: 102 stops, 61.6 km or 88 minutes.
- Edge betweenness: Pryzm to Victoria Centre W1 0.27; the Meadows to Trent Bridge links about 0.25; Gini 0.70.
- Communities: Leiden gives 32, Q 0.93 (rewired 0.78), NMI with NCT's colours 0.65. Eigenvector centrality localises (IPR 0.11).
- Walking and coverage: 98.9% of residents within 10 minutes of a stop and 81.1% within 5 (after the 23:33 fix); 10,088 walking pairs.
- Step 1: the corridor, Q, NMI (0.68 in the core) and coverage all survive. The diameter grows from 102 to 121 stops without the county routes, and the network breaks up above about 40 buses a day.

**Decisions and why**
- Road distance became the main weight, because the meeting notes asked for it ("weights so distance between bus stops") and because the timetable's times are interpolated (every timepoint flag is 0). Time and hops were kept as checks. The new notes after this meeting switch bus links to scheduled times.
- Walking speed is 80 m a minute, so 10 minutes is 800 m. Walking is measured along OpenStreetMap paths, excluding motorways and private paths.
- Eigenvector centrality was dropped because it localises.
- Proposed main network: the core (NCT links with at least 10 buses a day), with the full network as a check. This is not yet agreed with the supervisor.
- Next steps 2–10 were only suggested, as the student asked.

**Bugs found and fixed**
- igraph 1.0 argument names: `objective_function` for Leiden, and `eigenvector_centrality()` takes no `directed` argument.
- The eigenvector warning was traced to localisation rather than an error.
- The diameter's end stops were checked in the timetable: route 1 to Loughborough (3 trips a day) and county route 747.
- **23:33, the walking-snap bug:** stops and neighbourhood centres had snapped onto path fragments cut off from the main walking network. Fixed by snapping only to the main connected piece: coverage went from 97.9% to 98.9% and walking pairs from 10,016 to 10,088.

## Mon 30 November (00:00–00:47): teaching doc finished, a bus-count fix, then a reorder

**Asked**
- 00:35: reorder the teaching doc so it reads straight through, with each graph followed by its explanation and then its maths.

**Built and ran**
- 00:00–00:13: code appendix A1–A9, with excerpts cut from the scripts. All 14 figures were uploaded and placed in the doc.
- 00:13–00:15: Word and PDF exports, with the 41 in-page links restored in Word. Files: `Dissertation/docs/Teaching doc - the graphs and the maths behind them.*`.
- 00:16–00:18: corrected numbers put into the follow-up note, `HANDOVER.md`, the memory notes and `talk_notes.md`. The transcript was scanned for credentials (none found) and zipped, and the NTU OneDrive was re-synced.
- 00:36–00:47: the doc was reordered (graph, what it shows, why, maths, code link), re-exported to Word and PDF, and synced again. The transcript ends at 00:47.

**Bugs found and fixed**
- **00:03, doubled per-stop bus counts:** the first look's "buses a day" at a stop added the buses on all its links, so every bus passing through counted twice. Halved in `first_look.py` and `talk_figures.py`: the busiest stops have 1,140 buses a day, not 2,280.
- Re-running the first look (218 s) left every number unchanged except the eigenvector rank correlations, which moved by up to 0.16 because the vector localises. Figure 8 was redrawn.

## After the transcript

- **2 Dec (separate PC session):** the repo was packed. It added `CLAUDE.md`, `HANDOVER.md`, `Dissertation/requirements-linux.txt`, Markdown copies of the two docs in `Dissertation/docs/`, and `_context/`. The Markdown conversion lost the line breaks in the teaching doc's code blocks.
- **3 Dec:** the transcript zip was added, and the first cloud session checked that the Linux environment reproduces `data_audit.py` and `network_metrics.py`.

## Checked against HANDOVER.md section 3 (3 December)

The handover's table is right in substance. It misses or gets wrong the following:

1. **Wrong date:** the walking-snap fix was at 23:33 on **29 Nov**, not 30 Nov (the follow-up note's "Corrected on 30 November" repeats this). Only the doubled bus-count fix (00:03) and the end of the teaching doc fall on 30 Nov.
2. **Wrong date:** the teaching doc was started and mostly written on **29 Nov** (23:31–23:59). The appendix, figures, exports and reorder were done in the first 47 minutes of 30 Nov.
3. **Missing:** `code/talk_figures.py` was written on **23 Nov** for the deck (the slide-size figures in `outputs/talk_figures/`). The handover names it only in the 30 Nov row.
4. **Missing:** the 24 Nov open-data downloads (DfT counts, census 2011 commuting flows, IMD 2025, ONS centroids, OSM tram routes) are not listed as a step; they sit behind the layer tests.
5. **Missing:** a **personal** OneDrive copy (`Documents\Dissertation - Nottingham transport networks`, 59 files) was made on 24 Nov and never updated. It holds the old state, including the doubled bus counts and 97.9% coverage. Section 8 mentions only the NTU OneDrive.
6. **Missing:** the 29 Nov handover pack and the first `HANDOVER.md` (22:41), and the credential scans of the transcript before it was copied (29 Nov 22:28 and 30 Nov 00:18; nothing found).
7. **Nuance:** on 23 Nov the student said "Yes, draft slides" to Claude's offer. The next day they said they hadn't meant slides to be generated for the talk. "The student later said they hadn't wanted slides made" is fair, but the deck was made with their go-ahead.
8. **Overstated elsewhere:** the 24 Nov recap's "about 110 checked references". Only 6 (plan) and 9 (guide) were checked online. The research guide says so itself, so the handover does not repeat the claim, but references still need checking.
