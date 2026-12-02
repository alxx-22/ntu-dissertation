"""
service_sensitivity.py - next step 1 from the supervisor-meeting follow-up: do the results depend on which
services are counted?

Compares
  * full      - every route in the feed (NCT plus county-council route 747 and Centrebus route 833)
  * nct_only  - Nottingham City Transport routes only
  * core      - NCT routes, keeping only links with at least 10 buses a day (both directions together), which
                drops school-time extensions and other rarely served links; largest connected piece kept
and sweeps the cut-off (0 to 160 buses a day, NCT only) to show how each measure changes as rare links go.

Run from the Dissertation folder (about three minutes):
    .venv\\Scripts\\python.exe -I code\\service_sensitivity.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs
        --osm data\\raw\\osm_geofabrik\\nottinghamshire-latest.osm.pbf --raw data\\raw --out outputs\\service_sensitivity
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd

import network_metrics as nm
import talk_figures as tf

SWEEP = [0, 2, 5, 10, 20, 40, 80, 160]
CORE_K = 10


def pairkey(u, v):
    return (min(int(u), int(v)), max(int(u), int(v)))


def summary(R, C, E, full_corridor, full_top20, label, k):
    d = R["diameter"]
    eb = {pairkey(u, v): b for u, v, b in zip(E["u"], E["v"], E["edge_betweenness_road"])}
    top20 = {pairkey(u, v) for u, v in E.nlargest(20, "edge_betweenness_road")[["u", "v"]].values}
    top = E.nlargest(1, "edge_betweenness_road").iloc[0]
    tb = C.sort_values("betweenness_road", ascending=False).reset_index(drop=True)
    tb_rank = int(tb.index[tb["name"] == "Trent Bridge, Victoria Embknt"][0]) + 1 if (tb["name"] == "Trent Bridge, Victoria Embknt").any() else None
    md = R["modularity"]
    row = {
        "label": label, "min_link_buses": k, "routes": R["routes"], "trips": R["trips"],
        "stops": R["graphs"]["nodes"], "links": R["graphs"]["undirected_edges"], "directed_links": R["graphs"]["directed_edges"],
        "stops_dropped": R["filter"]["stops_dropped"],
        "reciprocity": R["components"]["reciprocity"], "largest_scc_share": R["components"]["largest_scc_share"],
        "diameter_stops": d["undirected_hops"]["length"], "diameter_from": d["undirected_hops"]["from"], "diameter_to": d["undirected_hops"]["to"],
        "diameter_road_km": d["undirected_road_m"]["length"] / 1000, "diameter_road_from": d["undirected_road_m"]["from"],
        "diameter_road_to": d["undirected_road_m"]["to"], "diameter_time_min": d["undirected_time_s"]["length"] / 60,
        "directed_diameter_stops": d["directed_scc_hops"]["length"], "directed_diameter_road_km": d["directed_scc_road_m"]["length"] / 1000,
        "mean_path_stops": d["undirected_mean_hops"],
        "top_link": f"{top['name_u']} - {top['name_v']}", "top_link_share": float(top["edge_betweenness_road"]),
        "corridor_links_present": sum(c in eb for c in full_corridor),
        "corridor_max_share": max((eb[c] for c in full_corridor if c in eb), default=np.nan),
        "top20_links_shared_with_full": len(top20 & full_top20),
        "trent_bridge_rank_betweenness_road": tb_rank,
        "edge_betweenness_vs_buses_spearman": R["edge_betweenness_vs_buses_spearman"],
        "communities": md["communities_weighted"], "Q_weighted": md["Q_weighted_by_buses"], "Q_unweighted": md["Q_unweighted"],
        "Q_rewired_mean": md["Q_unweighted_rewired_mean"], "nmi_vs_colours": md["nmi_communities_vs_colours"],
        "residents_within_10min": R["coverage"]["share_within_10min_800m"], "residents_within_5min": R["coverage"]["share_within_5min_400m"],
    }
    if "walking_effect" in R:
        row["walk_spearman_bus_vs_bus_walk"] = R["walking_effect"]["spearman_bus_vs_bus_walk"]
        row["walk_centre_share_top50"] = R["walking_effect"]["centre_share_of_top50_bus_walk"]
    return row


def figure(sweep, out, sizes):
    w, h = 1600, 900
    fig = tf.new_fig(w, h, tf.PAPER)
    panels = [("stops", "Stops in the network", "{:.0f}"),
              ("diameter_road_km", "Diameter by road (km)", "{:.0f}"),
              ("corridor_max_share", "Corridor link's share\nof shortest paths", "{:.2f}"),
              ("Q_unweighted", "Modularity Q:\nreal and rewired", "{:.2f}")]
    xs = np.arange(len(sweep))
    core_i = int(np.flatnonzero(sweep["min_link_buses"].values == CORE_K)[0])
    for i, (col, label, fmt) in enumerate(panels):
        x0 = 70 + i * 385
        ax = tf.ax_px(fig, w, h, left=x0 + 50, bottom=110, right=w - (x0 + 345), top=250)
        ax.set_facecolor(tf.PAPER)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.grid(axis="y", color=tf.GRID, lw=1.5 * tf.PT)
        ax.set_axisbelow(True)
        ax.axvspan(core_i - 0.4, core_i + 0.4, color=tf.ORANGE, alpha=0.12, lw=0, zorder=0)
        y = sweep[col].values.astype(float)
        ax.plot(xs, y, color=tf.BLUE, lw=3 * tf.PT, marker="o", ms=7 * tf.PT, zorder=3)
        if col == "Q_unweighted":
            ax.plot(xs, sweep["Q_rewired_mean"].values, color=tf.MUTED, lw=2.5 * tf.PT, ls=(0, (3, 2)), marker="o", ms=5 * tf.PT, zorder=2)
            tf.halo(ax.annotate("real", (xs[2], y[2]), xytext=(0, -14 * tf.PT), textcoords="offset points", ha="center", va="top",
                                fontsize=22 * tf.PT, color=tf.INK), tf.PAPER)
            tf.halo(ax.annotate("rewired", (xs[2], sweep["Q_rewired_mean"].values[2]), xytext=(0, -14 * tf.PT), textcoords="offset points",
                                ha="center", va="top", fontsize=22 * tf.PT, color=tf.INK2), tf.PAPER)
        for j in (0, core_i, len(xs) - 1):
            tf.halo(ax.annotate(fmt.format(y[j]), (xs[j], y[j]), xytext=(0, 12 * tf.PT), textcoords="offset points", ha="center",
                                fontsize=22 * tf.PT, fontweight="bold", color=tf.INK, zorder=5), tf.PAPER)
        lo, hi = np.nanmin(y), np.nanmax(y)
        if col == "Q_unweighted":
            lo = min(lo, np.nanmin(sweep["Q_rewired_mean"].values))
        pad = (hi - lo) * 0.25 or 0.1
        ax.set_ylim(0 if col in ("stops", "diameter_road_km") else lo - pad, hi + pad * 1.6)
        ax.set_xticks(xs)
        ax.set_xticklabels([str(k) for k in sweep["min_link_buses"]], fontsize=20 * tf.PT)
        ax.tick_params(axis="y", labelsize=20 * tf.PT)
        fig.text((x0 + 50) / w, 1 - 228 / h, label, fontsize=22 * tf.PT, fontweight="bold", color=tf.INK, va="bottom",
                 linespacing=1.15)
    fig.text(40 / w, 1 - 34 / h, "Dropping rarely served links trims the network's outskirts, not its core findings",
             fontsize=32 * tf.PT, fontweight="bold", color=tf.INK, va="top")
    fig.text(40 / w, 1 - 84 / h, "NCT routes only. Each point drops links with fewer buses a day (both directions together) than the "
             "value on the axis,\nthen keeps the largest connected piece. Shaded: the core network used in the write-up (10 buses a day).",
             fontsize=22 * tf.PT, color=tf.INK2, va="top", linespacing=1.3)
    fig.text(w / 2 / w, 30 / h, "Minimum buses a day on a link", fontsize=22 * tf.PT, color=tf.INK2, ha="center")
    tf.save(fig, out / "fig_service_sensitivity.png", sizes, w, h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--osm", required=True)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    tick = lambda m: print(f"[{time.time() - t0:6.1f}s] {m}", flush=True)
    ctx = nm.prepare(a.gtfs, a.osm, a.raw, a.date, tick)

    Rf, Cf, Ef = nm.analyse(ctx, "full", None, 0, walk=True, nulls=10, tick=tick)
    corridor = [pairkey(u, v) for u, v in Ef.nlargest(4, "edge_betweenness_road")[["u", "v"]].values]
    top20 = {pairkey(u, v) for u, v in Ef.nlargest(20, "edge_betweenness_road")[["u", "v"]].values}
    rows = [summary(Rf, Cf, Ef, corridor, top20, "full", 0)]
    for label, ops, k in (("nct_only", {"NCT"}, 0), ("core", {"NCT"}, CORE_K)):
        R, C, E = nm.analyse(ctx, label, ops, k, walk=True, nulls=10, out=out / label, tick=tick)
        rows.append(summary(R, C, E, corridor, top20, label, k))
    variants = pd.DataFrame(rows)
    variants.to_csv(out / "variants.csv", index=False)

    sweep = []
    for k in SWEEP:
        R, C, E = nm.analyse(ctx, f"nct_k{k}", {"NCT"}, k, walk=False, nulls=3, tick=tick)
        sweep.append(summary(R, C, E, corridor, top20, f"nct_k{k}", k))
    sweep = pd.DataFrame(sweep)
    sweep.to_csv(out / "sweep.csv", index=False)
    sizes = {}
    figure(sweep, out, sizes)
    (out / "results.json").write_text(json.dumps({"corridor_links": [[int(a_), int(b_)] for a_, b_ in corridor],
                                                  "variants": rows, "sweep": sweep.to_dict("records")}, indent=2, default=str),
                                      encoding="utf-8")
    tick("done")
    show = ["label", "min_link_buses", "routes", "stops", "links", "stops_dropped", "reciprocity", "largest_scc_share",
            "diameter_stops", "diameter_from", "diameter_to", "diameter_road_km", "diameter_road_to", "diameter_time_min",
            "mean_path_stops", "top_link", "top_link_share", "corridor_links_present", "corridor_max_share",
            "top20_links_shared_with_full", "trent_bridge_rank_betweenness_road", "communities", "Q_weighted", "Q_unweighted",
            "Q_rewired_mean", "nmi_vs_colours", "residents_within_10min", "residents_within_5min",
            "walk_spearman_bus_vs_bus_walk", "walk_centre_share_top50"]
    with pd.option_context("display.max_columns", None, "display.width", 250, "display.max_colwidth", 40):
        print(variants[[c for c in show if c in variants]].T.to_string())
        print(sweep[[c for c in show if c in sweep and not c.startswith("walk")]].T.to_string())


if __name__ == "__main__":
    main()
