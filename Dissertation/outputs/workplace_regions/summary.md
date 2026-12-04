# Regions around the official commuter destinations

Written by `code/workplace_regions.py`. Every destination comes from official data: the ONS 2011 Census workplace zones (WZs), the number of people working in each and how they travel there (table WP703EW), and the ONS Classification of Workplace Zones (COWZ), which says what kind of place each WZ is. Names are only labels (OpenStreetMap sites inside the zone, otherwise the House of Commons Library's MSOA name). This replaces the OpenStreetMap picks in `outputs/target_regions/`, which are kept as a check.

## 1. The destinations

**Rule:** a destination is a WZ with at least **750 commuters** (workers minus those working mainly at home) and a stop within 500 m of its outline. WZs normally hold a few hundred workers, so one this big is a single large site or a dense block of jobs. Touching destination WZs are merged. Result: **55 WZs in 36 destinations**, taking 28% of the commuters and 32% of the bus commuters who work within 500 m of a stop (282,203 and 41,639). 17% of the people working at the destinations come by bus, against 14% elsewhere.

| # | Destination | Main ONS class | Workplace zones | Commuters (2011) | By bus | Stops within 500 m | Stops in its catchment | Median minutes to it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | QMC & University Park | G2 Healthcare and public administration | 4 | 13,717 | 2,816 (21%) | 68 | 135 | 3.0 |
| 1 | ng2 Business Park & Castle Marina | B5 Science and business parks | 6 | 9,693 | 1,574 (16%) | 58 | 25 | 1.1 |
| 2 | College City Hub & Capital One | B2 Administrative centres | 5 | 8,303 | 1,917 (23%) | 45 | 64 | 4.7 |
| 3 | City Hospital | G2 Healthcare and public administration | 2 | 7,640 | 1,094 (14%) | 38 | 61 | 2.9 |
| 4 | Victoria Centre & York Place | A5 Shop until you drop | 3 | 3,165 | 1,674 (53%) | 75 | 70 | 1.5 |
| 5 | County Hall | G2 Healthcare and public administration | 1 | 2,142 | 205 (10%) | 19 | 37 | 4.0 |
| 6 | City Gate West & City Gate East | B4 Regional business centres | 2 | 2,094 | 612 (29%) | 58 | 22 | 1.4 |
| 7 | NTU City Campus | G3 Large scale education | 1 | 2,042 | 648 (32%) | 65 | 7 | 0.9 |
| 8 | Netherfield & Colwick | E2 Industrial units | 1 | 1,825 | 233 (13%) | 16 | 61 | 6.7 |
| 9 | Loughborough Storer & Queen's Park | G3 Large scale education | 2 | 1,820 | 77 (4%) | 2 | 0 | – |
| 10 | NTU Clifton Campus & Power Park Nottingham | G3 Large scale education | 2 | 1,800 | 190 (11%) | 46 | 72 | 2.7 |
| 11 | Ruddington Fields Business Park | B5 Science and business parks | 1 | 1,764 | 184 (10%) | 15 | 35 | 3.7 |
| 12 | Loughborough - Shelthorpe & Woodthorpe | G2 Healthcare and public administration | 2 | 1,636 | 87 (5%) | 4 | 2 | 0.4 |
| 13 | Nottingham Business Park | G1 Public administration and security | 1 | 1,537 | 61 (4%) | 18 | 10 | 0.9 |
| 14 | Loughborough Lemyngton & Hastings (business parks) | E3 Business parks | 1 | 1,195 | 14 (1%) | 1 | 0 | – |
| 15 | Chilwell West | G1 Public administration and security | 1 | 1,176 | 34 (3%) | 9 | 23 | 4.1 |
| 16 | Victoria Business Park | E1 Mining and quarrying facilities | 1 | 1,139 | 87 (8%) | 6 | 67 | 18.2 |
| 17 | Compton Acres & Lutterell | B5 Science and business parks | 1 | 1,096 | 123 (11%) | 19 | 33 | 2.7 |
| 18 | Beeston Rylands (science and business parks) | B5 Science and business parks | 1 | 1,086 | 70 (6%) | 15 | 22 | 3.8 |
| 19 | Beeston Town | E2 Industrial units | 1 | 1,076 | 125 (12%) | 13 | 4 | 0.3 |
| 20 | Beeston Rylands (industrial units) | E2 Industrial units | 1 | 1,064 | 85 (8%) | 22 | 12 | 0.1 |
| 21 | Bulwell West | E1 Mining and quarrying facilities | 1 | 1,059 | 93 (9%) | 15 | 26 | 3.7 |
| 22 | Bilborough North | G2 Healthcare and public administration | 1 | 966 | 57 (6%) | 32 | 40 | 1.5 |
| 23 | Phoenix Business Park | E3 Business parks | 1 | 963 | 88 (9%) | 22 | 58 | 3.5 |
| 24 | Bilborough South | E3 Business parks | 1 | 930 | 105 (11%) | 16 | 36 | 3.7 |
| 25 | Forest Fields | G2 Healthcare and public administration | 1 | 924 | 131 (14%) | 12 | 18 | 2.1 |
| 26 | Kegworth & Belton | E3 Business parks | 1 | 879 | 14 (2%) | 7 | 8 | 0.0 |
| 27 | Agora House | B4 Regional business centres | 1 | 876 | 356 (41%) | 47 | 11 | 1.1 |
| 28 | Sneinton | E2 Industrial units | 1 | 817 | 73 (9%) | 19 | 11 | 0.3 |
| 29 | Loughborough Lemyngton & Hastings (manufacturing, energy and utilities) | E4 Manufacturing, energy and utilities | 1 | 814 | 24 (3%) | 8 | 15 | 1.7 |
| 30 | Madford RP | G1 Public administration and security | 1 | 812 | 75 (9%) | 20 | 173 | 7.9 |
| 31 | Meadows | E2 Industrial units | 1 | 808 | 119 (15%) | 12 | 7 | 0.7 |
| 32 | Ratcliffe, Sutton Bonington & Gotham | E1 Mining and quarrying facilities | 1 | 801 | 18 (2%) | 6 | 19 | 3.0 |
| 33 | Bobbers Mill | G2 Healthcare and public administration | 1 | 783 | 50 (6%) | 27 | 39 | 3.3 |
| 34 | Gamston District Centre | A1 Low density wholesale and retail | 1 | 759 | 134 (18%) | 39 | 198 | 12.9 |
| 35 | Rise Park & Top Valley West | C3 Metro suburban distribution industries | 1 | 756 | 92 (12%) | 38 | 75 | 3.1 |

By main kind: industry, warehouses, business parks 13, hospitals and health 7, offices and business centres 7, universities and colleges 3, public administration 3, shopping and leisure 2, suburban services 1.

## 2. Catchments

Each stop joins the destination it reaches soonest (bus in the direction of travel, walks of up to 10 minutes between stops, then the walk to the destination; no waiting). Median time to the nearest destination 3.9 min; 90% of stops within 17.0 min; 88% within 15 min. Catchments use 34 of the 36 destinations.

## 3. Against the communities

| Partition | Parts | Q, bus | Q, bus + walking | NMI with catchments | NMI with bus communities | NMI with bus + walking communities |
| --- | --- | --- | --- | --- | --- | --- |
| Catchments by travel time | 34 | 0.831 | 0.659 | 1.00 | 0.73 | 0.72 |
| Catchments by straight-line distance | 35 | 0.807 | 0.660 | 0.81 | 0.71 | 0.72 |
| Louvain communities, bus | 34 | 0.927 | 0.669 | 0.73 | 1.00 | 0.79 |
| Louvain communities, bus + walking | 22 | 0.896 | 0.853 | 0.72 | 0.79 | 1.00 |
| k-means, 36 regions | 36 | 0.874 | 0.799 | 0.70 | 0.74 | 0.80 |
| Louvain with resolution 1.08 | 36 | 0.927 | 0.664 | 0.73 | 0.91 | 0.78 |
| Catchments of the OpenStreetMap destinations (earlier version) | 40 | 0.862 | 0.724 | 0.71 | 0.74 | 0.75 |

## 4. Does the size rule matter?

The same analysis with other minimum sizes (`sensitivity.csv`):

| Minimum commuters | Destination WZs | Destinations | Share of commuters | Q catchments | Q k-means | NMI catchments-communities | NMI k-means-communities | NMI with the main catchments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 500 | 175 | 43 | 54% | 0.800 | 0.875 | 0.70 | 0.76 | 0.68 |
| 625 | 95 | 50 | 38% | 0.829 | 0.863 | 0.75 | 0.76 | 0.86 |
| 750 | 55 | 36 | 28% | 0.831 | 0.874 | 0.73 | 0.74 | 1.00 |
| 1,000 | 29 | 21 | 20% | 0.816 | 0.877 | 0.69 | 0.74 | 0.78 |
| 1,500 | 14 | 13 | 14% | 0.803 | 0.841 | 0.65 | 0.67 | 0.69 |

## 5. Caveats

- The workplace data describe 2011. Some sites have changed since (Broadmarsh has been demolished; HMRC's Castle Meadow offices are now a university campus). Census 2021 took place during a lockdown, so the ONS advises care with its travel-to-work results; 2011 is the last normal year.
- Workplace data count workers, not students, so campuses appear through their staff only.
- Destinations are not weighted by size in the catchments: each stop joins the nearest one in travel time.

Sources: Office for National Statistics, 2011 Census table WP703EW (Nomis); Workplace Zones (December 2011) boundaries and population-weighted centroids; Classification of Workplace Zones (2011). Open Government Licence v3.0; contains OS data © Crown copyright and database right. MSOA names: House of Commons Library (Open Parliament Licence).

Files: `destination_zones.csv`, `destination_workplace_zones.csv` (every WZ used, with its class and travel modes), `stop_regions.csv`, `sensitivity.csv`, `results.json`, `fig_workplace_destinations.png`, `fig_workplace_regions.png`.
