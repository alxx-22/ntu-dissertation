# 2011 Census workplace zones around the bus network

Downloaded on 04 December 2026 by `code/get_census_workplaces.py`, for the box -1.3129 to -0.7432 E,
52.7362 to 53.1148 N (the stops' extent plus 0.03 degrees). Used by `code/workplace_regions.py`.

| File | What | Source |
| --- | --- | --- |
| `wz2011_centroids.csv` | 909 workplace zones (WZs): code and population-weighted centroid | ONS Open Geography portal, `Workplace_Zones_Dec_2011_PWC_in_England_and_Wales_2022` |
| `wz2011_classification.csv` | Each WZ's group in the ONS Classification of Workplace Zones (COWZ), its MSOA and local authority | ONS Open Geography portal, `WZ11_MSOA11_LAD17_GB_LU_Classification` |
| `wz2011_boundaries.geojson` | WZ outlines, generalised and clipped to the coastline, in degrees | ONS Open Geography portal, `Workplace_Zones_Dec_2011_GCB_in_England_and_Wales_2022` |
| `msoa2011_names_hocl.csv` | Readable names of the MSOAs (for example "Lenton & Dunkirk"), used only as labels | House of Commons Library, MSOA Names 1.21 (Open Parliament Licence) |
| `wp703ew_wz2011.csv` | 2011 Census table WP703EW, method of travel to work (workplace population): everyone who works in the WZ, by how they travel there. `all_workers` includes `work_mainly_at_home` | Nomis, dataset NM_1318_1 |

Licence: Open Government Licence v3.0. Credit on any slide or figure: "Source: Office for National Statistics,
2011 Census. Contains OS data © Crown copyright and database right."

The workplace zones were designed for the 2011 Census, so they and the classification describe 2011. Census 2021 took
place during a lockdown, which is why the ONS advises care with its travel-to-work results.
