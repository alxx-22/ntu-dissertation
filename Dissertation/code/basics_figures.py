"""
basics_figures.py - the first-run basics (degrees, one-way links, diameter, betweenness) redone with the smoothed
link times, for the presentation's slides on the graph itself.

The first look (23 November) weighted each bus link by the timetable's whole minutes, so a quarter of links took
0 s. Since 3 December every script uses the smoothed times of network_build.py (each trip's minutes spread along the
road). This script recomputes the time-weighted basics with them and redraws the betweenness map and the
busy-against-central scatter in the style of talk_figures.py. Measures that need no weights (degrees, the diameter
in stops, clustering) are unchanged and are repeated here so that the slides have one source.

Run from the Dissertation folder (under a minute):
    .venv/bin/python -I code/basics_figures.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics --first-look outputs/first_look --out outputs/basics
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

import network_build as nb
import talk_figures as tf

TOP = 10
# one label per corridor: the ring road (Western Boulevard, then Valley Road) and the Trent crossing
MAP_LABELS = ["Western Blvd, The Crown", "Valley Rd, Hucknall Rd", "Trent Bridge, Victoria Embknt"]


def gini(x):
    x = np.sort(np.asarray(x, float))
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum())) if x.sum() > 0 else 0.0


def ends(D: np.ndarray, names: list) -> tuple[float, str, str]:
    """The largest finite entry of a distance matrix and the two stops it joins."""
    M = np.where(np.isfinite(D), D, -1)
    i, j = np.unravel_index(np.argmax(M), M.shape)
    return float(M[i, j]), names[i], names[j]


def scatter(cen: pd.DataFrame, path, sizes):
    """Buses a day through each stop against its betweenness by travel time (talk style, card background)."""
    w, h = 808, 420
    fig = tf.new_fig(w, h, tf.CARD)
    ax = tf.ax_px(fig, w, h, left=78, bottom=70, right=24, top=56)
    ax.set_facecolor(tf.CARD)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color=tf.GRID, lw=2 * tf.PT)
    ax.set_axisbelow(True)
    ax.scatter(cen.buses_per_day, cen.b_minutes, s=(8 * tf.PT) ** 2, color="#A3B1C4", alpha=0.75, linewidths=0, zorder=2)
    ax.set_xlim(0, 1200)
    ax.set_ylim(0, 0.30)
    ax.set_xticks([0, 250, 500, 750, 1000])
    ax.set_xticklabels(["0", "250", "500", "750", "1,000"])
    ax.set_yticks([0, 0.1, 0.2, 0.3])
    ax.set_yticklabels(["0", "0.1", "0.2", "0.3"])
    fig.text(78 / w, (h - 22) / h, "Betweenness (travel time)", fontsize=24 * tf.PT, color=tf.INK2, va="top")
    fig.text((w - 24) / w, 6 / h, "Buses a day through the stop", fontsize=24 * tf.PT, color=tf.INK2, ha="right", va="bottom")

    def mark(sel, text, xytext, ha):
        ax.scatter(sel.buses_per_day, sel.b_minutes, s=(13 * tf.PT) ** 2, color=tf.INK, edgecolors=tf.CARD,
                   linewidths=2.5 * tf.PT, zorder=4)
        top = sel.sort_values("b_minutes").iloc[-1]
        t = ax.annotate(text, (top.buses_per_day, top.b_minutes), xytext=xytext, textcoords="offset points",
                        ha=ha, va="center", fontsize=24 * tf.PT, color=tf.INK, zorder=5,
                        arrowprops=dict(arrowstyle="-", color=tf.INK, lw=1.5 * tf.PT, shrinkA=2, shrinkB=7 * tf.PT))
        tf.halo(t, tf.CARD)

    first = cen.loc[[cen.b_minutes.idxmax()]]
    mark(first, f"{first.name.iloc[0].split(',')[0]}: {first.buses_per_day.iloc[0]:,.0f} buses a day", (40 * tf.PT, 0), "left")
    trent = cen[cen.name == "Trent Bridge, Victoria Embknt"]
    mark(trent, "Trent Bridge", (40 * tf.PT, 0), "left")
    busiest = cen[cen.buses_per_day >= cen.buses_per_day.max()]
    mark(busiest, "Busiest stop" if len(busiest) == 1 else f"{len(busiest)} busiest stops", (-34 * tf.PT, 76 * tf.PT), "right")
    tf.save(fig, path, sizes, w, h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True, help="folder written by network_metrics.py")
    ap.add_argument("--first-look", required=True, help="folder written by first_look.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    U, D, W = nb.load_saved_graphs(a.metrics)
    times, tinfo = nb.smoothed_link_times(a.gtfs, a.date, D)
    nb.add_smoothed_times(U, D, times)
    S = pd.read_csv(Path(a.metrics) / "stop_measures.csv")
    F = pd.read_csv(Path(a.first_look) / "stop_centralities.csv")
    h, nodes = nb.to_ig(U, False, ("t_s", "road_m"))
    names = [U.nodes[v]["name"] for v in nodes]
    assert list(S.node) == nodes or set(S.node) == set(nodes)
    S = S.set_index("node").loc[nodes].reset_index()
    F = F.set_index("node").loc[nodes].reset_index()
    assert (S.name.values == np.array(names)).all() and (F.name.values == np.array(names)).all()
    n, m = h.vcount(), h.ecount()
    R = {"stops": n, "links": m}

    # degrees, against the Poisson degrees of G(n, m)
    deg = np.array(h.degree())
    lam = 2 * m / n
    kmax = int(deg.max())
    R["degree"] = {
        "mean": lam, "max": kmax,
        "share": {k: float(np.mean(deg == k)) for k in range(0, kmax + 1)},
        "poisson_share": {k: math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, kmax + 1)},
        "count": {k: int(np.sum(deg == k)) for k in range(0, kmax + 1)},
        "second_moment": float(np.mean(deg ** 2)),
    }

    # direction and connectivity
    two_way = sum(1 for u, v in D.edges() if D.has_edge(v, u)) // 2
    R["direction"] = {"directed_links": D.number_of_edges(), "two_way_links": two_way, "one_way_links": m - two_way,
                      "share_of_links_one_way": (m - two_way) / m,
                      "reciprocity": 2 * two_way / D.number_of_edges()}
    R["components"] = {"connected": len(h.connected_components()),
                       "strongly_connected": len(nb.to_ig(D, True)[0].connected_components(mode="strong"))}
    R["clustering"] = {"mean_local": h.transitivity_avglocal_undirected(mode="zero"), "transitivity": h.transitivity_undirected()}

    # shortest paths and the diameter, in stops, minutes and km
    Dh = np.array(h.distances(), float)
    Dt = np.array(h.distances(weights="t_s"), float) / 60
    Dr = np.array(h.distances(weights="road_m"), float) / 1000
    iu = np.triu_indices(n, 1)
    R["paths"] = {"mean_stops": float(Dh[iu].mean()), "mean_minutes": float(Dt[iu].mean()), "mean_km": float(Dr[iu].mean())}
    R["diameter"] = {}
    for key, M in (("stops", Dh), ("minutes", Dt), ("km", Dr)):
        v, s, t = ends(M, names)
        R["diameter"][key] = {"length": v, "from": s, "to": t}

    # betweenness: the share of shortest paths through each stop, by travel time and by stops
    norm = (n - 1) * (n - 2) / 2
    S["b_minutes"] = np.array(h.betweenness(directed=False, weights="t_s")) / norm
    S["b_stops"] = np.array(h.betweenness(directed=False)) / norm
    S["b_first_look"] = F.betweenness_time.values
    busiest = S[S.buses_per_day >= S.buses_per_day.max()]
    R["betweenness"] = {
        "top_by_minutes": [{"stop": r.name, "betweenness": r.b_minutes, "buses_per_day": r.buses_per_day, "degree": int(r.degree),
                            "km_from_centre": r.km_from_centre, "first_look": r.b_first_look}
                           for r in S.nlargest(TOP, "b_minutes").itertuples()],
        "top_by_stops": [{"stop": r.name, "betweenness": r.b_stops} for r in S.nlargest(5, "b_stops").itertuples()],
        "gini_minutes": gini(S.b_minutes),
        "busiest_stops": [{"stop": r.name, "buses_per_day": r.buses_per_day, "betweenness": r.b_minutes} for r in busiest.itertuples()],
        "spearman_with_buses_per_day": float(spearmanr(S.b_minutes, S.buses_per_day)[0]),
        "spearman_with_first_look": float(spearmanr(S.b_minutes, S.b_first_look)[0]),
        "spearman_with_stops_betweenness": float(spearmanr(S.b_minutes, S.b_stops)[0]),
        "spearman_with_km_from_centre": float(spearmanr(S.b_minutes, S.km_from_centre)[0]),
        "share_of_stops_over_0.1": float(np.mean(S.b_minutes > 0.1)),
    }
    S[["node", "name", "lat", "lon", "degree", "buses_per_day", "km_from_centre", "b_minutes", "b_stops", "b_first_look"]] \
        .sort_values("b_minutes", ascending=False).to_csv(out / "stop_betweenness.csv", index=False, float_format="%.6g")

    # figures, in the talk style
    sizes = {}
    tf.SHORT.update({"Valley Rd, Hucknall Rd": "Valley Rd"})
    cen = S.drop(columns="betweenness_time").rename(columns={"b_minutes": "betweenness_time"})   # the map reads this column
    R["map_labels"] = tf.betweenness_map(U, cen, out / "fig_betweenness_map.png", sizes, label_stops=MAP_LABELS)
    scatter(S, out / "fig_busy_vs_betweenness.png", sizes)
    R["figure_sizes_slide_px"] = sizes

    (out / "results.json").write_text(json.dumps(R, indent=1, default=float))
    write_summary(out, R)
    print("done:", out)


def write_summary(out: Path, R: dict):
    d, dr, b, p = R["degree"], R["direction"], R["betweenness"], R["paths"]
    L = ["# The first-run basics, with the smoothed link times", "",
         "Written by `code/basics_figures.py`. Bus network in L-space: stops are vertices, consecutive stops on a trip are "
         "joined. Bus links are weighted by the smoothed scheduled times of `network_build.py`; the first look of "
         "23 November used the timetable's whole minutes, so a quarter of links took 0 s. Measures in stops do not depend "
         "on the weights and match the first look.", "",
         "## The graph", "",
         "| Measure | Value |", "| --- | --- |",
         f"| Stops (vertices) | {R['stops']:,} |",
         f"| Bus links (edges) | {R['links']:,} ({dr['directed_links']:,} one-way links in the directed graph) |",
         f"| Links served in both directions | {dr['two_way_links']:,} ({1 - dr['share_of_links_one_way']:.0%}); "
         f"the other {dr['one_way_links']:,} ({dr['share_of_links_one_way']:.0%}) in one direction only. Reciprocity {dr['reciprocity']:.2f} |",
         f"| Mean degree | {d['mean']:.2f} (largest {d['max']}) |",
         f"| Mean of k² | {d['second_moment']:.2f} |",
         f"| Connected pieces | {R['components']['connected']} (directed: {R['components']['strongly_connected']} strongly connected pieces) |",
         f"| Mean clustering | {R['clustering']['mean_local']:.3f} (transitivity {R['clustering']['transitivity']:.3f}) |",
         "", "## Degrees against G(n, m)", "",
         "G(n, m) with the same n and m has approximately Poisson degrees with mean 2m/n.", "",
         "| Degree | Stops | Share | Poisson share |", "| --- | --- | --- | --- |"]
    for k in d["count"]:
        L.append(f"| {k} | {d['count'][k]:,} | {d['share'][k]:.1%} | {d['poisson_share'][k]:.1%} |")
    L += ["", "## Paths and the diameter", "",
          f"Mean shortest path over all pairs of stops: {p['mean_stops']:.1f} stops, {p['mean_minutes']:.1f} minutes, "
          f"{p['mean_km']:.1f} km (undirected, no waiting time).", "",
          "| Diameter | Length | From | To |", "| --- | --- | --- | --- |"]
    for key, unit in (("stops", "stops"), ("minutes", "min"), ("km", "km")):
        x = R["diameter"][key]
        L.append(f"| In {key} | {x['length']:.0f} {unit} | {x['from']} | {x['to']} |" if key == "stops"
                 else f"| In {key} | {x['length']:.1f} {unit} | {x['from']} | {x['to']} |")
    L += ["", "## Betweenness by travel time", "",
          "b(v) = Σ σ_st(v)/σ_st over pairs s, t, divided by (n − 1)(n − 2)/2: the share of shortest paths (in minutes) "
          "between other stops that pass through v.", "",
          "| Rank | Stop | Betweenness | First look | Buses a day | Degree | km from the centre |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for i, r in enumerate(b["top_by_minutes"], 1):
        L.append(f"| {i} | {r['stop']} | {r['betweenness']:.3f} | {r['first_look']:.3f} | {r['buses_per_day']:,.0f} | {r['degree']} | {r['km_from_centre']:.1f} |")
    L += ["",
          (f"- The busiest stop ({b['busiest_stops'][0]['stop']}, {b['busiest_stops'][0]['buses_per_day']:,.0f} buses a day) has betweenness "
           f"{b['busiest_stops'][0]['betweenness']:.3f}." if len(b['busiest_stops']) == 1 else
           f"- The busiest stops ({', '.join(x['stop'] for x in b['busiest_stops'])}, {b['busiest_stops'][0]['buses_per_day']:,.0f} buses a day each) "
           f"have betweenness {', '.join(f'{x['betweenness']:.3f}' for x in b['busiest_stops'])}."),
          f"- Spearman correlation of betweenness with buses a day: {b['spearman_with_buses_per_day']:.2f}; with distance from the "
          f"centre: {b['spearman_with_km_from_centre']:.2f}; with betweenness in stops: {b['spearman_with_stops_betweenness']:.2f}; with the "
          f"first look's betweenness: {b['spearman_with_first_look']:.2f}.",
          f"- Gini coefficient {b['gini_minutes']:.2f}; {b['share_of_stops_over_0.1']:.1%} of stops have betweenness above 0.1.",
          "", "Files: `stop_betweenness.csv` (every stop), `results.json`, `fig_betweenness_map.png`, `fig_busy_vs_betweenness.png`.", ""]
    (out / "summary.md").write_text("\n".join(L))


if __name__ == "__main__":
    main()
