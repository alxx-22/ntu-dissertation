# NCT's colour lines against the communities and the commuting zones

Written by `code/colour_lines.py`. Each stop takes the colour of the route that calls there most often, so NCT's branding becomes a partition of the 1,496 stops: 15 colours plus one class for the 393 stops whose main route has no colour (county and Centrebus routes, and some NCT routes). The colour words describe the colour codes in the timetable; they are not NCT's official names. Communities are the unweighted Louvain communities of `communities.py` (34, Q = 0.927).

## 1. Every partition, scored on the same bus graph

Q = (share of links inside the parts) − (share expected by chance, Σ(d_c/2m)²). "Q if no link crossed" is the most a partition with these part sizes could score.

| Partition | Parts | Links inside | Expected by chance | Q | Q weighted by buses a day | Q if no link crossed | NMI with the communities | ARI | NMI with the colour lines | NMI with the commuting zones | NMI with the catchments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Louvain communities (the network's own) | 34 | 0.962 | 0.035 | 0.927 | 0.883 | 0.965 | 1.00 | 1.00 | 0.58 | 0.48 | 0.73 |
| Louvain forced to 16 communities | 16 | 0.979 | 0.071 | 0.908 | 0.870 | 0.929 | 0.84 | 0.57 | 0.58 | 0.49 | 0.70 |
| Louvain communities weighted by buses a day | 34 | 0.931 | 0.038 | 0.893 | 0.904 | 0.962 | 0.81 | 0.56 | 0.64 | 0.47 | 0.72 |
| k-means, 34 regions (plain distance) | 34 | 0.915 | 0.044 | 0.872 | 0.836 | 0.956 | 0.75 | 0.45 | 0.50 | 0.49 | 0.71 |
| k-means, 16 regions (plain distance) | 16 | 0.950 | 0.097 | 0.853 | 0.790 | 0.903 | 0.70 | 0.36 | 0.46 | 0.55 | 0.67 |
| Catchments of the workplace destinations | 34 | 0.890 | 0.059 | 0.831 | 0.807 | 0.941 | 0.73 | 0.39 | 0.51 | 0.49 | 1.00 |
| NCT colour lines, each uncoloured route on its own | 36 | 0.837 | 0.054 | 0.784 | 0.807 | 0.946 | 0.67 | 0.32 | 0.89 | 0.41 | 0.58 |
| Louvain forced to 5 communities | 5 | 0.992 | 0.221 | 0.771 | 0.731 | 0.779 | 0.59 | 0.21 | 0.43 | 0.52 | 0.54 |
| Census areas (MSOAs) | 83 | 0.774 | 0.016 | 0.758 | 0.712 | 0.984 | 0.75 | 0.36 | 0.51 | 0.47 | 0.71 |
| NCT colour lines | 16 | 0.853 | 0.107 | 0.746 | 0.803 | 0.893 | 0.58 | 0.20 | 1.00 | 0.33 | 0.51 |
| Bus-commuting zones (2011 census flows) | 5 | 0.943 | 0.247 | 0.696 | 0.635 | 0.753 | 0.48 | 0.15 | 0.33 | 1.00 | 0.49 |
| Local authority districts | 7 | 0.968 | 0.331 | 0.637 | 0.479 | 0.669 | 0.49 | 0.11 | 0.30 | 0.56 | 0.49 |
| k-means, 5 regions | 5 | 0.982 | 0.380 | 0.602 | 0.528 | 0.620 | 0.43 | 0.09 | 0.28 | 0.41 | 0.42 |

For reference, the best Q that Louvain finds in random graphs: 0.711 (G(n, m)) and 0.767 (configuration model, edge swaps), from `outputs/null_models/`.

## 2. What it shows

- **The colour lines are a weaker split than the communities, and weaker than plain distance.** With 16 parts each, the colour lines score Q = 0.746, k-means regions 0.853 and Louvain forced to 16 communities 0.908. Of the colour lines' links, 85.3% are inside a line (communities: 96.2%), and chance alone would put 10.7% inside (communities: 3.5%), because the lines are fewer and bigger. Weighted by buses a day the colour lines score 0.803.
- **They agree with the communities only partly:** NMI 0.58 (ARI 0.20). On the 1,103 stops that are on a colour line the NMI is 0.64, against 0.68 for k-means regions with the same number of parts.
- **Where the lines meet.** 280 links join two colour lines, against 72 between communities. 24% of them are within 1 km of the centre, three times the share of all links there (8%): every line runs into the centre, so the lines meet there, while the communities put the centre in its own communities. The rest are out in the suburbs, where lines share roads or branch; 29% of all the links between lines touch a stop whose main route has no colour.
- **A fairer version of the branding.** Giving each uncoloured route its own class instead of one big "no colour" class: 36 parts, Q = 0.784, NMI with the communities 0.67. Still below plain distance.
- **Weighted by buses a day** (as in the first look of 29 November), the colour lines score 0.803, against 0.904 for the communities found on that weighted graph and 0.790 for the 16 k-means regions. The busiest links run inside lines, so the branding fits where the buses run better than it fits the shape of the network; NMI with those communities 0.64.
- **Lines are split, communities are mixed.** 12 of the 15 colours have at least 5 stops in each of 3 or more communities: a line's branches on different sides of the city fall into different communities. 21 of the 34 communities have at least 5 stops on each of 2 or more lines.
- **Commuting zones.** The 2011 census bus-commuting zones (5 parts) score Q = 0.696 on the bus graph, against 0.771 for Louvain forced to 5 communities and 0.602 for 5 k-means regions. Their NMI is 0.33 with the colour lines and 0.48 with the communities. The catchments of the official workplace destinations score 0.831 (NMI with the colour lines 0.51).

## 3. Each colour line across the communities

Effective number of communities = 1/Σp², where p is the share of the line's stops in each community (1 if the whole line is in one community).

| Line | Routes | Stops | Main community | Share in it | Communities with 5+ of its stops | Effective number of communities | Q_c |
| --- | --- | --- | --- | --- | --- | --- | --- |
| no colour | 21 routes | 393 | Bingham | 18% | 16 | 11.4 | 0.1640 |
| green | 5–11 | 144 | Lady Bay | 33% | 5 | 4.1 | 0.0752 |
| navy | 1, 4, 48, 49 | 123 | East Leake / Stanford on Soar | 29% | 5 | 4.4 | 0.0699 |
| orange | 34–36 | 108 | Chilwell / Bramcote | 19% | 7 | 6.9 | 0.0558 |
| lilac | 25–27 | 96 | Carlton / Bakersfield | 30% | 5 | 4.5 | 0.0488 |
| turquoise | 77–79 | 93 | Bilborough | 33% | 5 | 4.4 | 0.0477 |
| lime | 56, 58, 59 | 82 | Woodthorpe / Arnold | 43% | 4 | 3.0 | 0.0467 |
| yellow | 68–71 | 82 | Bulwell | 63% | 3 | 2.1 | 0.0428 |
| blue | 39–42 | 64 | St Ann's / Mapperley | 50% | 2 | 2.2 | 0.0361 |
| red | 43, 44 | 60 | Bakersfield / Sneinton | 35% | 4 | 3.7 | 0.0329 |
| pink | 28, 30 | 59 | Wollaton Park / Beechdale | 37% | 4 | 3.6 | 0.0337 |
| grey | 53, A2 | 53 | Bilborough | 25% | 5 | 5.2 | 0.0235 |
| purple | 87–89 | 52 | Bestwood Park Estate / Top Valley | 73% | 3 | 1.8 | 0.0280 |
| brown | 15–17 | 47 | Highbury Vale | 51% | 3 | 2.9 | 0.0232 |
| sea blue | 901, 903 | 20 | Dunkirk | 55% | 2 | 2.0 | 0.0082 |
| sky blue | 45 | 20 | Netherfield | 50% | 2 | 2.6 | 0.0098 |

## 4. Each community across the lines

| Community (nearest place) | Stops | Main line | Share on it | Lines with 5+ of its stops | Effective number of lines |
| --- | --- | --- | --- | --- | --- |
| Lady Bay | 82 | green | 57% | 2 | 2.0 |
| Clifton | 81 | navy | 40% | 5 | 3.9 |
| City centre | 80 | navy | 28% | 5 | 4.9 |
| Bilborough | 75 | turquoise | 41% | 4 | 3.5 |
| Bingham | 70 | no colour | 100% | 1 | 1.0 |
| Bestwood Park Estate / Top Valley | 61 | purple | 62% | 3 | 2.2 |
| Bulwell | 58 | yellow | 90% | 1 | 1.2 |
| Southwell | 55 | lilac | 51% | 2 | 2.0 |
| Bell's Lane Estate | 52 | turquoise | 46% | 3 | 2.7 |
| Dunkirk | 48 | orange | 40% | 4 | 3.5 |
| Lenton Abbey / Wollaton Vale | 45 | orange | 44% | 3 | 2.7 |
| Woodthorpe / Arnold | 45 | lime | 78% | 2 | 1.6 |
| Calverton / Woodborough | 44 | no colour | 100% | 1 | 1.0 |
| Ruddington / Compton Acres | 43 | green | 95% | 1 | 1.1 |
| Wollaton Park / Beechdale | 43 | pink | 51% | 3 | 2.6 |
| Sherwood | 41 | lime | 27% | 5 | 4.6 |
| Arnold / Redhill | 40 | lime | 72% | 2 | 1.8 |
| Netherfield | 39 | lilac | 46% | 3 | 2.9 |
| Newark on Trent | 39 | no colour | 100% | 1 | 1.0 |
| Beeston / Beeston Rylands | 38 | no colour | 71% | 2 | 1.7 |
| West Bridgford | 38 | green | 74% | 2 | 1.6 |
| East Leake / Stanford on Soar | 37 | navy | 97% | 1 | 1.1 |
| City centre / Sneinton | 34 | red | 50% | 2 | 3.1 |
| St Ann's / Mapperley | 32 | blue | 100% | 1 | 1.0 |
| Carlton / Bakersfield | 31 | lilac | 94% | 1 | 1.1 |
| Mapperley | 31 | no colour | 90% | 1 | 1.2 |
| Highbury Vale | 31 | brown | 77% | 2 | 1.5 |
| City centre / New Basford | 30 | yellow | 40% | 3 | 3.6 |
| Gedling | 29 | red | 41% | 3 | 2.9 |
| Chilwell / Bramcote | 28 | orange | 71% | 2 | 1.7 |
| Mapperley / Bakersfield | 28 | blue | 100% | 1 | 1.0 |
| Stapleford / Bramcote | 24 | no colour | 100% | 1 | 1.0 |
| Wilford | 23 | navy | 100% | 1 | 1.0 |
| Bakersfield / Sneinton | 21 | red | 100% | 1 | 1.0 |

Files: `partition_scores.csv`, `lines.csv`, `communities.csv`, `stop_lines.csv`, `results.json`, `fig_colour_lines_vs_communities.png`, `fig_partition_scores.png`.
