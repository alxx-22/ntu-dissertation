# Dissertation workspace: complex transport networks (Nottingham)

| Folder / file | What it is |
|---|---|
| `Dissertation plan - transport networks.md` | The plan: datasets, research questions, lit review, maths menu, analyses, timeline, references |
| `code/nottnet.py` | Reusable functions: read GTFS, merge stops, build L-/P-/C-space networks, statistics, null models, percolation theory, robustness simulations |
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
| `Supervisor meeting notes - presentation.md` | The latest meeting's notes word for word, the task list with status, and the results of 3 December |
| `Meeting follow-up - graph computations (2026-11-29).md` | Results of the follow-up, what to focus on in the presentation, suggested next steps, and the step-1 result (section 7) |
| `docs/` | The research guide exported to Word and PDF (online version: see `LINKS.md` or `HANDOVER.md`) |
| `presentation/` | Talk notes, the slide deck's source files (Claude Slides format) and PNG previews of the 10 slides |
| `data/raw/osm_geofabrik/` | OpenStreetMap extract for Nottinghamshire (Geofabrik, 29 Nov 2026; ODbL) used for walking distances |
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
.venv\Scripts\python.exe -I code\presentation_figures.py --gtfs data\raw\nct_gtfs_2026-11-23\gtfs --metrics outputs\network_metrics --out outputs\presentation_figures
```

The last three read the graphs that `network_metrics.py` saved, so run them after it. They take about 75 s, 15 s and 15 s.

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
