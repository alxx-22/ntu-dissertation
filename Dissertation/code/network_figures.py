"""
network_figures.py - figures for the supervisor-meeting follow-up, drawn from the files network_metrics.py writes.

Run from the Dissertation folder, after network_metrics.py:
    .venv\\Scripts\\python.exe -I code\\network_figures.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs --metrics outputs\\network_metrics

Writes (slide-sized, twice the pixels of a 1920x1080 slide region):
    fig_edge_betweenness.png   links that carry the most shortest paths (road distance)
    fig_communities.png        Leiden communities next to NCT's colour corridors
    fig_walking_effect.png     betweenness with and without 10-minute walking links
    fig_diameter.png           the longest shortest path (hops), and who sets it
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.collections import LineCollection

import nottnet as nn
import talk_figures as tf                      # shared look: colours, fonts, map frame, labels

CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]


def title(fig, w, h, text, sub=None):
    fig.text(40 / w, 1 - 34 / h, text, fontsize=32 * tf.PT, fontweight="bold", color=tf.INK, va="top")
    if sub:
        fig.text(40 / w, 1 - 84 / h, sub, fontsize=24 * tf.PT, color=tf.INK2, va="top")


def segments(m_lat, m_lon, E):
    x, y = tf.km(m_lat, m_lon)
    return x, y


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True)
    a = ap.parse_args()
    out = Path(a.metrics)
    R = json.loads((out / "results.json").read_text(encoding="utf-8"))
    S = pd.read_csv(out / "stop_measures.csv")
    E = pd.read_csv(out / "edges_undirected.csv")
    pos = {int(n): tf.km(la, lo) for n, la, lo in zip(S["node"], S["lat"], S["lon"])}
    name = dict(zip(S["node"], S["name"]))
    seg = np.array([[pos[u], pos[v]] for u, v in zip(E["u"], E["v"])], float)
    sizes = {}

    # ------------------------------------------------------------ 1. edge betweenness map
    w, h = 1200, 900
    fig = tf.new_fig(w, h, tf.CARD)
    m = tf.MapFrame(fig, w, h, (600, 470), 58)
    eb = E["edge_betweenness_road"].values
    m.ax.add_collection(LineCollection(seg, colors="#D3D7DE", linewidths=1.2 * tf.PT, capstyle="round", zorder=1))
    top = np.argsort(eb)[-int(len(eb) * 0.12):]
    r = eb[top] / eb.max()
    o = np.argsort(r)
    m.ax.add_collection(LineCollection(seg[top][o], colors=tf.SEQ(0.25 + 0.75 * r[o]), linewidths=(1.5 + 9 * r[o]) * tf.PT,
                                       capstyle="round", zorder=3))
    placed = [tf.scale_bar(m, 2, tf.CARD), (0, 0, w, 130)]
    items = []
    for i in np.argsort(eb)[::-1]:
        mid = seg[i].mean(0)
        if all(np.hypot(*(mid - np.array(p[:2]))) > 1.2 for p in items):
            items.append((mid[0], mid[1], f"{name[E['u'][i]]} – {name[E['v'][i]]}"))
        if len(items) == 4:
            break
    tf.place_labels(m, [(x, y, t.replace("Trent Bridge, Victoria Embknt", "Trent Bridge").replace("City, ", "")) for x, y, t in items],
                    tf.CARD, placed, fs=22)
    i_top = int(np.argmax(eb))
    top_link = f"{name[E['u'][i_top]]} – {name[E['v'][i_top]]}".replace("City, ", "")
    title(fig, w, h, f"One link carries {eb.max():.0%} of all shortest paths",
          f"{top_link}; edge betweenness by road distance, top 12% of links")
    tf.save(fig, out / "fig_edge_betweenness.png", sizes, w, h)

    # ------------------------------------------------------------ 2. communities beside NCT colour corridors
    w, h = 1600, 900
    fig = tf.new_fig(w, h, tf.CARD)
    comm = dict(zip(S["node"], S["community"]))
    CG = nx.Graph()
    CG.add_nodes_from(set(comm.values()))
    for u, v in zip(E["u"], E["v"]):
        if comm[u] != comm[v]:
            CG.add_edge(comm[u], comm[v])
    shade = nx.greedy_color(CG, strategy="largest_first")
    for panel, x0 in (("comm", 0), ("colour", 800)):
        ax = fig.add_axes([x0 / w, 0, 800 / w, 760 / h])
        ax.set_axis_off()
        k = 46
        ax.set_xlim(-400 / k, 400 / k)
        ax.set_ylim(-420 / k, 340 / k)
        if panel == "comm":
            cols = [CAT[shade[comm[u]] % len(CAT)] if comm[u] == comm[v] else "#C9CED6" for u, v in zip(E["u"], E["v"])]
        else:
            g = nn.load_gtfs(a.gtfs)
            rc = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"].fillna("")))
            cols = [("#" + rc[r]) if isinstance(rc.get(r), str) and len(rc[r]) == 6 and rc[r].upper() != "FFFFFF" else "#AEB6C2"
                    for r in E["route_id"]]
        ax.add_collection(LineCollection(seg, colors=cols, linewidths=2.6 * tf.PT, capstyle="round"))
    md = R["modularity"]
    fig.text(40 / w, 1 - 34 / h, f"Network communities partly follow NCT's colour corridors", fontsize=32 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(40 / w, 1 - 84 / h, f"Left: {md['communities_weighted']} Leiden communities, modularity Q = {md['Q_weighted_by_buses']:.2f} "
             f"(weighted by buses). Right: NCT's {md['colour_corridors']} route colours. Agreement NMI = {md['nmi_communities_vs_colours']:.2f}",
             fontsize=24 * tf.PT, color=tf.INK2, va="top")
    fig.text(40 / w, 1 - 118 / h, f"Unweighted Q = {md['Q_unweighted']:.2f} against {md['Q_unweighted_rewired_mean']:.2f} ± "
             f"{md['Q_unweighted_rewired_sd']:.3f} for degree-preserving rewired copies: sparse spatial graphs score high even at random",
             fontsize=24 * tf.PT, color=tf.INK2, va="top")
    tf.save(fig, out / "fig_communities.png", sizes, w, h)

    # ------------------------------------------------------------ 3. walking effect on betweenness
    w, h = 1200, 820
    fig = tf.new_fig(w, h, tf.PAPER)
    ax = tf.ax_px(fig, w, h, left=110, bottom=100, right=40, top=170)
    ax.set_facecolor(tf.PAPER)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    x = S["betweenness_directed_time_bus"].values
    y = S["betweenness_directed_time_bus_walk"].values
    centre = S["km_from_centre"].values <= 1.0
    lim = max(x.max(), y.max()) * 1.05
    ax.plot([0, lim], [0, lim], color=tf.MUTED, lw=1.5 * tf.PT, ls=(0, (3, 3)), zorder=1)
    ax.scatter(x[~centre], y[~centre], s=(8 * tf.PT) ** 2, color="#A3B1C4", alpha=0.75, linewidths=0, zorder=2)
    ax.scatter(x[centre], y[centre], s=(10 * tf.PT) ** 2, color=tf.ORANGE, edgecolors=tf.PAPER, linewidths=1.5 * tf.PT, zorder=3)
    for nm in ("Trent Bridge, Victoria Embknt", "Priory Road", "Western Blvd, Bluecoat Sch"):
        i = int(np.flatnonzero(S["name"].values == nm)[0])
        ax.scatter([x[i]], [y[i]], s=(12 * tf.PT) ** 2, color=tf.INK, edgecolors=tf.PAPER, linewidths=2 * tf.PT, zorder=4)
        right = x[i] > 0.6 * max(x.max(), y.max())
        tf.halo(ax.annotate(nm.replace("Trent Bridge, Victoria Embknt", "Trent Bridge"), (x[i], y[i]),
                            xytext=((-14 if right else 14) * tf.PT, -4 * tf.PT), textcoords="offset points",
                            ha="right" if right else "left", fontsize=22 * tf.PT, color=tf.INK, va="top", zorder=5), tf.PAPER)
    ax.set_xlim(0, lim)
    ax.set_ylim(0, lim)
    ax.grid(color=tf.GRID, lw=1.5 * tf.PT)
    ax.set_axisbelow(True)
    ax.set_xlabel("Betweenness, buses only (travel time)", fontsize=24 * tf.PT, color=tf.INK2)
    ax.set_ylabel("With 10-minute walking links", fontsize=24 * tf.PT, color=tf.INK2)
    we = R["walking_effect"]
    title(fig, w, h, "Walking links barely change which stops are central",
          f"Spearman ρ = {we['spearman_bus_vs_bus_walk']:.2f} across {len(S):,} stops. Orange: within 1 km of the centre, "
          f"{we['centre_share_of_top50_bus_walk']:.0%} of the top 50 either way")
    tf.save(fig, out / "fig_walking_effect.png", sizes, w, h)

    # ------------------------------------------------------------ 4. diameter path
    w, h = 1200, 900
    fig = tf.new_fig(w, h, tf.CARD)
    path = R["diameter"]["undirected_hops"]["path_nodes"]
    P = np.array([pos[n] for n in path])
    span = np.ptp(P, axis=0)
    k = min((w - 200) / span[0], (h - 260) / span[1], 60)
    c = P.min(0) + span / 2
    m = tf.MapFrame(fig, w, h, (w / 2 - c[0] * k, h / 2 + 50 + c[1] * k), k)
    m.ax.add_collection(LineCollection(seg, colors="#D3D7DE", linewidths=1.2 * tf.PT, capstyle="round", zorder=1))
    m.ax.plot(P[:, 0], P[:, 1], color=tf.ORANGE, lw=4 * tf.PT, solid_capstyle="round", zorder=3)
    m.ax.scatter(P[[0, -1], 0], P[[0, -1], 1], s=(16 * tf.PT) ** 2, color=tf.INK, edgecolors=tf.CARD, linewidths=2 * tf.PT, zorder=4)
    placed = [tf.scale_bar(m, 5, tf.CARD), (0, 0, w, 130)]
    tf.place_labels(m, [(P[0, 0], P[0, 1], name[path[0]]), (P[-1, 0], P[-1, 1], name[path[-1]])], tf.CARD, placed, fs=22)
    d = R["diameter"]
    # end stops checked in the timetable: route 1 (Loughborough, 3 trips a day reach the school stop) and county route 747
    title(fig, w, h, f"The diameter runs {d['undirected_hops']['length']} stops, Loughborough to Miners Welfare",
          f"Ends of route 1 and county route 747. By road: {d['undirected_road_m']['length'] / 1000:.1f} km to route 90's Newark end, "
          f"{d['undirected_time_s']['length'] / 60:.0f} min")
    tf.save(fig, out / "fig_diameter.png", sizes, w, h)
    print(json.dumps(sizes))


if __name__ == "__main__":
    main()
