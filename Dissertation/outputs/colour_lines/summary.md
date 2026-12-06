# NCT's colour lines against the communities and the commuting zones

Written by `code/colour_lines.py`. Each stop takes the colour of the route that calls there most often, so NCT's branding becomes a partition of the bus graph's stops: 15 colours plus one class for the 505 stops whose main route has no colour (county and Centrebus routes, and some NCT routes). The colour words describe the colour codes in the timetable; they are not NCT's official names. Communities are the unweighted Louvain communities of `communities.py`.

## 1. Every partition, scored on the same bus graph

Q = (share of links inside the parts) − (share expected by chance, Σ(d_c/2m)²). "Q if no link crossed" is the most a partition with these part sizes could score.

| Partition | Parts | Links inside | Expected by chance | Q | Q weighted by buses a day | Q if no link crossed | NMI with the communities | ARI | NMI with the colour lines | NMI with the commuting zones | NMI with the catchments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Louvain communities (the network's own) | 34 | 0.956 | 0.036 | 0.921 | 0.879 | 0.964 | 1.00 | 1.00 | 0.57 | 0.47 | 0.69 |
| Louvain forced to 16 communities | 16 | 0.976 | 0.075 | 0.900 | 0.861 | 0.925 | 0.79 | 0.52 | 0.57 | 0.49 | 0.66 |
| Louvain communities weighted by buses a day | 32 | 0.934 | 0.039 | 0.895 | 0.904 | 0.961 | 0.78 | 0.50 | 0.65 | 0.48 | 0.70 |
| k-means, 34 regions (plain distance) | 34 | 0.915 | 0.044 | 0.871 | 0.839 | 0.956 | 0.75 | 0.47 | 0.52 | 0.52 | 0.70 |
| k-means, 16 regions (plain distance) | 16 | 0.953 | 0.095 | 0.858 | 0.792 | 0.905 | 0.68 | 0.35 | 0.46 | 0.57 | 0.67 |
| Catchments of the workplace destinations | 34 | 0.896 | 0.060 | 0.836 | 0.806 | 0.940 | 0.69 | 0.32 | 0.52 | 0.49 | 1.00 |
| Louvain forced to 5 communities | 8 | 0.987 | 0.162 | 0.826 | 0.783 | 0.838 | 0.67 | 0.29 | 0.52 | 0.53 | 0.60 |
| NCT colour lines, each uncoloured route on its own | 37 | 0.857 | 0.053 | 0.803 | 0.814 | 0.947 | 0.66 | 0.32 | 0.89 | 0.42 | 0.58 |
| NCT colour lines | 16 | 0.873 | 0.105 | 0.768 | 0.810 | 0.895 | 0.57 | 0.19 | 1.00 | 0.34 | 0.52 |
| Census areas (MSOAs) | 83 | 0.774 | 0.015 | 0.759 | 0.712 | 0.985 | 0.73 | 0.33 | 0.52 | 0.47 | 0.70 |
| Bus-commuting zones (2011 census flows) | 5 | 0.947 | 0.250 | 0.697 | 0.636 | 0.750 | 0.47 | 0.15 | 0.34 | 1.00 | 0.49 |
| Local authority districts | 7 | 0.968 | 0.331 | 0.637 | 0.477 | 0.669 | 0.45 | 0.10 | 0.30 | 0.56 | 0.48 |
| k-means, 5 regions | 5 | 0.983 | 0.377 | 0.606 | 0.530 | 0.623 | 0.43 | 0.10 | 0.28 | 0.42 | 0.41 |

For reference, the best Q that Louvain finds in random graphs: 0.719 (G(n, m)) and 0.781 (configuration model, edge swaps), from `outputs/null_models/`.

## 2. What it shows

- **The colour lines are a weaker split than the communities, and weaker than plain distance.** With 16 parts each, the colour lines score Q = 0.768, k-means regions 0.858 and Louvain forced to 16 communities 0.900. Of the colour lines' links, 87.3% are inside a line (communities: 95.6%), and chance alone would put 10.5% inside (communities: 3.6%), because the lines are fewer and bigger. Weighted by buses a day the colour lines score 0.810.
- **They agree with the communities only partly:** NMI 0.57 (ARI 0.19). On the 1,459 stops that are on a colour line the NMI is 0.62, against 0.66 for k-means regions with the same number of parts.
- **Where the lines meet.** 313 links join two colour lines, against 108 between communities. 22% of them are within 1 km of the centre, three times the share of all links there (7%): every line runs into the centre, so the lines meet there, while the communities put the centre in its own communities. The rest are out in the suburbs, where lines share roads or branch; 29% of all the links between lines touch a stop whose main route has no colour.
- **A fairer version of the branding.** Giving each uncoloured route its own class instead of one big "no colour" class: 37 parts, Q = 0.803, NMI with the communities 0.66. Still below plain distance.
- **Weighted by buses a day** (as in the first look of 29 November), the colour lines score 0.810, against 0.904 for the communities found on that weighted graph and 0.792 for the 16 k-means regions. The busiest links run inside lines, so the branding fits where the buses run better than it fits the shape of the network; NMI with those communities 0.65.
- **Lines are split, communities are mixed.** 12 of the 15 colours have at least 5 stops in each of 3 or more communities: a line's branches on different sides of the city fall into different communities. 22 of the 34 communities have at least 5 stops on each of 2 or more lines.
- **Commuting zones.** The 2011 census bus-commuting zones (5 parts) score Q = 0.697 on the bus graph, against 0.826 for Louvain forced to 5 communities and 0.606 for 5 k-means regions. Their NMI is 0.34 with the colour lines and 0.47 with the communities. The catchments of the official workplace destinations score 0.836 (NMI with the colour lines 0.52).

## 3. Each colour line across the communities

Effective number of communities = 1/Σp², where p is the share of the line's stops in each community (1 if the whole line is in one community).

| Line | Routes | Stops | Main community | Share in it | Communities with 5+ of its stops | Effective number of communities | Q_c |
| --- | --- | --- | --- | --- | --- | --- | --- |
| no colour | 21 routes | 505 | Newark on Trent / Balderton | 11% | 16 | 13.7 | 0.1649 |
| green | 5–11 | 191 | West Bridgford / Abbey Park | 35% | 5 | 3.9 | 0.0790 |
| navy | 1, 4, 48, 49 | 152 | East Leake / Stanford on Soar | 29% | 5 | 4.3 | 0.0702 |
| orange | 34–36 | 135 | Lenton Abbey / Beeston | 23% | 8 | 7.0 | 0.0518 |
| lilac | 25–27 | 127 | Bakersfield | 32% | 6 | 4.9 | 0.0526 |
| turquoise | 77–79 | 118 | Bell's Lane Estate | 37% | 7 | 4.4 | 0.0486 |
| lime | 56, 58, 59 | 118 | Arnold | 31% | 5 | 4.1 | 0.0494 |
| yellow | 68–71 | 109 | Old Basford | 53% | 2 | 2.1 | 0.0438 |
| blue | 39–42 | 90 | City centre / Sneinton | 47% | 3 | 2.4 | 0.0391 |
| red | 43, 44 | 79 | Bakersfield | 35% | 4 | 3.5 | 0.0328 |
| purple | 87–89 | 77 | Bestwood Park Estate / Top Valley | 69% | 3 | 1.9 | 0.0316 |
| pink | 28, 30 | 75 | Bilborough | 41% | 5 | 3.8 | 0.0320 |
| brown | 15–17 | 75 | Bestwood Park Estate / Top Valley | 72% | 3 | 1.8 | 0.0323 |
| grey | 53, A2 | 68 | Bilborough | 43% | 4 | 3.4 | 0.0252 |
| sky blue | 45 | 24 | Netherfield / Gedling | 50% | 2 | 2.5 | 0.0087 |
| sea blue | 901, 903 | 21 | Clifton | 48% | 2 | 2.5 | 0.0064 |

## 4. Each community across the lines

| Community (nearest place) | Stops | Main line | Share on it | Lines with 5+ of its stops | Effective number of lines |
| --- | --- | --- | --- | --- | --- |
| Bestwood Park Estate / Top Valley | 124 | brown | 44% | 3 | 2.6 |
| City centre | 107 | green | 39% | 6 | 4.2 |
| Clifton | 99 | navy | 44% | 5 | 3.4 |
| Bilborough | 97 | pink | 32% | 4 | 3.6 |
| West Bridgford / Abbey Park | 86 | green | 78% | 2 | 1.5 |
| City centre / Sneinton | 80 | blue | 52% | 3 | 2.7 |
| Lenton Abbey / Beeston | 77 | no colour | 56% | 2 | 2.1 |
| Old Basford | 75 | yellow | 77% | 3 | 1.6 |
| Sherwood | 75 | lime | 44% | 6 | 3.9 |
| Bakersfield | 71 | lilac | 58% | 2 | 2.0 |
| Bulwell | 71 | yellow | 66% | 3 | 2.0 |
| Wollaton Park | 67 | no colour | 30% | 5 | 4.4 |
| Bramcote / Stapleford | 66 | no colour | 64% | 2 | 1.9 |
| Arnold | 61 | lime | 61% | 3 | 2.3 |
| Netherfield / Gedling | 56 | lilac | 39% | 3 | 2.9 |
| Newark on Trent / Balderton | 56 | no colour | 100% | 1 | 1.0 |
| Mapperley / Gedling | 55 | no colour | 69% | 3 | 1.9 |
| Bell's Lane Estate | 53 | turquoise | 83% | 2 | 1.4 |
| Lambley / Woodborough | 50 | no colour | 100% | 1 | 1.0 |
| Ruddington / Compton Acres | 50 | green | 92% | 1 | 1.2 |
| Radcliffe-on-Trent | 48 | no colour | 67% | 2 | 1.8 |
| Cotgrave / Cropwell Bishop | 46 | no colour | 100% | 1 | 1.0 |
| East Leake / Stanford on Soar | 45 | navy | 98% | 1 | 1.0 |
| West Bridgford / Compton Acres | 44 | green | 68% | 2 | 1.8 |
| Bingham | 42 | no colour | 100% | 1 | 1.0 |
| Bramcote Hills / Wollaton | 38 | no colour | 61% | 2 | 1.9 |
| St Ann's / Mapperley | 38 | blue | 100% | 1 | 1.0 |
| City centre / St Ann's | 34 | no colour | 50% | 3 | 3.1 |
| Woodthorpe / Arnold | 28 | lime | 86% | 1 | 1.3 |
| Wilford | 28 | navy | 100% | 1 | 1.0 |
| Southwell | 27 | lilac | 100% | 1 | 1.0 |
| Wollaton Vale | 26 | orange | 73% | 2 | 1.6 |
| Calverton | 26 | no colour | 100% | 1 | 1.0 |
| Arnold (2) | 18 | lime | 100% | 1 | 1.0 |

Files: `partition_scores.csv`, `lines.csv`, `communities.csv`, `stop_lines.csv`, `results.json`, `fig_colour_lines_vs_communities.png`, `fig_partition_scores.png`.
