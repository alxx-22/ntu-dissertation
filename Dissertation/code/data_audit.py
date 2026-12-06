"""
data_audit.py - what the NCT timetable contains beyond stops, and four quick checks behind the research guide.

Run from the Dissertation folder:
    .venv\\Scripts\\python.exe -I code\\data_audit.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs --out outputs\\data_audit

Checks (weekday 25 Nov 2026 unless --date is given):
  1. Frequency: buses per hour on each directed link, and how many links are "turn up and go" (>= 6 an hour).
  2. Waiting time: expected wait for a passenger arriving at random, E[W] = E[H^2] / (2 E[H]) (the inspection
     paradox), against the wait if the same buses were evenly spaced, H/2.
  3. Planned congestion: scheduled running time between timing points in the morning peak against the evening.
  4. Chains: runs of degree-2 stops in L-space, against degree-preserving rewired copies of the same network.
  5. Vehicles: buses in service (block_id) against the most trips running at once.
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


def hm(s):
    s = int(s)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}"


def chain_stats(G):
    """Maximal runs of degree-2 nodes (connected components of the degree-2 subgraph)."""
    two = [n for n, d in G.degree() if d == 2]
    sizes = np.array([len(c) for c in nx.connected_components(G.subgraph(two))])
    both = np.mean([all(G.degree(m) == 2 for m in G[n]) for n in two])
    return {"chains": int(len(sizes)), "mean_len": float(sizes.mean()), "median_len": float(np.median(sizes)),
            "p90_len": float(np.percentile(sizes, 90)), "max_len": int(sizes.max()),
            "share_deg2_with_both_neighbours_deg2": float(both)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--merge-radius", type=float, default=nn.MERGE_RADIUS_M)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    R = {}

    g = nn.load_gtfs(a.gtfs)
    trips = nn.active_trip_ids(g, a.date)
    st = g["stop_times"]
    R["timepoint_values"] = st["timepoint"].value_counts().to_dict()
    st = st[st["trip_id"].isin(trips)].sort_values(["trip_id", "stop_sequence"])
    T = g["trips"].set_index("trip_id").loc[sorted(trips)]
    stop_to_node, nodes = nn.merge_stops(g["stops"], a.merge_radius)
    name_of = dict(zip(nodes["node"], nodes["label"]))
    R["weekday_trips"], R["weekday_stop_events"] = len(trips), len(st)

    # ---- 1-2. frequency and waiting time on directed links (all routes combined), inter-peak 10:00-15:00
    pairs = nn._consecutive_pairs(g, trips, stop_to_node)
    lo, hi = 10 * 3600, 15 * 3600
    win = pairs[(pairs["dep_s"] >= lo) & (pairs["dep_s"] < hi)]
    rows = []
    for (u, v), d in win.groupby(["node", "next_node"]):
        t = np.sort(d["dep_s"].unique())
        if len(t) < 2:
            continue
        h = np.diff(t) / 60.0
        h = h[h > 0]
        per_hour = len(t) / ((hi - lo) / 3600)
        ew = (h ** 2).sum() / (2 * h.sum())                      # inspection paradox, minutes
        even = 0.5 * (hi - lo) / 60.0 / len(t)                     # same buses evenly spaced
        rows.append({"from": name_of[u], "to": name_of[v], "per_hour": per_hour, "routes": d["route_id"].nunique(),
                     "mean_headway_min": h.mean(), "cv": h.std() / h.mean() if h.mean() else 0.0,
                     "expected_wait_min": ew, "even_wait_min": even, "wait_ratio": ew / even})
    F = pd.DataFrame(rows)
    F.to_csv(out / "link_frequency_waiting.csv", index=False)
    busy = F[F["per_hour"] >= 6]
    R["links_directed"] = len(F)
    R["share_links_turn_up_and_go"] = float((F["per_hour"] >= 6).mean())
    R["busy_links_median_wait_ratio"] = float(busy["wait_ratio"].median())
    R["busy_links_multi_route_median_wait_ratio"] = float(busy.loc[busy["routes"] >= 2, "wait_ratio"].median())
    R["busy_links_single_route_median_wait_ratio"] = float(busy.loc[busy["routes"] == 1, "wait_ratio"].median())
    R["example_irregular"] = busy.sort_values("wait_ratio", ascending=False).head(5).round(2).to_dict("records")
    R["example_busiest"] = F.sort_values("per_hour", ascending=False).head(5).round(2).to_dict("records")

    # ---- 3. planned congestion between consecutive timing points: 07:30-09:00 against 19:00-23:00
    tp = st[st["timepoint"] == "1"].copy()
    tp["node"] = tp["stop_id"].map(stop_to_node)
    tp = tp.dropna(subset=["node"])
    tp["next_node"] = tp.groupby("trip_id")["node"].shift(-1)
    tp["next_arr_s"] = tp.groupby("trip_id")["arr_s"].shift(-1)
    seg = tp.dropna(subset=["next_node"]).copy()
    seg["run_s"] = seg["next_arr_s"] - seg["dep_s"]
    seg = seg[seg["node"] != seg["next_node"]]
    am = seg[(seg["dep_s"] >= 7.5 * 3600) & (seg["dep_s"] < 9 * 3600)]
    ev = seg[(seg["dep_s"] >= 19 * 3600) & (seg["dep_s"] < 23 * 3600)]
    k = ["node", "next_node"]
    A = am.groupby(k)["run_s"].agg(["median", "size"])
    E = ev.groupby(k)["run_s"].agg(["median", "size"])
    J = A.join(E, lsuffix="_am", rsuffix="_ev", how="inner")
    J = J[(J["size_am"] >= 3) & (J["size_ev"] >= 3) & (J["median_ev"] >= 120)]
    J["ratio"] = J["median_am"] / J["median_ev"]
    J = J.reset_index()
    J["from"] = J["node"].astype(int).map(name_of)
    J["to"] = J["next_node"].astype(int).map(name_of)
    J.sort_values("ratio", ascending=False).to_csv(out / "planned_congestion_segments.csv", index=False)
    R["timing_segments_compared"] = len(J)
    R["segments_am_slower_by_25pct_or_more"] = float((J["ratio"] >= 1.25).mean())
    R["segments_median_ratio"] = float(J["ratio"].median())
    R["segments_top"] = J.sort_values("ratio", ascending=False).head(8)[["from", "to", "median_am", "median_ev", "ratio"]].round(2).to_dict("records")
    # whole trips: the same route pattern at 08:00 and 20:00
    span = st.groupby("trip_id").agg(start=("dep_s", "min"), end=("arr_s", "max"), first=("stop_id", "first"), last=("stop_id", "last"))
    span = span.join(T[["route_id", "direction_id", "block_id"]])
    span["run_min"] = (span["end"] - span["start"]) / 60
    span["pattern"] = span["route_id"] + "|" + span["direction_id"] + "|" + span["first"] + "|" + span["last"]
    am_t = span[(span["start"] >= 7.5 * 3600) & (span["start"] < 9 * 3600)].groupby("pattern")["run_min"].median()
    ev_t = span[(span["start"] >= 19 * 3600) & (span["start"] < 23 * 3600)].groupby("pattern")["run_min"].median()
    P = pd.concat([am_t.rename("am"), ev_t.rename("ev")], axis=1).dropna()
    P = P[P["ev"] >= 15]
    P["ratio"] = P["am"] / P["ev"]
    short = dict(zip(g["routes"]["route_id"], g["routes"]["route_short_name"]))
    P["route"] = [short.get(p.split("|")[0], p.split("|")[0]) for p in P.index]
    R["trip_patterns_compared"] = len(P)
    R["trip_patterns_median_ratio"] = float(P["ratio"].median())
    R["trip_patterns_top"] = P.sort_values("ratio", ascending=False).head(6).round(2).to_dict("records")

    # ---- 4. chains of degree-2 stops: real network against degree-preserving rewired copies
    L = nn.build_lspace(g, trips, stop_to_node, nodes)
    R["chains_real"] = chain_stats(L)
    rew = [chain_stats(h) for h in nn.null_samples(L, "config", 10, seed=3)]
    R["chains_rewired_mean"] = {key: float(np.mean([r[key] for r in rew])) for key in rew[0]}

    # ---- 5. vehicles: blocks in service against the most trips running at the same moment
    R["blocks_in_service"] = int(span["block_id"].nunique())
    ev_times = np.concatenate([span["start"].values, span["end"].values])
    ev_sign = np.concatenate([np.ones(len(span)), -np.ones(len(span))])
    order = np.lexsort((ev_sign, ev_times))                     # ends before starts at the same second
    running = np.cumsum(ev_sign[order])
    R["max_trips_running_at_once"] = int(running.max())
    R["time_of_max"] = hm(ev_times[order][running.argmax()])
    R["blocks_running_more_than_one_route"] = int((span.groupby("block_id")["route_id"].nunique() > 1).sum())

    (out / "audit.json").write_text(json.dumps(R, indent=2, default=str), encoding="utf-8")
    print(json.dumps(R, indent=1, default=str))


if __name__ == "__main__":
    main()
