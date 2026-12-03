# The quotient graph of the communities

Written by `code/quotient_graph.py`. Each community becomes one vertex. Two communities are joined by an edge weighted by the number of links between them, and each vertex has a self-loop weighted by its internal links l_c. Each vertex carries Q_c = l_c/m − (d_c/2m)², where d_c is the sum of its stops' degrees.

**Why Q is unchanged.** In the quotient graph, vertex c has strength 2l_c + Σ_d e_cd = d_c (a self-loop counts twice), and the total weight is Σ_c l_c + Σ_{c<d} e_cd = m. With every vertex in its own community, Q = Σ_c (2l_c/2m − (d_c/2m)²) = Σ_c Q_c, the modularity of the partition. Louvain's second phase builds exactly this graph and starts again.

**Merging two communities** c and d changes Q by ΔQ = e_cd/m − d_c d_d/(2m²). It helps only if the two share more than d_c d_d/(2m) links, the number expected by chance.

## Bus links only: 34 communities

- Q of the partition 0.927373; Q of the quotient graph with singletons 0.927373 (difference 0.0e+00).
- 96.2% of the 1,911 links are inside communities (the self-loops).
- The quotient graph has 54 edges between 34 vertices: mean degree 3.18, density 0.096, diameter 7, mean path 3.33 communities. It has 21 independent cycles (E − V + 1), so it is far from a tree but much sparser than complete.
- 39 of the 54 neighbouring pairs share a single link and 12 share two.
- Hub (highest betweenness): **City centre** community, 80 stops, 7 neighbouring communities, betweenness 0.39.
- Every merge lowers Q: the largest change is -2.9e-06, for Stapleford / Bramcote and Chilwell / Bramcote (1 shared link against 1.0 expected). For two communities of typical size (d_c = 2m/K), a merge needs more than 3.3 shared links.
- Louvain's levels in one run (each level is the quotient graph of the one before): 576 (Q 0.549), 217 (Q 0.811), 74 (Q 0.909), 37 (Q 0.925).

| Community (nearest place) | Busiest stop | Stops | Internal links | Links out | Q_c | Share of Q | Neighbours | Betweenness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| City centre | Trent Bridge, Victoria Embknt | 80 | 120 | 10 | 0.0585 | 6.3% | 7 | 0.39 |
| Clifton | Clifton Lane, Fabis Drive | 81 | 111 | 6 | 0.0545 | 5.9% | 5 | 0.08 |
| Lady Bay | Cricket Ground | 82 | 92 | 6 | 0.0457 | 4.9% | 4 | 0.18 |
| Bilborough | Chadwick Road | 75 | 89 | 8 | 0.0442 | 4.8% | 5 | 0.28 |
| Bingham | Etheldene | 70 | 86 | 3 | 0.0429 | 4.6% | 2 | 0.06 |
| Bestwood Park Estate / Top Valley | Hartcroft Road | 61 | 81 | 6 | 0.0405 | 4.4% | 3 | 0.02 |
| Bulwell | Sellers Wood Drive | 58 | 74 | 3 | 0.0372 | 4.0% | 2 | 0.00 |
| Bell's Lane Estate | Coventry Court | 52 | 66 | 6 | 0.0332 | 3.6% | 3 | 0.07 |
| Dunkirk | Hillside for Gatehouse Lodge | 48 | 66 | 9 | 0.0332 | 3.6% | 5 | 0.12 |
| Woodthorpe / Arnold | Daybrook Square | 45 | 61 | 6 | 0.0308 | 3.3% | 3 | 0.05 |
| Lenton Abbey / Wollaton Vale | Wollaton Park Gates | 45 | 61 | 6 | 0.0308 | 3.3% | 5 | 0.13 |
| Southwell | War Memorial | 55 | 57 | 3 | 0.0289 | 3.1% | 3 | 0.07 |
| Ruddington / Compton Acres | Rushcliffe Arena | 43 | 53 | 2 | 0.0269 | 2.9% | 2 | 0.00 |
| Arnold / Redhill | High Street Avenue | 40 | 52 | 5 | 0.0264 | 2.8% | 2 | 0.00 |
| Wollaton Park / Beechdale | Middleton Street | 43 | 51 | 6 | 0.0259 | 2.8% | 4 | 0.03 |
| Calverton / Woodborough | Westfields Lane | 44 | 50 | 2 | 0.0255 | 2.7% | 2 | 0.03 |
| Netherfield | Candle Meadow | 39 | 49 | 4 | 0.0249 | 2.7% | 4 | 0.05 |
| Sherwood | Mansfield Rd, Redcliffe Rd | 41 | 48 | 7 | 0.0244 | 2.6% | 6 | 0.24 |
| Beeston / Beeston Rylands | High Road, Bridge Avenue | 38 | 47 | 4 | 0.0239 | 2.6% | 3 | 0.02 |
| City centre / Sneinton | Pryzm | 34 | 45 | 7 | 0.0229 | 2.5% | 6 | 0.24 |
| Newark on Trent | Belvoir Road | 39 | 43 | 1 | 0.0220 | 2.4% | 1 | 0.00 |
| East Leake / Stanford on Soar | Nottingham Road (5) | 37 | 42 | 1 | 0.0215 | 2.3% | 1 | 0.00 |
| City centre / New Basford | Forest Recreation Ground | 30 | 41 | 3 | 0.0210 | 2.3% | 3 | 0.05 |
| West Bridgford | County Hall | 38 | 41 | 4 | 0.0209 | 2.3% | 4 | 0.09 |
| St Ann's / Mapperley | Curzon Street (2) | 32 | 38 | 2 | 0.0195 | 2.1% | 2 | 0.05 |
| Carlton / Bakersfield | Carlton Square | 31 | 34 | 3 | 0.0174 | 1.9% | 3 | 0.02 |
| Mapperley | Mapperley Shops | 31 | 34 | 4 | 0.0174 | 1.9% | 4 | 0.08 |
| Gedling | Newton Road | 29 | 33 | 3 | 0.0169 | 1.8% | 3 | 0.03 |
| Highbury Vale | Arnold Road (2) | 31 | 33 | 5 | 0.0169 | 1.8% | 3 | 0.01 |
| Stapleford / Bramcote | Valmont Road | 24 | 30 | 1 | 0.0154 | 1.7% | 1 | 0.00 |
| Chilwell / Bramcote | Cator Lane Top | 28 | 30 | 3 | 0.0154 | 1.7% | 3 | 0.06 |
| Wilford | Queens Dr, Clifton Br North | 23 | 30 | 3 | 0.0154 | 1.7% | 2 | 0.02 |
| Mapperley / Bakersfield | Porchester Rd, Morley Rd | 28 | 29 | 1 | 0.0149 | 1.6% | 1 | 0.00 |
| Bakersfield / Sneinton | Eyre Street | 21 | 22 | 1 | 0.0114 | 1.2% | 1 | 0.00 |

## Bus links plus walks of up to 10 min: 22 communities

- Q of the partition 0.853058; Q of the quotient graph with singletons 0.853058 (difference 0.0e+00).
- 94.6% of the 10,212 links are inside communities (the self-loops).
- The quotient graph has 37 edges between 22 vertices: mean degree 3.36, density 0.160, diameter 6, mean path 2.79 communities. It has 16 independent cycles (E − V + 1), so it is far from a tree but much sparser than complete.
- 11 of the 37 neighbouring pairs share a single link and 3 share two.
- Hub (highest betweenness): **Wollaton Park** community, 87 stops, 6 neighbouring communities, betweenness 0.26.
- Every merge lowers Q: the largest change is -1.2e-04, for Newark on Trent / Balderton and Bingham (1 shared link against 2.3 expected). For two communities of typical size (d_c = 2m/K), a merge needs more than 42.2 shared links.
- Louvain's levels in one run (each level is the quotient graph of the one before): 144 (Q 0.755), 43 (Q 0.847), 23 (Q 0.851).

| Community (nearest place) | Busiest stop | Stops | Internal links | Links out | Q_c | Share of Q | Neighbours | Betweenness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| City centre | Huntingdon Street | 83 | 2283 | 272 | 0.1674 | 19.6% | 4 | 0.07 |
| Whitemoor | Chadwick Road | 120 | 653 | 51 | 0.0595 | 7.0% | 4 | 0.17 |
| West Bridgford | Cricket Ground | 115 | 613 | 19 | 0.0563 | 6.6% | 5 | 0.21 |
| Arnold | High Street Avenue | 73 | 587 | 53 | 0.0539 | 6.3% | 3 | 0.06 |
| Sneinton | Brentcliffe Avenue | 97 | 575 | 177 | 0.0521 | 6.1% | 4 | 0.06 |
| Bulwell | Sellers Wood Drive | 73 | 553 | 30 | 0.0511 | 6.0% | 2 | 0.01 |
| Bestwood Park Estate / Top Valley | Hartcroft Road | 79 | 522 | 55 | 0.0482 | 5.7% | 3 | 0.03 |
| Sherwood | Forest Recreation Ground | 92 | 522 | 95 | 0.0480 | 5.6% | 6 | 0.23 |
| Wollaton Park | Hillside for Gatehouse Lodge | 87 | 516 | 84 | 0.0475 | 5.6% | 6 | 0.26 |
| Clifton | Clifton Lane, Fabis Drive | 87 | 496 | 8 | 0.0462 | 5.4% | 5 | 0.20 |
| Lenton Abbey / Beeston | High Road, Bridge Avenue | 71 | 473 | 29 | 0.0440 | 5.2% | 3 | 0.03 |
| The Meadows / Wilford | Trent Bridge, Victoria Embknt | 53 | 339 | 131 | 0.0316 | 3.7% | 5 | 0.18 |
| Gedling | Newton Road | 75 | 314 | 38 | 0.0297 | 3.5% | 3 | 0.08 |
| Bramcote / Chilwell | Cator Lane Top | 52 | 233 | 9 | 0.0223 | 2.6% | 2 | 0.00 |
| Bingham | Main Street (2) | 60 | 185 | 5 | 0.0178 | 2.1% | 4 | 0.17 |
| Wollaton Vale | Tremayne Road | 34 | 165 | 25 | 0.0159 | 1.9% | 4 | 0.08 |
| Cotgrave / Cropwell Bishop | Etheldene | 49 | 142 | 3 | 0.0137 | 1.6% | 2 | 0.00 |
| Calverton / Lambley | Westfields Lane | 49 | 135 | 2 | 0.0130 | 1.5% | 2 | 0.03 |
| Southwell | War Memorial | 57 | 134 | 3 | 0.0129 | 1.5% | 3 | 0.11 |
| Ruddington | Landmere Lane | 24 | 107 | 3 | 0.0104 | 1.2% | 2 | 0.00 |
| Newark on Trent / Balderton | Belvoir Road | 29 | 61 | 1 | 0.0059 | 0.7% | 1 | 0.00 |
| East Leake / Stanford on Soar | Nottingham Road (5) | 37 | 57 | 1 | 0.0055 | 0.7% | 1 | 0.00 |

Full tables: `quotient_nodes.csv` (vertices) and `quotient_edges.csv` (edges, with bus links, walk-only links, buses a day and merge gains).
