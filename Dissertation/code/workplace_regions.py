"""
workplace_regions.py - regions of the city built around where people work, from official ONS data.

On 4 December 2026 the student asked for the commuter destinations to come from an official dataset rather than from
our own picks. This replaces the OpenStreetMap choice of target_regions.py, which is kept as a check.

1. Destinations. The 2011 Census splits England and Wales into workplace zones (WZs) of a few hundred workers each,
   smaller where jobs are dense. Table WP703EW gives everyone who works in each WZ and how they travel there. The ONS
   Classification of Workplace Zones (COWZ) says what kind of place each WZ is, for example "Healthcare and public
   administration" (hospitals), "Large scale education" (campuses), "Shop until you drop" (shopping centres) or
   "Regional business centres" (offices). One rule picks the destinations: a WZ with at least MIN_COMMUTERS commuters
   (workers minus people working mainly at home), so a big single site or a dense block of jobs, with a stop within
   ACCESS_M of its outline. Destination WZs that touch are merged into one zone. Names come from OpenStreetMap or the
   House of Commons Library's MSOA names and are only labels.
2. Catchments, exactly as in target_regions.py: every stop joins the zone it reaches soonest by bus (in the direction
   of travel) and walks of up to 10 minutes between stops, then the walk to the zone. No waiting time.
3. Comparison with the communities: Q of the catchment partition, its agreement (NMI, ARI) with the Louvain communities,
   k-means and Louvain with the same number of parts, the OpenStreetMap version, and the same results for other
   values of MIN_COMMUTERS.

Run from the Dissertation folder (about 1 minute), after get_census_workplaces.py, communities.py and (for the check
against the OpenStreetMap version) target_regions.py:
  .venv/bin/python -I code/workplace_regions.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics
      --census data/raw/census_workplace_2011 --partitions outputs/communities/stop_partitions.csv
      --osm-extract outputs/osm_extract --osm-regions outputs/target_regions --out outputs/workplace_regions
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import matplotlib

matplotlib.use("Agg")
import networkx as nx
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

import communities as cm
import network_build as nb
import talk_figures as tf
from target_regions import TO_BNG, catchments, distance_to_polygon, matched_louvain, short

MIN_COMMUTERS = 750                  # a WZ this big is a single large site or a dense block of jobs
SENSITIVITY = [500, 625, 750, 1000, 1500]
ACCESS_M = 500.0                     # a WZ is served if a stop is this close to its outline
KIND = {"A": "shopping", "B": "offices", "C": "suburban", "D": "suburban", "E": "industry", "F": "rural",
        "G1": "public_admin", "G2": "health", "G3": "education"}
KIND_LABEL = {"health": "Hospitals and health (COWZ G2)", "education": "Universities and colleges (G3)",
              "offices": "Offices and business centres (B)", "public_admin": "Public administration (G1)",
              "shopping": "Shopping and leisure (A)", "industry": "Industry, warehouses, business parks (E)",
              "suburban": "Suburban services (C, D)", "rural": "Rural (F)"}
KIND_COLOUR = {"health": "#e34948", "education": "#2a78d6", "offices": "#6250d6", "public_admin": "#b05bc9",
               "shopping": "#eda100", "industry": "#6b7785", "suburban": "#3fb8c4", "rural": "#008300"}
OSM_LABEL_CATS = {"hospital": 1.0, "university": 1.0, "college": 1.0, "shopping_centre": 0.5, "retail_area": 2.0,
                  "commercial_area": 2.0, "office": 0.2}       # OpenStreetMap names used as labels: minimum area (ha)


def kind(code: str) -> str:
    return KIND.get(code, KIND.get(code[0], "suburban"))


# ------------------------------------------------------------------------------ data
def load_workplaces(census: Path) -> tuple[pd.DataFrame, dict]:
    C = pd.read_csv(census / "wz2011_centroids.csv")
    K = pd.read_csv(census / "wz2011_classification.csv")
    W = pd.read_csv(census / "wp703ew_wz2011.csv")
    N = pd.read_csv(census / "msoa2011_names_hocl.csv")
    D = C.merge(K, on="wz11cd").merge(W, on="wz11cd").merge(N[["msoa11cd", "msoa11hclnm"]], on="msoa11cd", how="left")
    D["commuters"] = D.all_workers - D.work_mainly_at_home
    D["kind"] = D.wzc11cd.map(kind)
    gj = json.loads((census / "wz2011_boundaries.geojson").read_text(encoding="utf-8"))
    rings, area = {}, {}
    for f in gj["features"]:
        code, g = f["properties"]["wz11cd"], f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        rs, a = [], 0.0
        for poly in polys:
            for k, ring in enumerate(poly):
                ring = np.asarray(ring, float)
                x, y = TO_BNG.transform(ring[:, 0], ring[:, 1])
                x, y = np.asarray(x), np.asarray(y)
                A = abs(0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))
                if k == 0:
                    rs.append((x, y))                              # outer rings only, for distances and drawing
                a += A if k == 0 else -A
        rings[code], area[code] = rs, a / 1e4
    D = D[D.wz11cd.isin(rings)].copy()
    D["area_ha"] = D.wz11cd.map(area)
    D["commuters_per_ha"] = D.commuters / D.area_ha
    return D.set_index("wz11cd"), rings


def touching(codes, rings, tol=15.0) -> list[tuple[str, str]]:
    """Pairs of WZs whose outlines meet (a vertex of one within tol metres of a vertex of the other)."""
    pts, owner = [], []
    for c in codes:
        for x, y in rings[c]:
            pts.append(np.column_stack([x, y]))
            owner += [c] * len(x)
    if not pts:
        return []
    P, owner = np.vstack(pts), np.array(owner)
    pairs = cKDTree(P).query_pairs(tol, output_type="ndarray")
    return sorted({tuple(sorted((owner[i], owner[j]))) for i, j in pairs if owner[i] != owner[j]})


# ------------------------------------------------------------------------------ 1. destinations
def osm_labels(osm: Path | None):
    if osm is None or not (osm / "osm_target_candidates.csv").exists():
        return None
    c = pd.read_csv(osm / "osm_target_candidates.csv")
    c = c[c.category.isin(OSM_LABEL_CATS) & (c.geometry == "area")]
    c = c[c.area_ha >= c.category.map(OSM_LABEL_CATS)]
    c = c[~c.tags.astype(str).str.contains("building=warehouse|building=industrial|shop=car|garden_centre")]
    x, y = TO_BNG.transform(c.lon.values, c.lat.values)
    return c.assign(x=x, y=y)


def build_zones(D, rings, dist, nodes, n_min, labels=None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Destination WZs (at least n_min commuters, a stop within ACCESS_M) merged where they touch."""
    served = {c for c in D.index if (dist[c] <= ACCESS_M).any()}
    pick = D[(D.commuters >= n_min) & D.index.isin(served)].copy()
    G = nx.Graph()
    G.add_nodes_from(pick.index)
    G.add_edges_from(touching(list(pick.index), rings))
    comps = sorted(nx.connected_components(G), key=lambda s: -pick.loc[list(s), "commuters"].sum())
    zones = []
    for z, comp in enumerate(comps):
        g = pick.loc[list(comp)].sort_values("commuters", ascending=False)
        pick.loc[g.index, "zone"] = z
        acc = {}
        for c in g.index:
            for j in np.flatnonzero(dist[c] <= ACCESS_M):
                acc[nodes[j]] = min(acc.get(nodes[j], np.inf), float(dist[c][j]))
        x, y = np.average(g.x, weights=g.commuters), np.average(g.y, weights=g.commuters)
        lon, lat = TO_BNG.transform(x, y, direction="INVERSE")
        names = []
        if labels is not None:          # the biggest named site in each of its busiest WZs (centre within 100 m)
            for c in g.index:
                near = distance_to_polygon(labels.x.values, labels.y.values, rings[c]) <= 100
                for n in labels[near].sort_values("area_ha", ascending=False).name:
                    if short(n) not in names:
                        names.append(short(n))
                        break
        place = g.msoa11hclnm.iloc[0] if isinstance(g.msoa11hclnm.iloc[0], str) else g.msoa11nm.iloc[0]
        label = " & ".join(names[:2]) if names else place
        zones.append({"zone": z, "label": label, "place": place, "wz_count": len(g), "commuters": int(g.commuters.sum()),
                      "bus_commuters": int(g.bus.sum()), "bus_share": float(g.bus.sum() / g.commuters.sum()),
                      "all_workers": int(g.all_workers.sum()), "area_ha": float(g.area_ha.sum()),
                      "main_kind": g.kind.iloc[0], "main_class": f"{g.wzc11cd.iloc[0]} {g.wzc11nm.iloc[0]}",
                      "classes": "; ".join(f"{c} {n}" for c, n in dict.fromkeys(zip(g.wzc11cd, g.wzc11nm))),
                      "named_sites": "; ".join(names), "msoas": "; ".join(dict.fromkeys(g.msoa11nm)),
                      "lat": float(lat), "lon": float(lon), "x": float(x), "y": float(y), "access": acc,
                      "members": list(g.index)})
    Z = pd.DataFrame(zones)
    dup = Z.label.duplicated(keep=False)                          # two zones with one name: add the ONS class
    Z.loc[dup, "label"] = Z.loc[dup, "label"] + " (" + Z.loc[dup, "main_class"].str.split(" ", n=1).str[1].str.lower() + ")"
    dup = Z.label.duplicated(keep=False)
    Z.loc[dup, "label"] = Z.loc[dup, "label"] + " " + (Z[dup].groupby("label").cumcount() + 1).astype(str)
    return Z, pick


def zone_partitions(CW, Z, nodes, dist) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    Tm, tmin = catchments(CW, Z, nodes)
    Dz = np.full((len(nodes), len(Z)), np.inf)
    for z, members in zip(Z.zone, Z.members):
        for c in members:
            Dz[:, z] = np.minimum(Dz[:, z], dist[c])
    return Tm.argmin(1), Dz.argmin(1), Tm, tmin


# ------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--census", required=True, help="folder written by get_census_workplaces.py")
    ap.add_argument("--partitions", required=True, help="stop_partitions.csv from communities.py")
    ap.add_argument("--osm-extract", default=None, help="osm_extract.py output, for labels only")
    ap.add_argument("--osm-regions", default=None, help="target_regions.py output, for the comparison")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    random.seed(a.seed)

    U, Dg, Wk = nb.load_saved_graphs(a.metrics)
    times, _ = nb.smoothed_link_times(a.gtfs, a.date, Dg)
    nb.add_smoothed_times(U, Dg, times)
    nodes = list(U.nodes)
    lat = np.array([U.nodes[v]["lat"] for v in nodes])
    lon = np.array([U.nodes[v]["lon"] for v in nodes])
    sx, sy = TO_BNG.transform(lon, lat)
    sx, sy = np.asarray(sx), np.asarray(sy)

    D, rings = load_workplaces(Path(a.census))
    tree = cKDTree(np.column_stack([sx, sy]))
    D["nearest_stop_to_centre_m"] = tree.query(D[["x", "y"]].values)[0]
    cand = D.index[D.nearest_stop_to_centre_m <= 5000]           # distances to outlines only where it can matter
    dist = {c: distance_to_polygon(sx, sy, rings[c]) for c in cand}
    D = D.loc[cand].copy()
    D["nearest_stop_m"] = [float(dist[c].min()) for c in D.index]
    D["served"] = D.nearest_stop_m <= ACCESS_M
    labels = osm_labels(Path(a.osm_extract)) if a.osm_extract else None

    CW = nx.DiGraph()
    CW.add_nodes_from(nodes)
    CW.add_edges_from(nb.bus_walk_graph(Dg, Wk).edges(data=True))
    parts = pd.read_csv(a.partitions).set_index("node").loc[nodes]
    hU, o1 = nb.to_ig(U, False)
    G2 = nx.Graph()
    G2.add_nodes_from(nodes)
    G2.add_edges_from(U.edges())
    G2.add_edges_from((int(r.u), int(r.v)) for r in Wk.itertuples())
    hW, o2 = nb.to_ig(G2, False)
    assert o1 == nodes and o2 == nodes
    lou, lou_w = parts["louvain"].values, parts["louvain_walk800"].values
    xy_km = np.column_stack([sx, sy]) / 1000

    # main run
    Z, pick = build_zones(D, rings, dist, nodes, MIN_COMMUTERS, labels)
    zone_time, zone_line, Tm, tmin = zone_partitions(CW, Z, nodes, dist)
    K = len(Z)
    P = {"catchment_time": zone_time, "catchment_straight_line": zone_line, "louvain": lou, "louvain_walk800": lou_w,
         f"kmeans_{K}": cm.kmeans_labels(xy_km, K)}
    P[f"louvain_{K}_matched"], gamma = matched_louvain(hU, K, a.seed)
    names = {"catchment_time": "Catchments by travel time", "catchment_straight_line": "Catchments by straight-line distance",
             "louvain": "Louvain communities, bus", "louvain_walk800": "Louvain communities, bus + walking",
             f"kmeans_{K}": f"k-means, {K} regions", f"louvain_{K}_matched": f"Louvain with resolution {gamma:.2f}"}
    osm_nmi = None
    if a.osm_regions and (Path(a.osm_regions) / "stop_regions.csv").exists():
        o = pd.read_csv(Path(a.osm_regions) / "stop_regions.csv").set_index("node").loc[nodes]
        P["osm_catchments"] = o["zone_by_time"].values
        names["osm_catchments"] = "Catchments of the OpenStreetMap destinations (earlier version)"
        osm_nmi = cm.nmi(zone_time, P["osm_catchments"])
    comp = {}
    for key, p in P.items():
        comp[key] = {"label": names[key], "parts": int(len(np.unique(p))), "Q_bus": float(hU.modularity(cm.codes(p))),
                     "Q_bus_plus_walk": float(hW.modularity(cm.codes(p))),
                     "nmi_with_catchments": cm.nmi(p, zone_time), "ari_with_catchments": cm.ari(p, zone_time),
                     "nmi_with_louvain_bus": cm.nmi(p, lou), "nmi_with_louvain_bus_walk": cm.nmi(p, lou_w)}

    # coverage: how much of the commuting near the network goes to the destinations
    near = D[D.served]
    cov = {"wzs_with_a_stop_within_500m": int(len(near)), "commuters_to_them": int(near.commuters.sum()),
           "bus_commuters_to_them": int(near.bus.sum()), "destination_wzs": int(len(pick)),
           "share_of_commuters_to_destinations": float(pick.commuters.sum() / near.commuters.sum()),
           "share_of_bus_commuters_to_destinations": float(pick.bus.sum() / near.bus.sum()),
           "bus_share_at_destinations": float(pick.bus.sum() / pick.commuters.sum()),
           "bus_share_elsewhere": float((near.bus.sum() - pick.bus.sum()) / (near.commuters.sum() - pick.commuters.sum()))}

    # sensitivity to the size rule
    sens = []
    for n in SENSITIVITY:
        Zs, ps = (Z, pick) if n == MIN_COMMUTERS else build_zones(D, rings, dist, nodes, n)
        zt = zone_partitions(CW, Zs, nodes, dist)[0] if n != MIN_COMMUTERS else zone_time
        km_ = cm.kmeans_labels(xy_km, len(Zs))
        sens.append({"min_commuters": n, "destination_wzs": len(ps), "zones": len(Zs),
                     "zones_used_by_catchments": int(len(np.unique(zt))),
                     "share_of_commuters": float(ps.commuters.sum() / near.commuters.sum()),
                     "Q_catchments": float(hU.modularity(cm.codes(zt))), "Q_kmeans": float(hU.modularity(cm.codes(km_))),
                     "nmi_catchments_louvain": cm.nmi(zt, lou), "nmi_kmeans_louvain": cm.nmi(km_, lou),
                     "nmi_with_main_catchments": cm.nmi(zt, zone_time)})
    sens = pd.DataFrame(sens)
    sens.to_csv(out / "sensitivity.csv", index=False)

    # tables
    contrib = cm.part_contributions(hU, cm.codes(zone_time))
    Z["stops_in_catchment"] = [int((zone_time == z).sum()) for z in Z.zone]
    Z["median_minutes_in_catchment"] = [float(np.median(tmin[zone_time == z])) if (zone_time == z).any() else np.nan
                                        for z in Z.zone]
    Z["access_stops"] = Z.access.map(len)
    codes_z = pd.factorize(pd.Series(zone_time))[1]
    Z["Q_c_bus"] = [float(contrib.loc[i, "Q_c"]) if i >= 0 and i in contrib.index else 0.0
                    for i in codes_z.get_indexer(Z.zone)]
    Z.drop(columns=["access", "members", "x", "y"]).to_csv(out / "destination_zones.csv", index=False)
    pick.assign(zone_label=pick.zone.map(Z.set_index("zone").label)).reset_index()[
        ["zone", "zone_label", "wz11cd", "wzc11cd", "wzc11nm", "kind", "msoa11nm", "msoa11hclnm", "lad17nm", "all_workers",
         "work_mainly_at_home", "commuters", "bus", "metro_light_rail_tram", "train", "car_driver", "on_foot", "bicycle",
         "area_ha", "commuters_per_ha", "nearest_stop_m", "lat", "lon"]].sort_values(["zone", "commuters"],
                                                                                   ascending=[True, False]).to_csv(
        out / "destination_workplace_zones.csv", index=False)
    st = pd.DataFrame({"node": nodes, "name": [U.nodes[v]["name"] for v in nodes], "lat": lat, "lon": lon,
                       "zone_by_time": zone_time, "zone_label": Z.set_index("zone").loc[zone_time, "label"].values,
                       "minutes_to_zone": tmin, "zone_by_straight_line": zone_line,
                       f"kmeans_{K}": P[f"kmeans_{K}"], f"louvain_{K}_matched": P[f"louvain_{K}_matched"]})
    st.to_csv(out / "stop_regions.csv", index=False)
    R = {"rule": {"min_commuters": MIN_COMMUTERS, "access_m": ACCESS_M,
                  "commuters": "workers in the WZ minus people working mainly at home (2011 Census WP703EW)",
                  "zones": "destination WZs whose outlines touch are merged"},
         "destination_wzs": int(len(pick)), "zones": K, "zones_by_main_kind": Z.main_kind.value_counts().to_dict(),
         "coverage": cov, "partitions": comp, "matched_louvain_resolution": gamma,
         "catchment_zones_used": {"travel_time": int(len(np.unique(zone_time))),
                                  "straight_line": int(len(np.unique(zone_line)))},
         "minutes_to_nearest_destination": {"median": float(np.median(tmin)), "p90": float(np.percentile(tmin, 90)),
                                            "share_within_15": float((tmin <= 15).mean()),
                                            "share_within_30": float((tmin <= 30).mean())},
         "nmi_with_openstreetmap_catchments": osm_nmi, "sensitivity": sens.to_dict("records")}
    (out / "results.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
    figures(out, U, nodes, D, rings, pick, Z, P, comp, K)
    write_summary(out, Z, R, comp, sens, K)
    c = comp["catchment_time"]
    print(f"{len(pick)} destination WZs in {K} zones ({100 * cov['share_of_commuters_to_destinations']:.0f}% of commuters); "
          f"catchments Q {c['Q_bus']:.3f}, NMI with Louvain {c['nmi_with_louvain_bus']:.3f}; k-means Q "
          f"{comp[f'kmeans_{K}']['Q_bus']:.3f}, NMI {comp[f'kmeans_{K}']['nmi_with_louvain_bus']:.3f}; "
          f"NMI with OSM version {osm_nmi}")


# ------------------------------------------------------------------------------ figures and summary
def figures(out, U, nodes, D, rings, pick, Z, P, comp, K):
    from matplotlib.collections import LineCollection, PolyCollection
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    pos = {v: tf.km(U.nodes[v]["lat"], U.nodes[v]["lon"]) for v in nodes}
    uv = list(U.edges())
    seg = np.array([[pos[u], pos[v]] for u, v in uv], float)

    def km_ring(x, y):
        lo, la = TO_BNG.transform(x, y, direction="INVERSE")
        kx, ky = tf.km(la, lo)
        return np.column_stack([kx, ky])

    # map of the destinations
    w, h = 1400, 1150
    win = (-9.2, 9.2, -9.6, 7.6)
    fig = tf.new_fig(w, h, tf.CARD)
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.83])
    other = [km_ring(x, y) for c in D.index if c not in pick.index for x, y in rings[c]]
    ax.add_collection(PolyCollection(other, facecolors="#F1F3F6", edgecolors="#DDE1E7", linewidths=0.4, zorder=0))
    ax.add_collection(LineCollection(seg, colors="#AEB5BF", linewidths=1.3 * tf.PT, zorder=1))
    polys, cols = [], []
    for c, r in pick.iterrows():
        for x, y in rings[c]:
            polys.append(km_ring(x, y))
            cols.append(KIND_COLOUR[r.kind])
    ax.add_collection(PolyCollection(polys, facecolors=cols, edgecolors=tf.CARD, linewidths=0.6, alpha=0.9, zorder=2))
    placed, outside = [(win[0], -2.2, win[2], -5.2)], []         # label boxes in km; the first is the legend
    cw, lh = 0.125, 0.3                                           # rough character width and line height, km
    spots = [(0, 0.22, "center", "bottom"), (0, -0.22, "center", "top"), (0.3, 0, "left", "center"),
             (-0.3, 0, "right", "center"), (0, 0.8, "center", "bottom"), (0, -0.8, "center", "top"),
             (0.6, 0.6, "left", "bottom"), (-0.6, -0.6, "right", "top"), (0.6, -0.6, "left", "top"),
             (-0.6, 0.6, "right", "bottom")]
    for r in Z.sort_values("commuters", ascending=False).itertuples():
        x, y = tf.km(r.lat, r.lon)
        if not (win[0] < x < win[1] and win[2] < y < win[3]):
            outside.append(f"{r.label} ({r.commuters:,})")
            continue
        wd = cw * len(r.label)
        for dx, dy, ha, va in spots:
            x0 = x + dx - {"center": wd / 2, "left": 0, "right": wd}[ha]
            y0 = y + dy - {"bottom": 0, "top": lh, "center": lh / 2}[va]
            box = (x0, x0 + wd, y0, y0 + lh)
            if box[0] < win[0] or box[1] > win[1] or box[2] < win[2] or box[3] > win[3]:
                continue
            if any(not (box[1] < q[0] or box[0] > q[1] or box[3] < q[2] or box[2] > q[3]) for q in placed):
                continue
            placed.append(box)
            if abs(dx) + abs(dy) > 0.5:
                ax.plot([x, x + 0.8 * dx], [y, y + 0.8 * dy], color=tf.INK2, lw=0.8 * tf.PT, zorder=4)
            tf.halo(ax.text(x + dx, y + dy, r.label, fontsize=13 * tf.PT, color=tf.INK, ha=ha, va=va, zorder=5),
                    tf.CARD, width=4)
            break
    ax.set_xlim(win[0], win[1])
    ax.set_ylim(win[2], win[3])
    ax.set_aspect("equal")
    ax.set_axis_off()
    kinds = [k for k in KIND_LABEL if k in set(pick.kind)]
    ax.legend(handles=[Patch(color=KIND_COLOUR[k], label=KIND_LABEL[k]) for k in kinds] +
              [Patch(facecolor="#F1F3F6", edgecolor="#DDE1E7", label="Other workplace zones")],
              loc="lower left", frameon=True, facecolor=tf.CARD, edgecolor="none", fontsize=14 * tf.PT)
    fig.text(30 / w, 1 - 28 / h, "Where people work: the official destinations (2011 Census)", fontsize=30 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 76 / h, textwrap.fill(
        f"Coloured: the {len(pick)} census workplace zones with at least {MIN_COMMUTERS:,} commuters, by the ONS "
        f"classification of workplace zones; touching ones form {K} destinations. Outside this window: "
        f"{', '.join(outside)}. Source: ONS 2011 Census (WP703EW), workplace zones and COWZ; Contains OS data "
        f"© Crown copyright and database right.", int(w / 11.2)),
        fontsize=17 * tf.PT, color=tf.INK2, va="top", linespacing=1.35)
    tf.save(fig, out / "fig_workplace_destinations.png", {}, w, h)

    # catchments against communities and k-means
    panels = [("catchment_time", f"Catchments of {comp['catchment_time']['parts']} destinations: "
                                 f"Q = {comp['catchment_time']['Q_bus']:.2f}"),
              ("louvain", f"{comp['louvain']['parts']} Louvain communities: Q = {comp['louvain']['Q_bus']:.2f}"),
              (f"kmeans_{K}", f"{K} k-means regions: Q = {comp[f'kmeans_{K}']['Q_bus']:.2f}")]
    w, h = 1800, 900
    fig = tf.new_fig(w, h, tf.CARD)
    zxy = np.array([tf.km(la, lo) for la, lo in zip(Z.lat, Z.lon)])
    for i, (key, caption) in enumerate(panels):
        ax = fig.add_axes([i / 3, 0.02, 1 / 3, 0.76])
        cm.draw(ax, seg, uv, dict(zip(nodes, P[key])))
        if key == "catchment_time":
            ax.scatter(zxy[:, 0], zxy[:, 1], marker="*", s=80, color=tf.INK, edgecolors=tf.CARD, linewidths=0.6, zorder=6)
        fig.text((i + 0.5) / 3, 0.785, caption, ha="center", va="bottom", fontsize=21 * tf.PT, color=tf.INK,
                 fontweight="bold")
    c = comp["catchment_time"]
    fig.text(30 / w, 1 - 30 / h, "Regions around the official destinations against the bus network's communities",
             fontsize=30 * tf.PT, fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 78 / h, textwrap.fill(
        f"Left: each stop joins the destination (stars: the 2011 Census workplace zones with at least "
        f"{MIN_COMMUTERS:,} commuters) it reaches soonest by bus and walking. Agreement with the communities: NMI "
        f"{c['nmi_with_louvain_bus']:.2f} (k-means: {comp[f'kmeans_{K}']['nmi_with_louvain_bus']:.2f}). Louvain set to "
        f"give {comp[f'louvain_{K}_matched']['parts']} communities scores Q = {comp[f'louvain_{K}_matched']['Q_bus']:.2f}.",
        int(w / 11.5)), fontsize=21 * tf.PT, color=tf.INK2, va="top", linespacing=1.4)
    tf.save(fig, out / "fig_workplace_regions.png", {}, w, h)


def write_summary(out, Z, R, comp, sens, K):
    cov, mt = R["coverage"], R["minutes_to_nearest_destination"]
    L = ["# Regions around the official commuter destinations", "",
         "Written by `code/workplace_regions.py`. Every destination comes from official data: the ONS 2011 Census "
         "workplace zones (WZs), the number of people working in each and how they travel there (table WP703EW), and "
         "the ONS Classification of Workplace Zones (COWZ), which says what kind of place each WZ is. Names are only "
         "labels (OpenStreetMap sites inside the zone, otherwise the House of Commons Library's MSOA name). "
         "This replaces the OpenStreetMap picks in `outputs/target_regions/`, which are kept as a check.", "",
         "## 1. The destinations", "",
         f"**Rule:** a destination is a WZ with at least **{MIN_COMMUTERS:,} commuters** (workers minus those working "
         f"mainly at home) and a stop within {ACCESS_M:.0f} m of its outline. WZs normally hold a few hundred workers, "
         f"so one this big is a single large site or a dense block of jobs. Touching destination WZs are merged. "
         f"Result: **{R['destination_wzs']} WZs in {K} destinations**, taking "
         f"{100 * cov['share_of_commuters_to_destinations']:.0f}% of the commuters and "
         f"{100 * cov['share_of_bus_commuters_to_destinations']:.0f}% of the bus commuters who work within 500 m of a "
         f"stop ({cov['commuters_to_them']:,} and {cov['bus_commuters_to_them']:,}). "
         f"{100 * cov['bus_share_at_destinations']:.0f}% of the people working at the destinations come by bus, "
         f"against {100 * cov['bus_share_elsewhere']:.0f}% elsewhere.", "",
         "| # | Destination | Main ONS class | Workplace zones | Commuters (2011) | By bus | Stops within 500 m | "
         "Stops in its catchment | Median minutes to it |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in Z.itertuples():
        L.append(f"| {r.zone} | {r.label} | {r.main_class} | {r.wz_count} | {r.commuters:,} | {r.bus_commuters:,} "
                 f"({100 * r.bus_share:.0f}%) | {r.access_stops} | {r.stops_in_catchment} | "
                 f"{'–' if np.isnan(r.median_minutes_in_catchment) else f'{r.median_minutes_in_catchment:.1f}'} |")
    L += ["", f"By main kind: " + ", ".join(f"{KIND_LABEL[k].split(' (')[0].lower()} {v}"
                                         for k, v in R["zones_by_main_kind"].items()) + ".", "",
          "## 2. Catchments", "",
          f"Each stop joins the destination it reaches soonest (bus in the direction of travel, walks of up to 10 minutes "
          f"between stops, then the walk to the destination; no waiting). Median time to the nearest destination "
          f"{mt['median']:.1f} min; 90% of stops within {mt['p90']:.1f} min; {100 * mt['share_within_15']:.0f}% within "
          f"15 min. Catchments use {R['catchment_zones_used']['travel_time']} of the {K} destinations.", "",
          "## 3. Against the communities", "",
          "| Partition | Parts | Q, bus | Q, bus + walking | NMI with catchments | NMI with bus communities | "
          "NMI with bus + walking communities |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for v in comp.values():
        L.append(f"| {v['label']} | {v['parts']} | {v['Q_bus']:.3f} | {v['Q_bus_plus_walk']:.3f} | "
                 f"{v['nmi_with_catchments']:.2f} | {v['nmi_with_louvain_bus']:.2f} | {v['nmi_with_louvain_bus_walk']:.2f} |")
    L += ["", "## 4. Does the size rule matter?", "",
          "The same analysis with other minimum sizes (`sensitivity.csv`):", "",
          "| Minimum commuters | Destination WZs | Destinations | Share of commuters | Q catchments | Q k-means | "
          "NMI catchments-communities | NMI k-means-communities | NMI with the main catchments |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in sens.itertuples():
        L.append(f"| {r.min_commuters:,} | {r.destination_wzs} | {r.zones} | {100 * r.share_of_commuters:.0f}% | "
                 f"{r.Q_catchments:.3f} | {r.Q_kmeans:.3f} | {r.nmi_catchments_louvain:.2f} | {r.nmi_kmeans_louvain:.2f} | "
                 f"{r.nmi_with_main_catchments:.2f} |")
    L += ["", "## 5. Caveats", "",
          "- The workplace data describe 2011. Some sites have changed since (Broadmarsh has been demolished; HMRC's Castle "
          "Meadow offices are now a university campus). Census 2021 took place during a lockdown, so the ONS advises "
          "care with its travel-to-work results; 2011 is the last normal year.",
          "- Workplace data count workers, not students, so campuses appear through their staff only.",
          "- Destinations are not weighted by size in the catchments: each stop joins the nearest one in travel time.",
          "", "Sources: Office for National Statistics, 2011 Census table WP703EW (Nomis); Workplace Zones (December 2011) "
          "boundaries and population-weighted centroids; Classification of Workplace Zones (2011). Open Government "
          "Licence v3.0; contains OS data © Crown copyright and database right. MSOA names: House of Commons Library "
          "(Open Parliament Licence).", "",
          "Files: `destination_zones.csv`, `destination_workplace_zones.csv` (every WZ used, with its class and travel "
          "modes), `stop_regions.csv`, `sensitivity.csv`, `results.json`, `fig_workplace_destinations.png`, "
          "`fig_workplace_regions.png`."]
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
