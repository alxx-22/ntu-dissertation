# Dissertation workspace: complex transport networks (Nottingham)

| Folder / file | What it is |
|---|---|
| `Dissertation plan - transport networks.md` | The plan: datasets, research questions, lit review, maths menu, analyses, timeline, references |
| `code/nottnet.py` | Reusable functions: read GTFS, merge stops, build L-/P-/C-space networks, statistics, null models, percolation theory, robustness simulations |
| `code/merge_radius.py` | Why same-name stop points are merged within 35 m: the distance from each point to the nearest point with the same name (its median, 36.7 m, sets the radius), and the bus graph built at other radii from no merging to 200 m (writes to `outputs/merge_radius/`, with `summary.md`) |
| `code/first_look.py` | First-look analysis for the December presentation (writes to `outputs/first_look/`) |
| `data/raw/nct_gtfs_2026-11-23/` | Nottingham City Transport GTFS timetable as downloaded on 23 Nov 2026 (`nct_gtfs.zip`, unpacked in `gtfs/`) |
| `outputs/first_look/` | Figures (PNG, 16:9 for slides), `summary.md`, CSV tables, `results.json` |
| `code/talk_figures.py` | Redraws the first-look results at slide size for the talk deck (writes to `outputs/talk_figures/`). Run after first_look.py: `.venv\Scripts\python.exe -I code\talk_figures.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --first-look outputs\first_look --out outputs\talk_figures` |
| `code/data_audit.py` | What the timetable holds beyond stops: frequency, waiting times, peak slow-downs, vehicle blocks, chains of two-neighbour stops (writes to `outputs/data_audit/`) |
| `code/layer_tests.py` | Tests four candidate second datasets against the bus network: DfT traffic counts, Census 2011 bus commuting, IMD 2025 deprivation, NET tram (writes to `outputs/layer_tests/`) |
| `data/raw/dft_traffic/`, `census_od_2011/`, `imd2025/`, `ons_geography/`, `osm/` | Open data downloaded 24 Nov 2026 for the layer tests (Open Government Licence; OpenStreetMap data under ODbL) |
| `code/network_metrics.py`, `code/network_figures.py` | Supervisor-meeting follow-up (29 Nov 2026): directed and undirected graphs weighted by road distance, 10-minute walking links over OpenStreetMap paths, edge betweenness, diameters, strongly connected components, modularity, centralities (writes to `outputs/network_metrics/`) |
| `code/service_sensitivity.py` | Next step 1: compares the full, NCT-only and core networks (NCT links with at least 10 buses a day) and sweeps the cut-off (writes to `outputs/service_sensitivity/`) |
| `code/network_build.py` | Shared loader for the December analyses: reads the graphs `network_metrics.py` saved and smooths the timetable's whole-minute times along the road (26% of links showed 0 s) |
| `code/null_models.py` | Latest supervisor meeting (Dec 2026): the real network against 10 Erdős–Rényi G(n, m), 10 edge-swap and 10 stub-matching configuration graphs on one battery of tests, plus theory checks (writes to `outputs/null_models/`, with `summary.md`) |
| `code/null_models_pspace.py` | The same comparison in P-space (stops joined when a route serves both), for the "one space two space" note: ER, edge-swap and route-shuffle random graphs, stub matching's loops in both spaces, and the small-world test (writes to `outputs/null_models_pspace/`, with `summary.md`; needs `null_models.py` and `communities.py` run first) |
| `code/communities.py` | Latest supervisor meeting: Louvain against Leiden, with and without walking links, directed communities, regions (districts, MSOAs, k-means) and 2011 census commuting communities (writes to `outputs/communities/`, with `summary.md`) |
| `code/quotient_graph.py` | The quotient graph of the communities (each community one vertex, links between communities as edge weights, a self-loop for internal links, Q_c on each vertex), with the check that Q is unchanged and the merge gains; bus only and with walking (writes to `outputs/quotient_graph/`, with `summary.md`) |
| `code/osm_extract.py` | Places and candidate commuter destinations (campuses, hospitals, shopping, office and business areas, the Lace Market) from the OpenStreetMap extract (writes to `outputs/osm_extract/`) |
| `code/target_regions.py` | Regions around commuter destinations: the chosen destinations, a check against 2011 census workplaces, travel-time catchments, and their modularity and match with the communities (writes to `outputs/target_regions/`, with `summary.md`; `commuter_targets.csv` is the list to check) |
| `code/presentation_figures.py` | Two explanatory figures for the talk: the city centre as a weighted graph, and the three random-graph models (writes to `outputs/presentation_figures/`) |
| `code/get_census_workplaces.py` | Downloads the official workplace data around the network: ONS 2011 Census workplace zones (centroids, outlines, the Classification of Workplace Zones), table WP703EW (travel to work by workplace) and MSOA names (writes to `data/raw/census_workplace_2011/`, with a README). Already run on 4 Dec 2026; rerun only for a fresh copy |
| `code/workplace_regions.py` | Regions around the official commuter destinations: every workplace zone with at least 750 commuters, travel-time catchments, their modularity and match with the communities, k-means and Louvain with the same number of parts, and a check of thresholds from 500 to 1,500 (writes to `outputs/workplace_regions/`, with `summary.md`). Replaces the OpenStreetMap picks of `target_regions.py`, which stay as a check |
| `code/basics_figures.py` | The first-run basics redone with the smoothed link times for the talk: degrees against the Poisson degrees of G(n, m), one-way links, the diameter in stops, minutes and km, and stop betweenness by travel time, with a new betweenness map and a busy-against-central scatter (writes to `outputs/basics/`, with `summary.md`; about 10 s) |
| `code/colour_lines.py` | NCT's colour lines as a partition (each stop takes the colour of its busiest route), scored on the bus graph against the communities, k-means, the workplace catchments, the 2011 bus-commuting zones, districts and MSOAs: modularity, Q weighted by buses a day, NMI and ARI, each line across the communities, and two figures (writes to `outputs/colour_lines/`, with `summary.md`; needs `communities.py` and `workplace_regions.py` run first; about 10 s) |
| `presentation/deck/` | Builds the PowerPoint for 7 Dec 2026: `make_assets.py` crops the figures, `make_equations.js` typesets the LaTeX formulas in `equations.js`, and `build_deck.js` writes `presentation/Nottingham buses against random graphs - 9 slides.pptx` (see `presentation/deck/README.md`) |
| `presentation/revision/` | Revision for the 7 Dec talk (5–6 Dec 2026): an eight-episode podcast (`podcast/`, MP3), a video answering the student's 24 flight notes (`video/Flight notes explained.mp4`, with chapters and subtitles), the same answers in writing (`Flight notes - answers.md`) and a phone-sized revision pack (`Revision pack.pdf`, with the Markdown it is printed from). `make_podcast.py` renders the episode scripts in `scripts/` with an offline voice model, `make_video.py` renders the video from `video/Flight notes explained - script.md`, and `make_pdf.py` prints the pack (see `presentation/revision/README.md`) |
| `Supervisor meeting notes - presentation.md` | The latest meeting's notes word for word, the task list with status, and the results of 3 and 4 December |
| `Meeting follow-up - graph computations (2026-11-29).md` | Results of the follow-up, what to focus on in the presentation, suggested next steps, and the step-1 result (section 7) |
| `docs/` | The research guide exported to Word and PDF (online version: see `LINKS.md` or `HANDOVER.md`) |
| `presentation/` | The 9-slide PowerPoint for 7 December (9 talk slides, two what's-next slides and the references), its outline, build scripts and slide previews, and the revision podcast, video and pack (`revision/`); also the earlier 10-slide deck of 23 November (Claude Slides source and PNG previews) |
| `data/raw/osm_geofabrik/` | OpenStreetMap extract for Nottinghamshire (Geofabrik, 29 Nov 2026; ODbL) used for walking distances |
| `data/raw/census_workplace_2011/` | ONS 2011 Census workplace zones and travel to work (WP703EW) around the network, for the commuter destinations (OGL v3.0) |
| `requirements.txt` | Exact Python package versions, to rebuild `.venv` |
| `.venv/` | Private Python 3.12 environment with the analysis packages (not synced to OneDrive) |

## Rebuild the Python environment on another computer

```
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Rerun everything, in order

```
.venv\Scripts\python.exe -I code\first_look.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --out outputs\first_look
.venv\Scripts\python.exe -I code\merge_radius.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --out outputs\merge_radius
.venv\Scripts\python.exe -I code\talk_figures.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --first-look outputs\first_look --out outputs\talk_figures
.venv\Scripts\python.exe -I code\data_audit.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --out outputs\data_audit
.venv\Scripts\python.exe -I code\layer_tests.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --raw data\raw --out outputs\layer_tests
.venv\Scripts\python.exe -I code\network_metrics.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --osm data\raw\osm_geofabrik\nottinghamshire-latest.osm.pbf --raw data\raw --out outputs\network_metrics
.venv\Scripts\python.exe -I code\network_figures.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics
.venv\Scripts\python.exe -I code\service_sensitivity.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --osm data\raw\osm_geofabrik\nottinghamshire-latest.osm.pbf --raw data\raw --out outputs\service_sensitivity
.venv\Scripts\python.exe -I code\null_models.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --out outputs\null_models
.venv\Scripts\python.exe -I code\communities.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --raw data\raw --out outputs\communities
.venv\Scripts\python.exe -I code\null_models_pspace.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --lspace outputs\null_models --partitions outputs\communities\stop_partitions.csv --out outputs\null_models_pspace
.venv\Scripts\python.exe -I code\osm_extract.py --osm data\raw\osm_geofabrik\nottinghamshire-latest.osm.pbf --metrics outputs\network_metrics --out outputs\osm_extract
.venv\Scripts\python.exe -I code\quotient_graph.py --metrics outputs\network_metrics --partitions outputs\communities\stop_partitions.csv --places outputs\osm_extract\osm_places.csv --out outputs\quotient_graph
.venv\Scripts\python.exe -I code\target_regions.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --osm-extract outputs\osm_extract --partitions outputs\communities\stop_partitions.csv --raw data\raw --out outputs\target_regions
.venv\Scripts\python.exe -I code\workplace_regions.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --census data\raw\census_workplace_2011 --partitions outputs\communities\stop_partitions.csv --osm-extract outputs\osm_extract --osm-regions outputs\target_regions --out outputs\workplace_regions
.venv\Scripts\python.exe -I code\colour_lines.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --partitions outputs\communities\stop_partitions.csv --workplace outputs\workplace_regions\stop_regions.csv --quotient outputs\quotient_graph\quotient_nodes.csv --nulls outputs\null_models\results.json --out outputs\colour_lines
.venv\Scripts\python.exe -I code\basics_figures.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --first-look outputs\first_look --out outputs\basics
.venv\Scripts\python.exe -I code\presentation_figures.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --out outputs\presentation_figures
.venv\Scripts\python.exe -I presentation\deck\make_assets.py
```

Everything from `null_models.py` on reads the graphs that `network_metrics.py` saved, so run it after that. `null_models.py` takes about 75 s; `workplace_regions.py`, `colour_lines.py` and `basics_figures.py` about 10 s each. Then build the PowerPoint with `presentation/deck/build_deck.js`, which needs Node.js and pptxgenjs (see `presentation/deck/README.md`).

The census workplace data are already in `data/raw/census_workplace_2011/`. For a fresh copy (needs the network to allow www.nomisweb.co.uk and services1.arcgis.com):

```
.venv\Scripts\python.exe -I code\get_census_workplaces.py --metrics outputs\network_metrics --out data\raw\census_workplace_2011
```

To measure one version of the network on its own, `network_metrics.py` also takes `--operators NCT` (keep only those operators) and `--min-link-buses 10` (drop links with fewer buses a day, both directions together).

## Rerun the first look

Open PowerShell in this folder and run:

```
.venv\Scripts\python.exe -I code\first_look.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --out outputs\first_look
```

Options: `--date 20261129` (a Sunday, for a different service day), `--merge-radius 0` (no stop merging, for sensitivity checks), `--random-runs 500` (more random-failure simulations for the final dissertation).

## Explore interactively (Jupyter)

```
.venv\Scripts\jupyter-lab.exe
```

In a notebook, start with `import sys; sys.path.insert(0, 'code'); import nottnet as nn`.

## Get a newer timetable

NCT's live feed: https://data.discoverpassenger.com/operator/nctx/dataset/current/download/gtfs. Save each download in a new dated folder under `data/raw/` so results stay reproducible.

## Data licences and attribution
- NCT GTFS: open data published by Nottingham City Transport. Check their open-data terms before publishing anything beyond the dissertation.
- If you add BODS or DfT data: Open Government Licence v3.0. OpenStreetMap: ODbL ("© OpenStreetMap contributors").
- ONS 2011 Census workplace zones, WP703EW and the Classification of Workplace Zones: Open Government Licence v3.0. Credit: "Source: Office for National Statistics, 2011 Census. Contains OS data © Crown copyright and database right." MSOA names: House of Commons Library, Open Parliament Licence.
