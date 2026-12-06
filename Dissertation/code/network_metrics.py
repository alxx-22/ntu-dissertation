"""
network_metrics.py - follow-up to the November 2026 supervisor meeting.

Builds the NCT bus network
  * as a DIRECTED graph (one edge per direction of bus travel) and as an UNDIRECTED graph,
  * with edges weighted by ROAD distance between consecutive stops (measured along each route's shape in
    shapes.txt) and by scheduled travel time,
  * plus WALKING links between stops within a 10-minute walk (800 m at 80 m per minute), measured over the
    OpenStreetMap road and footpath network rather than in straight lines,
and computes the measures discussed: edge betweenness, standard (hop) and weighted diameters, strongly
connected components, modularity compared with NCT's colour corridors, node centralities, and the share of
residents within a 5- and 10-minute walk of a stop.

The slow set-up (timetable, road distances, walking network) is done once by prepare(); analyse() then
measures any version of the network: all operators or some (--operators NCT), and optionally only links with
at least --min-link-buses buses a day (both directions together), keeping the largest connected piece.

Run from the Dissertation folder (about a minute):
  .venv\\Scripts\\python.exe -I code\\network_metrics.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs
      --osm data\\raw\\osm_geofabrik\\nottinghamshire-latest.osm.pbf --raw data\\raw --out outputs\\network_metrics
Figures are drawn separately by network_figures.py; service_sensitivity.py compares versions of the network.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import networkx as nx
import numpy as np
import osmium
import pandas as pd
from pyproj import Transformer
from scipy import stats
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components, dijkstra
from scipy.spatial import cKDTree

import nottnet as nn

KX, KY = 111.32e3 * np.cos(np.radians(52.95)), 111.32e3      # metres per degree of longitude / latitude
WALK_M_PER_MIN = 80.0                                          # 4.8 km/h
WALK_10 = 10 * WALK_M_PER_MIN                                  # 800 m
SNAP_MAX = 200.0                                               # a stop further than this from any path is not snapped
EXCLUDE = {"motorway", "motorway_link", "bus_guideway", "busway", "construction", "proposed", "raceway",
           "abandoned", "razed", "platform", "escape", "elevator", "no"}


def xy_m(lat, lon):
    return np.column_stack([np.asarray(lon, float) * KX, np.asarray(lat, float) * KY])


def wmedian(values, weights):
    o = np.argsort(values)
    v, w = np.asarray(values, float)[o], np.asarray(weights, float)[o]
    return float(v[np.searchsorted(np.cumsum(w), 0.5 * w.sum())])


# ------------------------------------------------------------------------------ road distance along shapes
def project_monotone(S, P, C, window=600, lost=150.0):
    """Position along a route shape (metres) of each stop, moving forward only."""
    j0, out, fallbacks = 0, [], 0
    for s in S:
        j1 = min(len(P), j0 + window)
        d = np.hypot(*(P[j0:j1] - s).T)
        j = j0 + int(np.argmin(d))
        if d.min() > lost:                                     # lost the route: search the rest of the shape
            d2 = np.hypot(*(P[j0:] - s).T)
            j = j0 + int(np.argmin(d2))
            fallbacks += 1
        out.append(C[j])
        j0 = j
    return np.array(out), fallbacks


def road_distances(g, trips, gtfs, s2n):
    st = g["stop_times"]
    st = st[st["trip_id"].isin(trips)].sort_values(["trip_id", "stop_sequence"])
    shape_of = dict(zip(g["trips"]["trip_id"], g["trips"]["shape_id"]))
    stops = g["stops"].set_index("stop_id")
    sh = pd.read_csv(Path(gtfs) / "shapes.txt", dtype={"shape_id": str}).sort_values(["shape_id", "shape_pt_sequence"])
    shapes = {}
    for sid, d in sh.groupby("shape_id"):
        P = xy_m(d["shape_pt_lat"].values, d["shape_pt_lon"].values)
        shapes[sid] = (P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    patterns = st.groupby("trip_id")["stop_id"].apply(tuple)
    counts = pd.Series([(shape_of[t], seq) for t, seq in patterns.items()]).value_counts()
    rec, fallbacks, nonpos = {}, 0, 0
    for (sid, seq), n_trips in counts.items():
        S = xy_m(stops.loc[list(seq), "stop_lat"].values, stops.loc[list(seq), "stop_lon"].values)
        if sid not in shapes or np.isnan(S).any():
            continue
        pos, fb = project_monotone(S, *shapes[sid])
        fallbacks += fb
        for a, b, d in zip(seq[:-1], seq[1:], np.diff(pos)):
            u, v = s2n.get(a), s2n.get(b)
            if u is None or v is None or u == v:
                continue
            if d <= 0:
                nonpos += 1
                continue
            rec.setdefault((int(u), int(v)), []).append((d, n_trips))
    road = {k: wmedian([d for d, _ in r], [w for _, w in r]) for k, r in rec.items()}
    return road, {"patterns": int(len(counts)), "projection_fallbacks": int(fallbacks), "non_positive_segments": int(nonpos)}


# ------------------------------------------------------------------------------ OpenStreetMap walking network
class WalkWays(osmium.SimpleHandler):
    def __init__(self, bbox):
        super().__init__()
        self.lat0, self.lat1, self.lon0, self.lon1 = bbox
        self.idx, self.lat, self.lon, self.a, self.b = {}, [], [], [], []

    def _node(self, ref, la, lo):
        i = self.idx.get(ref)
        if i is None:
            i = self.idx[ref] = len(self.lat)
            self.lat.append(la)
            self.lon.append(lo)
        return i

    def way(self, w):
        t = w.tags
        hw = t.get("highway")
        if hw is None or hw in EXCLUDE:
            return
        foot, access = t.get("foot"), t.get("access")
        if foot in ("no", "private") or (access in ("no", "private") and foot not in ("yes", "designated", "permissive")):
            return
        prev = None
        for n in w.nodes:
            loc = n.location
            if not loc.valid():
                prev = None
                continue
            la, lo = loc.lat, loc.lon
            if not (self.lat0 <= la <= self.lat1 and self.lon0 <= lo <= self.lon1):
                prev = None
                continue
            i = self._node(n.ref, la, lo)
            if prev is not None and prev != i:
                self.a.append(prev)
                self.b.append(i)
            prev = i


def walking_graph(pbf, bbox):
    h = WalkWays(bbox)
    h.apply_file(str(pbf), locations=True)
    lat, lon = np.array(h.lat), np.array(h.lon)
    a, b = np.array(h.a), np.array(h.b)
    lo, hi = np.minimum(a, b), np.maximum(a, b)
    key = np.unique(lo.astype(np.int64) * len(lat) + hi)
    lo, hi = key // len(lat), key % len(lat)
    XY = xy_m(lat, lon)
    w = np.hypot(*(XY[lo] - XY[hi]).T)
    n = len(lat)
    M = coo_matrix((np.r_[w, w], (np.r_[lo, hi], np.r_[hi, lo])), shape=(n, n)).tocsr()
    labels = connected_components(M, directed=False)[1]
    main = np.flatnonzero(labels == np.bincount(labels).argmax())   # snap only onto the main connected path network
    return M, XY, main


def snap(tree, main, pts):
    d, k = tree.query(pts)
    return d, main[k]


def walking_links(M, XY, main, stop_ids, stop_xy, limit, chunk=40):
    """Network walking distance (m) between all pairs of stop points within `limit`, snap distances included."""
    d0, node = snap(cKDTree(XY[main]), main, stop_xy)
    ok = d0 <= SNAP_MAX
    src = np.where(ok)[0]
    pairs = []
    for k in range(0, len(src), chunk):
        idx = src[k:k + chunk]
        D = dijkstra(M, directed=False, indices=node[idx], limit=limit)
        sub = D[:, node[src]] + d0[idx][:, None] + d0[src][None, :]
        r, c = np.nonzero(sub <= limit)
        for i, j in zip(r, c):
            if idx[i] < src[j]:
                pairs.append((stop_ids[idx[i]], stop_ids[src[j]], float(sub[i, j])))
    return pairs, int((~ok).sum())


# ------------------------------------------------------------------------------ partitions and igraph helpers
def nmi(x, y):
    x, y = pd.factorize(pd.Series(x))[0], pd.factorize(pd.Series(y))[0]
    C = np.zeros((x.max() + 1, y.max() + 1))
    np.add.at(C, (x, y), 1)
    P = C / C.sum()
    px, py = P.sum(1), P.sum(0)
    nz = P > 0
    I = (P[nz] * np.log(P[nz] / np.outer(px, py)[nz])).sum()
    H = lambda p: -(p[p > 0] * np.log(p[p > 0])).sum()
    return float(2 * I / (H(px) + H(py)))


def ari(x, y):
    x, y = pd.factorize(pd.Series(x))[0], pd.factorize(pd.Series(y))[0]
    C = np.zeros((x.max() + 1, y.max() + 1))
    np.add.at(C, (x, y), 1)
    c2 = lambda v: v * (v - 1) / 2
    s, a, b, n = c2(C).sum(), c2(C.sum(1)).sum(), c2(C.sum(0)).sum(), c2(C.sum())
    e = a * b / n
    return float((s - e) / (0.5 * (a + b) - e))


def to_ig(G, directed, keys=()):
    nodes = list(G.nodes)
    idx = {n: i for i, n in enumerate(nodes)}
    h = ig.Graph(n=len(nodes), edges=[(idx[u], idx[v]) for u, v in G.edges], directed=directed)
    for k in keys:
        h.es[k] = [float(G[u][v][k]) for u, v in G.edges]
    return h, nodes


def norm_b(h):
    n = h.vcount()
    return (n - 1) * (n - 2) / (1 if h.is_directed() else 2)


def norm_e(h):
    n = h.vcount()
    return n * (n - 1) / (1 if h.is_directed() else 2)


# ------------------------------------------------------------------------------ set-up, done once
def prepare(gtfs, osm, raw, date, tick=print):
    raw = Path(raw)
    g = nn.load_gtfs(gtfs)
    trips = nn.active_trip_ids(g, date)
    s2n, nodes = nn.merge_stops(g["stops"], nn.MERGE_RADIUS_M)
    pairs = nn._consecutive_pairs(g, trips, s2n)
    road, rinfo = road_distances(g, trips, gtfs, s2n)
    info = nodes.set_index("node")
    used = sorted(set(pairs["node"]) | set(pairs["next_node"]))
    lat, lon = info.loc[used, "lat"].values.astype(float), info.loc[used, "lon"].values.astype(float)
    M, WXY, main = walking_graph(osm, (lat.min() - 0.02, lat.max() + 0.02, lon.min() - 0.03, lon.max() + 0.03))
    tick(f"set-up: timetable, road distances and walking network ({M.shape[0]:,} OSM nodes)")
    imd = pd.read_csv(raw / "imd2025/File_7_IoD2025_All_Ranks_Scores_Deciles_Population_Denominators.csv")
    imd = imd[imd["Local Authority District name (2024)"] == "Nottingham"]
    pop_col = next(c for c in imd.columns if c.lower().startswith("total population"))
    ls = pd.read_csv(raw / "ons_geography/lsoa2021_pwc.csv", encoding="utf-8-sig")
    imd = imd.merge(ls[["Code", "x", "y"]], left_on="LSOA code (2021)", right_on="Code")
    lon_l, lat_l = Transformer.from_crs(27700, 4326, always_xy=True).transform(imd["x"].values, imd["y"].values)
    tree = cKDTree(WXY[main])
    d_l, n_l = snap(tree, main, xy_m(lat_l, lon_l))
    agency_of_route = dict(zip(g["routes"]["route_id"], g["routes"]["agency_id"]))
    agency = {t: agency_of_route[r] for t, r in zip(g["trips"]["trip_id"], g["trips"]["route_id"])}
    st = g["stop_times"].loc[g["stop_times"]["trip_id"].isin(trips), ["trip_id", "stop_id"]]
    colour = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"].fillna("").str.upper()))
    return {"g": g, "date": date, "trips": trips, "s2n": s2n, "info": info, "pairs": pairs, "road": road, "rinfo": rinfo,
            "M": M, "WXY": WXY, "main": main, "tree": tree, "imd": imd, "pop_col": pop_col, "d_l": d_l, "n_l": n_l,
            "agency": agency, "st": st, "colour": colour}


# ------------------------------------------------------------------------------ measure one version of the network
def analyse(ctx, label="full", operators=None, min_link_buses=0, walk=True, nulls=10, out=None, tick=print):
    g, s2n, info, road = ctx["g"], ctx["s2n"], ctx["info"], ctx["road"]
    trips = ctx["trips"] if not operators else {t for t in ctx["trips"] if ctx["agency"][t] in operators}
    pairs = ctx["pairs"][ctx["pairs"]["trip_id"].isin(trips)]
    R = {"label": label, "operators": sorted(operators) if operators else "all", "min_link_buses": min_link_buses,
         "date": ctx["date"], "trips": len(trips), "routes": int(pairs["route_id"].nunique()),
         "walk_speed_m_per_min": WALK_M_PER_MIN, "walk_limit_m": WALK_10, "road_distance": dict(ctx["rinfo"]),
         "walk_network": {"osm_nodes": int(ctx["M"].shape[0]), "osm_links": int(ctx["M"].nnz // 2)}}

    # ---------------------------------------------------------------- bus graphs
    agg = pairs.groupby(["node", "next_node"]).agg(trips=("trip_id", "size"), time_s=("time_s", "median"),
                                                   n_routes=("route_id", "nunique")).reset_index()
    dom = pairs.groupby(["node", "next_node", "route_id"]).size().reset_index(name="k").sort_values("k").drop_duplicates(["node", "next_node"], keep="last")
    agg = agg.merge(dom[["node", "next_node", "route_id"]], on=["node", "next_node"])
    D = nx.DiGraph()
    for n in set(agg["node"]) | set(agg["next_node"]):
        r = info.loc[n]
        D.add_node(int(n), name=r["label"], lat=float(r["lat"]), lon=float(r["lon"]))
    XYn = {n: xy_m(D.nodes[n]["lat"], D.nodes[n]["lon"])[0] for n in D.nodes}
    missing_road = 0
    for r in agg.itertuples():
        u, v = int(r.node), int(r.next_node)
        line = float(np.hypot(*(XYn[u] - XYn[v])))
        rd = road.get((u, v))
        if rd is None:
            rd, missing_road = line * 1.3, missing_road + 1            # no shape match: straight line x typical detour
        D.add_edge(u, v, trips=int(r.trips), time_s=max(float(r.time_s), 1.0), road_m=max(rd, 1.0), line_m=line,
                   n_routes=int(r.n_routes), route_id=r.route_id)
    R["road_distance"]["edges_without_shape_match"] = missing_road
    U = nx.Graph()
    U.add_nodes_from(D.nodes(data=True))
    for u, v, d in D.edges(data=True):
        if U.has_edge(u, v):
            e = U[u][v]
            e["trips"] += d["trips"]
            e["road_m"] = min(e["road_m"], d["road_m"])
            e["time_s"] = min(e["time_s"], d["time_s"])
            if d["trips"] > e["_top"]:
                e["route_id"], e["_top"] = d["route_id"], d["trips"]
        else:
            U.add_edge(u, v, trips=d["trips"], road_m=d["road_m"], time_s=d["time_s"], line_m=d["line_m"],
                       route_id=d["route_id"], _top=d["trips"])
    for u, v in U.edges:
        del U[u][v]["_top"]
    n0, m0 = U.number_of_nodes(), U.number_of_edges()
    if min_link_buses > 0:                                         # drop rarely served links
        U.remove_edges_from([(u, v) for u, v, d in U.edges(data=True) if d["trips"] < min_link_buses])
        D.remove_edges_from([e for e in list(D.edges) if not U.has_edge(*e)])
    keep = max(nx.connected_components(U), key=len)                # largest connected piece
    dropped = sorted(set(U.nodes) - keep, key=lambda n: U.nodes[n]["name"])
    U, D = U.subgraph(keep).copy(), D.subgraph(keep).copy()
    R["filter"] = {"stops_before": n0, "links_before": m0, "stops_kept": U.number_of_nodes(), "links_kept": U.number_of_edges(),
                   "stops_dropped": len(dropped)}
    ratio = np.array([d["road_m"] / max(d["line_m"], 1) for _, _, d in U.edges(data=True)])
    R["graphs"] = {"nodes": U.number_of_nodes(), "undirected_edges": U.number_of_edges(), "directed_edges": D.number_of_edges(),
                   "road_km_total_undirected": float(sum(d["road_m"] for *_, d in U.edges(data=True)) / 1000),
                   "median_road_over_straight": float(np.median(ratio))}
    tick(f"[{label}] bus graphs: {U.number_of_nodes()} stops, {U.number_of_edges()} undirected / {D.number_of_edges()} directed links")

    # ---------------------------------------------------------------- stops of this version, coverage, walking links
    st = ctx["st"][ctx["st"]["trip_id"].isin(trips)]
    used_stops = sorted(s for s in set(st["stop_id"]) if s2n.get(s) in keep)
    stops = g["stops"].set_index("stop_id").loc[used_stops].dropna(subset=["stop_lat"])
    sxy = xy_m(stops["stop_lat"].values, stops["stop_lon"].values)
    M, WXY, imd = ctx["M"], ctx["WXY"], ctx["imd"].copy()
    d_s, n_s = snap(ctx["tree"], ctx["main"], sxy)
    Dmin = dijkstra(M, directed=False, indices=np.unique(n_s[d_s <= SNAP_MAX]), limit=2000, min_only=True)
    imd["walk_to_stop_m"] = Dmin[ctx["n_l"]] + ctx["d_l"]
    pop = imd[ctx["pop_col"]].values
    R["coverage"] = {"lsoas": int(len(imd)), "population": int(pop.sum()),
                     "share_within_5min_400m": float(pop[imd["walk_to_stop_m"] <= 400].sum() / pop.sum()),
                     "share_within_10min_800m": float(pop[imd["walk_to_stop_m"] <= 800].sum() / pop.sum()),
                     "median_walk_to_stop_m": float(np.median(imd["walk_to_stop_m"]))}
    W = None
    if walk:
        wl, unsnapped = walking_links(M, WXY, ctx["main"], list(stops.index), sxy, WALK_10)
        best = {}
        for sa, sb, dm in wl:
            u, v = s2n.get(sa), s2n.get(sb)
            if u is None or v is None or u == v or u not in D or v not in D:
                continue
            k = (min(u, v), max(u, v))
            best[k] = min(best.get(k, np.inf), dm)
        W = pd.DataFrame([(u, v, d) for (u, v), d in best.items()], columns=["u", "v", "walk_m"])
        W["name_u"], W["name_v"] = W["u"].map(lambda n: D.nodes[n]["name"]), W["v"].map(lambda n: D.nodes[n]["name"])
        W["also_bus_link"] = [U.has_edge(u, v) for u, v in zip(W["u"], W["v"])]
        deg_w = pd.Series(0, index=list(D.nodes)).add(pd.concat([W["u"], W["v"]]).value_counts(), fill_value=0)
        R["walking_links"] = {"stop_points_unsnapped": unsnapped, "links": int(len(W)),
                              "links_not_already_bus_links": int((~W["also_bus_link"]).sum()),
                              "median_walk_m": float(W["walk_m"].median()),
                              "stops_with_at_least_one": int((deg_w > 0).sum()),
                              "median_walk_neighbours_per_stop": float(deg_w.median())}
        tick(f"[{label}] walking links: {len(W):,}")

    # ---------------------------------------------------------------- components, reciprocity, diameters
    hU, nodesU = to_ig(U, False, ("road_m", "time_s", "trips"))
    hD, nodesD = to_ig(D, True, ("road_m", "time_s", "trips"))
    name = lambda nodes_, i: D.nodes[nodes_[i]]["name"]
    scc = hD.connected_components(mode="strong")
    giant = max(scc, key=len)
    gset = set(giant)
    sizes = sorted((len(c) for c in scc), reverse=True)
    outside = [nodesD[i] for i in range(hD.vcount()) if i not in gset]
    R["components"] = {"undirected_connected_components": len(hU.connected_components()),
                       "weakly_connected_components": len(hD.connected_components(mode="weak")),
                       "strongly_connected_components": len(scc), "largest_scc": len(giant),
                       "largest_scc_share": len(giant) / hD.vcount(), "scc_sizes_top": sizes[:8],
                       "stops_outside_largest_scc": len(outside),
                       "outside_no_departures": int(sum(D.out_degree(n) == 0 for n in outside)),
                       "outside_no_arrivals": int(sum(D.in_degree(n) == 0 for n in outside)),
                       "reciprocity": float(hD.reciprocity())}

    def diam(h, nodes_, w, directed):
        path = h.get_diameter(directed=directed, weights=w)
        if w is None:
            length = len(path) - 1
        else:
            eids = h.get_eids(pairs=list(zip(path[:-1], path[1:])), directed=directed)
            length = float(sum(h.es[e][w] for e in eids))
        return {"length": length, "from": name(nodes_, path[0]), "to": name(nodes_, path[-1]), "stops_on_path": len(path),
                "path_nodes": [int(nodes_[i]) for i in path]}

    G_scc = hD.induced_subgraph(giant)
    nodes_scc = [nodesD[i] for i in giant]
    R["diameter"] = {
        "undirected_hops": diam(hU, nodesU, None, False),
        "undirected_road_m": diam(hU, nodesU, "road_m", False),
        "undirected_time_s": diam(hU, nodesU, "time_s", False),
        "directed_scc_hops": diam(G_scc, nodes_scc, None, True),
        "directed_scc_road_m": diam(G_scc, nodes_scc, "road_m", True),
        "directed_scc_time_s": diam(G_scc, nodes_scc, "time_s", True),
        "undirected_mean_hops": float(hU.average_path_length(directed=False)),
        "directed_scc_mean_hops": float(G_scc.average_path_length(directed=True)),
    }

    # ---------------------------------------------------------------- centralities
    C = pd.DataFrame({"node": nodesU, "name": [U.nodes[n]["name"] for n in nodesU],
                      "lat": [U.nodes[n]["lat"] for n in nodesU], "lon": [U.nodes[n]["lon"] for n in nodesU]})
    C["degree"] = hU.degree()
    C["buses_per_day"] = [sum(U[n][m]["trips"] for m in U[n]) / 2 for n in nodesU]
    C["betweenness_hops"] = np.array(hU.betweenness(directed=False)) / norm_b(hU)
    C["betweenness_road"] = np.array(hU.betweenness(directed=False, weights="road_m")) / norm_b(hU)
    C["betweenness_time"] = np.array(hU.betweenness(directed=False, weights="time_s")) / norm_b(hU)
    C["harmonic_road"] = hU.harmonic_centrality(weights="road_m", normalized=True)
    with warnings.catch_warnings():
        # igraph warns that many values are near zero: on this long, sparse network the leading eigenvector
        # localises on the dense city centre. That is a result, measured below, not an error.
        warnings.simplefilter("ignore", RuntimeWarning)
        ev = np.array(hU.eigenvector_centrality())
    C["eigenvector"] = ev
    x = ev / np.linalg.norm(ev)
    R["eigenvector_localisation"] = {"inverse_participation_ratio": float((x ** 4).sum()),
                                     "ipr_if_spread_evenly": 1 / len(x),
                                     "share_of_stops_below_0.1pct_of_max": float((ev < 1e-3 * ev.max()).mean())}
    idxD = {n: i for i, n in enumerate(nodesD)}
    bD = np.array(hD.betweenness(directed=True, weights="road_m")) / norm_b(hD)
    prD = hD.pagerank(directed=True, weights="trips")
    bT = np.array(hD.betweenness(directed=True, weights="time_s")) / norm_b(hD)
    C["betweenness_directed_road"] = [bD[idxD[n]] for n in nodesU]
    C["pagerank_directed"] = [prD[idxD[n]] for n in nodesU]
    C["betweenness_directed_time_bus"] = [bT[idxD[n]] for n in nodesU]
    C["km_from_centre"] = np.hypot(*(xy_m(C["lat"], C["lon"]) - xy_m(52.9534, -1.1500)).T) / 1000
    ebU = np.array(hU.edge_betweenness(directed=False, weights="road_m")) / norm_e(hU)
    E = pd.DataFrame({"u": [nodesU[e.source] for e in hU.es], "v": [nodesU[e.target] for e in hU.es]})
    E["name_u"] = E["u"].map(lambda n: U.nodes[n]["name"])
    E["name_v"] = E["v"].map(lambda n: U.nodes[n]["name"])
    E["road_m"], E["buses_per_day"] = hU.es["road_m"], hU.es["trips"]
    E["edge_betweenness_road"] = ebU
    E["edge_betweenness_hops"] = np.array(hU.edge_betweenness(directed=False)) / norm_e(hU)
    E["route_id"] = [U[u][v]["route_id"] for u, v in zip(E["u"], E["v"])]
    top_e = E.nlargest(15, "edge_betweenness_road")
    R["edge_betweenness_top15"] = top_e[["name_u", "name_v", "edge_betweenness_road", "buses_per_day", "road_m"]].round(4).to_dict("records")
    R["edge_betweenness_gini"] = float((lambda x: (2 * np.arange(1, len(x) + 1) - len(x) - 1).dot(np.sort(x)) / (len(x) * x.sum()))(ebU))
    R["edge_betweenness_vs_buses_spearman"] = float(stats.spearmanr(E["edge_betweenness_road"], E["buses_per_day"]).statistic)

    # bus plus walking (time): bus links in their direction of travel, walking links both ways
    if walk:
        CW = nx.DiGraph()
        CW.add_nodes_from(D.nodes)
        for u, v, d in D.edges(data=True):
            CW.add_edge(u, v, time_s=d["time_s"], mode="bus")
        for r in W.itertuples():
            t = r.walk_m / WALK_M_PER_MIN * 60
            for u, v in ((r.u, r.v), (r.v, r.u)):
                if not CW.has_edge(u, v) or CW[u][v]["time_s"] > t:
                    CW.add_edge(u, v, time_s=t, mode="walk")
        hW, nodesW = to_ig(CW, True, ("time_s",))
        idxW = {n: i for i, n in enumerate(nodesW)}
        bW = np.array(hW.betweenness(directed=True, weights="time_s")) / norm_b(hW)
        C["betweenness_directed_time_bus_walk"] = [bW[idxW[n]] for n in nodesU]
        C["walk_neighbours_10min"] = [int(deg_w.get(n, 0)) for n in nodesU]
        ebW = np.array(hW.edge_betweenness(directed=True, weights="time_s")) / norm_e(hW)
        modes = np.array(["walk" if CW[nodesW[e.source]][nodesW[e.target]]["mode"] == "walk" else "bus" for e in hW.es])
        R["walking_effect"] = {
            "centre_stops": int((C["km_from_centre"] <= 1.0).sum()),
            "centre_share_of_top50_bus_only": float(C.nlargest(50, "betweenness_directed_time_bus")["km_from_centre"].le(1.0).mean()),
            "centre_share_of_top50_bus_walk": float(C.nlargest(50, "betweenness_directed_time_bus_walk")["km_from_centre"].le(1.0).mean()),
            "spearman_bus_vs_bus_walk": float(stats.spearmanr(C["betweenness_directed_time_bus"], C["betweenness_directed_time_bus_walk"]).statistic),
            "spearman_betweenness_vs_km_from_centre_bus": float(stats.spearmanr(C["betweenness_directed_time_bus"], C["km_from_centre"]).statistic),
            "spearman_betweenness_vs_km_from_centre_bus_walk": float(stats.spearmanr(C["betweenness_directed_time_bus_walk"], C["km_from_centre"]).statistic),
            "walk_share_of_shortest_path_load": float(ebW[modes == "walk"].sum() / ebW.sum()),
            "walk_links_in_combined_graph": int((modes == "walk").sum()),
        }

    # ---------------------------------------------------------------- modularity and NCT colour corridors
    by_node = pairs.groupby(["node", "route_id"]).size().reset_index(name="k").sort_values("k").drop_duplicates("node", keep="last")
    node_colour = {int(r.node): (ctx["colour"].get(r.route_id) or "FFFFFF") for r in by_node.itertuples()}
    C["colour_corridor"] = [node_colour.get(n, "FFFFFF") for n in nodesU]
    random.seed(1)
    part_w = hU.community_leiden(objective_function="modularity", weights="trips", n_iterations=-1)
    part_u = hU.community_leiden(objective_function="modularity", n_iterations=-1)
    C["community"] = part_w.membership
    colour_codes = pd.factorize(C["colour_corridor"])[0]
    null_q = []
    for s in range(nulls):
        random.seed(100 + s)
        hn = hU.copy()
        hn.rewire(n=10 * hn.ecount(), mode="simple")
        null_q.append(hn.community_leiden(objective_function="modularity", n_iterations=-1).modularity)
    R["modularity"] = {
        "communities_weighted": len(part_w), "Q_weighted_by_buses": float(part_w.modularity),
        "communities_unweighted": len(part_u), "Q_unweighted": float(part_u.modularity),
        "Q_unweighted_rewired_mean": float(np.mean(null_q)) if null_q else None,
        "Q_unweighted_rewired_sd": float(np.std(null_q)) if null_q else None,
        "colour_corridors": int(C["colour_corridor"].nunique()),
        "Q_of_colour_corridors_weighted": float(hU.modularity(colour_codes, weights="trips")),
        "nmi_communities_vs_colours": nmi(part_w.membership, C["colour_corridor"]),
        "ari_communities_vs_colours": ari(part_w.membership, C["colour_corridor"]),
        "community_sizes_top": sorted((len(c) for c in part_w), reverse=True)[:10],
    }
    cols = [c for c in ["degree", "buses_per_day", "betweenness_hops", "betweenness_road", "betweenness_time", "harmonic_road",
                        "eigenvector", "betweenness_directed_road", "pagerank_directed", "betweenness_directed_time_bus",
                        "betweenness_directed_time_bus_walk"] if c in C]
    R["top10"] = {c: C.nlargest(10, c)["name"].tolist() for c in cols}
    tick(f"[{label}] measures done")

    if out is not None:
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        if W is not None:
            W.to_csv(out / "walking_links_10min.csv", index=False)
        imd[["LSOA code (2021)", "LSOA name (2021)", ctx["pop_col"], "walk_to_stop_m"]].to_csv(out / "coverage_lsoa.csv", index=False)
        pd.DataFrame({"node": outside, "name": [D.nodes[n]["name"] for n in outside],
                      "in_degree": [D.in_degree(n) for n in outside], "out_degree": [D.out_degree(n) for n in outside]}
                     ).to_csv(out / "stops_outside_largest_scc.csv", index=False)
        if dropped:
            pd.DataFrame({"node": dropped, "name": [info.loc[n, "label"] for n in dropped]}).to_csv(out / "stops_dropped.csv", index=False)
        E.sort_values("edge_betweenness_road", ascending=False).to_csv(out / "edges_undirected.csv", index=False)
        C.to_csv(out / "stop_measures.csv", index=False)
        C[cols].corr(method="spearman").round(3).to_csv(out / "centrality_spearman.csv")
        nx.write_graphml(U, out / "bus_undirected.graphml")
        nx.write_graphml(D, out / "bus_directed.graphml")
        (out / "results.json").write_text(json.dumps(R, indent=2, default=str), encoding="utf-8")
    return R, C, E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--osm", required=True)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--operators", default="", help="comma-separated agency ids to keep, e.g. NCT (default: all)")
    ap.add_argument("--min-link-buses", type=int, default=0, help="drop links with fewer buses a day, both directions together")
    ap.add_argument("--label", default="full")
    a = ap.parse_args()
    t0 = time.time()
    tick = lambda m: print(f"[{time.time() - t0:6.1f}s] {m}", flush=True)
    ctx = prepare(a.gtfs, a.osm, a.raw, a.date, tick)
    ops = {s for s in a.operators.split(",") if s} or None
    R, _, _ = analyse(ctx, a.label, ops, a.min_link_buses, walk=True, nulls=10, out=a.out, tick=tick)
    print(json.dumps({k: v for k, v in R.items() if k not in ("top10", "edge_betweenness_top15", "diameter")}, indent=1, default=str))


if __name__ == "__main__":
    main()
