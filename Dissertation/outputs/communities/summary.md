# Communities of the bus network

Written by `code/communities.py`. Bus network: 1,964 stops, 2,474 links (L-space). Each method was run 20 times; the table gives the best run's modularity Q, the mean ± sd over runs, and how alike the runs are.

## A. Louvain against Leiden

| Weights | Method | Best Q | Q over runs | Communities | Disconnected communities | Runs agree (mean NMI) |
| --- | --- | --- | --- | --- | --- | --- |
| None | Louvain | 0.9207 | 0.9198 ± 0.0005 | 34 | 0 | 0.862 |
| None | Leiden | 0.9245 | 0.9241 ± 0.0004 | 35 | 0 | 0.907 |
| Buses a day | Louvain | 0.9037 | 0.9021 ± 0.0006 | 32 | 0 | 0.922 |
| Buses a day | Leiden | 0.9057 | 0.9054 ± 0.0003 | 30 | 0 | 0.968 |
| 1/minutes | Louvain | 0.9386 | 0.9381 ± 0.0003 | 43 | 0 | 0.941 |
| 1/minutes | Leiden | 0.9411 | 0.9408 ± 0.0002 | 44 | 0 | 0.963 |

Agreement between Louvain and Leiden (NMI): None 0.912, Buses a day 0.923, 1/minutes 0.925.

## B. With walking links

| Walks added | Links | Louvain Q | Communities | Leiden Q | Communities | NMI with bus-only communities |
| --- | --- | --- | --- | --- | --- | --- |
| Up to 10 min (800 m) | 16,494 | 0.8701 | 25 | 0.8712 | 24 | 0.786 |
| Up to 5 min (400 m) | 5,868 | 0.9136 | 34 | 0.9140 | 35 | 0.799 |

Q falls when walking links are added because the graph becomes much denser; compare partitions by NMI, or score both partitions on the same graph: on the bus + 10-min walking graph the bus-only communities score Q = 0.686; on the bus + 5-min walking graph the bus-only communities score Q = 0.783.

## C. Directed (Louvain, directed modularity)

| Graph | Arcs | Best directed Q | Communities | NMI with undirected communities | Directed Q of the undirected communities |
| --- | --- | --- | --- | --- | --- |
| bus | 2,687 | 0.9146 | 31 | 0.842 | 0.9126 |
| bus plus walk 10min | 32,849 | 0.8707 | 27 | 0.940 | 0.8701 |

## D. Regions of the city

Each stop is placed by its nearest LSOA population-weighted centre (median 257 m away), which gives its local authority district (2024) and its MSOA.

Q = (share of links inside parts) − (share expected by chance, Σ(d_c/2m)²). The last Q column is the most a partition with these part sizes could score, if no link crossed a boundary.

| Partition | Parts | Links inside | Expected by chance | Q (bus links) | Q if no link crossed | Q (bus + 10-min walks) | NMI with Louvain communities | ARI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Louvain communities (bus links) | 34 | 0.956 | 0.036 | 0.9207 | 0.964 | 0.6862 | 1.000 | 1.000 |
| Leiden communities (bus links) | 35 | 0.957 | 0.032 | 0.9245 | 0.968 | 0.6906 | 0.912 | 0.805 |
| Local authority districts | 7 | 0.968 | 0.331 | 0.6369 | 0.669 | 0.5179 | 0.445 | 0.100 |
| Census areas (MSOAs, 2021) | 83 | 0.774 | 0.015 | 0.7592 | 0.985 | 0.6130 | 0.731 | 0.327 |
| k-means clusters of stop positions, k = 7 | 7 | 0.977 | 0.206 | 0.7710 | 0.794 | 0.7121 | 0.579 | 0.202 |
| k-means clusters of stop positions, k = 34 | 34 | 0.915 | 0.044 | 0.8711 | 0.956 | 0.8301 | 0.752 | 0.475 |
| k-means clusters of stop positions, k = 83 | 83 | 0.850 | 0.017 | 0.8334 | 0.983 | 0.7572 | 0.747 | 0.344 |
| NCT colour corridors (route branding) | 16 | 0.873 | 0.105 | 0.7683 | 0.895 | 0.4896 | 0.570 | 0.187 |

Each district's share of the modularity, Q_c = l_c/m − (d_c/2m)², is in `district_contributions.csv`.

## E. Commuting communities (census 2011, journeys to work between MSOAs)

84 MSOAs contain at least one stop (nearest MSOA centre). Flows within one MSOA are left out.

**Bus commuters** (32,899 journeys): Louvain finds 5 communities (Q = 0.107; Leiden agrees, NMI 0.97).

| Comparison over stops | NMI |
| --- | --- |
| Commuting communities against bus communities (34) | 0.471 |
| … against bus communities with the same number of parts (resolution 0.04) | 0.461 |
| … against local authority districts | 0.562 |
| … against k-means regions with the same number of parts | 0.417 |
| Bus communities (same number of parts) against those k-means regions | 0.388 |

Modularity on the bus graph: commuting communities 0.697, bus communities of the same size 0.747, k-means 0.606. On the commuting graph: commuting communities 0.107; bus communities, each MSOA taking the community of most of its stops, -0.026 (34 communities) and 0.047 (same number of parts).

**All commuters** (161,497 journeys): Louvain finds 4 communities (Q = 0.223; Leiden agrees, NMI 0.96).

| Comparison over stops | NMI |
| --- | --- |
| Commuting communities against bus communities (34) | 0.437 |
| … against bus communities with the same number of parts (resolution 0.04) | 0.532 |
| … against local authority districts | 0.546 |
| … against k-means regions with the same number of parts | 0.544 |
| Bus communities (same number of parts) against those k-means regions | 0.391 |

Modularity on the bus graph: commuting communities 0.627, bus communities of the same size 0.715, k-means 0.591. On the commuting graph: commuting communities 0.223; bus communities, each MSOA taking the community of most of its stops, 0.081 (34 communities) and 0.184 (same number of parts).

