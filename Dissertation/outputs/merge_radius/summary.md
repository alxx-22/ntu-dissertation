# Merging same-name stop points: the radius

Written by `code/merge_radius.py`. 2,414 stop points are served on 20261125; 1,848 of them share their name with another served point.

## A. Distance from each point to the nearest point with the same name

| Points counted | Points | Median | Quartiles |
| --- | --- | --- | --- |
| no cap | 1,848 | 36.7 m | 19–66 m |
| partners within 500 m | 1,824 | 35.8 m | 19–64 m |
| partners within 200 m | 1,805 | 35.4 m | 18–63 m |

The merge radius, 35 m, is about the median (36.7 m): it joins stops that face each other across a road and keeps staggered or distant same-name points apart.

## B. The bus graph at other radii

| Radius | Stops | Links | Mean degree | Degree 2 | Clustering | Triangles | Diameter | Mean path |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no merging | 2,414 | 2,708 | 2.24 | 83% | 0.007 | 14 | 111 | 37.1 |
| 35 m (used) | 1,964 | 2,474 | 2.52 | 67% | 0.028 | 54 | 102 | 34.2 |
| 50 m | 1,815 | 2,325 | 2.56 | 64% | 0.041 | 74 | 102 | 34.0 |
| 75 m | 1,666 | 2,149 | 2.58 | 62% | 0.063 | 101 | 102 | 33.9 |
| 100 m | 1,588 | 2,036 | 2.56 | 62% | 0.079 | 116 | 102 | 33.9 |
| 150 m | 1,519 | 1,942 | 2.56 | 63% | 0.102 | 139 | 102 | 33.8 |
| 200 m | 1,496 | 1,911 | 2.55 | 63% | 0.107 | 143 | 102 | 33.5 |

Clustering grows with the radius, because merging the two sides of a road closes loops; the diameter and the mean path hardly change once same-name points facing each other are joined.
