# Communities of the bus network

Written by `code/communities.py`. Bus network: 1,496 stops, 1,911 links (L-space). Each method was run 20 times; the table gives the best run's modularity Q, the mean ± sd over runs, and how alike the runs are.

## A. Louvain against Leiden

| Weights | Method | Best Q | Q over runs | Communities | Disconnected communities | Runs agree (mean NMI) |
| --- | --- | --- | --- | --- | --- | --- |
| None | Louvain | 0.9274 | 0.9261 ± 0.0008 | 34 | 0 | 0.896 |
| None | Leiden | 0.9292 | 0.9288 ± 0.0002 | 37 | 0 | 0.939 |
| Buses a day | Louvain | 0.9040 | 0.9032 ± 0.0005 | 34 | 0 | 0.951 |
| Buses a day | Leiden | 0.9047 | 0.9043 ± 0.0002 | 32 | 0 | 0.957 |
| 1/minutes | Louvain | 0.9396 | 0.9390 ± 0.0003 | 44 | 0 | 0.946 |
| 1/minutes | Leiden | 0.9415 | 0.9411 ± 0.0003 | 43 | 0 | 0.964 |

Agreement between Louvain and Leiden (NMI): None 0.893, Buses a day 0.921, 1/minutes 0.933.

## B. With walking links

| Walks added | Links | Louvain Q | Communities | Leiden Q | Communities | NMI with bus-only communities |
| --- | --- | --- | --- | --- | --- | --- |
| Up to 10 min (800 m) | 10,212 | 0.8531 | 22 | 0.8538 | 22 | 0.789 |
| Up to 5 min (400 m) | 3,834 | 0.8865 | 35 | 0.8874 | 34 | 0.841 |

Q falls when walking links are added because the graph becomes much denser; compare partitions by NMI, or score both partitions on the same graph: on the bus + 10-min walking graph the bus-only communities score Q = 0.669; on the bus + 5-min walking graph the bus-only communities score Q = 0.757.

## C. Directed (Louvain, directed modularity)

| Graph | Arcs | Best directed Q | Communities | NMI with undirected communities | Directed Q of the undirected communities |
| --- | --- | --- | --- | --- | --- |
| bus | 2,670 | 0.9157 | 30 | 0.847 | 0.9129 |
| bus plus walk 10min | 20,348 | 0.8525 | 23 | 0.985 | 0.8524 |

## D. Regions of the city

Each stop is placed by its nearest LSOA population-weighted centre (median 261 m away), which gives its local authority district (2024) and its MSOA.

Q = (share of links inside parts) − (share expected by chance, Σ(d_c/2m)²). The last Q column is the most a partition with these part sizes could score, if no link crossed a boundary.

| Partition | Parts | Links inside | Expected by chance | Q (bus links) | Q if no link crossed | Q (bus + 10-min walks) | NMI with Louvain communities | ARI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Louvain communities (bus links) | 34 | 0.962 | 0.035 | 0.9274 | 0.965 | 0.6687 | 1.000 | 1.000 |
| Leiden communities (bus links) | 37 | 0.961 | 0.032 | 0.9292 | 0.968 | 0.6617 | 0.893 | 0.724 |
| Local authority districts | 7 | 0.968 | 0.331 | 0.6370 | 0.669 | 0.5011 | 0.487 | 0.115 |
| Census areas (MSOAs, 2021) | 83 | 0.774 | 0.016 | 0.7581 | 0.984 | 0.5945 | 0.750 | 0.362 |
| k-means clusters of stop positions, k = 7 | 7 | 0.974 | 0.202 | 0.7717 | 0.798 | 0.6998 | 0.560 | 0.196 |
| k-means clusters of stop positions, k = 34 | 34 | 0.915 | 0.044 | 0.8716 | 0.956 | 0.7976 | 0.747 | 0.451 |
| k-means clusters of stop positions, k = 83 | 83 | 0.857 | 0.019 | 0.8372 | 0.981 | 0.7573 | 0.768 | 0.394 |
| NCT colour corridors (route branding) | 16 | 0.853 | 0.107 | 0.7465 | 0.893 | 0.4354 | 0.580 | 0.197 |

Each district's share of the modularity, Q_c = l_c/m − (d_c/2m)², is in `district_contributions.csv`.

## E. Commuting communities (census 2011, journeys to work between MSOAs)

84 MSOAs contain at least one stop (nearest MSOA centre). Flows within one MSOA are left out.

**Bus commuters** (32,899 journeys): Louvain finds 5 communities (Q = 0.107; Leiden agrees, NMI 0.97).

| Comparison over stops | NMI |
| --- | --- |
| Commuting communities against bus communities (34) | 0.477 |
| … against bus communities with the same number of parts (resolution 0.03) | 0.519 |
| … against local authority districts | 0.559 |
| … against k-means regions with the same number of parts | 0.408 |
| Bus communities (same number of parts) against those k-means regions | 0.368 |

Modularity on the bus graph: commuting communities 0.696, bus communities of the same size 0.771, k-means 0.602. On the commuting graph: commuting communities 0.107; bus communities, each MSOA taking the community of most of its stops, -0.029 (34 communities) and 0.054 (same number of parts).

**All commuters** (161,497 journeys): Louvain finds 4 communities (Q = 0.223; Leiden agrees, NMI 0.96).

| Comparison over stops | NMI |
| --- | --- |
| Commuting communities against bus communities (34) | 0.451 |
| … against bus communities with the same number of parts (resolution 0.02) | 0.488 |
| … against local authority districts | 0.549 |
| … against k-means regions with the same number of parts | 0.548 |
| Bus communities (same number of parts) against those k-means regions | 0.403 |

Modularity on the bus graph: commuting communities 0.628, bus communities of the same size 0.713, k-means 0.587. On the commuting graph: commuting communities 0.223; bus communities, each MSOA taking the community of most of its stops, 0.073 (34 communities) and 0.166 (same number of parts).

