# The quotient graph of the communities

Written by `code/quotient_graph.py`. Each community becomes one vertex. Two communities are joined by an edge weighted by the number of links between them, and each vertex has a self-loop weighted by its internal links l_c. Each vertex carries Q_c = l_c/m − (d_c/2m)², where d_c is the sum of its stops' degrees.

**Why Q is unchanged.** In the quotient graph, vertex c has strength 2l_c + Σ_d e_cd = d_c (a self-loop counts twice), and the total weight is Σ_c l_c + Σ_{c<d} e_cd = m. With every vertex in its own community, Q = Σ_c (2l_c/2m − (d_c/2m)²) = Σ_c Q_c, the modularity of the partition. Louvain's second phase builds exactly this graph and starts again.

**Merging two communities** c and d changes Q by ΔQ = e_cd/m − d_c d_d/(2m²). It helps only if the two share more than d_c d_d/(2m) links, the number expected by chance.

## Bus links only: 34 communities

- Q of the partition 0.920704; Q of the quotient graph with singletons 0.920704 (difference 0.0e+00).
- 95.6% of the 2,474 links are inside communities (the self-loops).
- The quotient graph has 61 edges between 34 vertices: mean degree 3.59, density 0.109, diameter 6, mean path 2.96 communities. It has 28 independent cycles (E − V + 1), so it is far from a tree but much sparser than complete.
- 29 of the 61 neighbouring pairs share a single link and 20 share two.
- Hub (highest betweenness): **City centre** community, 107 stops, 9 neighbouring communities, betweenness 0.40.
- Every merge lowers Q: the largest change is -8.0e-05, for Arnold and Woodthorpe / Arnold (2 shared links against 2.2 expected). For two communities of typical size (d_c = 2m/K), a merge needs more than 4.3 shared links.
- Louvain's levels in one run (each level is the quotient graph of the one before): 775 (Q 0.513), 291 (Q 0.771), 86 (Q 0.897), 36 (Q 0.920), 34 (Q 0.920).

| Community (nearest place) | Busiest stop | Stops | Internal links | Links out | Q_c | Share of Q | Neighbours | Betweenness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bestwood Park Estate / Top Valley | Hucknall Rd, City Hospital | 124 | 152 | 10 | 0.0574 | 6.2% | 4 | 0.04 |
| City centre | Cathedral | 107 | 143 | 18 | 0.0540 | 5.9% | 9 | 0.40 |
| Clifton | Sthchurch Dr, Clifton Library | 99 | 136 | 9 | 0.0517 | 5.6% | 5 | 0.09 |
| Bilborough | Westwick Road | 97 | 115 | 13 | 0.0441 | 4.8% | 8 | 0.32 |
| West Bridgford / Abbey Park | Cricket Ground (2) | 86 | 99 | 6 | 0.0383 | 4.2% | 4 | 0.05 |
| Sherwood | Forest Recreation Ground | 75 | 94 | 15 | 0.0363 | 3.9% | 9 | 0.24 |
| City centre / Sneinton | Pryzm | 80 | 90 | 10 | 0.0349 | 3.8% | 4 | 0.08 |
| Lenton Abbey / Beeston | Uni North Entrance | 77 | 90 | 10 | 0.0349 | 3.8% | 4 | 0.02 |
| Bulwell | Duke Street | 71 | 89 | 7 | 0.0346 | 3.8% | 2 | 0.00 |
| Old Basford | Perry Road | 75 | 84 | 9 | 0.0327 | 3.5% | 5 | 0.06 |
| Wollaton Park | Harrington Drive | 67 | 78 | 14 | 0.0303 | 3.3% | 5 | 0.15 |
| Bakersfield | Southwell Road | 71 | 77 | 5 | 0.0301 | 3.3% | 2 | 0.00 |
| Arnold | Nottingham Rd, Sainsbury's | 61 | 76 | 8 | 0.0297 | 3.2% | 4 | 0.00 |
| Bramcote / Stapleford | High Road, Bridge Avenue | 66 | 75 | 3 | 0.0294 | 3.2% | 2 | 0.00 |
| Netherfield / Gedling | Redland Grove | 56 | 71 | 7 | 0.0278 | 3.0% | 4 | 0.05 |
| Newark on Trent / Balderton | Staple Lane | 56 | 65 | 1 | 0.0256 | 2.8% | 1 | 0.00 |
| Bell's Lane Estate | Peveril Street | 53 | 65 | 7 | 0.0255 | 2.8% | 3 | 0.02 |
| Ruddington / Compton Acres | Queensbury Avenue | 50 | 63 | 3 | 0.0248 | 2.7% | 2 | 0.00 |
| Mapperley / Gedling | Turpin Avenue | 55 | 62 | 6 | 0.0244 | 2.6% | 4 | 0.09 |
| Lambley / Woodborough | Westfields Lane | 50 | 58 | 3 | 0.0229 | 2.5% | 3 | 0.08 |
| Cotgrave / Cropwell Bishop | Etheldene | 46 | 57 | 3 | 0.0225 | 2.4% | 2 | 0.00 |
| Radcliffe-on-Trent | War Memorial | 48 | 56 | 6 | 0.0221 | 2.4% | 6 | 0.17 |
| East Leake / Stanford on Soar | Nottingham Road (6) | 45 | 55 | 1 | 0.0217 | 2.4% | 1 | 0.00 |
| West Bridgford / Compton Acres | County Hall | 44 | 52 | 7 | 0.0205 | 2.2% | 4 | 0.06 |
| Bingham | Main Street (3) | 42 | 47 | 5 | 0.0186 | 2.0% | 4 | 0.09 |
| City centre / St Ann's | Woodborough Road (2) | 34 | 46 | 5 | 0.0182 | 2.0% | 3 | 0.01 |
| Bramcote Hills / Wollaton | Rivergreen Crescent | 38 | 46 | 6 | 0.0182 | 2.0% | 5 | 0.05 |
| St Ann's / Mapperley | Curzon Street (2) | 38 | 44 | 3 | 0.0174 | 1.9% | 2 | 0.02 |
| Wilford | B & Q Warehouse | 28 | 38 | 5 | 0.0151 | 1.6% | 2 | 0.01 |
| Wollaton Vale | Brindley Road | 26 | 32 | 3 | 0.0128 | 1.4% | 3 | 0.01 |
| Woodthorpe / Arnold | Banks Close | 28 | 32 | 4 | 0.0127 | 1.4% | 2 | 0.00 |
| Calverton | Foxwood Allotments | 26 | 30 | 1 | 0.0120 | 1.3% | 1 | 0.00 |
| Southwell | Nottingham Road for Halloughton | 27 | 29 | 1 | 0.0116 | 1.3% | 1 | 0.00 |
| Arnold (2) | Killisick, Gleneagles Dr | 18 | 20 | 2 | 0.0080 | 0.9% | 2 | 0.00 |

## Bus links plus walks of up to 10 min: 25 communities

- Q of the partition 0.870114; Q of the quotient graph with singletons 0.870114 (difference 0.0e+00).
- 94.4% of the 16,494 links are inside communities (the self-loops).
- The quotient graph has 41 edges between 25 vertices: mean degree 3.28, density 0.137, diameter 7, mean path 3.11 communities. It has 17 independent cycles (E − V + 1), so it is far from a tree but much sparser than complete.
- 9 of the 41 neighbouring pairs share a single link and 3 share two.
- Hub (highest betweenness): **The Meadows / Wilford** community, 67 stops, 5 neighbouring communities, betweenness 0.31.
- Every merge lowers Q: the largest change is -3.5e-05, for Bingham and Harlequin / Radcliffe-on-Trent (3 shared links against 3.6 expected). For two communities of typical size (d_c = 2m/K), a merge needs more than 52.8 shared links.
- Louvain's levels in one run (each level is the quotient graph of the one before): 145 (Q 0.765), 45 (Q 0.865), 25 (Q 0.869), 24 (Q 0.869).

| Community (nearest place) | Busiest stop | Stops | Internal links | Links out | Q_c | Share of Q | Neighbours | Betweenness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| City centre | Woodborough Road (2) | 94 | 2511 | 412 | 0.1251 | 14.4% | 4 | 0.05 |
| Bestwood Park Estate / Top Valley | Hucknall Rd, City Hospital | 138 | 1258 | 117 | 0.0699 | 8.0% | 4 | 0.05 |
| Sneinton / Bakersfield | Southwell Road | 140 | 1206 | 324 | 0.0662 | 7.6% | 4 | 0.06 |
| West Bridgford | Cricket Ground (2) | 160 | 1178 | 39 | 0.0661 | 7.6% | 5 | 0.24 |
| Whitemoor | Alfreton Rd, Gregory Blvd | 142 | 1113 | 104 | 0.0625 | 7.2% | 6 | 0.23 |
| Arnold | Nottingham Rd, Sainsbury's | 95 | 989 | 106 | 0.0560 | 6.4% | 3 | 0.09 |
| Woodthorpe | Forest Recreation Ground | 119 | 967 | 194 | 0.0545 | 6.3% | 6 | 0.19 |
| Bulwell | Duke Street | 92 | 911 | 52 | 0.0520 | 6.0% | 2 | 0.00 |
| Clifton | Harvester PH | 111 | 801 | 15 | 0.0462 | 5.3% | 4 | 0.11 |
| Lenton Abbey / Beeston | High Road, Bridge Avenue | 88 | 733 | 46 | 0.0423 | 4.9% | 3 | 0.02 |
| Wollaton Park | Harrington Drive | 103 | 736 | 118 | 0.0423 | 4.9% | 5 | 0.23 |
| Gedling | Turpin Avenue | 102 | 598 | 67 | 0.0348 | 4.0% | 3 | 0.08 |
| The Meadows / Wilford | Arkwright Street | 67 | 512 | 155 | 0.0298 | 3.4% | 5 | 0.31 |
| Bramcote / Stapleford | Mottram Road (2) | 65 | 389 | 14 | 0.0230 | 2.6% | 2 | 0.00 |
| Wollaton Vale | Westwick Road | 67 | 387 | 61 | 0.0228 | 2.6% | 4 | 0.07 |
| Bingham | Bingham, Market Place | 53 | 184 | 5 | 0.0110 | 1.3% | 3 | 0.08 |
| Cotgrave / Cropwell Bishop | Etheldene | 50 | 161 | 3 | 0.0097 | 1.1% | 3 | 0.04 |
| Lambley / Woodborough | Westfields Lane | 36 | 159 | 3 | 0.0095 | 1.1% | 3 | 0.11 |
| Harlequin / Radcliffe-on-Trent | Main Street (3) | 46 | 155 | 7 | 0.0093 | 1.1% | 4 | 0.18 |
| Southwell | War Memorial | 54 | 151 | 4 | 0.0091 | 1.0% | 3 | 0.15 |
| Ruddington | Cumberland Close | 28 | 147 | 8 | 0.0088 | 1.0% | 2 | 0.00 |
| Newark on Trent / Balderton | Staple Lane | 33 | 106 | 1 | 0.0064 | 0.7% | 1 | 0.00 |
| East Leake / Stanford on Soar | Nottingham Road (6) | 45 | 95 | 1 | 0.0057 | 0.7% | 1 | 0.00 |
| Calverton | Foxwood Allotments | 26 | 91 | 1 | 0.0055 | 0.6% | 1 | 0.00 |
| Assarts Farm Estate | Colindale Gardens | 10 | 26 | 3 | 0.0016 | 0.2% | 1 | 0.00 |

Full tables: `quotient_nodes.csv` (vertices) and `quotient_edges.csv` (edges, with bus links, walk-only links, buses a day and merge gains).
