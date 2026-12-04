"""
colour_lines.py - NCT's colour lines against the network's communities and the commuting zones.

Most NCT routes are branded as colour lines: for example routes 68-71 are yellow and 87-89 purple. Give each stop the
colour of the route that calls there most often (as network_metrics.py does) and the branding becomes a partition of
the 1,496 stops. It can then be scored like any other partition of the bus graph:

  * modularity Q, split into its two terms: the share of links inside the parts, minus the share expected by chance;
  * agreement (NMI, ARI) with the Louvain communities, against Louvain and k-means forced to the same number of parts;
  * how each line splits across the communities, and how many lines each community mixes;
  * where the links between lines are: near the city centre or out in the suburbs;
  * the same scores for the commuting zones: the 2011 census bus-commuting communities and the catchments of the
    official workplace destinations.

The first look (29 Nov) did this with Leiden communities weighted by buses a day (colour lines Q 0.80, NMI 0.65). This
script uses the unweighted Louvain communities of communities.py, like the rest of the December analyses, and gives
the buses-a-day version of every Q alongside.

The colour words (yellow, purple, ...) describe the colour codes in the timetable; they are not NCT's official names.

Run from the Dissertation folder (about 1 minute), after communities.py, quotient_graph.py and workplace_regions.py:
  .venv/bin/python -I code/colour_lines.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics
      --partitions outputs/communities/stop_partitions.csv --workplace outputs/workplace_regions/stop_regions.csv
      --quotient outputs/quotient_graph/quotient_nodes.csv --nulls outputs/null_models/results.json
      --out outputs/colour_lines
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import textwrap
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import matplotlib

matplotlib.use("Agg")
import numpy as np
import pandas as pd
from matplotlib.collections import LineCollection
from matplotlib.colors import to_hex, to_rgb
from pyproj import Transformer

import communities as cm
import network_build as nb
import talk_figures as tf
from target_regions import matched_louvain

NO_COLOUR = "FFFFFF"
NAMES = {"002663": "navy", "005581": "sea blue", "007A4D": "green", "00A1DE": "blue", "3FCFD5": "turquoise",
         "522398": "purple", "6AADE4": "sky blue", "92D400": "lime", "935E3A": "brown", "B5B6B3": "grey",
         "C1AFE5": "lilac", "CD202C": "red", "DA487E": "pink", "E37222": "orange", "FED100": "yellow",
         NO_COLOUR: "no colour"}
NO_COLOUR_DRAW = "#7D8590"        # links on routes without a colour
BETWEEN = "#D5D9DF"               # links that join two parts
SEED = 2026


def route_label(short_names) -> str:
    """['68', '68A', '69', '70', '71B'] -> '68-71' (letter variants folded into their number)."""
    nums, other = set(), set()
    for s in short_names:
        m = re.match(r"(\d+)", str(s))
        if m:
            nums.add(int(m.group(1)))
        else:
            other.add(str(s))
    runs, start, prev = [], None, None
    for n in sorted(nums):
        if start is None:
            start = prev = n
        elif n == prev + 1:
            prev = n
        else:
            runs.append((start, prev))
            start = prev = n
    if start is not None:
        runs.append((start, prev))
    parts = [str(a) if a == b else (f"{a}, {b}" if b == a + 1 else f"{a}–{b}") for a, b in runs]
    return ", ".join(parts + sorted(other))


def scores(h, memb, src, dst, deg) -> dict:
    """Q = (share of links inside parts) - (share expected by chance), checked against igraph; also weighted by buses a day."""
    c = cm.codes(memb)
    m = h.ecount()
    inside = float((c[src] == c[dst]).mean())
    d_c = np.bincount(c, weights=deg)
    expected = float(((d_c / (2 * m)) ** 2).sum())
    q = h.modularity(list(c))
    assert abs(q - (inside - expected)) < 1e-9
    return {"parts": int(c.max() + 1), "inside": inside, "expected": expected, "Q": float(q),
            "Q_buses_a_day": float(h.modularity(list(c), weights="trips")), "Q_if_no_link_crossed": 1 - expected}


def shade(hex_colour: str, i: int) -> str:
    """The i-th shade of a colour: 0 is the colour itself, then darker versions, to tell apart parts with one main line."""
    f = [0.0, 0.32, 0.55, 0.16, 0.7][i % 5]
    return to_hex(np.array(to_rgb("#" + hex_colour)) * (1 - f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--partitions", required=True, help="stop_partitions.csv from communities.py")
    ap.add_argument("--workplace", required=True, help="stop_regions.csv from workplace_regions.py")
    ap.add_argument("--quotient", required=True, help="quotient_nodes.csv from quotient_graph.py (community names)")
    ap.add_argument("--nulls", required=True, help="results.json from null_models.py (Q of random graphs)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    U, _, _ = nb.load_saved_graphs(a.metrics)
    h, nodes = nb.to_ig(U, False, keys=("trips",))
    src = np.array([e.source for e in h.es])
    dst = np.array([e.target for e in h.es])
    deg = np.array(h.degree(), float)
    P = pd.read_csv(a.partitions, dtype={"colour_corridor": str}).set_index("node").loc[nodes]
    S = pd.read_csv(Path(a.metrics) / "stop_measures.csv").set_index("node").loc[nodes]
    WR = pd.read_csv(a.workplace).set_index("node").loc[nodes]
    QN = pd.read_csv(a.quotient)
    names = QN[QN.graph == "bus"].set_index("community")["name"].to_dict()
    nulls = json.load(open(a.nulls))["battery"]["Q_louvain"]

    routes = pd.read_csv(Path(a.gtfs) / "routes.txt", dtype=str)
    routes["route_color"] = routes.route_color.fillna("").str.upper().replace("", NO_COLOUR)
    used = {d["route_id"] for _, _, d in U.edges(data=True)}
    edge_colour = dict(zip(routes.route_id, routes.route_color))

    colour = P.colour_corridor.str.upper().values
    comm = P.louvain.values
    # a fairer version of the branding: a stop whose main route has no colour joins that route instead of one big
    # "no colour" class (its main route = the route on its links with the most buses a day)
    best = {}
    for u, v, d in U.edges(data=True):
        for n in (u, v):
            best.setdefault(n, {}).setdefault(d["route_id"], 0)
            best[n][d["route_id"]] += d["trips"]
    main_route = np.array([max(best[n], key=best[n].get) for n in nodes])
    colour_split = np.where(colour == NO_COLOUR, np.char.add("route ", main_route.astype(str)), colour)
    K = len(set(colour))
    bx, by = Transformer.from_crs(4326, 27700, always_xy=True).transform(P.lon.values, P.lat.values)
    xy_km = np.column_stack([bx, by]) / 1000
    louv_K, gamma = matched_louvain(h, K, seed=SEED)
    km_K = cm.kmeans_labels(xy_km, K)
    print(f"[{time.time() - t0:5.1f}s] {K} colour classes; Louvain at resolution {gamma:.3f} gives {louv_K.max() + 1}")

    # ------------------------------------------------------------ every partition, scored the same way
    PARTS = [
        ("communities", "Louvain communities (the network's own)", comm),
        ("louvain_K", f"Louvain forced to {louv_K.max() + 1} communities", louv_K),
        ("kmeans_34", "k-means, 34 regions (plain distance)", P.kmeans_34.values),
        ("catchments", "Catchments of the workplace destinations", WR.zone_by_time.values),
        ("kmeans_K", f"k-means, {K} regions (plain distance)", km_K),
        ("msoas", "Census areas (MSOAs)", P.msoa.values),
        ("colour_lines", "NCT colour lines", colour),
        ("colour_lines_split", "NCT colour lines, each uncoloured route on its own", colour_split),
        ("communities_buses", "Louvain communities weighted by buses a day", P.louvain_buses_per_day.values),
        ("commuting_bus", "Bus-commuting zones (2011 census flows)", P.commuting_bus.values),
        ("louvain_5", "Louvain forced to 5 communities", P.louvain_coarse_bus.values),
        ("kmeans_5", "k-means, 5 regions", P.kmeans_5_bus.values),
        ("districts", "Local authority districts", P.district.values),
    ]
    rows = []
    for key, label, memb in PARTS:
        r = {"key": key, "partition": label, **scores(h, memb, src, dst, deg),
             "nmi_with_communities": cm.nmi(memb, comm), "ari_with_communities": cm.ari(memb, comm),
             "nmi_with_colour_lines": cm.nmi(memb, colour),
             "nmi_with_commuting_zones": cm.nmi(memb, P.commuting_bus.values),
             "nmi_with_catchments": cm.nmi(memb, WR.zone_by_time.values)}
        rows.append(r)
    T = pd.DataFrame(rows)
    T.to_csv(out / "partition_scores.csv", index=False, float_format="%.4f")
    sc = T.set_index("key")

    # only the stops on a colour line: is the branding closer to the communities than plain distance is?
    on_line = colour != NO_COLOUR
    sub = {"stops": int(on_line.sum()),
           "nmi_colour_lines_vs_communities": cm.nmi(colour[on_line], comm[on_line]),
           "nmi_kmeans_K_vs_communities": cm.nmi(km_K[on_line], comm[on_line]),
           "nmi_louvain_K_vs_colour_lines": cm.nmi(louv_K[on_line], colour[on_line]),
           "nmi_kmeans_K_vs_colour_lines": cm.nmi(km_K[on_line], colour[on_line])}

    # ------------------------------------------------------------ each line across the communities, and back
    m = h.ecount()
    line_rows = []
    for c in pd.Series(colour).value_counts().index:
        mask = colour == c
        cnt = pd.Series(comm[mask]).value_counts()
        p = cnt / cnt.sum()
        ins = int(((colour[src] == c) & (colour[dst] == c)).sum())
        d_c = deg[mask].sum()
        rr = routes[(routes.route_color == c) & routes.route_id.isin(used)]
        line_rows.append({
            "colour": c, "line": NAMES.get(c, c),
            "routes": route_label(rr.route_short_name) if c != NO_COLOUR else f"{rr.route_short_name.nunique()} routes",
            "stops": int(mask.sum()), "links_inside": ins, "Q_c": ins / m - (d_c / (2 * m)) ** 2,
            "main_community": names.get(int(cnt.index[0]), str(cnt.index[0])), "share_in_main_community": float(p.iloc[0]),
            "communities_with_a_stop": int(len(cnt)), "communities_with_5_or_more": int((cnt >= 5).sum()),
            "effective_communities": float(1 / (p ** 2).sum())})
    L = pd.DataFrame(line_rows)
    L.to_csv(out / "lines.csv", index=False, float_format="%.4f")

    comm_rows = []
    for k in pd.Series(comm).value_counts().index:
        mask = comm == k
        cnt = pd.Series(colour[mask]).value_counts()
        p = cnt / cnt.sum()
        comm_rows.append({
            "community": int(k), "name": names.get(int(k), str(k)), "stops": int(mask.sum()),
            "main_line": NAMES.get(cnt.index[0], cnt.index[0]), "main_colour": cnt.index[0],
            "share_on_main_line": float(p.iloc[0]), "lines_with_a_stop": int(len(cnt)),
            "lines_with_5_or_more": int((cnt >= 5).sum()), "effective_lines": float(1 / (p ** 2).sum())})
    Cm = pd.DataFrame(comm_rows)
    Cm.to_csv(out / "communities.csv", index=False, float_format="%.4f")

    # ------------------------------------------------------------ where the links between parts are
    kmc = (S.km_from_centre.values[src] + S.km_from_centre.values[dst]) / 2
    where = {}
    for key, memb in [("colour_lines", colour), ("communities", comm), ("kmeans_K", km_K)]:
        cut = cm.codes(memb)[src] != cm.codes(memb)[dst]
        where[key] = {"links_between_parts": int(cut.sum()),
                      **{f"share_within_{r}km_of_centre": float((kmc[cut] <= r).mean()) for r in (1, 2, 3)}}
    where["all_links"] = {f"share_within_{r}km_of_centre": float((kmc <= r).mean()) for r in (1, 2, 3)}
    cut = colour[src] != colour[dst]
    where["colour_lines"]["share_touching_no_colour"] = float(((colour[src] == NO_COLOUR) | (colour[dst] == NO_COLOUR))[cut].mean())

    stops = pd.DataFrame({"node": nodes, "name": P.name.values, "colour_line": colour,
                          "line": [NAMES.get(c, c) for c in colour], "community": comm,
                          "community_name": [names.get(int(k), str(k)) for k in comm],
                          f"louvain_{louv_K.max() + 1}": louv_K, f"kmeans_{K}": km_K})
    stops.to_csv(out / "stop_lines.csv", index=False)

    R = {"colour_classes": K, "colours": int(K - (NO_COLOUR in set(colour))),
         "stops_with_no_colour": int((~on_line).sum()), "louvain_K_resolution": gamma,
         "random_graph_Q": {"er": nulls["er"]["mean"], "configuration": nulls["swap"]["mean"]},
         "scores": T.set_index("key").drop(columns="partition").to_dict("index"),
         "coloured_stops_only": sub, "links_between_parts": where,
         "lines_split_over_3_or_more_communities": int((L[L.colour != NO_COLOUR].communities_with_5_or_more >= 3).sum()),
         "communities_mixing_2_or_more_lines": int((Cm.lines_with_5_or_more >= 2).sum())}
    (out / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    print(f"[{time.time() - t0:5.1f}s] scored {len(T)} partitions")

    figures(out, U, nodes, colour, comm, Cm, T, R, edge_colour)
    write_summary(out, T, L, Cm, R, sc, K)
    print(f"[{time.time() - t0:5.1f}s] done")


# ------------------------------------------------------------------------------ figures
def draw_parts(ax, seg, uv, lab, colour_of, window=(9.2, 9.6, 7.6)):
    """Links inside a part drawn in the part's colour; links between parts thin and pale underneath."""
    inside = np.array([lab[u] == lab[v] for u, v in uv])
    ax.add_collection(LineCollection(seg[~inside], colors=BETWEEN, linewidths=1.6 * tf.PT, capstyle="round", zorder=1))
    cols = [colour_of[lab[u]] for (u, v), i in zip(uv, inside) if i]
    ax.add_collection(LineCollection(seg[inside], colors=cols, linewidths=2.6 * tf.PT, capstyle="round", zorder=2))
    x, y_lo, y_hi = window
    ax.set_xlim(-x, x)
    ax.set_ylim(-y_lo, y_hi)
    ax.set_aspect("equal")
    ax.set_axis_off()


def figures(out, U, nodes, colour, comm, Cm, T, R, edge_colour):
    pos = {n: tf.km(U.nodes[n]["lat"], U.nodes[n]["lon"]) for n in nodes}
    uv = list(U.edges())
    seg = np.array([[pos[u], pos[v]] for u, v in uv], float)

    # 1. the lines and the communities, side by side; each community in the colour of its main line
    line_of = dict(zip(nodes, colour))
    line_colour = {c: (NO_COLOUR_DRAW if c == NO_COLOUR else "#" + c) for c in set(colour)}
    comm_of = dict(zip(nodes, comm))
    comm_colour, seen = {}, {}
    for r in Cm.itertuples():                                      # largest first, so the biggest gets the pure colour
        base = r.main_colour
        i = seen.get(base, 0)
        seen[base] = i + 1
        comm_colour[r.community] = shade(NO_COLOUR_DRAW[1:] if base == NO_COLOUR else base, i)
    w, h = 1800, 1040
    fig = tf.new_fig(w, h, tf.CARD)
    sc = T.set_index("key")
    for i, (lab, col, cap) in enumerate([
            (line_of, line_colour, f"NCT's colour lines: Q = {sc.loc['colour_lines', 'Q']:.2f}"),
            (comm_of, comm_colour, f"The {len(Cm)} communities: Q = {sc.loc['communities', 'Q']:.2f}")]):
        ax = fig.add_axes([i / 2, 0.02, 1 / 2, 0.78])
        draw_parts(ax, seg, uv, lab, col)
        fig.text((i + 0.5) / 2, 0.80, cap, ha="center", va="bottom", fontsize=24 * tf.PT, color=tf.INK, fontweight="bold")
    nmi = sc.loc["colour_lines", "nmi_with_communities"]
    fig.text(30 / w, 1 - 26 / h, "Do the communities follow NCT's colour lines? Partly", fontsize=32 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 76 / h, textwrap.fill(
        f"Each stop takes the colour of the route that calls there most; grey links are on routes with no colour. "
        f"Right: each community is drawn in the colour of the line most of its stops are on, darker shades telling apart "
        f"communities on the same line. Pale links join two parts. Agreement NMI = {nmi:.2f}.", 150),
        fontsize=19 * tf.PT, color=tf.INK2, va="top", linespacing=1.35)
    tf.save(fig, out / "fig_colour_lines_vs_communities.png", {}, w, h)

    # 2. every partition's Q on the same bus graph, against the best split of a random graph
    order = T[~T.key.isin(["communities_buses", "colour_lines_split"])].sort_values("Q")
    w, h = 1500, 900
    fig = tf.new_fig(w, h, tf.CARD)
    ax = tf.ax_px(fig, w, h, 560, 110, 60, 160)
    ax.set_facecolor(tf.CARD)
    y = np.arange(len(order))
    lo, hi = R["random_graph_Q"]["er"], R["random_graph_Q"]["configuration"]
    ax.axvspan(lo, hi, color="#EDE9DF", zorder=0)
    ax.text((lo + hi) / 2, len(order) - 0.35, "best split of\na random graph", ha="center", va="bottom",
            fontsize=18 * tf.PT, color=tf.MUTED)
    highlight = {"communities": tf.INK, "colour_lines": tf.ORANGE, "commuting_bus": tf.AQUA, "catchments": tf.BLUE}
    cols = [highlight.get(k, "#B9BDC6") for k in order.key]
    ax.barh(y, order.Q, color=cols, height=0.62, zorder=2)
    for yi, (q, p) in enumerate(zip(order.Q, order.parts)):
        ax.text(q + 0.008, yi, f"{q:.2f}", va="center", fontsize=20 * tf.PT, color=tf.INK, fontweight="bold")
    ax.set_yticks(y, [f"{lbl.replace(' (', ', ').rstrip(')')} ({p})" for lbl, p in zip(order.partition, order.parts)],
                  fontsize=19 * tf.PT)
    ax.set_xlim(0.5, 1.0)
    ax.set_ylim(-0.6, len(order) + 0.6)
    ax.set_xlabel("modularity Q on the bus graph (number of parts in brackets)", fontsize=20 * tf.PT)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color=tf.GRID, zorder=0)
    fig.text(30 / w, 1 - 26 / h, "How well does each way of splitting the stops fit the bus network?", fontsize=30 * tf.PT,
             fontweight="bold", color=tf.INK, va="top")
    fig.text(30 / w, 1 - 72 / h, textwrap.fill(
        "Q = share of links inside the parts − share expected by chance. The shaded band is the best Q that Louvain finds "
        f"in random graphs with the same size ({lo:.2f}) or the same degrees ({hi:.2f}).", 125),
        fontsize=19 * tf.PT, color=tf.INK2, va="top", linespacing=1.35)
    tf.save(fig, out / "fig_partition_scores.png", {}, w, h)


# ------------------------------------------------------------------------------ summary
def write_summary(out, T, L, Cm, R, sc, K):
    f2 = lambda x: f"{x:.2f}"
    cl, co, kk, lk = sc.loc["colour_lines"], sc.loc["communities"], sc.loc["kmeans_K"], sc.loc["louvain_K"]
    sub, wh = R["coloured_stops_only"], R["links_between_parts"]
    L_ = ["# NCT's colour lines against the communities and the commuting zones", "",
          "Written by `code/colour_lines.py`. Each stop takes the colour of the route that calls there most often, so "
          f"NCT's branding becomes a partition of the 1,496 stops: {R['colours']} colours plus one class for the "
          f"{R['stops_with_no_colour']} stops whose main route has no colour (county and Centrebus routes, and some NCT "
          "routes). The colour words describe the colour codes in the timetable; they are not NCT's official names. "
          "Communities are the unweighted Louvain communities of `communities.py` (34, Q = 0.927).", "",
          "## 1. Every partition, scored on the same bus graph", "",
          "Q = (share of links inside the parts) − (share expected by chance, Σ(d_c/2m)²). \"Q if no link crossed\" is "
          "the most a partition with these part sizes could score.", "",
          "| Partition | Parts | Links inside | Expected by chance | Q | Q weighted by buses a day | Q if no link crossed "
          "| NMI with the communities | ARI | NMI with the colour lines | NMI with the commuting zones | NMI with the catchments |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in T.sort_values("Q", ascending=False).itertuples():
        L_.append(f"| {r.partition} | {r.parts} | {r.inside:.3f} | {r.expected:.3f} | {r.Q:.3f} | {r.Q_buses_a_day:.3f} | "
                  f"{r.Q_if_no_link_crossed:.3f} | {f2(r.nmi_with_communities)} | {f2(r.ari_with_communities)} | "
                  f"{f2(r.nmi_with_colour_lines)} | {f2(r.nmi_with_commuting_zones)} | {f2(r.nmi_with_catchments)} |")
    L_ += ["", f"For reference, the best Q that Louvain finds in random graphs: {R['random_graph_Q']['er']:.3f} (G(n, m)) and "
           f"{R['random_graph_Q']['configuration']:.3f} (configuration model, edge swaps), from `outputs/null_models/`.", "",
           "## 2. What it shows", "",
           f"- **The colour lines are a weaker split than the communities, and weaker than plain distance.** With "
           f"{K} parts each, the colour lines score Q = {cl.Q:.3f}, k-means regions {kk.Q:.3f} and Louvain forced to "
           f"{lk.parts} communities {lk.Q:.3f}. Of the colour lines' links, {cl.inside:.1%} are inside a line "
           f"(communities: {co.inside:.1%}), and chance alone would put {cl.expected:.1%} inside "
           f"(communities: {co.expected:.1%}), because the lines are fewer and bigger. Weighted by buses a day the colour "
           f"lines score {cl.Q_buses_a_day:.3f}.",
           f"- **They agree with the communities only partly:** NMI {cl.nmi_with_communities:.2f} (ARI "
           f"{cl.ari_with_communities:.2f}). On the {sub['stops']:,} stops that are on a colour line the NMI is "
           f"{sub['nmi_colour_lines_vs_communities']:.2f}, against {sub['nmi_kmeans_K_vs_communities']:.2f} for k-means "
           f"regions with the same number of parts.",
           f"- **Where the lines meet.** {wh['colour_lines']['links_between_parts']:,} links join two colour lines, "
           f"against {wh['communities']['links_between_parts']:,} between communities. "
           f"{wh['colour_lines']['share_within_1km_of_centre']:.0%} of them are within 1 km of the centre, three times "
           f"the share of all links there ({wh['all_links']['share_within_1km_of_centre']:.0%}): every line runs into "
           f"the centre, so the lines meet there, while the communities put the centre in its own communities. The "
           f"rest are out in the suburbs, where lines share roads or branch; "
           f"{wh['colour_lines']['share_touching_no_colour']:.0%} of all the links between lines touch a stop whose main "
           f"route has no colour.",
           f"- **A fairer version of the branding.** Giving each uncoloured route its own class instead of one big "
           f"\"no colour\" class: {sc.loc['colour_lines_split', 'parts']} parts, Q = {sc.loc['colour_lines_split', 'Q']:.3f}, "
           f"NMI with the communities {sc.loc['colour_lines_split', 'nmi_with_communities']:.2f}. Still below plain "
           f"distance.",
           f"- **Weighted by buses a day** (as in the first look of 29 November), the colour lines score "
           f"{cl.Q_buses_a_day:.3f}, against {sc.loc['communities_buses', 'Q_buses_a_day']:.3f} for the communities found "
           f"on that weighted graph and {kk.Q_buses_a_day:.3f} for the {K} k-means regions. The busiest links run inside "
           f"lines, so the branding fits where the buses run better than it fits the shape of the network; NMI with "
           f"those communities {sc.loc['communities_buses', 'nmi_with_colour_lines']:.2f}.",
           f"- **Lines are split, communities are mixed.** {R['lines_split_over_3_or_more_communities']} of the "
           f"{R['colours']} colours have at least 5 stops in each of 3 or more communities: a line's branches on "
           f"different sides of the city fall into different communities. {R['communities_mixing_2_or_more_lines']} of "
           f"the {len(Cm)} communities have at least 5 stops on each of 2 or more lines.",
           f"- **Commuting zones.** The 2011 census bus-commuting zones (5 parts) score Q = "
           f"{sc.loc['commuting_bus', 'Q']:.3f} on the bus graph, against {sc.loc['louvain_5', 'Q']:.3f} for Louvain forced to "
           f"5 communities and {sc.loc['kmeans_5', 'Q']:.3f} for 5 k-means regions. Their NMI is "
           f"{sc.loc['commuting_bus', 'nmi_with_colour_lines']:.2f} with the colour lines and "
           f"{sc.loc['commuting_bus', 'nmi_with_communities']:.2f} with the communities. The catchments of the official "
           f"workplace destinations score {sc.loc['catchments', 'Q']:.3f} (NMI with the colour lines "
           f"{sc.loc['catchments', 'nmi_with_colour_lines']:.2f}).", "",
           "## 3. Each colour line across the communities", "",
           "Effective number of communities = 1/Σp², where p is the share of the line's stops in each community "
           "(1 if the whole line is in one community).", "",
           "| Line | Routes | Stops | Main community | Share in it | Communities with 5+ of its stops | Effective number of communities | Q_c |",
           "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in L.itertuples():
        L_.append(f"| {r.line} | {r.routes} | {r.stops} | {r.main_community} | {r.share_in_main_community:.0%} | "
                  f"{r.communities_with_5_or_more} | {r.effective_communities:.1f} | {r.Q_c:.4f} |")
    L_ += ["", "## 4. Each community across the lines", "",
           "| Community (nearest place) | Stops | Main line | Share on it | Lines with 5+ of its stops | Effective number of lines |",
           "| --- | --- | --- | --- | --- | --- |"]
    for r in Cm.itertuples():
        L_.append(f"| {r.name} | {r.stops} | {r.main_line} | {r.share_on_main_line:.0%} | {r.lines_with_5_or_more} | "
                  f"{r.effective_lines:.1f} |")
    L_ += ["", "Files: `partition_scores.csv`, `lines.csv`, `communities.csv`, `stop_lines.csv`, `results.json`, "
           "`fig_colour_lines_vs_communities.png`, `fig_partition_scores.png`."]
    (out / "summary.md").write_text("\n".join(L_) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
