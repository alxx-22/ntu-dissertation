"""
merge_radius.py - why same-name stop points are merged within 35 m, and how much the radius matters.

A stop "point" is one pole in the timetable. Where a road has a stop on each side, the two poles usually share
a name, and a passenger thinks of them as one place. nottnet.merge_stops joins points with the same name that
lie within MERGE_RADIUS_M of each other (union-find, so a chain of close points becomes one stop).

  Part A  For every point served on the study day that shares its name with another served point: the
          distance to the nearest point with the same name. Its median is what MERGE_RADIUS_M is based on.
  Part B  The bus graph built with other radii (0 = no merging): stops, links, degrees, clustering,
          triangles, diameter and mean shortest path (in stops).

Outputs (in --out): nearest_same_name.csv, radius_sweep.csv, results.json, summary.md.

Run from the Dissertation folder:
  .venv/bin/python -I code/merge_radius.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --out outputs/merge_radius
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import networkx as nx
import numpy as np
import pandas as pd

import nottnet as nn

RADII = (0, 35, 50, 75, 100, 150, 200)


def nearest_same_name(points: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for name, grp in points.groupby("stop_name"):
        if len(grp) < 2:
            continue
        lat, lon = grp["stop_lat"].to_numpy(), grp["stop_lon"].to_numpy()
        D = np.array([nn.haversine_m(lat[i], lon[i], lat, lon) for i in range(len(grp))])
        np.fill_diagonal(D, np.inf)
        rows += [{"stop_id": sid, "stop_name": name, "nearest_same_name_m": d} for sid, d in zip(grp["stop_id"], D.min(axis=1))]
    return pd.DataFrame(rows)


def graph_at(g: dict, trips, radius_m: float) -> nx.Graph:
    s2n, _ = nn.merge_stops(g["stops"], radius_m)
    pairs = nn._consecutive_pairs(g, trips, s2n)
    G = nx.Graph()
    G.add_edges_from(zip(pairs["node"], pairs["next_node"]))
    G.remove_edges_from(nx.selfloop_edges(G))
    return G


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    g = nn.load_gtfs(a.gtfs)
    trips = nn.active_trip_ids(g, a.date)
    st = g["stop_times"]
    used = set(st.loc[st["trip_id"].isin(trips), "stop_id"])
    points = g["stops"][g["stops"]["stop_id"].isin(used)]

    # A. nearest same-name distances
    near = nearest_same_name(points)
    near.to_csv(out / "nearest_same_name.csv", index=False)
    d = near["nearest_same_name_m"].to_numpy()
    caps = {}
    for cap in (None, 500, 200):
        x = d if cap is None else d[d <= cap]
        caps["no cap" if cap is None else f"partners within {cap} m"] = {
            "points": int(len(x)), "median_m": float(np.median(x)),
            "quartiles_m": [float(np.percentile(x, 25)), float(np.percentile(x, 75))]}

    # B. the graph at each radius
    rows = []
    for r in RADII:
        G = graph_at(g, trips, float(r))
        H = G.subgraph(max(nx.connected_components(G), key=len))
        deg = np.array([k for _, k in G.degree()])
        rows.append({"radius_m": r, "stops": G.number_of_nodes(), "links": G.number_of_edges(), "mean_degree": deg.mean(),
                     "share_degree_2": (deg == 2).mean(), "clustering": nx.average_clustering(G),
                     "triangles": sum(nx.triangles(G).values()) // 3, "pieces": nx.number_connected_components(G),
                     "diameter": nx.diameter(H), "mean_path": nx.average_shortest_path_length(H)})
        print(f"radius {r} m: {rows[-1]['stops']} stops, {rows[-1]['links']} links", flush=True)
    sweep = pd.DataFrame(rows)
    sweep.to_csv(out / "radius_sweep.csv", index=False)

    res = {"date": a.date, "points_served": int(len(points)), "points_sharing_a_name": int(len(near)),
           "merge_radius_used_m": nn.MERGE_RADIUS_M, "nearest_same_name": caps, "sweep": rows}
    (out / "results.json").write_text(json.dumps(res, indent=2, default=float))

    c = caps["no cap"]
    lines = [
        "# Merging same-name stop points: the radius",
        "",
        f"Written by `code/merge_radius.py`. {len(points):,} stop points are served on {a.date}; {len(near):,} of them share "
        f"their name with another served point.",
        "",
        "## A. Distance from each point to the nearest point with the same name",
        "",
        "| Points counted | Points | Median | Quartiles |",
        "| --- | --- | --- | --- |",
        *[f"| {k} | {v['points']:,} | {v['median_m']:.1f} m | {v['quartiles_m'][0]:.0f}–{v['quartiles_m'][1]:.0f} m |" for k, v in caps.items()],
        "",
        f"The merge radius, {nn.MERGE_RADIUS_M:.0f} m, is about the median ({c['median_m']:.1f} m): it joins stops that face "
        "each other across a road and keeps staggered or distant same-name points apart.",
        "",
        "## B. The bus graph at other radii",
        "",
        "| Radius | Stops | Links | Mean degree | Degree 2 | Clustering | Triangles | Diameter | Mean path |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        *[f"| {'no merging' if r['radius_m'] == 0 else str(r['radius_m']) + ' m'}{' (used)' if r['radius_m'] == nn.MERGE_RADIUS_M else ''} | "
          f"{r['stops']:,} | {r['links']:,} | {r['mean_degree']:.2f} | {r['share_degree_2']:.0%} | {r['clustering']:.3f} | "
          f"{r['triangles']} | {r['diameter']} | {r['mean_path']:.1f} |" for r in rows],
        "",
        "Clustering grows with the radius, because merging the two sides of a road closes loops; the diameter and the "
        "mean path hardly change once same-name points facing each other are joined.",
        "",
    ]
    (out / "summary.md").write_text("\n".join(lines))
    print("wrote", out)


if __name__ == "__main__":
    main()
