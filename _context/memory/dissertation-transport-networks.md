---
name: dissertation-transport-networks
description: "User's final-year maths dissertation (MATH30324) on complex networks; plan points at Nottingham bus+tram transport networks; key dates and data sources"
metadata:
  node_type: memory
  type: project
  originSessionId: 97147852-5fb2-40bb-b554-2e4ba029e5c1
  modified: 2026-11-29T23:15:57.578Z
---

The user's final-year project (MATH30324 Project & Professional Skills, NTU) is on **complex networks**. On 2026-11-23 they asked to apply it to traffic and public transport, preferably Nottingham (otherwise London).
The plan is saved at `D:\Claude\University\Dissertation\Dissertation plan - transport networks.md` (datasets, research questions, lit review, maths menu, analysis menu, timeline, references).

- Recommended: Option A, the Nottingham City Transport bus network (open GTFS: data.discoverpassenger.com/operator/nctx/dataset/current/download/gtfs, about 3.6 MB) plus a hand-built NET tram layer.
  Alternatives: B, Nottingham roads with DfT counts (LA E06000018, 199 count points); C, London rail with TfL NUMBAT 2016–2025 and the Elizabeth line before/after; D, a job-linked customer–product "attach" network.
- The user's link networkrepository.com/bn.php is the brain-networks collection. That suggests their project is JC4 "Complex brain networks" with Dr Jonathan Crofts, the module leader, who also teaches Linear Systems and wrote papers on communicability. This is inferred, not confirmed.
- Key dates: oral presentation 7–11 Dec 2026 (10 min + 5 min questions); poster 14:30 Fri 5 Mar 2027; dissertation 14:30 Wed 14 Apr 2027 (60% maths content + 10% report quality, typically 40–50 pages, conclusions 3–6 pages); portfolio 20 Apr 2027.
- Python wasn't installed on the user's laptop as of 2026-11-23. BODS bulk download needs a free account, which the user has to create themselves.
- Set up on 2026-11-23: Python 3.12.10 (per-user, winget) plus a venv at `D:\Claude\University\Dissertation\.venv`.
  Code: `code\nottnet.py` (library) and `code\first_look.py`. Run with `.venv\Scripts\python.exe -I code\first_look.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --out outputs\first_look` (about 2 min).
  Outputs and talk outline are in `outputs\first_look\` (`summary.md`, `talk_notes.md`, `fig1`–`fig6`).
- First results (Wed 25 Nov 2026 timetable):
  - L-space has 1,496 stops and 1,911 links; mean degree 2.55, 63% of stops have degree 2. Mean path is 33.5 stops vs 7.5 in an ER graph, so it is not a small world. P-space averages 1.67 changes (max 4).
  - Top betweenness sits on the centre/station-to-Trent Bridge corridor, robust across merging rules. The busiest stops have low betweenness (Spearman 0.29).
  - Random failure halves the giant component at f = 0.11, vs configuration-model theory 0.29 (rewired null 0.287 matches the theory). Degree attack 0.03.
  - Feed quirk: two stops had (0,0) coordinates, now imputed from the same-named stop opposite.
- 2026-11-24: the user said they didn't need slides; what they wanted was a research guide. It's a Claude Doc, "Nottingham transport networks: dissertation research guide", at https://claude.ai/artifact/S1HACj9mywj7YHVv299ddS. It covers the module scope and marking grid, dataset suitability, data layers and tests, hypotheses H1–H10, maths topics, algorithms, the reading list and a plan to April.
- Marking: dissertation content is 60% of the module, presentation 10%. A typical report is 40–50 pages with conclusions of 3–6 pages; the user's 60-page split is unconfirmed (a comment asks them). MLO6 requires synthesis across modules plus ethics/sustainability/EDI. SST rules: an AI usage form with each submission, and verify every reference.
- Layer tests (`code/layer_tests.py`): the NET tram (OSM) raises f50 from 0.108 to 0.126–0.147, so it is the recommended second layer. DfT bus counts match the timetable (ρ = 0.75) but traffic doesn't track slow-downs (ρ ≈ 0), so traffic needs BODS live positions. For Census 2011 bus commuting, load vs frequency gives ρ 0.24 vs 0.20 for betweenness. IMD 2025: no daytime gradient, but the Sunday share rises with deprivation (ρ = 0.27).
- Data audit (`code/data_audit.py`): the timepoint flags are all 0 (times interpolated), the AM peak is 22% slower than evening, there are 260 blocks, and degree-2 chains are no longer than in rewired copies (so chains don't explain the fragility).
- Talk deck (2026-11-23): 10-slide Slides artifact https://claude.ai/artifact/6igpMMiMjd4dLfVax92mTU, with speaker notes. Its figures come from `code\talk_figures.py` → `outputs\talk_figures\` and are uploaded as artifact assets. The cover still has [Your name] and [Supervisor’s name] placeholders.

- 2026-11-29 supervisor meeting: the notes asked for edge betweenness, 10-minute walking links measured over roads, weighted edges, directed and undirected graphs, diameter, strongly connected components, modularity and centralities. The talk is now 10 min plus 2–3 min of questions, structured as background, progress and next stages.
  Done in `code\network_metrics.py` and `network_figures.py`; outputs are in `outputs\network_metrics\`, with the write-up in `Meeting follow-up - graph computations (2026-11-29).md`.
- Results: reciprocity 0.57. The largest strongly connected component holds 1,494 of 1,496 stops; the other two are departure stands at Parliament St P3/P5. Diameter is 102 hops, 61.6 km and 88 min (route 1 Loughborough to route 747). The top edge betweenness (about 0.25–0.27) is on the Victoria Centre and Meadows–Trent Bridge links.
  Walking: 10,088 links; 98.9% of residents are within 10 minutes of a stop; Spearman ρ between bus-only and bus+walk betweenness is 0.87, so the centre is still not central. Leiden finds 32 communities with Q 0.90 (unweighted 0.93 vs 0.78 for the null); NMI with NCT's colours is 0.65.
- 2026-11-29 upload: everything is in the NTU OneDrive. `Claude University workspace\` holds all content plus `HANDOVER.md` and `_handover\` (memory files and the zipped transcript); `Dissertation - Transport networks\` is a separate folder, updated in place. The 24 Nov personal-OneDrive copy is superseded.

- 2026-11-29 next step 1 (user said "Start step 1"): `code\service_sensitivity.py` compared the full network (1,496 stops), NCT only (1,411; drops routes 747 and 833) and the core network (NCT links with at least 10 buses a day, 1,311 stops).
  - The same top-4 corridor links appear in all three, Trent Bridge stays in the top 3, Q stays at 0.93 (null 0.78–0.79), NMI with colours rises to 0.68 in the core, and coverage is 98.4–98.9%.
  - The diameter is fragile: 102 stops in the full network, 121 without the county routes.
  - In the cut-off sweep the network breaks apart at 40 or more buses a day.
  - Suggested main network: the core (not yet agreed with the supervisor). Eigenvector centrality localises (IPR 0.11), so don't use it.
  - `network_metrics.py` now has prepare()/analyse() and the flags `--operators`, `--min-link-buses`.

- 2026-11-30 teaching doc (the user asked for one doc to learn the graphs and maths from before the talk): Claude Doc https://claude.ai/artifact/B6qusERsBVQKFS9ifoBcKi, "Nottingham bus network: the graphs and the maths behind them". It has 14 figures explained in teaching style, every dataset with source and example rows, a quick reference with likely questions, and a code appendix (A1–A9, exact excerpts) linked both ways from sections and figures. The user asked for the appendix mid-task. Word and PDF copies are in `Dissertation\docs\`; the Word links were restored by post-processing.
  - Fixes the same night: the walking-snap bug (coverage 98.9%/81.1%, 10,088 walking pairs) and the first look's per-stop buses double count. The busiest stops are 1,140 a day, not 2,280; `talk_figures.py` and `first_look.py` were fixed and Figure 8 redrawn.
  - First-look eigenvector Spearman values are run-to-run noise, because 80% of the scores are about 0.

**Why:** they need a dataset and first results for the December talk, then a full 50-page report. **How to apply:** build on the plan file rather than restarting. Keep maths-heavy (most of the marks) and Nottingham-focused. Related: [[ntu-course-material]], [[user-profile]]
