"""
communities.py - community structure of Nottingham's bus network (latest supervisor meeting, December 2026).

  A. Methods. Louvain against Leiden on the same graph: unweighted, weighted by buses a day, and weighted by
     1/minutes. Each method is run 20 times; the best run is kept, and the 20 runs show how stable each method is.
     Also checks Leiden's guarantee that every community is connected (Louvain does not promise this).
  B. Walking. The same with footpath links added between stops up to 10 (and 5) minutes' walk apart.
  C. Directed. Directed modularity (Leicht and Newman 2008) with Louvain (networkx; igraph's Leiden is undirected
     only), on the bus graph in its direction of travel and on bus plus walking.
  D. Regions. Each stop goes into an official area: its local authority district and its census MSOA (from the
     nearest population-weighted LSOA centre), or into k-means clusters of the stop positions, a purely geographic
     split. For each partition: its modularity, and its agreement (NMI, ARI) with the communities.
  E. Commuting. Louvain on the 2011 census journeys to work between MSOAs (bus commuters; and all modes), compared
     with the bus network's communities, at the same level of detail (Louvain's resolution is tuned so both have the
     same number of communities) and against geography baselines.

Modularity reads a weight as the strength of a tie, so minutes are never used directly as a modularity weight.

Run from the Dissertation folder (about 2 minutes), after network_metrics.py:
  .venv/bin/python -I code/communities.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics
      --raw data/raw --out outputs/communities
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import textwrap
import time
import zipfile
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.collections import LineCollection
from pyproj import Transformer
from scipy.cluster.vq import kmeans2
from scipy.spatial import cKDTree

import network_build as nb
import talk_figures as tf                      # shared look: colours, fonts, map coordinates

RUNS = 20
CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948", "#7a5c3e", "#3fb8c4"]
IMD_FILE = "imd2025/File_7_IoD2025_All_Ranks_Scores_Deciles_Population_Denominators.csv"


def codes(x) -> np.ndarray:
    return pd.factorize(pd.Series(list(x)))[0]


def nmi(a, b) -> float:
    return float(ig.compare_communities(list(codes(a)), list(codes(b)), method="nmi"))


def ari(a, b) -> float:
    return float(ig.compare_communities(list(codes(a)), list(codes(b)), method="adjusted_rand"))


def part_contributions(h: ig.Graph, membership, weights=None) -> pd.DataFrame:
    """Each part's share of the modularity, Q_c = l_c/m - (d_c/2m)^2 (weighted if weights given); they sum to Q."""
    w = np.ones(h.ecount()) if weights is None else np.asarray(h.es[weights] if isinstance(weights, str) else weights, float)
    mem = np.asarray(membership)
    el = np.array(h.get_edgelist())
    m = w.sum()
    inside = mem[el[:, 0]] == mem[el[:, 1]]
    l_c = pd.Series(w[inside]).groupby(mem[el[inside, 0]]).sum()
    strength = np.zeros(h.vcount())
    np.add.at(strength, el[:, 0], w)
    np.add.at(strength, el[:, 1], w)
    d_c = pd.Series(strength).groupby(mem).sum()
    stops = pd.Series(1, index=range(h.vcount())).groupby(mem).sum()
    df = pd.DataFrame({"stops": stops, "links_inside": l_c, "link_ends": d_c}).fillna(0)
    df["links_leaving"] = df["link_ends"] - 2 * df["links_inside"]
    df["share_of_links_kept_inside"] = 2 * df["links_inside"] / df["link_ends"].where(df["link_ends"] > 0)
    df["Q_c"] = df["links_inside"] / m - (df["link_ends"] / (2 * m)) ** 2
    return df


def runs(h: ig.Graph, method: str, weights=None, resolution=1.0, n=RUNS, seed=0) -> list[np.ndarray]:
    random.seed(seed)                                            # igraph draws from Python's random module
    out = []
    for _ in range(n):
        if method == "louvain":
            p = h.community_multilevel(weights=weights, resolution=resolution)
        else:
            p = h.community_leiden(objective_function="modularity", weights=weights, resolution=resolution, n_iterations=-1)
        out.append(np.array(p.membership))
    return out


def describe(h: ig.Graph, parts: list[np.ndarray], weights=None) -> tuple[dict, np.ndarray]:
    qs = np.array([h.modularity(p, weights=weights) for p in parts])
    best = parts[int(np.argmax(qs))]
    groups = pd.Series(range(h.vcount())).groupby(best).apply(list)
    stab = [nmi(a, b) for a, b in combinations(parts, 2)]
    return {"Q_best": float(qs.max()), "Q_mean": float(qs.mean()), "Q_sd": float(qs.std(ddof=1)),
            "communities": int(best.max() + 1), "largest_community": int(groups.map(len).max()),
            "smallest_community": int(groups.map(len).min()),
            "disconnected_communities": int(sum(not h.induced_subgraph(g).is_connected() for g in groups)),
            "stability_mean_nmi_between_runs": float(np.mean(stab))}, best


def louvain_directed(G: nx.DiGraph, n=RUNS, seed=0) -> tuple[float, list[set]]:
    best_q, best = -1.0, None
    for s in range(n):
        comms = nx.community.louvain_communities(G, weight=None, seed=seed + s)
        q = nx.community.modularity(G, comms, weight=None)
        if q > best_q:
            best_q, best = q, comms
    return float(best_q), best


def membership_of(comms: list[set], nodes: list) -> np.ndarray:
    lab = {n: i for i, c in enumerate(comms) for n in c}
    return np.array([lab[n] for n in nodes])


def kmeans_labels(xy: np.ndarray, k: int, seeds=10) -> np.ndarray:
    best, best_cost = None, np.inf
    for s in range(seeds):
        cent, lab = kmeans2(xy, k, minit="++", seed=s)
        cost = ((xy - cent[lab]) ** 2).sum()
        if cost < best_cost and len(np.unique(lab)) == k:
            best, best_cost = lab, cost
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True, help="output folder of network_metrics.py")
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    raw, out = Path(a.raw), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    tick = lambda msg: print(f"[{time.time() - t0:6.1f}s] {msg}", flush=True)

    U, D, W = nb.load_saved_graphs(a.metrics)
    times, _ = nb.smoothed_link_times(a.gtfs, a.date, D)
    nb.add_smoothed_times(U, D, times)
    for _, _, d in U.edges(data=True):
        d["per_minute"] = 60.0 / d["t_s"]                        # 1/minutes: quick links count as strong ties
    nodes = list(U.nodes)
    h, hn = nb.to_ig(U, False, ("trips", "per_minute"))
    assert hn == nodes
    R = {"stops": len(nodes), "links": U.number_of_edges(), "runs_per_method": RUNS, "seed": a.seed}
    P = {}                                                       # stop partitions, aligned with `nodes`

    # ---------------------------------------------------------------- A. Louvain against Leiden
    A = {}
    best = {}
    for wname, w in (("unweighted", None), ("buses_per_day", "trips"), ("per_minute", "per_minute")):
        A[wname] = {}
        for method in ("louvain", "leiden"):
            A[wname][method], best[(wname, method)] = describe(h, runs(h, method, w, seed=a.seed), w)
        A[wname]["nmi_louvain_vs_leiden"] = nmi(best[(wname, "louvain")], best[(wname, "leiden")])
        A[wname]["ari_louvain_vs_leiden"] = ari(best[(wname, "louvain")], best[(wname, "leiden")])
    A["nmi_unweighted_vs_buses_per_day_louvain"] = nmi(best[("unweighted", "louvain")], best[("buses_per_day", "louvain")])
    A["nmi_unweighted_vs_per_minute_louvain"] = nmi(best[("unweighted", "louvain")], best[("per_minute", "louvain")])
    R["A_methods"] = A
    P["louvain"], P["leiden"] = best[("unweighted", "louvain")], best[("unweighted", "leiden")]
    P["louvain_buses_per_day"] = best[("buses_per_day", "louvain")]
    tick(f"A: Louvain Q {A['unweighted']['louvain']['Q_best']:.4f}, Leiden Q {A['unweighted']['leiden']['Q_best']:.4f}, "
         f"NMI {A['unweighted']['nmi_louvain_vs_leiden']:.3f}")

    # ---------------------------------------------------------------- B. with walking links
    B = {}
    hw = {}
    for limit in (800, 400):
        G = nx.Graph()
        G.add_nodes_from(nodes)
        G.add_edges_from(U.edges())
        G.add_edges_from((int(r.u), int(r.v)) for r in W.itertuples() if r.walk_m <= limit)
        hw[limit], gn = nb.to_ig(G, False)
        assert gn == nodes
        res = {"walk_limit_m": limit, "walk_limit_min": limit / nb.WALK_M_PER_MIN, "links": hw[limit].ecount(),
               "walking_links_added": hw[limit].ecount() - h.ecount()}
        for method in ("louvain", "leiden"):
            res[method], P[f"{method}_walk{limit}"] = describe(hw[limit], runs(hw[limit], method, seed=a.seed))
        lw = P[f"louvain_walk{limit}"]
        res.update(nmi_louvain_vs_leiden=nmi(lw, P[f"leiden_walk{limit}"]), nmi_with_bus_only_louvain=nmi(lw, P["louvain"]),
                   ari_with_bus_only_louvain=ari(lw, P["louvain"]),
                   Q_of_bus_only_communities_on_this_graph=float(hw[limit].modularity(P["louvain"])),
                   Q_of_these_communities_on_bus_only_graph=float(h.modularity(lw)))
        B[f"walk_{limit}m"] = res
    R["B_walking"] = B
    tick(f"B: with 10-min walking, Louvain Q {B['walk_800m']['louvain']['Q_best']:.4f}, "
         f"{B['walk_800m']['louvain']['communities']} communities, NMI with bus only {B['walk_800m']['nmi_with_bus_only_louvain']:.3f}")

    # ---------------------------------------------------------------- C. directed
    Dg = nx.DiGraph()
    Dg.add_nodes_from(nodes)
    Dg.add_edges_from(D.edges())
    CW = nx.DiGraph()
    CW.add_nodes_from(nodes)
    CW.add_edges_from(nb.bus_walk_graph(D, W).edges())
    C = {}
    for key, G, und in (("bus", Dg, P["louvain"]), ("bus_plus_walk_10min", CW, P["louvain_walk800"])):
        q, comms = louvain_directed(G, seed=a.seed)
        mem = membership_of(comms, nodes)
        P[f"louvain_directed_{key}"] = mem
        und_sets = [set(np.array(nodes)[und == c]) for c in np.unique(und)]
        C[key] = {"arcs": G.number_of_edges(), "Q_directed_best": q, "communities": len(comms),
                  "nmi_with_undirected_louvain": nmi(mem, und), "ari_with_undirected_louvain": ari(mem, und),
                  "Q_directed_of_undirected_communities": float(nx.community.modularity(G, und_sets, weight=None))}
    R["C_directed"] = C
    tick(f"C: directed bus Q {C['bus']['Q_directed_best']:.4f}, NMI with undirected {C['bus']['nmi_with_undirected_louvain']:.3f}")

    # ---------------------------------------------------------------- D. regions of the city
    lat = np.array([U.nodes[n]["lat"] for n in nodes])
    lon = np.array([U.nodes[n]["lon"] for n in nodes])
    bx, by = Transformer.from_crs(4326, 27700, always_xy=True).transform(lon, lat)
    sxy = np.column_stack([bx, by])
    lsoa = pd.read_csv(raw / "ons_geography/lsoa2021_pwc.csv", encoding="utf-8-sig")[["Code", "x", "y"]]
    imd = pd.read_csv(raw / IMD_FILE, usecols=["LSOA code (2021)", "LSOA name (2021)", "Local Authority District name (2024)"])
    lsoa = lsoa.merge(imd, left_on="Code", right_on="LSOA code (2021)")          # England only
    d_l, k_l = cKDTree(lsoa[["x", "y"]].values).query(sxy)
    P["district"] = lsoa["Local Authority District name (2024)"].values[k_l]
    P["msoa"] = lsoa["LSOA name (2021)"].str[:-1].values[k_l]                     # "Nottingham 001A" is in MSOA "Nottingham 001"
    km_xy = sxy / 1000
    n_comm = int(P["louvain"].max() + 1)
    n_dist, n_msoa = len(np.unique(P["district"])), len(np.unique(P["msoa"]))
    for k in sorted({n_dist, n_comm, n_msoa}):
        P[f"kmeans_{k}"] = kmeans_labels(km_xy, k)
    S = pd.read_csv(Path(a.metrics) / "stop_measures.csv").set_index("node")
    P["colour_corridor"] = S.loc[nodes, "colour_corridor"].values
    regions = {"louvain": "Louvain communities (bus links)", "leiden": "Leiden communities (bus links)",
               "district": "Local authority districts", "msoa": "Census areas (MSOAs, 2021)",
               **{f"kmeans_{k}": f"k-means clusters of stop positions, k = {k}" for k in sorted({n_dist, n_comm, n_msoa})},
               "colour_corridor": "NCT colour corridors (route branding)"}
    Dres = {"stop_to_lsoa_centre_m": {"median": float(np.median(d_l)), "p95": float(np.percentile(d_l, 95)),
                                      "max": float(d_l.max())},
            "districts": pd.Series(P["district"]).value_counts().to_dict(), "partitions": {}}
    for key, label in regions.items():
        mem = codes(P[key])
        el = np.array(h.get_edgelist())
        share_in = float((mem[el[:, 0]] == mem[el[:, 1]]).mean())
        expected = float(((pd.Series(h.degree()).groupby(mem).sum() / (2 * h.ecount())) ** 2).sum())
        Dres["partitions"][key] = {"label": label, "parts": int(mem.max() + 1), "Q_bus": float(h.modularity(mem)),
                                   "share_of_links_inside": share_in, "share_expected_by_chance": expected,
                                   "Q_if_no_link_crossed": 1 - expected,
                                   "Q_bus_plus_walk_10min": float(hw[800].modularity(mem)),
                                   "nmi_with_louvain": nmi(mem, P["louvain"]), "ari_with_louvain": ari(mem, P["louvain"])}
    contrib = part_contributions(h, codes(P["district"]))
    contrib.index = pd.Index(pd.factorize(pd.Series(P["district"]))[1], name="district")
    contrib.sort_values("stops", ascending=False).to_csv(out / "district_contributions.csv")
    Dres["district_contributions"] = contrib.sort_values("stops", ascending=False).round(4).reset_index().to_dict("records")
    R["D_regions"] = Dres
    tick(f"D: districts Q {Dres['partitions']['district']['Q_bus']:.4f} ({n_dist} parts), MSOAs "
         f"Q {Dres['partitions']['msoa']['Q_bus']:.4f} ({n_msoa}), k-means k={n_comm} Q {Dres['partitions'][f'kmeans_{n_comm}']['Q_bus']:.4f}")

    # ---------------------------------------------------------------- E. commuting communities (census 2011)
    ms = pd.read_csv(raw / "ons_geography/msoa2011_pwc.csv", encoding="utf-8-sig")
    d_m, k_m = cKDTree(ms[["x", "y"]].values).query(sxy)
    stop_msoa = ms["Code"].values[k_m]
    study = sorted(set(stop_msoa))
    with zipfile.ZipFile(raw / "census_od_2011/wu03ew_msoa.zip") as z:
        od = pd.read_csv(z.open("wu03ew_msoa.csv"), usecols=[0, 1, 2, 6])
    od.columns = ["o", "d", "all", "bus"]
    inside = od[od["o"].isin(study) & od["d"].isin(study)]
    od = inside[inside["o"] != inside["d"]]
    Eres = {"msoas_with_a_stop": len(study), "stop_to_msoa_centre_m_median": float(np.median(d_m)),
            "commuters_between_these_msoas": {"all": int(od["all"].sum()), "bus": int(od["bus"].sum())},
            "commuters_living_and_working_in_same_msoa": {"all": int(inside.loc[inside["o"] == inside["d"], "all"].sum()),
                                                         "bus": int(inside.loc[inside["o"] == inside["d"], "bus"].sum())},
            "modes": {}}
    idx = {c: i for i, c in enumerate(study)}
    names11 = dict(zip(ms["Code"], ms["Name"]))
    msoa_rows = pd.DataFrame({"msoa": study, "name": [names11[c] for c in study]})
    for mode in ("bus", "all"):
        f = od[od[mode] > 0]
        key = pd.DataFrame({"a": np.minimum(f["o"].map(idx), f["d"].map(idx)), "b": np.maximum(f["o"].map(idx), f["d"].map(idx)),
                            "w": f[mode]}).groupby(["a", "b"])["w"].sum().reset_index()
        hc = ig.Graph(n=len(study), edges=list(zip(key["a"], key["b"])))
        hc.es["w"] = key["w"].astype(float).tolist()
        res, cm = describe(hc, runs(hc, "louvain", "w", seed=a.seed), "w")
        resl, cml = describe(hc, runs(hc, "leiden", "w", seed=a.seed), "w")
        res = {"pairs_with_flow": int(len(key)), "louvain": res, "leiden": resl, "nmi_louvain_vs_leiden": nmi(cm, cml)}
        msoa_rows[f"commuting_community_{mode}"] = cm
        stop_comm = cm[[idx[c] for c in stop_msoa]]
        P[f"commuting_{mode}"] = stop_comm
        k_target = int(cm.max() + 1)
        # bus communities with the same number of parts: lower Louvain's resolution until the counts match
        # A run at one resolution can give a different count from another run at the same resolution, so keep
        # every run, at every resolution on the grid, that has exactly k_target parts, and take the one with the
        # highest (ordinary) modularity. Only if no run hits k_target exactly, take the closest count.
        grid = np.round(np.r_[np.arange(0.02, 0.2, 0.01), np.arange(0.2, 1.01, 0.05)], 3)
        tried = [(g, p) for g in grid for p in runs(h, "louvain", resolution=g, n=5, seed=a.seed)]
        exact = [(g, p) for g, p in tried if int(p.max() + 1) == k_target]
        if not exact:
            gap = min(abs(int(p.max() + 1) - k_target) for _, p in tried)
            exact = [(g, p) for g, p in tried if abs(int(p.max() + 1) - k_target) == gap]
        g_best, coarse = max(exact, key=lambda gp: h.modularity(gp[1]))
        P[f"louvain_coarse_{mode}"] = coarse
        k_geo = kmeans_labels(km_xy, k_target)
        P[f"kmeans_{k_target}_{mode}"] = k_geo
        # each MSOA's bus community: the one most of its stops are in
        bus_of_msoa = pd.Series(P["louvain"]).groupby(stop_msoa).agg(lambda s: s.value_counts().index[0])
        bus_mem = codes(bus_of_msoa.reindex(study).values)
        coarse_of_msoa = pd.Series(coarse).groupby(stop_msoa).agg(lambda s: s.value_counts().index[0])
        coarse_mem = codes(coarse_of_msoa.reindex(study).values)
        res.update({
            "resolution_for_same_number_of_bus_communities": float(g_best),
            "bus_communities_at_that_resolution": int(coarse.max() + 1),
            "stop_level": {"nmi_with_bus_louvain": nmi(stop_comm, P["louvain"]), "ari_with_bus_louvain": ari(stop_comm, P["louvain"]),
                           "nmi_with_bus_louvain_same_size": nmi(stop_comm, coarse),
                           "ari_with_bus_louvain_same_size": ari(stop_comm, coarse),
                           "nmi_with_districts": nmi(stop_comm, P["district"]),
                           "nmi_with_kmeans_same_size": nmi(stop_comm, k_geo),
                           "nmi_bus_same_size_with_kmeans_same_size": nmi(coarse, k_geo)},
            "Q_on_bus_graph": {"commuting_communities": float(h.modularity(codes(stop_comm))),
                               "bus_communities_same_size": float(h.modularity(coarse)),
                               "kmeans_same_size": float(h.modularity(k_geo))},
            "Q_on_commuting_graph": {"commuting_communities": float(hc.modularity(cm, weights="w")),
                                     "bus_communities_by_majority_of_stops": float(hc.modularity(bus_mem, weights="w")),
                                     "bus_communities_same_size_by_majority": float(hc.modularity(coarse_mem, weights="w"))},
        })
        Eres["modes"][mode] = res
        tick(f"E: {mode} commuting, {k_target} communities (Q {res['louvain']['Q_best']:.3f}); stop-level NMI with bus "
             f"communities of the same size {res['stop_level']['nmi_with_bus_louvain_same_size']:.3f}, with k-means "
             f"{res['stop_level']['nmi_with_kmeans_same_size']:.3f}")
    msoa_rows.to_csv(out / "msoa_commuting_communities.csv", index=False)
    R["E_commuting"] = Eres

    # ---------------------------------------------------------------- save
    part = pd.DataFrame({"node": nodes, "name": [U.nodes[n]["name"] for n in nodes], "lat": lat, "lon": lon,
                         "msoa2011": stop_msoa, **{k: v for k, v in P.items()}})
    part.to_csv(out / "stop_partitions.csv", index=False)
    (out / "results.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
    figures(out, U, nodes, P, R, n_comm)
    write_summary(out, R, n_comm)
    tick("done")


# ------------------------------------------------------------------------------ figures
def draw(ax, seg, uv, labels, k_window=(9.2, 9.6, 7.6)):
    """Links coloured by part where both ends share it (grey where a link joins two parts); neighbours differ."""
    CG = nx.Graph()
    CG.add_nodes_from(set(labels.values()))
    for u, v in uv:
        if labels[u] != labels[v]:
            CG.add_edge(labels[u], labels[v])
    if CG.number_of_nodes() <= len(CAT):                          # few parts: each its own colour, largest first
        size = pd.Series(list(labels.values())).value_counts()
        shade = {c: i for i, c in enumerate(size.index)}
    else:                                                         # many parts: neighbouring parts get different colours
        shade = nx.greedy_color(CG, strategy="largest_first")
    cols = [CAT[shade[labels[u]] % len(CAT)] if labels[u] == labels[v] else "#C9CED6" for u, v in uv]
    order = np.argsort([c != "#C9CED6" for c in cols])           # grey underneath
    ax.add_collection(LineCollection(seg[order], colors=np.array(cols)[order], linewidths=2.4 * tf.PT, capstyle="round"))
    x, y_lo, y_hi = k_window
    ax.set_xlim(-x, x)
    ax.set_ylim(-y_lo, y_hi)
    ax.set_aspect("equal")
    ax.set_axis_off()


def panel_fig(out, name, U, nodes, panels, title, sub):
    pos = {n: tf.km(U.nodes[n]["lat"], U.nodes[n]["lon"]) for n in nodes}
    uv = list(U.edges())
    seg = np.array([[pos[u], pos[v]] for u, v in uv], float)
    w, h = 600 * len(panels), 900
    fig = tf.new_fig(w, h, tf.CARD)
    for i, (labels, caption) in enumerate(panels):
        ax = fig.add_axes([i / len(panels), 0.02, 1 / len(panels), 0.78])
        draw(ax, seg, uv, dict(zip(nodes, labels)))
        fig.text((i + 0.5) / len(panels), 0.805, caption, ha="center", va="bottom", fontsize=21 * tf.PT, color=tf.INK,
                 fontweight="bold")
    fig.text(30 / w, 1 - 30 / h, title, fontsize=30 * tf.PT, fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 78 / h, textwrap.fill(sub, int(w / 11.5)), fontsize=21 * tf.PT, color=tf.INK2, va="top",
             linespacing=1.4)
    tf.save(fig, out / name, {}, w, h)


def figures(out, U, nodes, P, R, n_comm):
    A, B, Dp, E = R["A_methods"], R["B_walking"], R["D_regions"]["partitions"], R["E_commuting"]["modes"]
    lv, ld = A["unweighted"]["louvain"], A["unweighted"]["leiden"]
    panel_fig(out, "fig_louvain_vs_leiden.png", U, nodes,
              [(P["louvain"], f"Louvain: {lv['communities']} communities, Q = {lv['Q_best']:.3f}"),
               (P["leiden"], f"Leiden: {ld['communities']} communities, Q = {ld['Q_best']:.3f}")],
              "Louvain and Leiden find almost the same communities",
              f"Unweighted bus network, best of {RUNS} runs each. Agreement NMI = {A['unweighted']['nmi_louvain_vs_leiden']:.2f}. "
              f"Grey links join two communities.")
    b8 = B["walk_800m"]
    panel_fig(out, "fig_walking_communities.png", U, nodes,
              [(P["louvain"], f"Bus links only: {lv['communities']} communities"),
               (P["louvain_walk800"], f"Plus walks up to 10 min: {b8['louvain']['communities']} communities")],
              "Adding footpath links merges neighbouring communities",
              f"Louvain, unweighted. Bus links drawn; colours show each stop's community. NMI between the two = "
              f"{b8['nmi_with_bus_only_louvain']:.2f}. {b8['walking_links_added']:,} walking links added.")
    panel_fig(out, "fig_regions.png", U, nodes,
              [(P["louvain"], f"Communities: Q = {Dp['louvain']['Q_bus']:.2f}"),
               (P["district"], f"Districts: Q = {Dp['district']['Q_bus']:.2f}"),
               (P[f"kmeans_{n_comm}"], f"{n_comm} k-means regions: Q = {Dp[f'kmeans_{n_comm}']['Q_bus']:.2f}")],
              "Any compact split of the city scores a high modularity",
              f"Modularity Q of each partition of the bus network. Agreement with the communities: districts NMI "
              f"{Dp['district']['nmi_with_louvain']:.2f}, k-means NMI {Dp[f'kmeans_{n_comm}']['nmi_with_louvain']:.2f}, "
              f"MSOAs NMI {Dp['msoa']['nmi_with_louvain']:.2f}.")
    eb = E["bus"]
    panel_fig(out, "fig_commuting.png", U, nodes,
              [(P["louvain_coarse_bus"], f"Bus network: {eb['bus_communities_at_that_resolution']} communities"),
               (P["commuting_bus"], f"Bus commuters, 2011: {eb['louvain']['communities']} communities")],
              "Bus-network communities against where bus commuters travel",
              f"Left: Louvain at resolution {eb['resolution_for_same_number_of_bus_communities']:g} (to match the number of "
              f"commuting communities). Right: Louvain on census flows between MSOAs; each stop takes its MSOA's community. "
              f"NMI = {eb['stop_level']['nmi_with_bus_louvain_same_size']:.2f}.")


def write_summary(out, R, n_comm):
    A, B, C, Dr, E = R["A_methods"], R["B_walking"], R["C_directed"], R["D_regions"], R["E_commuting"]
    L = ["# Communities of the bus network", "",
         f"Written by `code/communities.py`. Bus network: {R['stops']:,} stops, {R['links']:,} links (L-space). Each method was run "
         f"{RUNS} times; the table gives the best run's modularity Q, the mean ± sd over runs, and how alike the runs are.", "",
         "## A. Louvain against Leiden", "",
         "| Weights | Method | Best Q | Q over runs | Communities | Disconnected communities | Runs agree (mean NMI) |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    wl = {"unweighted": "None", "buses_per_day": "Buses a day", "per_minute": "1/minutes"}
    for wk, wlabel in wl.items():
        for mk in ("louvain", "leiden"):
            r = A[wk][mk]
            L.append(f"| {wlabel} | {mk.title()} | {r['Q_best']:.4f} | {r['Q_mean']:.4f} ± {r['Q_sd']:.4f} | {r['communities']} | "
                     f"{r['disconnected_communities']} | {r['stability_mean_nmi_between_runs']:.3f} |")
    L += ["", "Agreement between Louvain and Leiden (NMI): " + ", ".join(
        f"{wl[k]} {A[k]['nmi_louvain_vs_leiden']:.3f}" for k in wl) + ".", "",
          "## B. With walking links", "",
          "| Walks added | Links | Louvain Q | Communities | Leiden Q | Communities | NMI with bus-only communities |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for k, r in B.items():
        L.append(f"| Up to {r['walk_limit_min']:.0f} min ({r['walk_limit_m']} m) | {r['links']:,} | {r['louvain']['Q_best']:.4f} | "
                 f"{r['louvain']['communities']} | {r['leiden']['Q_best']:.4f} | {r['leiden']['communities']} | "
                 f"{r['nmi_with_bus_only_louvain']:.3f} |")
    L += ["", "Q falls when walking links are added because the graph becomes much denser; compare partitions by NMI, "
          "or score both partitions on the same graph: " + "; ".join(
              f"on the bus + {r['walk_limit_min']:.0f}-min walking graph the bus-only communities score Q = "
              f"{r['Q_of_bus_only_communities_on_this_graph']:.3f}" for r in B.values()) + ".", "",
          "## C. Directed (Louvain, directed modularity)", "",
          "| Graph | Arcs | Best directed Q | Communities | NMI with undirected communities | Directed Q of the undirected communities |",
          "| --- | --- | --- | --- | --- | --- |"]
    for k, r in C.items():
        L.append(f"| {k.replace('_', ' ')} | {r['arcs']:,} | {r['Q_directed_best']:.4f} | {r['communities']} | "
                 f"{r['nmi_with_undirected_louvain']:.3f} | {r['Q_directed_of_undirected_communities']:.4f} |")
    L += ["", "## D. Regions of the city", "",
          f"Each stop is placed by its nearest LSOA population-weighted centre (median {Dr['stop_to_lsoa_centre_m']['median']:.0f} m "
          "away), which gives its local authority district (2024) and its MSOA.", "",
          "Q = (share of links inside parts) − (share expected by chance, Σ(d_c/2m)²). The last Q column is the most a "
          "partition with these part sizes could score, if no link crossed a boundary.", "",
          "| Partition | Parts | Links inside | Expected by chance | Q (bus links) | Q if no link crossed | "
          "Q (bus + 10-min walks) | NMI with Louvain communities | ARI |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for k, r in Dr["partitions"].items():
        L.append(f"| {r['label']} | {r['parts']} | {r['share_of_links_inside']:.3f} | {r['share_expected_by_chance']:.3f} | "
                 f"{r['Q_bus']:.4f} | {r['Q_if_no_link_crossed']:.3f} | {r['Q_bus_plus_walk_10min']:.4f} | "
                 f"{r['nmi_with_louvain']:.3f} | {r['ari_with_louvain']:.3f} |")
    L += ["", "Each district's share of the modularity, Q_c = l_c/m − (d_c/2m)², is in `district_contributions.csv`.", "",
          "## E. Commuting communities (census 2011, journeys to work between MSOAs)", "",
          f"{E['msoas_with_a_stop']} MSOAs contain at least one stop (nearest MSOA centre). Flows within one MSOA are left out.", ""]
    for mode, r in E["modes"].items():
        s, qb, qc = r["stop_level"], r["Q_on_bus_graph"], r["Q_on_commuting_graph"]
        L += [f"**{'Bus commuters' if mode == 'bus' else 'All commuters'}** "
              f"({E['commuters_between_these_msoas'][mode]:,} journeys): Louvain finds {r['louvain']['communities']} communities "
              f"(Q = {r['louvain']['Q_best']:.3f}; Leiden agrees, NMI {r['nmi_louvain_vs_leiden']:.2f}).", "",
              "| Comparison over stops | NMI |", "| --- | --- |",
              f"| Commuting communities against bus communities ({R['A_methods']['unweighted']['louvain']['communities']}) | {s['nmi_with_bus_louvain']:.3f} |",
              f"| … against bus communities with the same number of parts (resolution {r['resolution_for_same_number_of_bus_communities']:g}) | {s['nmi_with_bus_louvain_same_size']:.3f} |",
              f"| … against local authority districts | {s['nmi_with_districts']:.3f} |",
              f"| … against k-means regions with the same number of parts | {s['nmi_with_kmeans_same_size']:.3f} |",
              f"| Bus communities (same number of parts) against those k-means regions | {s['nmi_bus_same_size_with_kmeans_same_size']:.3f} |",
              "", f"Modularity on the bus graph: commuting communities {qb['commuting_communities']:.3f}, bus communities of the "
              f"same size {qb['bus_communities_same_size']:.3f}, k-means {qb['kmeans_same_size']:.3f}. On the commuting graph: "
              f"commuting communities {qc['commuting_communities']:.3f}; bus communities, each MSOA taking the community of "
              f"most of its stops, {qc['bus_communities_by_majority_of_stops']:.3f} ({R['A_methods']['unweighted']['louvain']['communities']} "
              f"communities) and {qc['bus_communities_same_size_by_majority']:.3f} (same number of parts).", ""]
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
