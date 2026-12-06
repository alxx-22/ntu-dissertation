# Regions around the official commuter destinations

Written by `code/workplace_regions.py`. Every destination comes from official data: the ONS 2011 Census workplace zones (WZs), the number of people working in each and how they travel there (table WP703EW), and the ONS Classification of Workplace Zones (COWZ), which says what kind of place each WZ is. Names are only labels (OpenStreetMap sites inside the zone, otherwise the House of Commons Library's MSOA name). This replaces the OpenStreetMap picks in `outputs/target_regions/`, which are kept as a check.

## 1. The destinations

**Rule:** a destination is a WZ with at least **750 commuters** (workers minus those working mainly at home) and a stop within 500 m of its outline. WZs normally hold a few hundred workers, so one this big is a single large site or a dense block of jobs. Touching destination WZs are merged. Result: **55 WZs in 36 destinations**, taking 28% of the commuters and 32% of the bus commuters who work within 500 m of a stop (282,203 and 41,639). 17% of the people working at the destinations come by bus, against 14% elsewhere.

| # | Destination | Main ONS class | Workplace zones | Commuters (2011) | By bus | Stops within 500 m | Stops in its catchment | Median minutes to it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | QMC & University Park | G2 Healthcare and public administration | 4 | 13,717 | 2,816 (21%) | 86 | 175 | 3.4 |
| 1 | ng2 Business Park & Castle Marina | B5 Science and business parks | 6 | 9,693 | 1,574 (16%) | 65 | 28 | 1.1 |
| 2 | College City Hub & Capital One | B2 Administrative centres | 5 | 8,303 | 1,917 (23%) | 58 | 80 | 4.5 |
| 3 | City Hospital | G2 Healthcare and public administration | 2 | 7,640 | 1,094 (14%) | 50 | 84 | 3.0 |
| 4 | Victoria Centre & York Place | A5 Shop until you drop | 3 | 3,165 | 1,674 (53%) | 86 | 92 | 1.9 |
| 5 | County Hall | G2 Healthcare and public administration | 1 | 2,142 | 205 (10%) | 29 | 56 | 4.8 |
| 6 | City Gate West & City Gate East | B4 Regional business centres | 2 | 2,094 | 612 (29%) | 61 | 27 | 2.2 |
| 7 | NTU City Campus | G3 Large scale education | 1 | 2,042 | 648 (32%) | 69 | 6 | 0.4 |
| 8 | Netherfield & Colwick | E2 Industrial units | 1 | 1,825 | 233 (13%) | 20 | 70 | 6.9 |
| 9 | Loughborough Storer & Queen's Park | G3 Large scale education | 2 | 1,820 | 77 (4%) | 2 | 0 | – |
| 10 | NTU Clifton Campus & Power Park Nottingham | G3 Large scale education | 2 | 1,800 | 190 (11%) | 62 | 93 | 2.7 |
| 11 | Ruddington Fields Business Park | B5 Science and business parks | 1 | 1,764 | 184 (10%) | 19 | 42 | 4.0 |
| 12 | Loughborough - Shelthorpe & Woodthorpe | G2 Healthcare and public administration | 2 | 1,636 | 87 (5%) | 5 | 3 | 0.8 |
| 13 | Nottingham Business Park | G1 Public administration and security | 1 | 1,537 | 61 (4%) | 20 | 11 | 1.0 |
| 14 | Loughborough Lemyngton & Hastings (business parks) | E3 Business parks | 1 | 1,195 | 14 (1%) | 1 | 0 | – |
| 15 | Chilwell West | G1 Public administration and security | 1 | 1,176 | 34 (3%) | 9 | 27 | 6.1 |
| 16 | Victoria Business Park | E1 Mining and quarrying facilities | 1 | 1,139 | 87 (8%) | 7 | 76 | 18.6 |
| 17 | Compton Acres & Lutterell | B5 Science and business parks | 1 | 1,096 | 123 (11%) | 24 | 46 | 3.1 |
| 18 | Beeston Rylands (science and business parks) | B5 Science and business parks | 1 | 1,086 | 70 (6%) | 17 | 27 | 4.4 |
| 19 | Beeston Town | E2 Industrial units | 1 | 1,076 | 125 (12%) | 20 | 5 | 0.2 |
| 20 | Beeston Rylands (industrial units) | E2 Industrial units | 1 | 1,064 | 85 (8%) | 26 | 14 | 0.1 |
| 21 | Bulwell West | E1 Mining and quarrying facilities | 1 | 1,059 | 93 (9%) | 16 | 29 | 3.8 |
| 22 | Bilborough North | G2 Healthcare and public administration | 1 | 966 | 57 (6%) | 43 | 51 | 1.7 |
| 23 | Phoenix Business Park | E3 Business parks | 1 | 963 | 88 (9%) | 32 | 85 | 4.1 |
| 24 | Bilborough South | E3 Business parks | 1 | 930 | 105 (11%) | 24 | 42 | 3.8 |
| 25 | Forest Fields | G2 Healthcare and public administration | 1 | 924 | 131 (14%) | 18 | 28 | 2.5 |
| 26 | Kegworth & Belton | E3 Business parks | 1 | 879 | 14 (2%) | 7 | 8 | 0.0 |
| 27 | Agora House | B4 Regional business centres | 1 | 876 | 356 (41%) | 47 | 11 | 1.1 |
| 28 | Sneinton | E2 Industrial units | 1 | 817 | 73 (9%) | 27 | 34 | 3.0 |
| 29 | Loughborough Lemyngton & Hastings (manufacturing, energy and utilities) | E4 Manufacturing, energy and utilities | 1 | 814 | 24 (3%) | 9 | 16 | 1.9 |
| 30 | Madford RP | G1 Public administration and security | 1 | 812 | 75 (9%) | 31 | 246 | 8.2 |
| 31 | Meadows | E2 Industrial units | 1 | 808 | 119 (15%) | 15 | 10 | 0.8 |
| 32 | Ratcliffe, Sutton Bonington & Gotham | E1 Mining and quarrying facilities | 1 | 801 | 18 (2%) | 8 | 24 | 3.0 |
| 33 | Bobbers Mill | G2 Healthcare and public administration | 1 | 783 | 50 (6%) | 36 | 66 | 4.1 |
| 34 | Gamston District Centre | A1 Low density wholesale and retail | 1 | 759 | 134 (18%) | 50 | 251 | 12.3 |
| 35 | Rise Park & Top Valley West | C3 Metro suburban distribution industries | 1 | 756 | 92 (12%) | 62 | 101 | 3.1 |

By main kind: industry, warehouses, business parks 13, hospitals and health 7, offices and business centres 7, universities and colleges 3, public administration 3, shopping and leisure 2, suburban services 1.

## 2. Catchments

Each stop joins the destination it reaches soonest (bus in the direction of travel, walks of up to 10 minutes between stops, then the walk to the destination; no waiting). Median time to the nearest destination 4.2 min; 90% of stops within 16.9 min; 88% within 15 min. Catchments use 34 of the 36 destinations.

## 3. Against the communities

| Partition | Parts | Q, bus | Q, bus + walking | NMI with catchments | NMI with bus communities | NMI with bus + walking communities |
| --- | --- | --- | --- | --- | --- | --- |
| Catchments by travel time | 34 | 0.836 | 0.691 | 1.00 | 0.69 | 0.72 |
| Catchments by straight-line distance | 35 | 0.811 | 0.702 | 0.80 | 0.68 | 0.72 |
| Louvain communities, bus | 34 | 0.921 | 0.686 | 0.69 | 1.00 | 0.79 |
| Louvain communities, bus + walking | 25 | 0.892 | 0.870 | 0.72 | 0.79 | 1.00 |
| k-means, 36 regions | 36 | 0.872 | 0.826 | 0.72 | 0.76 | 0.82 |
| Louvain with resolution 1.08 | 36 | 0.920 | 0.671 | 0.70 | 0.87 | 0.77 |
| Catchments of the OpenStreetMap destinations (earlier version) | 40 | 0.857 | 0.732 | 0.70 | 0.73 | 0.75 |

## 4. Does the size rule matter?

The same analysis with other minimum sizes (`sensitivity.csv`):

| Minimum commuters | Destination WZs | Destinations | Share of commuters | Q catchments | Q k-means | NMI catchments-communities | NMI k-means-communities | NMI with the main catchments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 500 | 175 | 43 | 54% | 0.807 | 0.865 | 0.68 | 0.76 | 0.67 |
| 625 | 95 | 50 | 38% | 0.834 | 0.861 | 0.71 | 0.75 | 0.85 |
| 750 | 55 | 36 | 28% | 0.836 | 0.872 | 0.69 | 0.76 | 1.00 |
| 1,000 | 29 | 21 | 20% | 0.817 | 0.867 | 0.65 | 0.72 | 0.77 |
| 1,500 | 14 | 13 | 14% | 0.795 | 0.844 | 0.62 | 0.67 | 0.68 |

## 5. Caveats

- The workplace data describe 2011. Some sites have changed since (for example, the Broadmarsh shopping centre has been demolished). Census 2021 took place during a lockdown, so the ONS advises care with its travel-to-work results; 2011 is the last normal year.
- Workplace data count workers, not students, so campuses appear through their staff only.
- Destinations are not weighted by size in the catchments: each stop joins the nearest one in travel time.

Sources: Office for National Statistics, 2011 Census table WP703EW (Nomis); Workplace Zones (December 2011) boundaries and population-weighted centroids; Classification of Workplace Zones (2011). Open Government Licence v3.0; contains OS data © Crown copyright and database right. MSOA names: House of Commons Library (Open Parliament Licence).

Files: `destination_zones.csv`, `destination_workplace_zones.csv` (every WZ used, with its class and travel modes), `stop_regions.csv`, `sensitivity.csv`, `results.json`, `fig_workplace_destinations.png`, `fig_workplace_regions.png`.
