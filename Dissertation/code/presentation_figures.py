"""
presentation_figures.py - two explanatory figures for the December 2026 talk (slides 2 and 3 of the outline).

  fig_weighted_graph.png   the city centre as a graph: bus links in NCT route colours (weighted by scheduled minutes)
                           and walking links of up to 10 minutes (grey)
  fig_random_graphs.png    the three ways of drawing a random graph used in null_models.py:
                           G(n, m), stub matching (with a self-loop and a double link), and one edge swap

Run from the Dissertation folder, after network_metrics.py:
  .venv/bin/python -I code/presentation_figures.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics
      --out outputs/presentation_figures
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch

import network_build as nb
import nottnet as nn
import talk_figures as tf

DOT = "#14213D"


def weighted_graph(gtfs, metrics, out):
    U, D, W = nb.load_saved_graphs(metrics)
    times, _ = nb.smoothed_link_times(gtfs, "20261125", D)
    nb.add_smoothed_times(U, D, times)
    g = nn.load_gtfs(gtfs)
    rc = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"].fillna("")))
    pos = {n: np.array(tf.km(U.nodes[n]["lat"], U.nodes[n]["lon"])) for n in U.nodes}
    box = (-1.7, 1.7, -1.25, 1.15)                                # km around Old Market Square
    inside = lambda p: box[0] - 0.3 <= p[0] <= box[1] + 0.3 and box[2] - 0.3 <= p[1] <= box[3] + 0.3
    walk = np.array([[pos[int(r.u)], pos[int(r.v)]] for r in W.itertuples() if inside(pos[int(r.u)]) or inside(pos[int(r.v)])])
    bus_e = [(u, v, d) for u, v, d in U.edges(data=True) if inside(pos[u]) or inside(pos[v])]
    bus = np.array([[pos[u], pos[v]] for u, v, _ in bus_e])
    col = [("#" + rc[d["route_id"]]) if len(rc.get(d["route_id"], "")) == 6 and rc[d["route_id"]].upper() != "FFFFFF"
           else "#8C96A5" for _, _, d in bus_e]
    w, h = 1400, 1000
    fig = tf.new_fig(w, h, tf.CARD)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.80])
    ax.add_collection(LineCollection(walk, colors="#B9BFC9", linewidths=0.9 * tf.PT, alpha=0.55, zorder=1))
    ax.add_collection(LineCollection(bus, colors=col, linewidths=4.2 * tf.PT, capstyle="round", zorder=2))
    P = np.array([p for p in pos.values() if inside(p)])
    ax.scatter(P[:, 0], P[:, 1], s=9, color=DOT, zorder=3, linewidths=0)
    ax.set_xlim(box[0], box[1])
    ax.set_ylim(box[2], box[3])
    ax.set_aspect("equal")
    ax.set_axis_off()
    strict = lambda p: box[0] <= p[0] <= box[1] and box[2] <= p[1] <= box[3]
    n_walk_in = sum(strict(pos[int(r.u)]) and strict(pos[int(r.v)]) for r in W.itertuples())
    n_bus_in = sum(strict(pos[u]) and strict(pos[v]) for u, v, _ in bus_e)
    ax.legend(handles=[Line2D([], [], color="#2A78D6", lw=4.2 * tf.PT, label="bus link: weight = scheduled minutes"),
                       Line2D([], [], color="#B9BFC9", lw=2 * tf.PT, label="walking link: up to 10 minutes on foot (800 m)"),
                       Line2D([], [], color=DOT, marker="o", lw=0, ms=4, label=f"stop (same-name points within {nn.MERGE_RADIUS_M:.0f} m merged)")],
              loc="lower left", frameon=True, facecolor=tf.CARD, edgecolor="none", fontsize=20 * tf.PT)
    x1, y0 = box[1] - 0.12, box[2] + 0.12                        # 500 m scale bar, bottom right
    ax.plot([x1 - 0.5, x1], [y0, y0], color=tf.INK, lw=4 * tf.PT, solid_capstyle="butt", zorder=5)
    tf.halo(ax.text(x1 - 0.25, y0 + 0.04, "500 m", ha="center", va="bottom", fontsize=20 * tf.PT, color=tf.INK, zorder=5),
            tf.CARD)
    fig.text(30 / w, 1 - 30 / h, "From timetable to weighted graph: Nottingham city centre", fontsize=30 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 80 / h, f"{n_bus_in} bus links and {n_walk_in:,} walking links lie wholly inside this 3.4 km × 2.4 km window. "
             "Bus links in NCT route colours.", fontsize=21 * tf.PT, color=tf.INK2, va="top")
    tf.save(fig, out / "fig_weighted_graph.png", {}, w, h)


def node(ax, xy, label=None, r=0.11):
    ax.add_patch(Circle(xy, r, facecolor=tf.CARD, edgecolor=DOT, lw=2.4 * tf.PT, zorder=3))
    if label:
        ax.text(*xy, label, ha="center", va="center", fontsize=20 * tf.PT, color=DOT, fontweight="bold", zorder=4)


def edge(ax, a, b, rad=0.0, colour=DOT, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={rad}", arrowstyle="-", lw=2.6 * tf.PT, color=colour,
                                 linestyle=ls, shrinkA=9, shrinkB=9, zorder=2))


def random_graphs(out):
    w, h = 1800, 760
    fig = tf.new_fig(w, h, tf.CARD)
    red, green = "#E34948", "#1BAF7A"
    titles = ["Erdős–Rényi G(n, m)", "Configuration model: stub matching", "Configuration model: edge swaps"]
    notes = ["Pick m of the n(n−1)/2 pairs at random:\nevery graph with n stops and m links\nis equally likely",
             "Cut every link in half and rejoin the\nhalf-links at random. Degrees are kept, but\nself-loops and double links can appear",
             "Swap the ends of two links, many times.\nReject a swap that makes a loop or a\ndouble link. Degrees are kept"]
    for i in range(3):
        ax = fig.add_axes([i / 3 + 0.01, 0.20, 1 / 3 - 0.02, 0.62])
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(-1.15, 1.2)
        ax.set_aspect("equal")
        ax.set_axis_off()
        fig.text((i + 0.5) / 3, 0.86, titles[i], ha="center", fontsize=24 * tf.PT, fontweight="bold", color=tf.INK)
        fig.text((i + 0.5) / 3, 0.17, notes[i], ha="center", va="top", fontsize=19 * tf.PT, color=tf.INK2, linespacing=1.35)
        if i == 0:
            ang = np.linspace(0, 2 * np.pi, 8, endpoint=False) + np.pi / 2
            P = np.column_stack([np.cos(ang), np.sin(ang)]) * 0.95
            rng = np.random.default_rng(4)
            pairs = [(a, b) for a in range(8) for b in range(a + 1, 8)]
            for k in rng.choice(len(pairs), 10, replace=False):
                edge(ax, P[pairs[k][0]], P[pairs[k][1]])
            for p in P:
                node(ax, p)
            ax.text(-1.3, 1.12, "n = 8, m = 10", ha="left", fontsize=19 * tf.PT, color=tf.INK2)
        elif i == 1:
            P = {"A": (-0.85, 0.55), "B": (0.0, 0.95), "C": (0.85, 0.55), "D": (-0.5, -0.55), "E": (0.6, -0.55)}
            edge(ax, P["A"], P["B"])
            edge(ax, P["B"], P["C"])
            edge(ax, P["C"], P["E"])
            edge(ax, P["A"], P["D"])
            edge(ax, P["D"], P["E"], rad=0.28, colour=red)
            edge(ax, P["D"], P["E"], rad=-0.28, colour=red)
            ax.add_patch(Circle((P["A"][0] - 0.24, P["A"][1] + 0.16), 0.2, facecolor="none", edgecolor=red, lw=2.6 * tf.PT,
                                zorder=2))
            for k, p in P.items():
                node(ax, p, k)
            ax.text(P["A"][0] - 0.30, P["A"][1] + 0.50, "self-loop", ha="center", fontsize=18 * tf.PT, color=red)
            ax.text(0.05, -1.0, "double link", ha="center", fontsize=18 * tf.PT, color=red)
        else:
            L = {"a": (-1.15, 0.55), "b": (-0.35, 0.55), "c": (-1.15, -0.45), "d": (-0.35, -0.45)}
            R = {k: (x + 1.5, y) for k, (x, y) in L.items()}
            edge(ax, L["a"], L["b"])
            edge(ax, L["c"], L["d"])
            edge(ax, R["a"], R["d"], colour=green)
            edge(ax, R["c"], R["b"], colour=green)
            for S in (L, R):
                for k, p in S.items():
                    node(ax, p, k)
            ax.add_patch(FancyArrowPatch((-0.15, 0.05), (0.2, 0.05), arrowstyle="-|>", mutation_scale=22, lw=2.4 * tf.PT,
                                         color=tf.INK2))
            ax.text(-0.75, -0.9, "a–b, c–d", ha="center", fontsize=19 * tf.PT, color=tf.INK2)
            ax.text(0.75, -0.9, "a–d, c–b", ha="center", fontsize=19 * tf.PT, color=green)
    fig.text(30 / w, 1 - 26 / h, "Three random graphs to compare the real network with", fontsize=30 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    tf.save(fig, out / "fig_random_graphs.png", {}, w, h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    weighted_graph(a.gtfs, a.metrics, out)
    random_graphs(out)


if __name__ == "__main__":
    main()
