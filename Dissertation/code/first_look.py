"""
first_look.py - first look at the Nottingham City Transport (NCT) bus network as a complex network.
Produces the statistics, figures and summary used for the December presentation.

Run from the Dissertation folder:
    .venv\\Scripts\\python.exe -I code\\first_look.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs --out outputs\\first_look

Steps
  1. Read the GTFS timetable and pick one service day (default Wed 25 Nov 2026).
  2. Merge stop points with the same name within 35 m (both sides of a road -> one node; nn.MERGE_RADIUS_M).
  3. Build L-space (consecutive stops), P-space (stops sharing a route) and C-space (routes).
  4. Summary statistics + Erdos-Renyi and degree-preserving null models.
  5. Centralities on the L-space giant component; Spearman correlations between them.
  6. Robustness: random failures vs targeted attacks, compared with percolation theory for the
     configuration model (Callaway et al. 2000) and with simulations on a rewired null graph.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib import colors, patheffects
from matplotlib.collections import LineCollection
from scipy.linalg import expm

import nottnet as nn

CENTRE = (52.9534, -1.1500)          # Old Market Square, approx.
FIGSIZE = (13.33, 7.5)               # 16:9 slide
DPI = 150


def interp_crossing(f, S, level=0.5):
    """Removal fraction at which S first falls below `level` (linear interpolation)."""
    for i in range(1, len(S)):
        if S[i] < level <= S[i - 1]:
            return f[i - 1] + (S[i - 1] - level) * (f[i] - f[i - 1]) / (S[i - 1] - S[i])
    return float("nan")


def xy(G, nodes):
    lat0 = np.radians(CENTRE[0])
    return np.array([[G.nodes[n]["lon"] * np.cos(lat0), G.nodes[n]["lat"]] for n in nodes])


def network_map(G, node_values, title, path, edge_colours=None, cbar_label=None, label_top=None):
    fig, ax = plt.subplots(figsize=FIGSIZE)
    nodes = [n for n in G.nodes if np.isfinite(G.nodes[n]["lat"])]          # skip stops with no position
    pos = dict(zip(nodes, xy(G, nodes)))
    edges = [(i, (u, v)) for i, (u, v) in enumerate(G.edges) if u in pos and v in pos]
    segs = [(pos[u], pos[v]) for _, (u, v) in edges]
    trips = np.array([G[u][v]["trips"] for _, (u, v) in edges], dtype=float)
    widths = 0.3 + 3.2 * np.sqrt(trips / trips.max())
    ec = [edge_colours[i] for i, _ in edges] if edge_colours is not None else "#9aa5b1"
    ax.add_collection(LineCollection(segs, linewidths=widths, colors=ec, alpha=0.9, zorder=1, capstyle="round"))
    P = np.array([pos[n] for n in nodes])
    if node_values is not None:
        v = np.array([node_values.get(n, 0.0) for n in nodes]) + 1e-6
        sc = ax.scatter(P[:, 0], P[:, 1], c=v, s=7, cmap="plasma", norm=colors.LogNorm(vmin=max(v.min(), 1e-4), vmax=v.max()), zorder=2, linewidths=0)
        cb = fig.colorbar(sc, ax=ax, shrink=0.7, pad=0.01)
        cb.set_label(cbar_label or "")
    else:
        ax.scatter(P[:, 0], P[:, 1], s=3, c="#33415c", zorder=2, linewidths=0)
    for n in (label_top or []):
        x, y = pos[n]
        t = ax.annotate(G.nodes[n]["name"], (x, y), xytext=(6, 6), textcoords="offset points", fontsize=9.5, weight="bold", zorder=3)
        t.set_path_effects([patheffects.withStroke(linewidth=3, foreground="white")])
    ax.autoscale()
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, fontsize=14, loc="left")
    ax.text(0.0, -0.02, "Data: Nottingham City Transport GTFS (open data), downloaded 23 Nov 2026. Line width = buses per day.",
            transform=ax.transAxes, fontsize=8.5, color="#555")
    fig.tight_layout()
    fig.savefig(path, dpi=DPI)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125", help="service day YYYYMMDD (default Wed 25 Nov 2026)")
    ap.add_argument("--merge-radius", type=float, default=nn.MERGE_RADIUS_M)
    ap.add_argument("--random-runs", type=int, default=100)
    ap.add_argument("--null-samples", type=int, default=20)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    t0 = time.time()
    tick = lambda msg: print(f"[{time.time() - t0:6.1f}s] {msg}", flush=True)
    R = {"date": a.date, "merge_radius_m": a.merge_radius}

    # ---------------------------------------------------------------- 1. data
    g = nn.load_gtfs(a.gtfs)
    trips = nn.active_trip_ids(g, a.date)
    d0 = datetime.strptime(a.date, "%Y%m%d")
    week = {}
    for i in range(-((d0.weekday())), 7 - d0.weekday()):
        d = d0 + timedelta(days=i)
        week[d.strftime("%a %d %b")] = len(nn.active_trip_ids(g, d.strftime("%Y%m%d")))
    R["trips_per_day_this_week"] = week
    R["agencies"] = g["agency"]["agency_name"].tolist()
    R["routes_total"] = len(g["routes"])
    R["stop_points_total"] = len(g["stops"])
    R["trips_on_date"] = len(trips)
    tick(f"{len(trips)} trips on {a.date}; week: {week}")

    # ---------------------------------------------------------------- 2-3. networks
    stop_to_node, nodes = nn.merge_stops(g["stops"], a.merge_radius)
    L = nn.build_lspace(g, trips, stop_to_node, nodes)
    route_sets = nn.route_node_sets(g, trips, stop_to_node)
    P = nn.build_pspace(route_sets, nodes)
    C = nn.build_cspace(route_sets)
    s2n0, nodes0 = nn.merge_stops(g["stops"], 0)
    L0 = nn.build_lspace(g, trips, s2n0, nodes0)
    s2nB, nodesB = nn.merge_stops(g["stops"], a.merge_radius, any_name_radius_m=100)
    LB = nn.build_lspace(g, trips, s2nB, nodesB)
    R["routes_on_date"] = len(route_sets)
    R["stops_with_placeholder_coordinates"] = g["fixed_stops"].to_dict("records")
    tick(f"L-space {L.number_of_nodes()} nodes / {L.number_of_edges()} edges; P-space {P.number_of_edges()} edges; C-space {C.number_of_nodes()} routes")

    # ---------------------------------------------------------------- 4. statistics + nulls
    stats = {"L-space (stops merged)": nn.summarise_fast(L), "L-space (no merging)": nn.summarise_fast(L0),
             "L-space (also merge any stops within 100 m)": nn.summarise_fast(LB),
             "P-space": nn.summarise_fast(P), "C-space (routes)": nn.summarise_fast(C)}
    for kind, label in (("er", "Erdős–Rényi null (same N, M)"), ("config", "Degree-preserving null")):
        samples = [nn.summarise_fast(H) for H in nn.null_samples(L, kind, a.null_samples, seed=a.seed)]
        stats[label] = {k: float(np.mean([s[k] for s in samples])) for k in samples[0]}
        stats[label + " (sd)"] = {k: float(np.std([s[k] for s in samples])) for k in samples[0]}
    Ls, Er = stats["L-space (stops merged)"], stats["Erdős–Rényi null (same N, M)"]
    sigma = (Ls["avg_clustering"] / Er["avg_clustering"]) / (Ls["avg_path_length"] / Er["avg_path_length"]) if Er["avg_clustering"] > 0 else float("nan")
    R["small_world_sigma_L"] = sigma
    stats_df = pd.DataFrame(stats).T
    stats_df.to_csv(out / "network_statistics.csv")
    tick("statistics done")

    # ---------------------------------------------------------------- 5. centralities (L-space giant component)
    GC = nn.giant(L)
    A = nx.to_numpy_array(GC, nodelist=list(GC.nodes))
    sub = np.diag(expm(A))
    cen = pd.DataFrame({
        "name": [GC.nodes[n]["name"] for n in GC.nodes],
        "lat": [GC.nodes[n]["lat"] for n in GC.nodes], "lon": [GC.nodes[n]["lon"] for n in GC.nodes],
        "degree": [GC.degree(n) for n in GC.nodes],
        "strength_buses_per_day": [GC.degree(n, weight="trips") for n in GC.nodes],
    }, index=list(GC.nodes))
    cen["betweenness_hops"] = pd.Series(nx.betweenness_centrality(GC))
    cen["betweenness_time"] = pd.Series(nx.betweenness_centrality(GC, weight="time_s"))
    cen["closeness_time"] = pd.Series(nx.closeness_centrality(GC, distance="time_s"))
    cen["eigenvector"] = pd.Series(nx.eigenvector_centrality_numpy(GC))
    cen["subgraph_centrality"] = sub
    cen["km_from_centre"] = nn.haversine_m(cen["lat"], cen["lon"], CENTRE[0], CENTRE[1]) / 1000
    cen.index.name = "node"
    cen.sort_values("betweenness_time", ascending=False).to_csv(out / "stop_centralities.csv")
    measures = ["degree", "strength_buses_per_day", "betweenness_hops", "betweenness_time", "closeness_time", "eigenvector", "subgraph_centrality"]
    spear = cen[measures].corr(method="spearman")
    spear.to_csv(out / "centrality_spearman.csv")
    b = np.sort(cen["betweenness_time"].to_numpy())
    R["betweenness_gini"] = float((2 * np.arange(1, len(b) + 1) - len(b) - 1).dot(b) / (len(b) * b.sum()))
    R["spearman_betweenness_vs_km_from_centre"] = float(cen[["betweenness_time", "km_from_centre"]].corr(method="spearman").iloc[0, 1])
    # sensitivity: does the ranking survive a different stop-merging rule?
    GB = nn.giant(LB)
    bB = pd.Series(nx.betweenness_centrality(GB, weight="time_s"))
    R["top10_betweenness_merge_any_100m"] = [GB.nodes[n]["name"] for n in bB.sort_values(ascending=False).index[:10]]
    G0 = nn.giant(L0)
    b0 = pd.Series(nx.betweenness_centrality(G0, weight="time_s"))
    R["top10_betweenness_no_merging"] = [G0.nodes[n]["name"] for n in b0.sort_values(ascending=False).index[:10]]
    tick("centralities done")

    # ---------------------------------------------------------------- 6. robustness
    h, order_nodes = nn.to_igraph(GC)
    n0 = h.vcount()
    fr = np.round(np.arange(0, 0.6001, 0.02), 2)
    deg = np.array(h.degree())
    runs_S, runs_E = [], []
    for r in range(a.random_runs):
        S, E = nn.removal_curve(h, list(rng.permutation(n0)), fr, efficiency=(r < 20))
        runs_S.append(S)
        if r < 20:
            runs_E.append(E)
    runs_S, runs_E = np.array(runs_S), np.array(runs_E)
    tie = rng.random(n0)
    order_deg = list(np.lexsort((tie, -deg)))
    btw = np.array(h.betweenness())
    order_btw = list(np.lexsort((tie, -btw)))
    curves = {
        "Random failure (mean)": (runs_S.mean(0), runs_E.mean(0)),
        "Degree attack": nn.removal_curve(h, order_deg, fr),
        "Betweenness attack": nn.removal_curve(h, order_btw, fr),
        "Betweenness attack (recalculated)": nn.removal_curve(h, None, fr, adaptive="betweenness"),
    }
    # random failures on a degree-preserving rewired copy: isolates the effect of spatial structure
    Hc = nn.null_samples(GC, "config", 1, seed=a.seed)[0]
    hc, _ = nn.to_igraph(Hc)
    null_S = np.array([nn.removal_curve(hc, list(rng.permutation(n0)), fr, efficiency=False)[0] for _ in range(max(20, a.random_runs // 2))])
    fine = np.linspace(0, 0.9, 181)
    kk = np.array([d for _, d in GC.degree()])
    theory_S, f_c = nn.percolation_theory(kk, fine)
    k2 = (kk.astype(float) ** 2).mean()
    R["degree_moments"] = {"mean_k": float(kk.mean()), "mean_k2": float(k2), "kappa": float(k2 / kk.mean())}
    R["theory_f_c"] = float(f_c)
    R["f50"] = {name: float(interp_crossing(fr, c[0])) for name, c in curves.items()}
    R["f50"]["Random failure on degree-preserving null"] = float(interp_crossing(fr, null_S.mean(0)))
    R["f50"]["Configuration-model theory"] = float(interp_crossing(fine, theory_S))
    pd.DataFrame({"fraction_removed": fr, **{f"S {k}": v[0] for k, v in curves.items()}, **{f"E/E0 {k}": v[1] for k, v in curves.items()},
                  "S random (5th pct)": np.percentile(runs_S, 5, axis=0), "S random (95th pct)": np.percentile(runs_S, 95, axis=0),
                  "S random on degree-preserving null": null_S.mean(0)}).to_csv(out / "robustness_curves.csv", index=False)
    tick("robustness done")

    # ---------------------------------------------------------------- figures
    top5 = []                                    # top-betweenness stops, at least 1.2 km apart so labels don't collide
    for n, r in cen.sort_values("betweenness_time", ascending=False).iterrows():
        if all(nn.haversine_m(r["lat"], r["lon"], cen.at[m, "lat"], cen.at[m, "lon"]) > 1200 for m in top5):
            top5.append(n)
        if len(top5) == 5:
            break
    network_map(GC, cen["betweenness_time"].to_dict(),
                f"Nottingham City Transport bus network as a graph (L-space): {GC.number_of_nodes():,} stops, {GC.number_of_edges():,} links",
                out / "fig1_network_betweenness.png", cbar_label="Betweenness centrality (travel-time weighted)", label_top=top5)
    rc = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"]))
    ecol = []
    for u, v in GC.edges:
        c = rc.get(GC[u][v]["route_id"], "")
        ecol.append("#" + c if c and c.upper() not in ("FFFFFF", "") else "#b0b7c3")
    network_map(GC, None, "The same network coloured by NCT's route colours (dominant route on each link)",
                out / "fig2_network_route_colours.png", edge_colours=ecol)

    fig, axs = plt.subplots(1, 3, figsize=FIGSIZE)
    kL = np.array([d for _, d in L.degree()])
    ks = np.arange(1, kL.max() + 1)
    axs[0].bar(ks, [np.mean(kL == k) for k in ks], color="#4c72b0", label="NCT L-space")
    lam = kL.mean()
    from scipy.stats import poisson
    axs[0].plot(ks, poisson.pmf(ks, lam), "o-", color="#dd8452", label=f"Poisson, mean {lam:.2f} (Erdős–Rényi)")
    axs[0].set_xlabel("degree k (neighbouring stops)"); axs[0].set_ylabel("P(k)"); axs[0].set_title("L-space degree distribution"); axs[0].legend(fontsize=9)
    kP = np.sort(np.array([d for _, d in P.degree()]))
    ccdf = 1 - np.arange(len(kP)) / len(kP)
    axs[1].semilogy(kP, ccdf, ".", ms=3, color="#55a868"); axs[1].set_title("P-space: P(K ≥ k), log-linear")
    axs[1].set_xlabel("degree k (stops reachable without changing)"); axs[1].set_ylabel("P(K ≥ k)")
    axs[2].loglog(kP, ccdf, ".", ms=3, color="#55a868"); axs[2].set_title("P-space: P(K ≥ k), log-log")
    axs[2].set_xlabel("degree k")
    axs[2].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())      # avoid overlapping minor tick labels
    for ax in axs:
        ax.grid(alpha=0.3)
    fig.suptitle("Degree distributions: a straight line on log-linear axes suggests exponential decay; on log-log axes, a power law", fontsize=11)
    fig.tight_layout(); fig.savefig(out / "fig3_degree_distributions.png", dpi=DPI); plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 7.5))
    labels = ["degree", "strength\n(buses/day)", "betweenness\n(hops)", "betweenness\n(time)", "closeness\n(time)", "eigenvector", "subgraph\n(e^A)"]
    im = ax.imshow(spear.values, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels, fontsize=9); ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels, fontsize=9)
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, f"{spear.values[i, j]:.2f}", ha="center", va="center", fontsize=9, color="white" if abs(spear.values[i, j]) > 0.6 else "black")
    fig.colorbar(im, ax=ax, shrink=0.8, label="Spearman rank correlation")
    ax.set_title("Do the centrality measures agree? (L-space giant component)", loc="left")
    fig.tight_layout(); fig.savefig(out / "fig4_centrality_agreement.png", dpi=DPI); plt.close(fig)

    fig, axs = plt.subplots(1, 2, figsize=FIGSIZE)
    style = {"Random failure (mean)": ("#4c72b0", "-"), "Degree attack": ("#dd8452", "-"), "Betweenness attack": ("#c44e52", "-"),
             "Betweenness attack (recalculated)": ("#8172b3", "--")}
    axs[0].fill_between(fr, np.percentile(runs_S, 5, 0), np.percentile(runs_S, 95, 0), color="#4c72b0", alpha=0.18, label="Random failure (5–95%)")
    for name, (S, E) in curves.items():
        col, ls = style[name]
        axs[0].plot(fr, S, ls, color=col, lw=2, label=name)
        axs[1].plot(fr, E, ls, color=col, lw=2, label=name)
    axs[0].plot(fr, null_S.mean(0), ":", color="#4c72b0", lw=2, label="Random failure, degree-preserving null")
    axs[0].plot(fine, theory_S, color="black", lw=1.5, label="Configuration-model theory")
    if 0 < f_c < 0.9:
        axs[0].axvline(f_c, color="black", lw=0.8, ls=":")
        axs[0].text(f_c + 0.005, 0.92, f"theory $f_c$ = {f_c:.2f}", fontsize=9)
    axs[0].set_xlim(0, 0.6); axs[1].set_xlim(0, 0.6)
    axs[0].set_xlabel("fraction of stops removed f"); axs[0].set_ylabel("giant component S (fraction of stops)")
    axs[1].set_xlabel("fraction of stops removed f"); axs[1].set_ylabel("global efficiency E / E₀")
    axs[0].set_title("Connectivity under failures and attacks", loc="left"); axs[1].set_title("Efficiency under failures and attacks", loc="left")
    axs[0].legend(fontsize=8.5); axs[1].legend(fontsize=8.5)
    for ax in axs:
        ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out / "fig5_robustness.png", dpi=DPI); plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6.5))
    ax.scatter(cen["km_from_centre"], cen["betweenness_time"] + 1e-5, s=8, alpha=0.6, color="#c44e52")
    ax.set_yscale("log"); ax.set_xlabel("distance from Old Market Square (km)"); ax.set_ylabel("betweenness (travel-time weighted)")
    ax.set_title(f"How central are stops near the city centre? (Spearman ρ = {R['spearman_betweenness_vs_km_from_centre']:.2f})", loc="left")
    ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out / "fig6_betweenness_vs_distance.png", dpi=DPI); plt.close(fig)
    tick("figures done")

    # ---------------------------------------------------------------- written summary
    fmt = lambda x: f"{x:,.3f}" if isinstance(x, float) and abs(x) < 1000 else (f"{x:,.0f}" if isinstance(x, (int, float)) else str(x))
    cols = ["nodes", "edges", "mean_degree", "max_degree", "components", "giant_fraction", "diameter", "avg_path_length",
            "avg_clustering", "transitivity", "assortativity", "global_efficiency"]
    show = ["L-space (stops merged)", "Erdős–Rényi null (same N, M)", "Degree-preserving null", "L-space (no merging)",
            "L-space (also merge any stops within 100 m)", "P-space", "C-space (routes)"]
    lines = [f"# First look: NCT bus network as a complex network\n",
             f"Timetable: NCT open GTFS (downloaded 23 Nov 2026), service day **{d0:%A %d %B %Y}** ({len(trips):,} trips on {R['routes_on_date']} routes). "
             f"Operators in the feed: {', '.join(R['agencies'])}. Stop points with the same name within {a.merge_radius:.0f} m are merged into one node.\n",
             "Trips per day this week: " + ", ".join(f"{k}: {v:,}" for k, v in week.items()) + "\n",
             "## Network statistics\n", "| | " + " | ".join(c.replace("_", " ") for c in cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for s in show:
        lines.append(f"| {s} | " + " | ".join(fmt(float(stats[s][c])) if c not in ("nodes", "edges", "max_degree", "components", "diameter") else f"{stats[s][c]:,.0f}" for c in cols) + " |")
    Ps = stats["P-space"]
    fixed = g["fixed_stops"]
    lines += [f"\nNull-model rows are means over {a.null_samples} random graphs. "
              f"{len(fixed)} stop(s) had placeholder coordinates (0, 0) in the feed: {', '.join(fixed['stop_name'])}. "
              "They were given the position of the same-named stop opposite.\n",
              "**Small world?** In L-space (stop to stop), clustering is "
              f"{Ls['avg_clustering'] / Er['avg_clustering']:.0f}× the random value but paths are {Ls['avg_path_length'] / Er['avg_path_length']:.1f}× *longer* "
              f"(σ = {sigma:.1f} only looks large because random clustering is tiny). So the stop-level network is a spatial, branching network, **not** a small world. "
              f"In P-space (who can reach whom without changing bus), the average journey needs **{Ps['avg_path_length'] - 1:.2f} changes**, "
              f"at most {Ps['diameter'] - 1:.0f}, with clustering {Ps['avg_clustering']:.2f}. That is the small-world view of the same system.\n",
              "## Most central stops (L-space, travel-time betweenness)\n", "| Rank | Stop | Betweenness | Buses/day | Degree | km from centre |", "|---|---|---|---|---|---|"]
    for i, (n, r) in enumerate(cen.sort_values("betweenness_time", ascending=False).head(10).iterrows(), 1):
        lines.append(f"| {i} | {r['name']} | {r['betweenness_time']:.3f} | {r['strength_buses_per_day'] / 2:,.0f} | {r['degree']} | {r['km_from_centre']:.1f} |")
    lines += ["\n## Busiest stops (buses per day through the stop)\n", "| Rank | Stop | Buses/day | Betweenness |", "|---|---|---|---|"]
    for i, (n, r) in enumerate(cen.sort_values("strength_buses_per_day", ascending=False).head(10).iterrows(), 1):
        lines.append(f"| {i} | {r['name']} | {r['strength_buses_per_day'] / 2:,.0f} | {r['betweenness_time']:.3f} |")
    lines += ["\n**Sensitivity check:** top-10 betweenness stops under other stop-merging rules.\n",
              "- Also merge any stops within 100 m: " + "; ".join(R["top10_betweenness_merge_any_100m"]),
              "- No merging (every stop point separate): " + "; ".join(R["top10_betweenness_no_merging"])]
    lines += [f"\nBetweenness is very unequal: Gini coefficient **{R['betweenness_gini']:.2f}**. Spearman correlation between betweenness and distance from Old Market Square: **{R['spearman_betweenness_vs_km_from_centre']:.2f}**.\n",
              "## Robustness (L-space giant component)\n",
              f"Degree moments: ⟨k⟩ = {R['degree_moments']['mean_k']:.2f}, ⟨k²⟩ = {R['degree_moments']['mean_k2']:.2f}, κ = ⟨k²⟩/⟨k⟩ = {R['degree_moments']['kappa']:.2f}. "
              f"Configuration-model theory predicts random failures destroy the giant component at **f_c = 1 − 1/(κ − 1) = {f_c:.2f}**.\n",
              "| Strategy | Fraction of stops removed before the giant component falls below 50% |", "|---|---|"]
    for k, v in R["f50"].items():
        lines.append(f"| {k} | {v:.3f} |" if np.isfinite(v) else f"| {k} | not reached by f = 0.6 |")
    lines += ["\n## Figures\n", "- `fig1_network_betweenness.png`: network map coloured by betweenness",
              "- `fig2_network_route_colours.png`: same network in NCT route colours", "- `fig3_degree_distributions.png`",
              "- `fig4_centrality_agreement.png`", "- `fig5_robustness.png`", "- `fig6_betweenness_vs_distance.png`",
              "\nData files: `network_statistics.csv`, `stop_centralities.csv`, `centrality_spearman.csv`, `robustness_curves.csv`, `results.json`."]
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    (out / "results.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8")
    tick(f"done -> {out}")


if __name__ == "__main__":
    main()
