# Regions around commuter destinations

Written by `code/target_regions.py`. The destinations come from OpenStreetMap (`osm_extract.py`) by fixed rules; **check the list in `commuter_targets.csv`**, because OpenStreetMap is edited by volunteers and its tags vary.

## 1. The destinations

Rules (OpenStreetMap areas, minimum size): university campus 3 ha; hospital 5 ha; shopping centre 1 ha; retail park or shopping area 2.5 ha; business park or office area 5 ha; large office building 0.2 ha; college campus 1 ha; plus the Lace Market (a named point) and the city and town centres (OpenStreetMap's place points: Old Market Square and the centres of Beeston, Bulwell, Arnold, West Bridgford, Hucknall and the other towns) as the main shopping areas. Garden centres, car dealers, warehouses and logistics offices are left out. The OpenStreetMap extract covers Nottinghamshire only, so destinations in Leicestershire and Derbyshire (Loughborough, East Midlands Airport, Long Eaton, Ilkeston) are missing. A destination counts only if a stop is within 500 m, and destinations whose centres are less than 500 m apart form one zone. Result: **64 destinations in 41 zones**.

| Zone | Destinations in it | Kind | Area (ha) | Stops within 500 m | Stops in its catchment | Median minutes to it |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | University Park | university | 117.6 | 56 | 93 | 3.6 |
| 1 | City Hospital | hospital | 40.7 | 40 | 236 | 6.6 |
| 2 | Sutton Bonington Campus | university | 39.9 | 1 | 8 | 14.0 |
| 3 | Victoria Business Park; Victoria RP | commercial area, retail area | 35.2 | 7 | 8 | 3.4 |
| 4 | King's Meadow Campus; Lenton Lane Industrial Estate; Riverside RP | commercial area, retail area, university | 34.9 | 19 | 28 | 2.3 |
| 5 | Nottingham Trent University - Brackenhurst Campus | university | 32.3 | 3 | 11 | 5.0 |
| 6 | NTU Clifton Campus | university | 31.1 | 24 | 81 | 10.0 |
| 7 | Jubilee Campus | university | 27.9 | 41 | 93 | 4.3 |
| 8 | City centre (Old Market Square); Lace Market; NTU City Campus; Castle Meadow Campus; Victoria Centre; Capital One; Agora House; Unity Square; Parexel; City Gate West; City Gate East; The Pod; York Place; College City Hub; Castle Marina | college, office, quarter, retail area, shopping centre, town centre, university | 27.5 | 126 | 212 | 3.8 |
| 9 | Vision Express; Ruddington Fields Business Park; College Emtec | college, commercial area, office | 24.8 | 5 | 45 | 6.0 |
| 10 | EON; Phoenix Business Park | commercial area, office | 17.5 | 18 | 33 | 4.1 |
| 11 | QMC | hospital | 17.3 | 24 | 7 | 0.2 |
| 12 | ng2 Business Park | commercial area | 14.7 | 13 | 13 | 2.0 |
| 13 | Nottingham Business Park | commercial area | 13.2 | 6 | 24 | 5.8 |
| 14 | Boots D90 offices; Power Park Nottingham | commercial area, office | 11.9 | 13 | 6 | 1.1 |
| 15 | Chinook Sciences; Science Park | commercial area, office | 11.2 | 13 | 5 | 0.9 |
| 16 | Lowdham Leisureworld | retail area | 6.7 | 5 | 83 | 16.0 |
| 17 | College Basford | college | 6.1 | 28 | 38 | 3.5 |
| 18 | Bilborough College | college | 6.0 | 11 | 37 | 5.6 |
| 19 | Highbury Hospital | hospital | 5.6 | 16 | 20 | 2.3 |
| 20 | Teal Park | commercial area | 5.4 | 4 | 17 | 7.1 |
| 21 | Gamston District Centre | retail area | 4.5 | 8 | 41 | 3.9 |
| 22 | Castle RP | retail area | 3.1 | 8 | 16 | 4.6 |
| 23 | Lady Bay RP | retail area | 3.1 | 11 | 33 | 5.4 |
| 24 | Clifton Shopping | retail area | 2.9 | 15 | 50 | 3.7 |
| 25 | Springfield RP | retail area | 2.6 | 26 | 66 | 4.9 |
| 26 | College Beeston Centre | college | 1.3 | 8 | 32 | 6.1 |
| 27 | Waterfront House | office | 0.5 | 4 | 11 | 5.1 |
| 28 | G&M Gunn and Moore | office | 0.3 | 5 | 0 | nan |
| 29 | County Hall | office | 0.2 | 12 | 55 | 5.7 |
| 30 | Southwell town centre | town centre | 0.0 | 5 | 18 | 3.7 |
| 31 | Netherfield town centre | town centre | 0.0 | 7 | 59 | 8.7 |
| 32 | Carlton town centre | town centre | 0.0 | 14 | 63 | 6.7 |
| 33 | Beeston town centre | town centre | 0.0 | 16 | 23 | 4.5 |
| 34 | West Bridgford town centre | town centre | 0.0 | 16 | 63 | 5.5 |
| 35 | Bulwell town centre | town centre | 0.0 | 21 | 23 | 3.7 |
| 36 | Arnold town centre | town centre | 0.0 | 26 | 119 | 7.2 |
| 37 | Cotgrave town centre | town centre | 0.0 | 6 | 44 | 10.0 |
| 38 | Stapleford town centre | town centre | 0.0 | 7 | 36 | 5.9 |
| 39 | Bingham town centre | town centre | 0.0 | 6 | 68 | 8.9 |
| 40 | Newark on Trent town centre | town centre | 0.0 | 5 | 46 | 10.2 |

Left out because no NCT stop is within 500 m: Portland College (college, nearest stop 8.5 km); Air and Space Institute (college, nearest stop 0.7 km); Sherwood Business Park (commercial area, nearest stop 7.0 km); British Geological Survey (commercial area, nearest stop 2.6 km); John Deere (commercial area, nearest stop 1.0 km); Nottinghamshire Police Headquarters (commercial area, nearest stop 2.9 km); Newstead Court (office, nearest stop 7.5 km); Midland Aerospace (office, nearest stop 12.5 km); Loxley House (office, nearest stop 7.3 km); Oakstead Court (office, nearest stop 7.4 km); Bombardier (office, nearest stop 12.5 km); Pure Offices (office, nearest stop 7.1 km); Nationwide: Crash Repair Centre Ltd (office, nearest stop 1.7 km); Giltbrook Retail Park (retail area, nearest stop 3.7 km); East Midlands Designer Outlet (retail area, nearest stop 12.6 km); Criftin Enterprise Centre (retail area, nearest stop 0.6 km); Chilwell Retail Park (retail area, nearest stop 1.4 km); Northgate Retail Park (retail area, nearest stop 1.0 km); Hucknall town centre (town centre, nearest stop 3.0 km); Eastwood town centre (town centre, nearest stop 6.0 km); Kirkby-in-Ashfield town centre (town centre, nearest stop 10.4 km); Kimberley town centre (town centre, nearest stop 2.5 km).

## 2. Check against the 2011 census

Workers by workplace MSOA (people working at home left out), for the 83 MSOAs whose centre is within 1 km of a stop (274,987 workers). The 20 biggest workplace MSOAs hold 63% of these workers. **16 of the 20 have a chosen destination within 1 km of their centre**, covering 85% of their workers. Over all MSOAs near the network, those with a destination within 1 km hold 74% of the workers and 85% of the people who commute by bus. MSOA centres are population-weighted, so for areas with many jobs and few residents they can sit away from the jobs.

| MSOA | Workers (2011) | Of whom by bus | Nearest destination | Distance (km) |
| --- | --- | --- | --- | --- |
| Nottingham 039 | 28,914 | 8,638 | Capital One | 0.1 |
| Nottingham 031 | 16,693 | 3,062 | Jubilee Campus | 0.6 |
| Newark and Sherwood 007 | 12,519 | 360 | Newark on Trent town centre | 0.7 |
| Charnwood 002 | 11,774 | 460 | Sutton Bonington Campus | 6.6 |
| Nottingham 040 | 10,709 | 1,731 | Unity Square | 0.6 |
| Nottingham 023 | 9,702 | 3,492 | Victoria Centre | 0.2 |
| Nottingham 022 | 9,242 | 2,689 | NTU City Campus | 0.2 |
| Nottingham 007 | 8,046 | 1,155 | City Hospital | 0.1 |
| Rushcliffe 005 | 7,823 | 986 | West Bridgford town centre | 0.5 |
| Nottingham 028 | 7,814 | 2,031 | City Gate West | 0.6 |
| Nottingham 032 | 7,798 | 1,112 | University Park | 0.0 |
| Charnwood 003 | 6,690 | 526 | Sutton Bonington Campus | 6.4 |
| Gedling 015 | 6,020 | 610 | Netherfield town centre | 0.2 |
| Broxtowe 011 | 6,005 | 795 | Beeston town centre | 0.3 |
| Nottingham 029 | 5,383 | 942 | Lady Bay RP | 0.6 |
| Nottingham 002 | 4,001 | 478 | Springfield RP | 0.4 |
| Rushcliffe 007 | 3,845 | 469 | Riverside RP | 1.8 |
| North West Leicestershire 002 | 3,759 | 200 | Sutton Bonington Campus | 1.9 |
| Nottingham 005 | 3,538 | 355 | Phoenix Business Park | 0.8 |
| Rushcliffe 011 | 3,470 | 357 | Ruddington Fields Business Park | 1.0 |

## 3. Catchments

Each stop joins the zone it reaches soonest (bus in the direction of travel, walks of up to 10 minutes between stops, then the walk to the destination; no waiting time). Median time to the nearest destination 5.6 min; 90% of stops within 12.1 min; 94% within 15 min. Catchments use 40 of the 41 zones.

## 4. Against the communities

| Partition | Parts | Q, bus | Q, bus + walking | NMI with catchments | NMI with bus communities | NMI with bus + walking communities |
| --- | --- | --- | --- | --- | --- | --- |
| Catchments by travel time | 40 | 0.857 | 0.732 | 1.00 | 0.73 | 0.75 |
| Catchments by straight-line distance | 41 | 0.824 | 0.743 | 0.79 | 0.71 | 0.73 |
| Louvain communities, bus | 34 | 0.921 | 0.686 | 0.73 | 1.00 | 0.79 |
| Louvain communities, bus + walking | 25 | 0.892 | 0.870 | 0.75 | 0.79 | 1.00 |
| k-means, 41 regions | 41 | 0.867 | 0.829 | 0.76 | 0.75 | 0.81 |
| Louvain with resolution 1.40 | 41 | 0.919 | 0.668 | 0.74 | 0.89 | 0.78 |

Files: `commuter_targets.csv` (every destination, with its OpenStreetMap id), `zones.csv`, `stop_regions.csv` (each stop's zone, minutes to it and minutes to the city-centre zone), `census_workplaces_check.csv`.
