"""
target_regions.py - regions of the city built around where commuters go.

Supervisor meeting: "modularity communities split out vs regions of cities". On 3 December 2026 the student chose
regions defined by commuter destinations: university campuses, the Lace Market, large office areas, hospitals and
shopping areas.

1. Destinations are chosen from the OpenStreetMap candidates (osm_extract.py) by the fixed rules in RULES, plus the
   town centres (OpenStreetMap's town points, and Old Market Square for the city) as the main shopping areas, and the
   Lace Market by name. Each must have a bus stop within 500 m. Destinations whose centres are less than MERGE_M apart
   are joined into one zone (single linkage), so the city-centre ones form one city-centre zone.
2. A check against demand: 2011 census workers by workplace MSOA (WU03EW, excluding people working at home). Which of
   the biggest workplace areas near the network have a destination within 1 km of their centre?
3. Regions ("catchments"): every stop joins the zone it reaches soonest. The journey can use buses in their direction
   of travel and walks of up to 10 minutes between stops, then the final walk to the destination (80 m a minute,
   straight line). Bus times are the smoothed scheduled times, and waiting is not counted. This is a Voronoi diagram
   drawn in travel time instead of distance; the straight-line version is kept for comparison.
4. Comparison with the communities: the modularity Q of the catchment partition on the bus network (and with walking
   links), its agreement (NMI, ARI) with the Louvain communities, and k-means regions and Louvain communities with the
   same number of parts.

Run from the Dissertation folder (about 30 seconds), after osm_extract.py and communities.py:
  .venv/bin/python -I code/target_regions.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics
      --osm-extract outputs/osm_extract --partitions outputs/communities/stop_partitions.csv --raw data/raw
      --out outputs/target_regions
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import textwrap
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import matplotlib

matplotlib.use("Agg")
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.path import Path as MplPath
from pyproj import Transformer
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial import cKDTree

import communities as cm
import network_build as nb
import talk_figures as tf

# category: minimum area in hectares (OpenStreetMap areas only; points have no area)
RULES = {"university": 3.0, "hospital": 5.0, "shopping_centre": 1.0, "retail_area": 2.5, "commercial_area": 5.0,
         "office": 0.2, "college": 1.0}                         # office: a building footprint of 2,000 m2 or more
NOT_DESTINATIONS = ("shop=garden_centre", "shop=car", "shop=motorhome", "office=logistics", "building=warehouse",
                    "building=industrial")
NAMED_POINTS = {"Lace Market"}                                   # asked for by name; a point in OpenStreetMap
ACCESS_M = 500.0                                                 # a destination is served if a stop is this close
MERGE_M = 500.0                                                  # destinations closer than this form one zone
CATEGORY_LABEL = {"university": "University campus", "college": "College campus", "hospital": "Hospital",
                  "shopping_centre": "Shopping centre", "retail_area": "Retail park or shopping area",
                  "commercial_area": "Business park or office area", "office": "Large office building",
                  "quarter": "City-centre quarter", "town_centre": "City or town centre"}
CATEGORY_COLOUR = {"university": "#2a78d6", "college": "#3fb8c4", "hospital": "#e34948", "shopping_centre": "#eda100",
                   "retail_area": "#eb6834", "commercial_area": "#6250d6", "office": "#8f5bd6", "quarter": "#008300",
                   "town_centre": "#14213D"}
PRIORITY = ["town_centre", "quarter", "university", "hospital", "shopping_centre", "office", "commercial_area", "college",
            "retail_area"]
SHORT = {"University of Nottingham": "University Park", "Nottingham Trent University": "NTU City Campus",
         "Nottingham Trent University (Clifton Campus)": "NTU Clifton Campus",
         "Jubilee Campus (University of Nottingham)": "Jubilee Campus",
         "University of Nottingham King's Meadow Campus": "King's Meadow Campus",
         "University of Nottingham Castle Meadow Campus": "Castle Meadow Campus",
         "University of Nottingham (Sutton Bonington Campus)": "Sutton Bonington Campus",
         "Queens Medical Centre": "QMC", "Nottingham Science and Technology Park": "Science Park",
         "Nottinghamshire Police Headquarters": "Police HQ", "D90W": "Boots D90 offices", "D90E": "Boots D90 offices",
         "Castle Marina Retail Park": "Castle Marina", "Nottingham College - City Hub": "College City Hub"}
TO_BNG = Transformer.from_crs("EPSG:4326", "EPSG:27700", always_xy=True)


def short(name: str) -> str:
    return SHORT.get(name, name.replace("Nottingham College - ", "College ").replace(" Retail Park", " RP"))


# ------------------------------------------------------------------------------ geometry
def distance_to_polygon(px, py, rings):
    """Distance in metres from points to a polygon given as BNG rings (0 inside an outer ring)."""
    d = np.full(len(px), np.inf)
    inside = np.zeros(len(px), bool)
    P = np.column_stack([px, py])
    for x, y in rings:
        if len(x) >= 3:
            inside |= MplPath(np.column_stack([x, y])).contains_points(P)
        ax, ay = np.asarray(x), np.asarray(y)
        bx, by = np.roll(ax, -1), np.roll(ay, -1)
        vx, vy = bx - ax, by - ay
        L2 = np.where(vx ** 2 + vy ** 2 > 0, vx ** 2 + vy ** 2, 1.0)
        t = np.clip(((px[:, None] - ax) * vx + (py[:, None] - ay) * vy) / L2, 0, 1)
        dx = px[:, None] - (ax + t * vx)
        dy = py[:, None] - (ay + t * vy)
        d = np.minimum(d, np.sqrt(dx ** 2 + dy ** 2).min(1))
    d[inside] = 0.0
    return d


# ------------------------------------------------------------------------------ 1. destinations
def choose_targets(cands: pd.DataFrame, places: pd.DataFrame, polys: dict, sx, sy, stop_ids
                   ) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    keep = []
    for r in cands.itertuples():
        tags = str(r.tags)
        if r.geometry == "point":
            ok = r.category == "quarter" and r.name in NAMED_POINTS
        else:
            ok = r.category in RULES and r.area_ha >= RULES[r.category] and not any(x in tags for x in NOT_DESTINATIONS)
            if r.category == "office":
                ok = ok and "building=" in tags                  # a building, not a yard or depot
        if ok:
            keep.append(r._asdict())
    for r in places[places.place.isin(["city", "town"])].itertuples():
        keep.append({"name": "City centre (Old Market Square)" if r.place == "city" else f"{r.name} town centre",
                     "category": "town_centre", "geometry": "point", "area_ha": 0.0, "lat": r.lat, "lon": r.lon,
                     "osm": r.osm, "operator": "", "tags": f"place={r.place}"})
    T = pd.DataFrame(keep).drop(columns="Index", errors="ignore").drop_duplicates("osm").reset_index(drop=True)
    access, nearest = {}, []
    for i, r in T.iterrows():
        if r.geometry == "point":
            x0, y0 = TO_BNG.transform(r.lon, r.lat)
            d = np.hypot(sx - x0, sy - y0)
        else:
            rings = [TO_BNG.transform(np.array(ring)[:, 0], np.array(ring)[:, 1]) for ring in polys[r.osm]]
            d = distance_to_polygon(sx, sy, rings)
        nearest.append(float(d.min()))
        access[i] = {stop_ids[j]: float(d[j]) for j in np.flatnonzero(d <= ACCESS_M)}
    T["nearest_stop_m"] = nearest
    T["access_stops"] = [len(access[i]) for i in T.index]
    T["served"] = T["access_stops"] > 0
    T["x"], T["y"] = TO_BNG.transform(T.lon.values, T.lat.values)
    unserved = T[~T.served].copy()
    T = T[T.served].copy()
    # zones: single linkage on the centres
    if len(T) > 1:
        T["zone"] = fcluster(linkage(T[["x", "y"]].values, "single"), MERGE_M, criterion="distance") - 1
    else:
        T["zone"] = 0
    T["priority"] = T.category.map({c: i for i, c in enumerate(PRIORITY)})
    zones = []
    for z, g in T.groupby("zone"):
        g = g.sort_values(["priority", "area_ha"], ascending=[True, False])
        names = list(dict.fromkeys(short(n) for n in g.name))
        acc = {}
        for i in g.index:
            for s, dm in access[i].items():
                acc[s] = min(acc.get(s, np.inf), dm)
        label = names[0] + (f" (+{len(names) - 1})" if len(names) > 1 else "")
        if any(n.startswith("City centre") for n in names):
            label = f"City centre (+{len(names) - 1})"
        zones.append({"zone": int(z), "label": label,
                      "members": "; ".join(names), "categories": ", ".join(sorted(set(g.category))),
                      "main_category": g.category.iloc[0], "area_ha": float(g.area_ha.sum()),
                      "lat": float(np.average(g.lat, weights=g.area_ha + 1)),
                      "lon": float(np.average(g.lon, weights=g.area_ha + 1)), "access": acc})
    Z = pd.DataFrame(zones).sort_values("zone").reset_index(drop=True)
    # renumber zones by size so labels are stable
    Z = Z.sort_values("area_ha", ascending=False).reset_index(drop=True)
    remap = {old: new for new, old in enumerate(Z.zone)}
    Z["zone"] = range(len(Z))
    T["zone"] = T["zone"].map(remap)
    return T, Z, {"unserved": unserved[["name", "category", "area_ha", "nearest_stop_m"]].to_dict("records")}


# ------------------------------------------------------------------------------ 2. census check
def census_check(raw: Path, T: pd.DataFrame, polys: dict, sx, sy, top=20) -> tuple[pd.DataFrame, dict]:
    ms = pd.read_csv(raw / "ons_geography/msoa2011_pwc.csv", encoding="utf-8-sig")
    tree = cKDTree(np.column_stack([sx, sy]))
    near = tree.query(ms[["x", "y"]].values, distance_upper_bound=1000)[0] < np.inf
    ms = ms[near].copy()
    with zipfile.ZipFile(raw / "census_od_2011/wu03ew_msoa.zip") as z:
        od = pd.read_csv(z.open("wu03ew_msoa.csv"), usecols=[0, 1, 2, 3, 6])
    od.columns = ["o", "d", "all", "home", "bus"]
    od["workers"] = od["all"] - np.where(od["o"] == od["d"], od["home"], 0)
    jobs = od.groupby("d")[["workers", "bus"]].sum()
    ms = ms.join(jobs, on="Code").fillna({"workers": 0, "bus": 0}).sort_values("workers", ascending=False)
    dist = np.full(len(ms), np.inf)
    nearest = [""] * len(ms)
    mx, my = ms.x.values, ms.y.values
    for r in T.itertuples():
        if r.geometry == "point":
            d = np.hypot(mx - r.x, my - r.y)
        else:
            rings = [TO_BNG.transform(np.array(ring)[:, 0], np.array(ring)[:, 1]) for ring in polys[r.osm]]
            d = distance_to_polygon(mx, my, rings)
        better = d < dist
        dist[better] = d[better]
        for j in np.flatnonzero(better):
            nearest[j] = short(r.name)
    ms["nearest_destination"] = nearest
    ms["distance_to_it_m"] = dist
    ms["has_destination_within_1km"] = dist <= 1000
    topd = ms.head(top)
    res = {"msoas_near_network": int(len(ms)), "workers_in_them_2011": int(ms.workers.sum()),
           f"top_{top}_share_of_workers": float(topd.workers.sum() / ms.workers.sum()),
           f"top_{top}_with_destination_within_1km": int(topd.has_destination_within_1km.sum()),
           f"top_{top}_workers_covered_share": float(topd.loc[topd.has_destination_within_1km, "workers"].sum()
                                                    / topd.workers.sum()),
           "bus_commuters_to_msoas_with_destination_within_1km_share":
               float(ms.loc[ms.has_destination_within_1km, "bus"].sum() / ms.bus.sum()),
           "workers_in_msoas_with_destination_within_1km_share":
               float(ms.loc[ms.has_destination_within_1km, "workers"].sum() / ms.workers.sum())}
    out = ms[["Code", "Name", "workers", "bus", "nearest_destination", "distance_to_it_m", "has_destination_within_1km"]]
    return out.rename(columns={"Code": "msoa", "Name": "msoa_name", "workers": "workers_2011",
                               "bus": "bus_commuters_2011"}), res


# ------------------------------------------------------------------------------ 3. catchments
def catchments(CW: nx.DiGraph, Z: pd.DataFrame, nodes: list) -> tuple[np.ndarray, np.ndarray]:
    """Minutes from every stop to every zone (bus and walking, then the final walk), as a stops x zones matrix."""
    h, order = nb.to_ig(CW, True, ("t_s",))
    assert order == nodes
    idx = {v: i for i, v in enumerate(order)}
    base = h.vcount()
    h.add_vertices(len(Z))
    e, w = [], []
    for z, acc in zip(Z.zone, Z.access):
        for s, dm in acc.items():
            e.append((idx[s], base + z))
            w.append(dm / nb.WALK_M_PER_MIN * 60)
    h.add_edges(e, attributes={"t_s": w})
    T = np.array(h.distances(source=range(base), target=range(base, base + len(Z)), weights="t_s", mode="out")) / 60
    return T, T.min(1)


def matched_louvain(h: ig.Graph, k: int, seed: int) -> tuple[np.ndarray, float]:
    """Louvain with its resolution lowered or raised until it finds k communities (best of 5 runs at that value)."""
    best = None
    for g in np.geomspace(0.02, 3.0, 60):
        parts = cm.runs(h, "louvain", resolution=g, n=5, seed=seed)
        p = max(parts, key=lambda q: h.modularity(q, resolution=g))
        c = int(p.max() + 1)
        if best is None or abs(c - k) < abs(best[2] - k):
            best = (p, g, c)
    return best[0], float(best[1])


# ------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--osm-extract", required=True, help="output folder of osm_extract.py")
    ap.add_argument("--partitions", required=True, help="stop_partitions.csv from communities.py")
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    out, osm, raw = Path(a.out), Path(a.osm_extract), Path(a.raw)
    out.mkdir(parents=True, exist_ok=True)
    random.seed(a.seed)

    U, D, W = nb.load_saved_graphs(a.metrics)
    times, _ = nb.smoothed_link_times(a.gtfs, a.date, D)
    nb.add_smoothed_times(U, D, times)
    nodes = list(U.nodes)
    lat = np.array([U.nodes[v]["lat"] for v in nodes])
    lon = np.array([U.nodes[v]["lon"] for v in nodes])
    sx, sy = TO_BNG.transform(lon, lat)
    sx, sy = np.asarray(sx), np.asarray(sy)
    cands = pd.read_csv(osm / "osm_target_candidates.csv")
    places = pd.read_csv(osm / "osm_places.csv")
    polys = json.loads((osm / "osm_target_polygons.json").read_text(encoding="utf-8"))

    T, Z, info = choose_targets(cands, places, polys, sx, sy, nodes)
    R = {"rules_min_area_ha": RULES, "named_points": sorted(NAMED_POINTS), "access_m": ACCESS_M, "merge_m": MERGE_M,
         "destinations": int(len(T)), "zones": int(len(Z)), "not_served_by_a_stop_within_500m": info["unserved"],
         "destinations_by_category": T.category.value_counts().to_dict()}
    census, R["census_check"] = census_check(raw, T, polys, sx, sy)
    census.to_csv(out / "census_workplaces_check.csv", index=False)

    CW = nx.DiGraph()
    CW.add_nodes_from(nodes)
    CW.add_edges_from(nb.bus_walk_graph(D, W).edges(data=True))
    Tm, tmin = catchments(CW, Z, nodes)
    zone_time = Tm.argmin(1)
    zx, zy = TO_BNG.transform(Z.lon.values, Z.lat.values)
    # straight line: nearest destination polygon or point, by distance
    Dz = np.full((len(nodes), len(Z)), np.inf)
    for r in T.itertuples():
        if r.geometry == "point":
            d = np.hypot(sx - r.x, sy - r.y)
        else:
            rings = [TO_BNG.transform(np.array(ring)[:, 0], np.array(ring)[:, 1]) for ring in polys[r.osm]]
            d = distance_to_polygon(sx, sy, rings)
        Dz[:, r.zone] = np.minimum(Dz[:, r.zone], d)
    zone_line = Dz.argmin(1)
    R["minutes_to_nearest_destination"] = {"median": float(np.median(tmin)), "p90": float(np.percentile(tmin, 90)),
                                          "max": float(tmin.max()), "share_within_15": float((tmin <= 15).mean()),
                                          "share_within_30": float((tmin <= 30).mean())}

    # 4. comparison with the communities
    parts = pd.read_csv(a.partitions).set_index("node").loc[nodes]
    hU, o1 = nb.to_ig(U, False)
    G2 = nx.Graph()
    G2.add_nodes_from(nodes)
    G2.add_edges_from(U.edges())
    G2.add_edges_from((int(r.u), int(r.v)) for r in W.itertuples())
    hW, o2 = nb.to_ig(G2, False)
    assert o1 == nodes and o2 == nodes
    K = len(Z)
    used_time, used_line = len(np.unique(zone_time)), len(np.unique(zone_line))
    P = {"catchment_time": zone_time, "catchment_straight_line": zone_line, "louvain": parts["louvain"].values,
         "louvain_walk800": parts["louvain_walk800"].values,
         f"kmeans_{K}": cm.kmeans_labels(np.column_stack([sx, sy]) / 1000, K)}
    P[f"louvain_{K}_matched"], gamma = matched_louvain(hU, K, a.seed)
    names = {"catchment_time": "Catchments by travel time", "catchment_straight_line": "Catchments by straight-line distance",
             "louvain": "Louvain communities, bus", "louvain_walk800": "Louvain communities, bus + walking",
             f"kmeans_{K}": f"k-means, {K} regions", f"louvain_{K}_matched": f"Louvain with resolution {gamma:.2f}"}
    comp = {}
    for key, p in P.items():
        comp[key] = {"label": names[key], "parts": int(len(np.unique(p))), "Q_bus": float(hU.modularity(cm.codes(p))),
                     "Q_bus_plus_walk": float(hW.modularity(cm.codes(p))),
                     "nmi_with_catchments": cm.nmi(p, zone_time), "ari_with_catchments": cm.ari(p, zone_time),
                     "nmi_with_louvain_bus": cm.nmi(p, P["louvain"]),
                     "nmi_with_louvain_bus_walk": cm.nmi(p, P["louvain_walk800"])}
    R["partitions"] = comp
    R["catchment_zones_used"] = {"travel_time": used_time, "straight_line": used_line}
    R["matched_louvain_resolution"] = gamma
    contrib = cm.part_contributions(hU, cm.codes(zone_time))

    # tables
    Z["stops_in_catchment"] = [int((zone_time == z).sum()) for z in Z.zone]
    Z["median_minutes_in_catchment"] = [float(np.median(tmin[zone_time == z])) if (zone_time == z).any() else np.nan
                                        for z in Z.zone]
    Z["access_stops"] = Z.access.map(len)
    Z["Q_c_bus"] = [float(contrib.loc[i, "Q_c"]) if i in contrib.index else 0.0
                    for i in pd.factorize(pd.Series(zone_time))[1].get_indexer(Z.zone)]
    Z.drop(columns="access").to_csv(out / "zones.csv", index=False)
    T.sort_values(["zone", "priority"])[["zone", "name", "category", "area_ha", "lat", "lon", "osm", "operator", "tags",
                                         "nearest_stop_m", "access_stops"]].to_csv(out / "commuter_targets.csv", index=False)
    st = pd.DataFrame({"node": nodes, "name": [U.nodes[v]["name"] for v in nodes], "lat": lat, "lon": lon,
                       "zone_by_time": zone_time, "zone_label": Z.set_index("zone").loc[zone_time, "label"].values,
                       "minutes_to_zone": tmin, "zone_by_straight_line": zone_line,
                       "minutes_to_city_centre_zone": np.nan})
    st[f"kmeans_{K}"] = P[f"kmeans_{K}"]
    st[f"louvain_{K}_matched"] = P[f"louvain_{K}_matched"]
    cc = Z.index[Z.members.str.contains("Old Market Square|Lace Market")]
    if len(cc):
        st["minutes_to_city_centre_zone"] = Tm[:, int(Z.loc[cc[0], "zone"])]
        R["city_centre_zone"] = {"zone": int(Z.loc[cc[0], "zone"]), "members": Z.loc[cc[0], "members"],
                                 "median_minutes_from_all_stops": float(np.median(st["minutes_to_city_centre_zone"]))}
    st.to_csv(out / "stop_regions.csv", index=False)
    (out / "results.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
    figures(out, U, nodes, T, Z, P, comp, K, gamma)
    write_summary(out, T, Z, R, census, K)
    print(f"{len(T)} destinations in {K} zones; catchments Q {comp['catchment_time']['Q_bus']:.3f}, NMI with Louvain "
          f"{comp['catchment_time']['nmi_with_louvain_bus']:.3f}; k-means Q {comp[f'kmeans_{K}']['Q_bus']:.3f}")


# ------------------------------------------------------------------------------ figures and summary
def figures(out, U, nodes, T, Z, P, comp, K, gamma):
    pos = {v: tf.km(U.nodes[v]["lat"], U.nodes[v]["lon"]) for v in nodes}
    uv = list(U.edges())
    seg = np.array([[pos[u], pos[v]] for u, v in uv], float)
    from matplotlib.collections import LineCollection
    from matplotlib.lines import Line2D

    # map of the destinations
    w, h = 1400, 1150
    fig = tf.new_fig(w, h, tf.CARD)
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.84])
    ax.add_collection(LineCollection(seg, colors="#C9CED6", linewidths=1.6 * tf.PT, zorder=1))
    tx = np.array([tf.km(la, lo) for la, lo in zip(T.lat, T.lon)])
    ax.scatter(tx[:, 0], tx[:, 1], s=40 + 4 * np.sqrt(T.area_ha.values) * 6, c=[CATEGORY_COLOUR[c] for c in T.category],
               edgecolors=tf.CARD, linewidths=1.0, zorder=3, alpha=0.95)
    placed, outside = [], []
    for r, (x, y) in sorted(zip(Z.itertuples(), [tf.km(la, lo) for la, lo in zip(Z.lat, Z.lon)]), key=lambda q: -q[0].area_ha):
        if not (-9.2 < x < 9.2 and -9.6 < y < 7.6):
            outside.append(r.label)
            continue
        if any(abs(x - px) < 1.6 and abs(y - py) < 0.45 for px, py in placed):
            continue
        placed.append((x, y))
        tf.halo(ax.text(x, y + 0.32, r.label, fontsize=14 * tf.PT, color=tf.INK, ha="center", va="bottom", zorder=5),
                tf.CARD, width=4)
    ax.set_xlim(-9.2, 9.2)
    ax.set_ylim(-9.6, 7.6)
    ax.set_aspect("equal")
    ax.set_axis_off()
    cats = [c for c in PRIORITY if c in set(T.category)]
    ax.legend(handles=[Line2D([], [], marker="o", lw=0, color=CATEGORY_COLOUR[c], ms=8, label=CATEGORY_LABEL[c]) for c in cats],
              loc="lower left", frameon=True, facecolor=tf.CARD, edgecolor="none", fontsize=15 * tf.PT)
    fig.text(30 / w, 1 - 30 / h, "Where commuters go: destinations from OpenStreetMap", fontsize=30 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 80 / h, textwrap.fill(
        f"{len(T)} destinations with a bus stop within {ACCESS_M:.0f} m, joined into {K} zones where closer than "
        f"{MERGE_M:.0f} m (a label per zone; '+n' counts the others in it). Dot area grows with the site's area. "
        f"Outside this window: {', '.join(sorted(outside))}.",
        int(w / 11.5)), fontsize=19 * tf.PT, color=tf.INK2, va="top", linespacing=1.4)
    tf.save(fig, out / "fig_commuter_targets.png", {}, w, h)

    # catchments against communities and k-means
    panels = [("catchment_time", f"Catchments of {comp['catchment_time']['parts']} destination zones: "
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
            ax.scatter(zxy[:, 0], zxy[:, 1], marker="*", s=70, color=tf.INK, edgecolors=tf.CARD, linewidths=0.6, zorder=6)
        fig.text((i + 0.5) / 3, 0.785, caption, ha="center", va="bottom", fontsize=21 * tf.PT, color=tf.INK, fontweight="bold")
    c = comp["catchment_time"]
    fig.text(30 / w, 1 - 30 / h, "Regions around commuter destinations against the bus network's communities",
             fontsize=30 * tf.PT, fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 78 / h, textwrap.fill(
        f"Left: each stop joins the destination zone (stars) it reaches soonest by bus and walking. Agreement with the "
        f"communities: NMI {c['nmi_with_louvain_bus']:.2f} (k-means: {comp[f'kmeans_{K}']['nmi_with_louvain_bus']:.2f}). "
        f"Louvain with its resolution set to give {comp[f'louvain_{K}_matched']['parts']} communities scores "
        f"Q = {comp[f'louvain_{K}_matched']['Q_bus']:.2f}.", int(w / 11.5)),
        fontsize=21 * tf.PT, color=tf.INK2, va="top", linespacing=1.4)
    tf.save(fig, out / "fig_target_regions.png", {}, w, h)


def write_summary(out, T, Z, R, census, K):
    c = R["census_check"]
    mt = R["minutes_to_nearest_destination"]
    L = ["# Regions around commuter destinations", "",
         "Written by `code/target_regions.py`. The destinations come from OpenStreetMap (`osm_extract.py`) by fixed rules; "
         "**check the list in `commuter_targets.csv`**, because OpenStreetMap is edited by volunteers and its tags vary.", "",
         "## 1. The destinations", "",
         "Rules (OpenStreetMap areas, minimum size): " + "; ".join(
             f"{CATEGORY_LABEL[k].lower()} {v:g} ha" for k, v in RULES.items()) +
         f"; plus the Lace Market (a named point) and the city and town centres (OpenStreetMap's place points: Old Market "
         f"Square and the centres of Beeston, Bulwell, Arnold, West Bridgford, Hucknall and the other towns) as the main "
         f"shopping areas. Garden centres, car dealers, warehouses and logistics offices are left out. The "
         f"OpenStreetMap extract covers Nottinghamshire only, so destinations in Leicestershire and Derbyshire "
         f"(Loughborough, East Midlands Airport, Long Eaton, Ilkeston) are missing. A destination counts only if a stop is within {ACCESS_M:.0f} m, and destinations whose centres are less "
         f"than {MERGE_M:.0f} m apart form one zone. Result: **{R['destinations']} destinations in {K} zones**.", "",
         "| Zone | Destinations in it | Kind | Area (ha) | Stops within 500 m | Stops in its catchment | Median minutes to it |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in Z.itertuples():
        L.append(f"| {r.zone} | {r.members} | {r.categories.replace('_', ' ')} | {r.area_ha:.1f} | {r.access_stops} | "
                 f"{r.stops_in_catchment} | {r.median_minutes_in_catchment:.1f} |")
    if R["not_served_by_a_stop_within_500m"]:
        L += ["", "Left out because no NCT stop is within 500 m: " + "; ".join(
            f"{x['name']} ({x['category'].replace('_', ' ')}, nearest stop {x['nearest_stop_m'] / 1000:.1f} km)"
            for x in R["not_served_by_a_stop_within_500m"]) + "."]
    top = census.head(20)
    L += ["", "## 2. Check against the 2011 census", "",
          f"Workers by workplace MSOA (people working at home left out), for the {c['msoas_near_network']} MSOAs whose "
          f"centre is within 1 km of a stop ({c['workers_in_them_2011']:,} workers). The 20 biggest workplace MSOAs hold "
          f"{100 * c['top_20_share_of_workers']:.0f}% of these workers. **{c['top_20_with_destination_within_1km']} of the 20 "
          f"have a chosen destination within 1 km of their centre**, covering {100 * c['top_20_workers_covered_share']:.0f}% "
          f"of their workers. Over all MSOAs near the network, those with a destination within 1 km hold "
          f"{100 * c['workers_in_msoas_with_destination_within_1km_share']:.0f}% of the workers and "
          f"{100 * c['bus_commuters_to_msoas_with_destination_within_1km_share']:.0f}% of the people who commute by bus. "
          "MSOA centres are population-weighted, so for areas with many jobs and few residents they can sit away from "
          "the jobs.", "",
          "| MSOA | Workers (2011) | Of whom by bus | Nearest destination | Distance (km) |", "| --- | --- | --- | --- | --- |"]
    for r in top.itertuples():
        L.append(f"| {r.msoa_name} | {r.workers_2011:,.0f} | {r.bus_commuters_2011:,.0f} | {r.nearest_destination} | "
                 f"{r.distance_to_it_m / 1000:.1f} |")
    P = R["partitions"]
    L += ["", "## 3. Catchments", "",
          f"Each stop joins the zone it reaches soonest (bus in the direction of travel, walks of up to 10 minutes between "
          f"stops, then the walk to the destination; no waiting time). Median time to the nearest destination "
          f"{mt['median']:.1f} min; 90% of stops within {mt['p90']:.1f} min; {100 * mt['share_within_15']:.0f}% within 15 min. "
          f"Catchments use {R['catchment_zones_used']['travel_time']} of the {K} zones.", "",
          "## 4. Against the communities", "",
          "| Partition | Parts | Q, bus | Q, bus + walking | NMI with catchments | NMI with bus communities | NMI with bus + walking communities |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for v in P.values():
        L.append(f"| {v['label']} | {v['parts']} | {v['Q_bus']:.3f} | {v['Q_bus_plus_walk']:.3f} | {v['nmi_with_catchments']:.2f} | "
                 f"{v['nmi_with_louvain_bus']:.2f} | {v['nmi_with_louvain_bus_walk']:.2f} |")
    L += ["", "Files: `commuter_targets.csv` (every destination, with its OpenStreetMap id), `zones.csv`, `stop_regions.csv` "
          "(each stop's zone, minutes to it and minutes to the city-centre zone), `census_workplaces_check.csv`."]
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
