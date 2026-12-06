"""
nottnet.py - turn a GTFS bus timetable into complex-network representations, plus the
analysis helpers used in the dissertation.

Network representations (Kurant & Thiran 2006; von Ferber et al. 2009):
  L-space : nodes = stops; an edge joins two stops that are consecutive on at least one trip.
  P-space : nodes = stops; an edge joins two stops served by at least one common route
            (shortest-path length in P-space = 1 + number of transfers needed).
  C-space : nodes = routes; an edge joins two routes that share at least one stop.

GTFS reference: https://gtfs.org/schedule/reference/
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

EARTH_RADIUS_M = 6_371_000.0


# --------------------------------------------------------------------------------------
# Loading GTFS
# --------------------------------------------------------------------------------------
def load_gtfs(folder: str | Path) -> dict[str, pd.DataFrame]:
    """Read the GTFS text files we need. Identifiers are kept as strings."""
    folder = Path(folder)
    read = lambda name: pd.read_csv(folder / f"{name}.txt", dtype=str, keep_default_na=False)
    g = {name: read(name) for name in ("agency", "routes", "stops", "trips", "calendar", "stop_times")}
    if (folder / "calendar_dates.txt").exists():
        g["calendar_dates"] = read("calendar_dates")
    s = g["stops"]
    s["stop_lat"] = s["stop_lat"].astype(float)
    s["stop_lon"] = s["stop_lon"].astype(float)
    # Some feeds contain placeholder coordinates (0, 0). Borrow the position of a stop with the same
    # name (normally the stop on the other side of the road); otherwise leave the position missing.
    bad = (s["stop_lat"].abs() < 1) & (s["stop_lon"].abs() < 1)
    good = s[~bad].groupby("stop_name")[["stop_lat", "stop_lon"]].mean()
    for i in s.index[bad]:
        name = s.at[i, "stop_name"]
        s.loc[i, ["stop_lat", "stop_lon"]] = good.loc[name].values if name in good.index else (np.nan, np.nan)
    g["fixed_stops"] = s.loc[bad, ["stop_id", "stop_name"]].assign(imputed=s.loc[bad, "stop_lat"].notna())
    st = g["stop_times"]
    st["stop_sequence"] = st["stop_sequence"].astype(int)
    st["arr_s"] = hhmmss_to_seconds(st["arrival_time"])
    st["dep_s"] = hhmmss_to_seconds(st["departure_time"])
    return g


def hhmmss_to_seconds(col: pd.Series) -> pd.Series:
    """GTFS times may exceed 24:00:00 (trips running past midnight), so parse manually."""
    parts = col.str.split(":", expand=True).astype(int)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def active_trip_ids(g: dict[str, pd.DataFrame], date: str) -> set[str]:
    """Trips running on `date` (YYYYMMDD), using calendar.txt (+ calendar_dates.txt if present)."""
    cal = g["calendar"]
    weekday = datetime.strptime(date, "%Y%m%d").strftime("%A").lower()
    on = cal[(cal["start_date"] <= date) & (cal["end_date"] >= date) & (cal[weekday] == "1")]
    services = set(on["service_id"])
    if "calendar_dates" in g:
        cd = g["calendar_dates"][g["calendar_dates"]["date"] == date]
        services |= set(cd.loc[cd["exception_type"] == "1", "service_id"])
        services -= set(cd.loc[cd["exception_type"] == "2", "service_id"])
    trips = g["trips"]
    return set(trips.loc[trips["service_id"].isin(services), "trip_id"])


# --------------------------------------------------------------------------------------
# Geography helpers
# --------------------------------------------------------------------------------------
def haversine_m(lat1, lon1, lat2, lon2):
    """Great-circle distance in metres (vectorised)."""
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 2 * EARTH_RADIUS_M * np.arcsin(np.sqrt(a))


# --------------------------------------------------------------------------------------
# Stop merging: GTFS lists each side of the road as a separate stop. For an undirected
# network we merge stops with the same name that lie within `radius_m` of each other.
# radius_m = 0 keeps every stop point separate (use this for a sensitivity check).
#
# MERGE_RADIUS_M = 35 m is about the median distance from a stop point to the nearest point with
# the same name: 36.7 m over the 1,848 points served on Wednesday 25 November 2026 that share a
# name, 35.8 m leaving out partners more than 500 m away (other places). It merges the two sides
# of a road where the stops face each other, and keeps staggered or distant same-name points apart.
# --------------------------------------------------------------------------------------
MERGE_RADIUS_M = 35.0


def merge_stops(stops: pd.DataFrame, radius_m: float = MERGE_RADIUS_M, any_name_radius_m: float = 0.0) -> tuple[dict[str, int], pd.DataFrame]:
    """Union of two rules: same-name stops within `radius_m`, and (optionally) ANY stops within
    `any_name_radius_m` (e.g. stops on different streets at the same junction)."""
    parent = {sid: sid for sid in stops["stop_id"]}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    if radius_m > 0:
        for _, grp in stops.groupby("stop_name"):
            ids, lat, lon = grp["stop_id"].to_numpy(), grp["stop_lat"].to_numpy(), grp["stop_lon"].to_numpy()
            for i in range(len(ids)):
                d = haversine_m(lat[i], lon[i], lat[i + 1:], lon[i + 1:])
                for j in np.nonzero(d <= radius_m)[0]:
                    parent[find(ids[i + 1 + j])] = find(ids[i])
    if any_name_radius_m > 0:
        ids, lat, lon = stops["stop_id"].to_numpy(), stops["stop_lat"].to_numpy(), stops["stop_lon"].to_numpy()
        for i in range(len(ids)):
            d = haversine_m(lat[i], lon[i], lat[i + 1:], lon[i + 1:])
            for j in np.nonzero(d <= any_name_radius_m)[0]:
                parent[find(ids[i + 1 + j])] = find(ids[i])

    roots = stops["stop_id"].map(find)
    groups = stops.assign(root=roots).groupby("root")
    nodes = groups.agg(name=("stop_name", "first"), lat=("stop_lat", "mean"),
                       lon=("stop_lon", "mean"), n_stop_points=("stop_id", "size")).reset_index()
    # disambiguate repeated names, e.g. two different "Main Street" clusters
    dup = nodes.groupby("name").cumcount()
    nodes["label"] = np.where(dup > 0, nodes["name"] + " (" + (dup + 1).astype(str) + ")", nodes["name"])
    nodes["node"] = np.arange(len(nodes))
    root_to_node = dict(zip(nodes["root"], nodes["node"]))
    stop_to_node = {sid: root_to_node[r] for sid, r in zip(stops["stop_id"], roots)}
    return stop_to_node, nodes.drop(columns="root")


# --------------------------------------------------------------------------------------
# Network construction
# --------------------------------------------------------------------------------------
def _consecutive_pairs(g, trips: set[str], stop_to_node: dict[str, int]) -> pd.DataFrame:
    st = g["stop_times"]
    st = st[st["trip_id"].isin(trips)].sort_values(["trip_id", "stop_sequence"]).copy()
    st["node"] = st["stop_id"].map(stop_to_node)
    st = st.dropna(subset=["node"])                              # stop_times rows whose stop is missing from stops.txt
    st["node"] = st["node"].astype(int)
    st["next_node"] = st.groupby("trip_id")["node"].shift(-1)
    st["next_arr_s"] = st.groupby("trip_id")["arr_s"].shift(-1)
    pairs = st.dropna(subset=["next_node"]).copy()
    pairs["next_node"] = pairs["next_node"].astype(int)
    pairs = pairs[pairs["node"] != pairs["next_node"]]          # drop self-loops created by merging
    pairs["time_s"] = (pairs["next_arr_s"] - pairs["dep_s"]).clip(lower=0)
    route_of = dict(zip(g["trips"]["trip_id"], g["trips"]["route_id"]))
    pairs["route_id"] = pairs["trip_id"].map(route_of)
    return pairs


def _add_nodes(G: nx.Graph, nodes: pd.DataFrame, used: set[int]) -> None:
    for r in nodes[nodes["node"].isin(used)].itertuples():
        G.add_node(int(r.node), name=r.label, lat=float(r.lat), lon=float(r.lon), n_stop_points=int(r.n_stop_points))


def build_lspace(g, trips, stop_to_node, nodes, peak=(7 * 3600, 10 * 3600)) -> nx.Graph:
    """Undirected L-space graph. Edge attributes:
       trips     : trips per day along the link (both directions)
       peak_tph  : trips per hour during the `peak` window (default 07:00-10:00)
       time_s    : median scheduled in-vehicle time (seconds)
       n_routes  : number of distinct routes using the link
       route_id  : the route running most trips on the link (used for colouring maps)
       dist_m    : straight-line distance between the two stop clusters"""
    p = _consecutive_pairs(g, trips, stop_to_node)
    p["a"] = p[["node", "next_node"]].min(axis=1)
    p["b"] = p[["node", "next_node"]].max(axis=1)
    p["is_peak"] = (p["dep_s"] >= peak[0]) & (p["dep_s"] < peak[1])
    agg = p.groupby(["a", "b"]).agg(trips=("trip_id", "size"), peak_trips=("is_peak", "sum"),
                                    time_s=("time_s", "median"), n_routes=("route_id", "nunique")).reset_index()
    top_route = p.groupby(["a", "b", "route_id"]).size().reset_index(name="k").sort_values("k").drop_duplicates(["a", "b"], keep="last")
    agg = agg.merge(top_route[["a", "b", "route_id"]], on=["a", "b"])
    G = nx.Graph()
    _add_nodes(G, nodes, set(agg["a"]) | set(agg["b"]))
    for r in agg.itertuples():
        G.add_edge(int(r.a), int(r.b), trips=int(r.trips), peak_tph=float(r.peak_trips) / ((peak[1] - peak[0]) / 3600),
                   time_s=max(float(r.time_s), 1.0), n_routes=int(r.n_routes), route_id=r.route_id)
    for u, v in G.edges:
        G[u][v]["dist_m"] = float(haversine_m(G.nodes[u]["lat"], G.nodes[u]["lon"], G.nodes[v]["lat"], G.nodes[v]["lon"]))
    return G


def route_node_sets(g, trips, stop_to_node) -> dict[str, set[int]]:
    st = g["stop_times"]
    st = st[st["trip_id"].isin(trips)]
    route_of = dict(zip(g["trips"]["trip_id"], g["trips"]["route_id"]))
    df = pd.DataFrame({"route_id": st["trip_id"].map(route_of), "node": st["stop_id"].map(stop_to_node)}).dropna()
    return {r: set(grp["node"].astype(int)) for r, grp in df.groupby("route_id")}


def build_pspace(route_sets: dict[str, set[int]], nodes: pd.DataFrame) -> nx.Graph:
    """Undirected P-space graph; edge weight `n_routes` = number of routes serving both stops."""
    G = nx.Graph()
    _add_nodes(G, nodes, set().union(*route_sets.values()))
    for members in route_sets.values():
        m = sorted(members)
        for i in range(len(m)):
            for j in range(i + 1, len(m)):
                if G.has_edge(m[i], m[j]):
                    G[m[i]][m[j]]["n_routes"] += 1
                else:
                    G.add_edge(m[i], m[j], n_routes=1)
    return G


def build_cspace(route_sets: dict[str, set[int]]) -> nx.Graph:
    """Route graph: edge weight `shared` = number of stop clusters the two routes have in common."""
    G = nx.Graph()
    G.add_nodes_from(route_sets)
    names = list(route_sets)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            s = len(route_sets[names[i]] & route_sets[names[j]])
            if s:
                G.add_edge(names[i], names[j], shared=s)
    return G


# --------------------------------------------------------------------------------------
# Summary statistics and null models
# --------------------------------------------------------------------------------------
def giant(G: nx.Graph) -> nx.Graph:
    return G.subgraph(max(nx.connected_components(G), key=len)).copy()


def summarise(G: nx.Graph) -> dict:
    """Standard statistics. Path-based quantities are computed on the giant component."""
    GC = giant(G)
    deg = np.array([d for _, d in G.degree()])
    return {
        "nodes": G.number_of_nodes(), "edges": G.number_of_edges(),
        "mean_degree": deg.mean(), "max_degree": int(deg.max()),
        "density": nx.density(G), "components": nx.number_connected_components(G),
        "giant_fraction": GC.number_of_nodes() / G.number_of_nodes(),
        "diameter": nx.diameter(GC), "avg_path_length": nx.average_shortest_path_length(GC),
        "avg_clustering": nx.average_clustering(G), "transitivity": nx.transitivity(G),
        "assortativity": nx.degree_assortativity_coefficient(G),
        "global_efficiency": nx.global_efficiency(G),
    }


def summarise_fast(G: nx.Graph) -> dict:
    """Same statistics as `summarise`, computed with igraph (needed for dense P-space graphs).
    avg_clustering counts nodes of degree < 2 as zero (matches networkx.average_clustering)."""
    h, _ = to_igraph(G)
    n, m = h.vcount(), h.ecount()
    deg = np.array(h.degree())
    comps = h.connected_components()
    gc = comps.giant()
    return {
        "nodes": n, "edges": m, "mean_degree": float(deg.mean()), "max_degree": int(deg.max()),
        "density": 2 * m / (n * (n - 1)), "components": len(comps), "giant_fraction": gc.vcount() / n,
        "diameter": gc.diameter(), "avg_path_length": gc.average_path_length(),
        "avg_clustering": h.transitivity_avglocal_undirected(mode="zero"),
        "transitivity": h.transitivity_undirected(),
        "assortativity": h.assortativity_degree(directed=False),
        "global_efficiency": _efficiency(h, n),
    }


def null_samples(G: nx.Graph, kind: str, n: int, seed: int = 0) -> list[nx.Graph]:
    """'er' = Erdos-Renyi G(N, M) with the same N and M;
       'config' = degree-preserving rewiring (Maslov & Sneppen 2002), ~10 swaps per edge."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        s = int(rng.integers(1 << 31))
        if kind == "er":
            out.append(nx.gnm_random_graph(G.number_of_nodes(), G.number_of_edges(), seed=s))
        elif kind == "config":
            H = nx.Graph(G)
            m = H.number_of_edges()
            nx.double_edge_swap(H, nswap=10 * m, max_tries=100 * m, seed=s)
            out.append(H)
        else:
            raise ValueError(kind)
    return out


# --------------------------------------------------------------------------------------
# Percolation theory for the configuration model (Callaway et al. 2000; Newman 2018 ch.15)
# Random removal of a fraction f of nodes; phi = 1 - f nodes kept.
#   G0(x) = sum_k p_k x^k,   G1(x) = G0'(x) / G0'(1)
#   u = 1 - phi + phi * G1(u)      (smallest root in [0, 1])
#   S = phi * (1 - G0(u))          (giant component as a fraction of the ORIGINAL nodes)
# Critical point: phi_c = 1 / G1'(1) = <k> / (<k^2> - <k>), i.e. f_c = 1 - 1/(kappa - 1).
# --------------------------------------------------------------------------------------
def percolation_theory(degrees: np.ndarray, fractions: np.ndarray) -> tuple[np.ndarray, float]:
    kmax = int(degrees.max())
    pk = np.bincount(degrees, minlength=kmax + 1) / len(degrees)
    k = np.arange(kmax + 1)
    mean_k = (k * pk).sum()
    G0 = lambda x: (pk * x ** k).sum()
    G1 = lambda x: (k[1:] * pk[1:] * x ** (k[1:] - 1)).sum() / mean_k
    S = []
    for f in fractions:
        phi, u = 1 - f, 0.0
        for _ in range(5000):
            u_new = 1 - phi + phi * G1(u)
            if abs(u_new - u) < 1e-12:
                break
            u = u_new
        S.append(phi * (1 - G0(u)))
    kappa = (k ** 2 * pk).sum() / mean_k
    f_c = 1 - 1 / (kappa - 1) if kappa > 2 else 0.0
    return np.array(S), f_c


# --------------------------------------------------------------------------------------
# Robustness simulations (python-igraph for speed)
# --------------------------------------------------------------------------------------
def to_igraph(G: nx.Graph):
    import igraph as ig
    nodes = list(G.nodes)
    idx = {n: i for i, n in enumerate(nodes)}
    return ig.Graph(n=len(nodes), edges=[(idx[u], idx[v]) for u, v in G.edges]), nodes


def _giant_frac(h, n0: int) -> float:
    return max(h.connected_components().sizes()) / n0 if h.vcount() else 0.0


def _efficiency(h, n0: int) -> float:
    if h.vcount() < 2:
        return 0.0
    d = np.asarray(h.distances(), dtype=float)
    with np.errstate(divide="ignore"):
        inv = 1.0 / d
    inv[~np.isfinite(inv)] = 0.0
    return inv.sum() / (n0 * (n0 - 1))     # removed nodes count as unreachable


def removal_curve(h0, order: list[int] | None, fractions: np.ndarray, *, adaptive: str | None = None,
                  efficiency: bool = True) -> tuple[np.ndarray, np.ndarray]:
    """Remove nodes in `order` (vertex indices of h0) and record the giant-component fraction S
    and normalised global efficiency E/E0 at each removal fraction.
    adaptive='betweenness' recomputes betweenness on the damaged graph before each step."""
    n0 = h0.vcount()
    E0 = _efficiency(h0, n0) if efficiency else 1.0
    h = h0.copy()
    h.vs["orig"] = list(range(n0))
    S, E, removed = [], [], 0
    for f in fractions:
        target = int(round(f * n0))
        while removed < target:
            k = target - removed
            if adaptive == "betweenness":
                b = np.asarray(h.betweenness())
                kill = [int(i) for i in np.argsort(-b)[:k]]
            else:
                alive = {o: i for i, o in enumerate(h.vs["orig"])}
                kill = [int(alive[o]) for o in order[removed:removed + k] if o in alive]
            h.delete_vertices(kill)
            removed += k
        S.append(_giant_frac(h, n0))
        E.append(_efficiency(h, n0) / E0 if efficiency else np.nan)
    return np.array(S), np.array(E)
