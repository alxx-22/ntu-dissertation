"""
network_build.py - shared loader for the presentation analyses (null_models.py, communities.py).

Reads the bus network that network_metrics.py saved (outputs/network_metrics: the undirected and directed L-space
graphs and the 10-minute walking links), so the new analyses use exactly the same stops and links, and gives every
bus link a realistic scheduled time.

Why the times need work: the GTFS timetable gives times to the whole minute, so consecutive stops often show the
same minute. Taking each link's median over trips, about a fifth of the links get 0 s and most are exact minutes.
Zero-time links act as free shortcuts in shortest paths.

The fix, trip by trip:
  * Walk along the trip with cumulative road distance x (from the route shapes) and cumulative timetable time T.
  * Runs of consecutive stops that show the same minute form a "plateau". Assume the rounded minute is right at the
    plateau's middle (in road distance), which is symmetric whether the timetable rounded up, down or to nearest.
  * Join the plateau middles with straight lines in (x, T) and read off the time at every stop (extending the end
    pieces at the neighbouring speed). Each link's time is the difference.
So each trip keeps its total time to within the rounding, and within each stretch time is shared in proportion to
road distance, i.e. constant speed between plateau middles. A link's smoothed time is its median over all trips.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import networkx as nx
import numpy as np
import pandas as pd

import nottnet as nn

WALK_M_PER_MIN = 80.0                                          # 4.8 km/h, so 10 minutes = 800 m


def load_saved_graphs(metrics_dir) -> tuple[nx.Graph, nx.DiGraph, pd.DataFrame]:
    """The undirected (U) and directed (D) bus graphs and the walking links saved by network_metrics.py."""
    metrics_dir = Path(metrics_dir)
    U = nx.read_graphml(metrics_dir / "bus_undirected.graphml", node_type=int)
    D = nx.read_graphml(metrics_dir / "bus_directed.graphml", node_type=int)
    W = pd.read_csv(metrics_dir / "walking_links_10min.csv")
    return U, D, W


def _trip_times(x: np.ndarray, T: np.ndarray) -> np.ndarray | None:
    """Smoothed cumulative times at the stops of one trip (see module docstring)."""
    start = np.flatnonzero(np.r_[True, np.diff(T) > 0])           # first stop of each plateau
    end = np.r_[start[1:] - 1, len(T) - 1]
    xa, Ta = (x[start] + x[end]) / 2, T[start]
    if len(xa) < 2:
        return None                                               # whole trip shows one minute: no information
    Tt = np.interp(x, xa, Ta)
    lo, hi = x < xa[0], x > xa[-1]
    Tt[lo] = Ta[0] + (x[lo] - xa[0]) * (Ta[1] - Ta[0]) / (xa[1] - xa[0])
    Tt[hi] = Ta[-1] + (x[hi] - xa[-1]) * (Ta[-1] - Ta[-2]) / (xa[-1] - xa[-2])
    return Tt


def smoothed_link_times(gtfs, date, D: nx.DiGraph, merge_radius_m: float = nn.MERGE_RADIUS_M) -> tuple[dict, dict]:
    """Median smoothed scheduled time (s) of every directed bus link, plus diagnostics."""
    g = nn.load_gtfs(gtfs)
    trips = nn.active_trip_ids(g, date)
    s2n, _ = nn.merge_stops(g["stops"], merge_radius_m)
    pairs = nn._consecutive_pairs(g, trips, s2n).sort_values(["trip_id", "stop_sequence"])
    road = {(u, v): d["road_m"] for u, v, d in D.edges(data=True)}
    pairs["road_m"] = [road.get((u, v), np.nan) for u, v in zip(pairs["node"], pairs["next_node"])]
    missing = int(pairs["road_m"].isna().sum())
    rec_u, rec_v, rec_t = [], [], []
    skipped = 0
    for _, grp in pairs.groupby("trip_id", sort=False):
        if grp["road_m"].isna().any():
            skipped += 1
            continue
        x = np.r_[0.0, np.cumsum(grp["road_m"].values)]
        T = np.r_[0.0, np.cumsum(grp["time_s"].values.astype(float))]
        Tt = _trip_times(x, T)
        if Tt is None:
            skipped += 1
            continue
        rec_u.append(grp["node"].values)
        rec_v.append(grp["next_node"].values)
        rec_t.append(np.diff(Tt))
    df = pd.DataFrame({"u": np.concatenate(rec_u), "v": np.concatenate(rec_v), "t": np.concatenate(rec_t)})
    med = df.groupby(["u", "v"])["t"].median()
    times = {(int(u), int(v)): max(float(t), 1.0) for (u, v), t in med.items()}
    raw = np.array([d["time_s"] for _, _, d in D.edges(data=True)])
    new = np.array([times.get((u, v), d["time_s"]) for u, v, d in D.edges(data=True)])
    road_m = np.array([d["road_m"] for _, _, d in D.edges(data=True)])
    info = {"trips": len(trips), "trips_skipped": skipped, "pairs_without_road_distance": missing,
            "links_without_smoothed_time": int(sum((u, v) not in times for u, v in D.edges)),
            "share_links_raw_time_zero": float((raw <= 1).mean()),
            "share_links_smoothed_time_under_10s": float((new < 10).mean()),
            "median_raw_s": float(np.median(raw)), "median_smoothed_s": float(np.median(new)),
            "median_speed_kmh_smoothed": float(np.median(road_m / new * 3.6)),
            "speed_kmh_5th_95th_smoothed": [float(v) for v in np.percentile(road_m / new * 3.6, [5, 95])],
            "links_over_80kmh_smoothed": int((road_m / new * 3.6 > 80).sum()),       # timetable or shape oddities
            "links_under_3kmh_smoothed": int((road_m / new * 3.6 < 3).sum()),        # timing points with layover time
            "total_link_minutes_raw": float(raw.sum() / 60), "total_link_minutes_smoothed": float(new.sum() / 60)}
    return times, info


def add_smoothed_times(U: nx.Graph, D: nx.DiGraph, times: dict) -> None:
    """Store the smoothed times as edge attribute 't_s' (undirected: the faster direction, as for time_s)."""
    for u, v, d in D.edges(data=True):
        d["t_s"] = times.get((u, v), d["time_s"])
    for u, v, d in U.edges(data=True):
        ts = [D[a][b]["t_s"] for a, b in ((u, v), (v, u)) if D.has_edge(a, b)]
        d["t_s"] = min(ts) if ts else d["time_s"]


def bus_walk_graph(D: nx.DiGraph, W: pd.DataFrame, weight: str = "t_s") -> nx.DiGraph:
    """Directed bus links (their own direction) plus walking links both ways, each with time 't_s' and 'mode'.
    Where a walk is faster than the bus link between the same two stops, the walk is kept (as network_metrics.py)."""
    CW = nx.DiGraph()
    CW.add_nodes_from(D.nodes(data=True))
    for u, v, d in D.edges(data=True):
        CW.add_edge(u, v, t_s=d[weight], mode="bus", trips=d["trips"])
    for r in W.itertuples():
        t = r.walk_m / WALK_M_PER_MIN * 60
        for u, v in ((int(r.u), int(r.v)), (int(r.v), int(r.u))):
            if u in CW and v in CW and (not CW.has_edge(u, v) or CW[u][v]["t_s"] > t):
                CW.add_edge(u, v, t_s=t, mode="walk", trips=CW[u][v]["trips"] if CW.has_edge(u, v) else 0)
    return CW


def to_ig(G, directed: bool, keys=()) -> tuple[ig.Graph, list]:
    nodes = list(G.nodes)
    idx = {n: i for i, n in enumerate(nodes)}
    h = ig.Graph(n=len(nodes), edges=[(idx[u], idx[v]) for u, v in G.edges], directed=directed)
    for k in keys:
        h.es[k] = [float(G[u][v][k]) for u, v in G.edges]
    return h, nodes
