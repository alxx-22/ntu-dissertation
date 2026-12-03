"""
quotient_graph.py - the quotient graph of the bus network's communities (latest supervisor meeting: "quotient graph,
treat each module as a vertex, basically a higher level graph"; the student chose regular link counts as weights).

For a partition of the network into communities:
  * each community c becomes one vertex, carrying its number of stops, its internal links l_c, the sum of its
    stops' degrees d_c and its share of the modularity, Q_c = l_c/m - (d_c/2m)^2;
  * two communities c and d are joined by an edge of weight e_cd = the number of links between them;
  * each vertex has a self-loop of weight l_c.
Then each vertex's strength is d_c and the total weight is m, so the modularity of the quotient graph with every vertex
in its own community equals the modularity of the partition. That is the step Louvain repeats, and the script checks it.

It also works out, for each pair of neighbouring communities, the change in Q if they were merged,
dQ = e_cd/m - d_c d_d/(2m^2); at a modularity optimum every such change is negative.

Two partitions from communities.py: the 34 Louvain communities of the bus network, and the 22 Louvain communities of
the bus network plus walking links of up to 10 minutes.

Communities are named after the OpenStreetMap place (city, town, suburb or village) nearest to most of their stops,
from osm_extract.py's osm_places.csv; the busiest stop is given too.

Run from the Dissertation folder (a few seconds), after communities.py and osm_extract.py:
  .venv/bin/python -I code/quotient_graph.py --metrics outputs/network_metrics
      --partitions outputs/communities/stop_partitions.csv --places outputs/osm_extract/osm_places.csv
      --out outputs/quotient_graph
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import matplotlib

matplotlib.use("Agg")
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.collections import LineCollection
from matplotlib.colors import Normalize
from pyproj import Transformer
from scipy.spatial import cKDTree

import network_build as nb
import talk_figures as tf

GRAPHS = {"bus": ("louvain", "Bus links only"), "bus_plus_walk": ("louvain_walk800", "Bus links plus walks of up to 10 min")}


def build_graphs(metrics):
    U, D, W = nb.load_saved_graphs(metrics)
    G = nx.Graph()
    G.add_nodes_from(U.nodes(data=True))
    G.add_edges_from(U.edges(data=True))
    Gw = G.copy()
    for r in W.itertuples():
        if not Gw.has_edge(int(r.u), int(r.v)):
            Gw.add_edge(int(r.u), int(r.v), walk_only=True)
    return {"bus": G, "bus_plus_walk": Gw}


def place_names(G: nx.Graph, comm: dict, places_csv) -> dict:
    """Name each community after the place nearest to most of its stops ('A / B' when a second place has a quarter).
    Stops within 1 km of Old Market Square count as "City centre"; the others take the nearest town, suburb or village."""
    pl = pd.read_csv(places_csv)
    pl = pl[pl.place.isin(["city", "town", "suburb", "village"])].drop_duplicates("name").reset_index(drop=True)
    to_bng = Transformer.from_crs("EPSG:4326", "EPSG:27700", always_xy=True)
    px, py = to_bng.transform(pl.lon.values, pl.lat.values)
    nodes = list(G.nodes)
    sx, sy = to_bng.transform([G.nodes[v]["lon"] for v in nodes], [G.nodes[v]["lat"] for v in nodes])
    city = (pl.place == "city").values                           # Nottingham: Old Market Square
    _, k = cKDTree(np.column_stack([px[~city], py[~city]])).query(np.column_stack([sx, sy]))
    near = pl.name.values[~city][k]
    if city.any():                                               # "City centre" only within 1 km of Old Market Square
        d_city = np.hypot(np.asarray(sx) - px[city][0], np.asarray(sy) - py[city][0])
        near = np.where(d_city <= 1000, "City centre", near)
    df = pd.DataFrame({"comm": [comm[v] for v in nodes], "place": near})
    first, second, runner_up = {}, {}, {}
    for c, g in df.groupby("comm"):
        vc = g.place.value_counts()
        first[c] = vc.index[0]
        runner_up[c] = vc.index[1] if len(vc) > 1 else None
        second[c] = runner_up[c] if len(vc) > 1 and vc.iloc[1] >= 0.25 * len(g) else None
    names = {c: first[c] + (f" / {second[c]}" if second[c] else "") for c in first}
    seen = set()
    for c in sorted(names, key=lambda c: -int((df.comm == c).sum())):     # the largest keeps the plain name
        n = names[c]
        if n in seen and second[c] is None and runner_up[c]:
            n = f"{first[c]} / {runner_up[c]}"                  # a repeated name takes its next most common place
        k = 2
        while n in seen:
            n, k = f"{names[c]} ({k})", k + 1
        names[c] = n
        seen.add(n)
    return names


def quotient(G: nx.Graph, comm: dict, trips_at_stop: dict, area_names: dict):
    """Nodes and edges of the quotient graph, with the check that Q is unchanged."""
    m = G.number_of_edges()
    labels = sorted(set(comm.values()))
    k = dict(G.degree())
    l = dict.fromkeys(labels, 0)
    bus_inside = dict.fromkeys(labels, 0)
    e, e_bus, e_trips = {}, {}, {}
    for u, v, d in G.edges(data=True):
        a, b = comm[u], comm[v]
        if a == b:
            l[a] += 1
            continue
        key = (min(a, b), max(a, b))
        e[key] = e.get(key, 0) + 1
        if not d.get("walk_only"):
            e_bus[key] = e_bus.get(key, 0) + 1
            e_trips[key] = e_trips.get(key, 0) + d.get("trips", 0)
    dc = dict.fromkeys(labels, 0)
    stops = dict.fromkeys(labels, 0)
    for v in G.nodes:
        dc[comm[v]] += k[v]
        stops[comm[v]] += 1

    # the quotient graph in igraph: inter-community edges plus one self-loop per community
    idx = {c: i for i, c in enumerate(labels)}
    edges = [(idx[a], idx[b]) for a, b in e] + [(idx[c], idx[c]) for c in labels]
    w = [e[key] for key in e] + [l[c] for c in labels]
    hq = ig.Graph(n=len(labels), edges=edges)
    hq.es["w"] = w
    assert np.allclose(hq.strength(weights="w"), [dc[c] for c in labels]) and sum(w) == m
    hG, order = nb.to_ig(G, False)
    Q_partition = hG.modularity([comm[v] for v in order])
    Q_quotient = hq.modularity(list(range(len(labels))), weights="w")
    Qc = {c: l[c] / m - (dc[c] / (2 * m)) ** 2 for c in labels}

    # the quotient graph without self-loops, for its shape
    H = nx.Graph()
    H.add_nodes_from(labels)
    for (a, b), x in e.items():
        H.add_edge(a, b, links=x, dist=1.0 / x)
    btw = nx.betweenness_centrality(H)
    btw_w = nx.betweenness_centrality(H, weight="dist")
    nodes = []
    for c in labels:
        members = [v for v in G.nodes if comm[v] == c]
        busiest = max(members, key=lambda v: trips_at_stop.get(v, 0))
        nodes.append({"community": c, "name": area_names[c], "busiest_stop": G.nodes[busiest]["name"], "stops": stops[c],
                      "internal_links": l[c],
                      "links_to_other_communities": dc[c] - 2 * l[c], "degree_sum_d_c": dc[c], "Q_c": Qc[c],
                      "share_of_Q": Qc[c] / Q_partition, "share_of_link_ends_leaving": (dc[c] - 2 * l[c]) / dc[c],
                      "neighbouring_communities": H.degree(c), "betweenness": btw[c],
                      "betweenness_strong_ties_short": btw_w[c],
                      "lat": float(np.mean([G.nodes[v]["lat"] for v in members])),
                      "lon": float(np.mean([G.nodes[v]["lon"] for v in members])),
                      "buses_per_day_busiest_stop": trips_at_stop.get(busiest, 0)})
    nodes = pd.DataFrame(nodes)
    rows = []
    for (a, b), x in e.items():
        thr = dc[a] * dc[b] / (2 * m)
        rows.append({"community_a": a, "community_b": b, "links": x, "bus_links": e_bus.get((a, b), 0),
                     "walk_only_links": x - e_bus.get((a, b), 0), "buses_per_day_on_bus_links": e_trips.get((a, b), 0),
                     "links_expected_by_chance_d_a_d_b_over_2m": thr, "merge_gain_dQ": x / m - dc[a] * dc[b] / (2 * m * m)})
    edges_df = pd.DataFrame(rows).sort_values("links", ascending=False)
    comps = list(nx.connected_components(H))
    Hg = H.subgraph(max(comps, key=len))
    hub = nodes.loc[nodes.betweenness.idxmax()]
    summary = {"links_m": m, "communities": len(labels), "Q_of_partition": Q_partition,
               "Q_of_quotient_graph_singletons": Q_quotient, "difference": abs(Q_partition - Q_quotient),
               "share_of_links_inside_communities": sum(l.values()) / m, "quotient_edges": H.number_of_edges(),
               "quotient_density": nx.density(H), "quotient_cycle_rank_E_minus_V_plus_1": H.number_of_edges() - H.number_of_nodes() + 1,
               "quotient_diameter": nx.diameter(Hg), "quotient_mean_path": nx.average_shortest_path_length(Hg),
               "quotient_mean_degree": 2 * H.number_of_edges() / H.number_of_nodes(),
               "pairs_joined_by_one_link": int((edges_df.links == 1).sum()),
               "pairs_joined_by_two_links": int((edges_df.links == 2).sum()),
               "hub": {"community": int(hub.community), "name": hub["name"], "neighbours": int(hub.neighbouring_communities),
                       "betweenness": float(hub.betweenness), "stops": int(hub.stops)},
               "max_merge_gain": float(edges_df.merge_gain_dQ.max()),
               "pair_closest_to_merging": {
                   "a": nodes.set_index("community").loc[edges_df.loc[edges_df.merge_gain_dQ.idxmax(), "community_a"], "name"],
                   "b": nodes.set_index("community").loc[edges_df.loc[edges_df.merge_gain_dQ.idxmax(), "community_b"], "name"],
                   "links": int(edges_df.loc[edges_df.merge_gain_dQ.idxmax(), "links"]),
                   "links_expected_by_chance": float(edges_df.loc[edges_df.merge_gain_dQ.idxmax(),
                                                                   "links_expected_by_chance_d_a_d_b_over_2m"])},
               "typical_merge_threshold_links": float((2 * m / len(labels)) ** 2 / (2 * m))}
    return nodes, edges_df, summary, hG


def louvain_levels(h: ig.Graph, seed: int) -> list[dict]:
    """One Louvain run, level by level: each level works on the quotient graph of the one before."""
    random.seed(seed)
    levels = h.community_multilevel(return_levels=True)
    return [{"level": i + 1, "communities": len(p), "Q": p.modularity} for i, p in enumerate(levels)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--metrics", required=True, help="output folder of network_metrics.py")
    ap.add_argument("--partitions", required=True, help="stop_partitions.csv from communities.py")
    ap.add_argument("--places", required=True, help="osm_places.csv from osm_extract.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    graphs = build_graphs(a.metrics)
    parts = pd.read_csv(a.partitions).set_index("node")
    G = graphs["bus"]
    trips_at_stop = {v: sum(d["trips"] for *_, d in G.edges(v, data=True)) for v in G.nodes}
    R, all_nodes, all_edges = {}, [], []
    for key, (col, label) in GRAPHS.items():
        comm = parts[col].to_dict()
        nodes, edges_df, summ, hG = quotient(graphs[key], comm, trips_at_stop, place_names(graphs[key], comm, a.places))
        summ["louvain_levels_one_run"] = louvain_levels(hG, a.seed)
        summ["label"] = label
        R[key] = summ
        all_nodes.append(nodes.assign(graph=key))
        all_edges.append(edges_df.assign(graph=key))
        print(f"{key}: {summ['communities']} communities, Q {summ['Q_of_partition']:.6f} = quotient {summ['Q_of_quotient_graph_singletons']:.6f}; "
              f"hub {summ['hub']['name']} ({summ['hub']['neighbours']} neighbours); max merge gain {summ['max_merge_gain']:.5f}")
    nodes = pd.concat(all_nodes, ignore_index=True)[["graph"] + [c for c in all_nodes[0].columns if c != "graph"]]
    edges_df = pd.concat(all_edges, ignore_index=True)[["graph"] + [c for c in all_edges[0].columns if c != "graph"]]
    nodes.to_csv(out / "quotient_nodes.csv", index=False)
    edges_df.to_csv(out / "quotient_edges.csv", index=False)
    (out / "results.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
    figure(out, graphs["bus"], nodes, edges_df, R)
    write_summary(out, nodes, edges_df, R)


def figure(out, G, nodes, edges_df, R):
    pos = {v: tf.km(G.nodes[v]["lat"], G.nodes[v]["lon"]) for v in G.nodes}
    seg = np.array([[pos[u], pos[v]] for u, v in G.edges()], float)
    allxy = np.array([tf.km(la, lo) for la, lo in zip(nodes.lat, nodes.lon)])
    x0, x1 = allxy[:, 0].min() - 1.8, allxy[:, 0].max() + 1.8
    y0, y1 = allxy[:, 1].min() - 1.8, allxy[:, 1].max() + 1.8
    w, h = 1800, 1100
    fig = tf.new_fig(w, h, tf.CARD)
    min_label = {"bus": 3, "bus_plus_walk": 10}
    for i, key in enumerate(GRAPHS):
        nd = nodes[nodes.graph == key].set_index("community")
        ed = edges_df[edges_df.graph == key]
        xy = {c: tf.km(r.lat, r.lon) for c, r in nd.iterrows()}
        norm = Normalize(0, nd.Q_c.max())
        ax = fig.add_axes([i / 2 + 0.005, 0.10, 0.49, 0.70])
        ax.add_collection(LineCollection(seg, colors="#DADDE3", linewidths=1.0 * tf.PT, zorder=1))
        for r in ed.itertuples():
            (xa, ya), (xb, yb) = xy[r.community_a], xy[r.community_b]
            ax.plot([xa, xb], [ya, yb], color="#5B6577", lw=(1.0 + 1.6 * np.sqrt(r.links)) * tf.PT, alpha=0.85, zorder=2,
                    solid_capstyle="round")
            if r.links >= min_label[key]:
                tf.halo(ax.text((xa + xb) / 2, (ya + yb) / 2, str(r.links), fontsize=12 * tf.PT, color=tf.INK2,
                                ha="center", va="center", zorder=5), tf.CARD, width=4)
        ax.scatter([xy[c][0] for c in nd.index], [xy[c][1] for c in nd.index], s=14 + 1.0 * nd.stops.values,
                   c=nd.Q_c.values, cmap=tf.SEQ, norm=norm, edgecolors=tf.INK, linewidths=0.7, zorder=4)
        hub = R[key]["hub"]["community"]
        placed = []
        for c in [hub] + [c for c in nd.sort_values("Q_c", ascending=False).index if c != hub]:
            x, y = xy[c]
            if any(abs(x - px) < 6.5 and abs(y - py) < 1.8 for px, py in placed):
                continue
            placed.append((x, y))
            ha = "right" if x > x1 - 6 else ("left" if x < x0 + 6 else "center")
            tf.halo(ax.text(x, y - 0.7, nd.loc[c, "name"], fontsize=13 * tf.PT, color=tf.INK, ha=ha, va="top",
                            zorder=6, fontweight="bold" if c == hub else "normal"), tf.CARD, width=4)
        ax.set_xlim(x0, x1)
        ax.set_ylim(y0, y1)
        ax.set_aspect("equal")
        ax.set_axis_off()
        S = R[key]
        fig.text((i + 0.5) / 2, 0.815, f"{GRAPHS[key][1]}: {S['communities']} vertices, {S['quotient_edges']} edges",
                 ha="center", va="bottom", fontsize=21 * tf.PT, color=tf.INK, fontweight="bold")
        cax = fig.add_axes([i / 2 + 0.17, 0.055, 0.16, 0.016])
        cb = matplotlib.colorbar.ColorbarBase(cax, cmap=tf.SEQ, norm=norm, orientation="horizontal")
        cb.set_label("vertex colour: the community's share of Q, Q_c", fontsize=14 * tf.PT, color=tf.INK2)
        cb.ax.tick_params(labelsize=12 * tf.PT, colors=tf.INK2)
    b = R["bus"]
    fig.text(30 / w, 1 - 30 / h, "The quotient graph: each community becomes one vertex", fontsize=30 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 80 / h, textwrap.fill(
        f"Vertex: a community, drawn at the centre of its stops and sized by its number of stops. Edge width: links between "
        f"two communities (numbers shown from {min_label['bus']} on the left, {min_label['bus_plus_walk']} on the right). "
        f"Each vertex also has a self-loop for its internal links, so the quotient graph keeps Q exactly "
        f"({b['Q_of_quotient_graph_singletons']:.4f} for the bus network). Bold: the community with the highest betweenness.",
        int(w / 11.5)), fontsize=19 * tf.PT, color=tf.INK2, va="top", linespacing=1.4)
    tf.save(fig, out / "fig_quotient_graph.png", {}, w, h)


def write_summary(out, nodes, edges_df, R):
    L = ["# The quotient graph of the communities", "",
         "Written by `code/quotient_graph.py`. Each community becomes one vertex. Two communities are joined by an edge "
         "weighted by the number of links between them, and each vertex has a self-loop weighted by its internal links "
         "l_c. Each vertex carries Q_c = l_c/m − (d_c/2m)², where d_c is the sum of its stops' degrees.", "",
         "**Why Q is unchanged.** In the quotient graph, vertex c has strength 2l_c + Σ_d e_cd = d_c (a self-loop counts "
         "twice), and the total weight is Σ_c l_c + Σ_{c<d} e_cd = m. With every vertex in its own community, "
         "Q = Σ_c (2l_c/2m − (d_c/2m)²) = Σ_c Q_c, the modularity of the partition. Louvain's second phase builds exactly "
         "this graph and starts again.", "",
         "**Merging two communities** c and d changes Q by ΔQ = e_cd/m − d_c d_d/(2m²). It helps only if the two share more "
         "than d_c d_d/(2m) links, the number expected by chance.", ""]
    for key in GRAPHS:
        S = R[key]
        nd = nodes[nodes.graph == key].sort_values("Q_c", ascending=False)
        ed = edges_df[edges_df.graph == key]
        lv = ", ".join(f"{x['communities']} (Q {x['Q']:.3f})" for x in S["louvain_levels_one_run"])
        L += [f"## {S['label']}: {S['communities']} communities", "",
              f"- Q of the partition {S['Q_of_partition']:.6f}; Q of the quotient graph with singletons "
              f"{S['Q_of_quotient_graph_singletons']:.6f} (difference {S['difference']:.1e}).",
              f"- {100 * S['share_of_links_inside_communities']:.1f}% of the {S['links_m']:,} links are inside communities "
              f"(the self-loops).",
              f"- The quotient graph has {S['quotient_edges']} edges between {S['communities']} vertices: mean degree "
              f"{S['quotient_mean_degree']:.2f}, density {S['quotient_density']:.3f}, diameter {S['quotient_diameter']}, mean "
              f"path {S['quotient_mean_path']:.2f} communities. It has {S['quotient_cycle_rank_E_minus_V_plus_1']} independent "
              f"cycles (E − V + 1), so it is far from a tree but much sparser than complete.",
              f"- {S['pairs_joined_by_one_link']} of the {S['quotient_edges']} neighbouring pairs share a single link and "
              f"{S['pairs_joined_by_two_links']} share two.",
              f"- Hub (highest betweenness): **{S['hub']['name']}** community, {S['hub']['stops']} stops, "
              f"{S['hub']['neighbours']} neighbouring communities, betweenness {S['hub']['betweenness']:.2f}.",
              f"- Every merge lowers Q: the largest change is {S['max_merge_gain']:.1e}, for {S['pair_closest_to_merging']['a']} "
              f"and {S['pair_closest_to_merging']['b']} ({S['pair_closest_to_merging']['links']} shared "
              f"link{'s' if S['pair_closest_to_merging']['links'] != 1 else ''} against "
              f"{S['pair_closest_to_merging']['links_expected_by_chance']:.1f} expected). For two communities of typical size "
              f"(d_c = 2m/K), a merge needs more than {S['typical_merge_threshold_links']:.1f} shared links.",
              f"- Louvain's levels in one run (each level is the quotient graph of the one before): {lv}.", "",
              "| Community (nearest place) | Busiest stop | Stops | Internal links | Links out | Q_c | Share of Q | Neighbours | Betweenness |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in nd.itertuples():
            L.append(f"| {r.name} | {r.busiest_stop} | {r.stops} | {r.internal_links} | {r.links_to_other_communities} | {r.Q_c:.4f} | "
                     f"{100 * r.share_of_Q:.1f}% | {r.neighbouring_communities} | {r.betweenness:.2f} |")
        L.append("")
    L.append("Full tables: `quotient_nodes.csv` (vertices) and `quotient_edges.csv` (edges, with bus links, walk-only links, "
             "buses a day and merge gains).")
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
