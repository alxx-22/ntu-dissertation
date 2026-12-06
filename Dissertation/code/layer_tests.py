"""
layer_tests.py - tests four candidate second datasets against the NCT bus network, to choose the best layer.

Run from the Dissertation folder:
    .venv\\Scripts\\python.exe -I code\\layer_tests.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs --raw data\\raw --out outputs\\layer_tests

A. Road traffic counts (DfT, Nottingham): do they sit on bus routes, agree with the timetable's buses,
   and track the timetable's peak slow-downs?
B. Commuting demand (Census 2011 travel to work by bus, MSOA to MSOA): does demand explain where buses run
   better than network structure does, and does a gravity model with network travel time fit?
C. Deprivation (IMD 2025 with LSOA population-weighted centroids): does bus supply vary with deprivation,
   in the day, the evening and on Sunday?
D. NET tram (OpenStreetMap route relations): how much does a tram layer change robustness to random failures?
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import networkx as nx
import numpy as np
import pandas as pd
from pyproj import Transformer
from scipy import stats
from scipy.spatial import cKDTree

import nottnet as nn

KX, KY = 111.32 * np.cos(np.radians(52.95)), 111.32          # km per degree of longitude / latitude near Nottingham


def xy_km(lat, lon):
    return np.column_stack([np.asarray(lon, float) * KX, np.asarray(lat, float) * KY])


def spearman(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = ~(np.isnan(a) | np.isnan(b))
    r = stats.spearmanr(a[ok], b[ok])
    return {"rho": round(float(r.statistic), 3), "p": float(f"{r.pvalue:.2g}"), "n": int(ok.sum())}


def seg_dist(P, A, B):
    """Distance from each point in P to each segment A-B (all in km)."""
    AB = B - A
    t = ((P[:, None, :] - A[None]) * AB[None]).sum(-1) / np.maximum((AB ** 2).sum(-1), 1e-12)[None]
    proj = A[None] + np.clip(t, 0, 1)[..., None] * AB[None]
    return np.linalg.norm(P[:, None, :] - proj, axis=-1)


def poisson_gravity(y, offset, x):
    """Poisson GLM log(mu) = offset + a - beta * x by iteratively reweighted least squares.
    Returns beta and the share of the deviance explained relative to beta = 0."""
    X = np.column_stack([np.ones_like(x), -x])
    b = np.array([np.log(y.sum() / np.exp(offset).sum()), 0.0])
    for _ in range(100):
        eta = offset + X @ b
        mu = np.exp(eta)
        z = eta - offset + (y - mu) / mu
        b_new = np.linalg.solve(X.T @ (mu[:, None] * X), X.T @ (mu * z))
        if np.max(np.abs(b_new - b)) < 1e-10:
            b = b_new
            break
        b = b_new
    mu = np.exp(offset + X @ b)
    mu0 = np.exp(offset) * y.sum() / np.exp(offset).sum()
    dev = lambda m: 2 * np.sum(np.where(y > 0, y * np.log(np.where(y > 0, y, 1) / m), 0) - (y - m))
    return float(b[1]), float(1 - dev(mu) / dev(mu0))


def concentration_index(y, rank_from_most_deprived):
    r = (np.argsort(np.argsort(rank_from_most_deprived)) + 0.5) / len(y)   # fractional rank, most deprived first
    return float(2 * np.cov(y, r, bias=True)[0, 1] / np.mean(y))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--sunday", default="20261129")
    a = ap.parse_args()
    raw, out = Path(a.raw), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    R = {}

    g = nn.load_gtfs(a.gtfs)
    trips = nn.active_trip_ids(g, a.date)
    s2n, nodes = nn.merge_stops(g["stops"], nn.MERGE_RADIUS_M)
    L = nn.build_lspace(g, trips, s2n, nodes)
    pairs = nn._consecutive_pairs(g, trips, s2n)
    node_ids = np.array(list(L.nodes))
    node_xy = xy_km([L.nodes[n]["lat"] for n in node_ids], [L.nodes[n]["lon"] for n in node_ids])
    node_tree = cKDTree(node_xy)
    edges = list(L.edges)
    key = lambda u, v: (min(u, v), max(u, v))

    def window(lo, hi):
        w = pairs[(pairs["dep_s"] >= lo * 3600) & (pairs["dep_s"] < hi * 3600)].copy()
        w["a"] = w[["node", "next_node"]].min(axis=1)
        w["b"] = w[["node", "next_node"]].max(axis=1)
        return w.groupby(["a", "b"])["time_s"].median()

    times = pd.concat([window(7.5, 9).rename("am"), window(10, 15).rename("ip"), window(19, 23).rename("ev")], axis=1)
    times = times[(times["ip"] >= 30) & (times["ev"] >= 30)]
    times["am_ev"] = times["am"] / times["ev"]
    times["am_ip"] = times["am"] / times["ip"]

    # ------------------------------------------------------------------ A. DfT traffic counts
    cp = pd.read_csv(raw / "dft_traffic/dft_countpoints_nottingham.csv")
    aadf = pd.read_csv(raw / "dft_traffic/dft_aadf_nottingham.csv", low_memory=False)
    cnt = aadf[(aadf["estimation_method"] == "Counted") & (aadf["year"] >= 2015)]
    cnt = cnt.sort_values("year").groupby("count_point_id").tail(1).reset_index(drop=True)
    sh = pd.read_csv(Path(a.gtfs) / "shapes.txt", dtype={"shape_id": str})
    wk = g["trips"][g["trips"]["trip_id"].isin(trips)]
    per_shape = wk.groupby("shape_id").size()
    sh = sh[sh["shape_id"].isin(per_shape.index)]
    s_tree = cKDTree(xy_km(sh["shape_pt_lat"], sh["shape_pt_lon"]))
    pxy = xy_km(cnt["latitude"], cnt["longitude"])
    cnt["tt_buses_day"] = [per_shape.reindex(list(set(sh["shape_id"].values[i]))).sum() if i else 0
                           for i in s_tree.query_ball_point(pxy, r=0.030)]
    E1 = xy_km([L.nodes[u]["lat"] for u, v in edges], [L.nodes[u]["lon"] for u, v in edges])
    E2 = xy_km([L.nodes[v]["lat"] for u, v in edges], [L.nodes[v]["lon"] for u, v in edges])
    D = seg_dist(pxy, E1, E2)
    cnt["edge"] = [key(*edges[k]) for k in D.argmin(1)]
    cnt["edge_dist_m"] = D.min(1) * 1000
    cnt["am_ev"] = [times["am_ev"].get(e, np.nan) for e in cnt["edge"]]
    cnt["am_ip"] = [times["am_ip"].get(e, np.nan) for e in cnt["edge"]]
    rawc = pd.read_csv(raw / "dft_traffic/dft_rawcount_nottingham.csv", low_memory=False)
    rawc = rawc[rawc["year"] >= 2015]
    rawc = rawc[rawc["year"] == rawc.groupby("count_point_id")["year"].transform("max")]
    hours = rawc.groupby(["count_point_id", "hour"])["all_motor_vehicles"].sum().unstack()
    cnt = cnt.merge((hours[8] / hours[[10, 11, 12, 13, 14]].mean(axis=1)).rename("traffic_am_ip"),
                    left_on="count_point_id", right_index=True, how="left")
    on = cnt[(cnt["tt_buses_day"] > 0) & (cnt["edge_dist_m"] <= 150)]
    cnt.drop(columns=["edge"]).to_csv(out / "A_traffic_counts_matched.csv", index=False)
    R["A_traffic"] = {
        "count_points": int(len(cp)), "counted_since_2015": int(len(cnt)), "on_bus_routes": int(len(on)),
        "dft_buses_vs_timetable_buses": spearman(on["buses_and_coaches"], on["tt_buses_day"]),
        "median_dft_over_timetable_buses": float((on["buses_and_coaches"] / on["tt_buses_day"]).median()),
        "traffic_aadf_vs_bus_peak_slowdown": spearman(on["all_motor_vehicles"], on["am_ev"]),
        "traffic_peak_ratio_vs_bus_peak_ratio": spearman(on["traffic_am_ip"], on["am_ip"]),
    }
    print("A done", json.dumps(R["A_traffic"]), flush=True)

    # ------------------------------------------------------------------ B. Census 2011 bus commuting
    to_wgs = Transformer.from_crs(27700, 4326, always_xy=True)
    ms = pd.read_csv(raw / "ons_geography/msoa2011_pwc.csv", encoding="utf-8-sig")
    lon, lat = to_wgs.transform(ms["x"].values, ms["y"].values)
    d_km, k = node_tree.query(xy_km(lat, lon))
    ms["node"], ms["dist_km"], ms["lat"], ms["lon"] = node_ids[k], d_km, lat, lon
    served = ms[ms["dist_km"] <= 0.5]
    node_of = dict(zip(served["Code"], served["node"]))
    with zipfile.ZipFile(raw / "census_od_2011/wu03ew_msoa.zip") as z:
        od = pd.read_csv(z.open("wu03ew_msoa.csv"), usecols=[0, 1, 2, 6])
    od.columns = ["o", "d", "all", "bus"]
    od = od[od["o"].isin(node_of) & od["d"].isin(node_of) & (od["o"] != od["d"])]
    codes = sorted(node_of)
    tt, load = {}, {}
    flows = od.set_index(["o", "d"])["bus"]
    for o in codes:
        dist, path = nx.single_source_dijkstra(L, node_of[o], weight="time_s")
        for d_code in codes:
            if d_code == o or node_of[d_code] not in dist:
                continue
            tt[(o, d_code)] = dist[node_of[d_code]] / 60.0
            f = flows.get((o, d_code), 0)
            if f > 0:
                p = path[node_of[d_code]]
                for u, v in zip(p[:-1], p[1:]):
                    load[key(u, v)] = load.get(key(u, v), 0) + f
    trips_e = np.array([L[u][v]["trips"] for u, v in edges], float)
    load_e = np.array([load.get(key(u, v), 0.0) for u, v in edges])
    ebc = nx.edge_betweenness_centrality(L, weight="time_s")
    ebc_e = np.array([ebc.get((u, v), ebc.get((v, u))) for u, v in edges])
    pd.DataFrame({"u": [u for u, v in edges], "v": [v for u, v in edges], "buses_day": trips_e,
                  "commuter_load": load_e, "edge_betweenness": ebc_e}).to_csv(out / "B_edge_demand.csv", index=False)
    pairs_df = pd.DataFrame([(o, d_code, t) for (o, d_code), t in tt.items()], columns=["o", "d", "t_min"])
    pairs_df["y"] = [flows.get((o, d_code), 0) for o, d_code in zip(pairs_df["o"], pairs_df["d"])]
    O, Dd = pairs_df.groupby("o")["y"].transform("sum"), pairs_df.groupby("d")["y"].transform("sum")
    keep = (O > 0) & (Dd > 0)
    pdf = pairs_df[keep]
    crow = dict(zip(ms["Code"], xy_km(ms["lat"], ms["lon"]).tolist()))
    pdf = pdf.assign(km=[float(np.linalg.norm(np.subtract(crow[o], crow[d_code]))) for o, d_code in zip(pdf["o"], pdf["d"])])
    off = np.log(O[keep].values * Dd[keep].values)
    beta_t, r2_t = poisson_gravity(pdf["y"].values.astype(float), off, pdf["t_min"].values)
    beta_d, r2_d = poisson_gravity(pdf["y"].values.astype(float), off, pdf["km"].values)
    R["B_demand"] = {
        "msoas_served": int(len(codes)), "od_pairs": int(len(pdf)), "bus_commuters": int(pdf["y"].sum()),
        "share_bus_of_all_commuting_in_area": float(od["bus"].sum() / od["all"].sum()),
        "commuter_load_vs_buses_per_day": spearman(load_e, trips_e),
        "edge_betweenness_vs_buses_per_day": spearman(ebc_e, trips_e),
        "gravity_beta_per_minute": beta_t, "gravity_deviance_explained_network_time": r2_t,
        "gravity_beta_per_km": beta_d, "gravity_deviance_explained_straight_km": r2_d,
    }
    print("B done", json.dumps(R["B_demand"]), flush=True)

    # ------------------------------------------------------------------ C. Deprivation (IMD 2025)
    imd = pd.read_csv(raw / "imd2025/File_7_IoD2025_All_Ranks_Scores_Deciles_Population_Denominators.csv")
    imd = imd[imd["Local Authority District name (2024)"] == "Nottingham"]
    pop_col = next(c for c in imd.columns if c.lower().startswith("total population"))
    ls = pd.read_csv(raw / "ons_geography/lsoa2021_pwc.csv", encoding="utf-8-sig")
    imd = imd.merge(ls[["Code", "x", "y"]], left_on="LSOA code (2021)", right_on="Code")
    lon, lat = to_wgs.transform(imd["x"].values, imd["y"].values)
    st_all = g["stop_times"]
    stops = g["stops"].dropna(subset=["stop_lat"])
    s_tree2 = cKDTree(xy_km(stops["stop_lat"], stops["stop_lon"]))
    near = s_tree2.query_ball_point(xy_km(lat, lon), r=0.4)
    sun = nn.active_trip_ids(g, a.sunday)

    def per_hour(trip_set, lo, hi):
        w = st_all[st_all["trip_id"].isin(trip_set) & (st_all["dep_s"] >= lo * 3600) & (st_all["dep_s"] < hi * 3600)]
        by_stop = w.groupby("stop_id")["trip_id"].apply(set)
        ids = stops["stop_id"].values
        return np.array([len(set().union(*[by_stop.get(ids[j], set()) for j in idx])) / (hi - lo) if idx else 0.0 for idx in near])

    imd["day"], imd["eve"], imd["sun"] = per_hour(trips, 10, 15), per_hour(trips, 19, 23), per_hour(sun, 10, 15)
    score = imd["Index of Multiple Deprivation (IMD) Score"].values
    rank = imd["Index of Multiple Deprivation (IMD) Rank (where 1 is most deprived)"].values
    eve_share = np.where(imd["day"] > 0, imd["eve"] / imd["day"].replace(0, np.nan), np.nan)
    sun_share = np.where(imd["day"] > 0, imd["sun"] / imd["day"].replace(0, np.nan), np.nan)
    imd.assign(eve_share=eve_share, sun_share=sun_share).to_csv(out / "C_lsoa_supply_deprivation.csv", index=False)
    R["C_deprivation"] = {
        "lsoas": int(len(imd)), "population": int(imd[pop_col].sum()),
        "lsoas_with_no_bus_within_400m_daytime": int((imd["day"] == 0).sum()),
        "imd_score_vs_daytime_buses_per_hour": spearman(score, imd["day"]),
        "imd_score_vs_evening_share": spearman(score, eve_share),
        "imd_score_vs_sunday_share": spearman(score, sun_share),
        "concentration_index_daytime_supply": concentration_index(imd["day"].values, rank),
        "median_daytime_buses_per_hour_most_deprived_decile": float(imd.loc[imd["Index of Multiple Deprivation (IMD) Decile (where 1 is most deprived 10% of LSOAs)"] == 1, "day"].median()),
    }
    print("C done", json.dumps(R["C_deprivation"]), flush=True)

    # ------------------------------------------------------------------ D. NET tram from OpenStreetMap
    osm = json.load(open(raw / "osm/net_tram_routes.json", encoding="utf-8"))
    coords = {e["id"]: (e["lat"], e["lon"]) for e in osm["elements"] if e["type"] == "node"}
    seqs = [[m["ref"] for m in r["members"] if m["type"] == "node" and m["role"].startswith("stop") and m["ref"] in coords]
            for r in osm["elements"] if r["type"] == "relation"]
    ids = sorted({s for q in seqs for s in q})
    P = xy_km([coords[i][0] for i in ids], [coords[i][1] for i in ids])
    parent = list(range(len(ids)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, j in cKDTree(P).query_pairs(r=0.08):                 # platforms of one stop, either direction
        parent[find(i)] = find(j)
    cluster = {ids[i]: f"t{find(i)}" for i in range(len(ids))}
    tram_edges = set()
    for q in seqs:
        for s1, s2 in zip(q[:-1], q[1:]):
            if cluster[s1] != cluster[s2]:
                tram_edges.add(tuple(sorted((cluster[s1], cluster[s2]))))
    centre = {c: P[[i for i in range(len(ids)) if cluster[ids[i]] == c]].mean(0) for c in set(cluster.values())}
    bus, tram = list(L.nodes), sorted(set(cluster.values()))

    def with_tram(radius_km):
        M = L.copy()
        M.add_edges_from(tram_edges)
        tr = [(c, int(node_ids[j])) for c, xy in centre.items() for j in node_tree.query_ball_point(xy, r=radius_km)]
        M.add_edges_from(tr)
        return M, len(tr)

    def f50(G, fail_nodes, runs=40, seed=7):
        """Random removal of a fraction f of `fail_nodes`; S = share of bus stops in the largest component."""
        rng = np.random.default_rng(seed)
        order = list(G.nodes)
        idx = {n: i for i, n in enumerate(order)}
        h = ig.Graph(n=len(order), edges=[(idx[u], idx[v]) for u, v in G.edges])
        is_bus = np.zeros(len(order), bool)
        is_bus[[idx[n] for n in bus]] = True
        grid = np.arange(0, 0.61, 0.01)
        S = np.zeros((runs, len(grid)))
        for r in range(runs):
            kill = rng.permutation([idx[n] for n in fail_nodes])
            for gi, f in enumerate(grid):
                gone = kill[: int(round(f * len(fail_nodes)))]
                hh = h.copy()
                hh.delete_vertices(gone.tolist())
                keep_bus = np.delete(is_bus, gone)
                S[r, gi] = max(keep_bus[c].sum() for c in hh.connected_components()) / len(bus)
        mean = S.mean(0)
        below = int(np.argmax(mean < 0.5))
        x0, x1, y0, y1 = grid[below - 1], grid[below], mean[below - 1], mean[below]
        return float(x0 + (y0 - 0.5) * (x1 - x0) / (y0 - y1))

    R["D_tram"] = {"tram_route_directions": len(seqs), "tram_stops": len(tram), "tram_links": len(tram_edges),
                   "f50_bus_only": f50(L, bus)}
    for rad in (0.15, 0.25, 0.40):
        M, n_tr = with_tram(rad)
        R["D_tram"][f"walk_{int(rad * 1000)}m"] = {"transfer_links": n_tr,
                                                   "f50_tram_intact": f50(M, bus),
                                                   "f50_tram_stops_fail_too": f50(M, bus + tram)}
    print("D done", json.dumps(R["D_tram"]), flush=True)

    (out / "results.json").write_text(json.dumps(R, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
