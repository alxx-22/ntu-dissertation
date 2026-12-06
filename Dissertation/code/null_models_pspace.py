"""
null_models_pspace.py - the random-graph comparison redone in P-space, for the supervisor's note
"possibility of loops, on one space two space" (two readings: see `Supervisor meeting notes - presentation.md`).

L-space (used by every other script): stops are joined when they are consecutive on a trip. 1,964 stops, 2,474 links.
P-space: stops are joined when at least one route serves both, so a link means "no change of bus needed" and a
shortest path of k links means k - 1 changes. 1,964 stops, 101,762 links: each of the 95 routes is a clique.

The real P-space is compared with 10 graphs of each kind:
  * ER G(n, m): the same n and m, every such graph equally likely;
  * configuration model by edge swaps (the Markov-chain method): igraph's rewire, 10m swap attempts, simple graphs only;
  * route shuffle (an extra, not asked for): shuffle which stops each route serves, keeping every route's number of
    stops and every stop's number of routes (swaps in the stop-route table), then rebuild P-space. This keeps the 95
    cliques and their sizes, so it asks what the real choice of stops (geography) adds.
Every graph gets the same tests: connectedness, mean shortest path and diameter, efficiency, clustering,
transitivity, assortativity, betweenness concentration, Louvain and Leiden modularity, the largest adjacency
eigenvalue and algebraic connectivity.

It also runs stub matching ("cut every link in half and rejoin the halves at random") in P-space, where it fails:
with nu = sum k(k-1)/sum k about 111, each sample has about 56 self-loops and thousands of double links. The L-space
numbers for the same check come from outputs/null_models/results.json, so run null_models.py first.

Run from the Dissertation folder (about 1 minute):
  .venv/bin/python -I code/null_models_pspace.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs
      --lspace outputs/null_models --partitions outputs/communities/stop_partitions.csv --out outputs/null_models_pspace
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import igraph as ig
import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import sparse
from scipy.sparse.linalg import eigsh

import network_build as nb
import nottnet as nn

FAMILIES = {"er": "Erdős–Rényi G(n, m)", "swap": "Configuration: edge swaps (Markov chain)",
            "routes": "Route shuffle: same route lengths and stop route counts"}
COLOURS = {"real": "#111111", "er": "#d95f02", "swap": "#1b9e77", "routes": "#7570b3"}
_fonts = {f.name for f in matplotlib.font_manager.fontManager.ttflist}
plt.rcParams.update({"font.family": [f for f in ("Arial", "Liberation Sans", "DejaVu Sans") if f in _fonts],
                     "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def gini(x):
    x = np.sort(np.asarray(x, float))
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum())) if x.sum() > 0 else 0.0


def battery(h: ig.Graph, seed: int) -> tuple[dict, np.ndarray]:
    """The tests on one undirected simple graph (unweighted). Returns the results and the best Louvain membership."""
    random.seed(seed)                                            # igraph draws from Python's random module
    n, m = h.vcount(), h.ecount()
    deg = np.array(h.degree())
    R = {"nodes": n, "links": m, "mean_degree": 2 * m / n, "max_degree": int(deg.max()), "density": m / (n * (n - 1) / 2)}
    comps = h.connected_components()
    gi = np.array(max(comps, key=len))
    R["components"] = len(comps)
    R["giant_fraction"] = len(gi) / n
    Dh = np.array(h.distances(), float)
    sh = Dh[np.ix_(gi, gi)][np.triu_indices(len(gi), 1)]
    R.update(mean_path=sh.mean(), diameter=sh.max(), share_pairs_direct=(sh == 1).mean(),
             share_pairs_within_one_change=(sh <= 2).mean(), share_pairs_within_two_changes=(sh <= 3).mean())
    with np.errstate(divide="ignore"):
        inv = 1 / Dh
    inv[~np.isfinite(inv)] = 0
    np.fill_diagonal(inv, 0)
    R["global_efficiency"] = inv.sum() / (n * (n - 1))
    R["avg_clustering"] = h.transitivity_avglocal_undirected(mode="zero")
    R["transitivity"] = h.transitivity_undirected()
    R["assortativity"] = h.assortativity_degree(directed=False)
    b = np.array(h.betweenness(directed=False)) / ((n - 1) * (n - 2) / 2)
    R.update(betweenness_gini=gini(b), betweenness_max=b.max())
    lou = max((h.community_multilevel() for _ in range(5)), key=lambda p: p.modularity)
    lei = max((h.community_leiden(objective_function="modularity", n_iterations=-1) for _ in range(5)),
              key=lambda p: p.modularity)
    R.update(Q_louvain=lou.modularity, communities_louvain=len(lou), Q_leiden=lei.modularity, communities_leiden=len(lei),
             nmi_louvain_vs_leiden=ig.compare_communities(lou, lei, method="nmi"))
    A = sparse.csr_matrix(h.get_adjacency_sparse(), dtype=float)
    val, vec = eigsh(A, k=1, which="LA")
    x = vec[:, 0] / np.linalg.norm(vec[:, 0])
    Ag = A[gi][:, gi]
    L = np.diag(np.asarray(Ag.sum(1)).ravel()) - Ag.toarray()
    R.update(lambda1_adjacency=float(val[0]), lambda1_over_mean_degree=float(val[0]) / (2 * m / n),
             eigenvector_ipr=float((x ** 4).sum()), algebraic_connectivity=float(np.linalg.eigvalsh(L)[1]))
    return R, np.array(lou.membership)


# ------------------------------------------------------------------------------ P-space and its random graphs
def project(route_sets: list[set[int]], n: int) -> ig.Graph:
    """P-space from routes given as sets of vertex indices: every pair of stops on a common route is linked."""
    edges = set()
    for s in route_sets:
        edges.update(itertools.combinations(sorted(s), 2))
    return ig.Graph(n=n, edges=sorted(edges))


def route_shuffle(route_sets: list[set[int]], seed: int, swaps_per_membership=20) -> tuple[list[set[int]], float]:
    """Swaps in the stop-route table: (s1 on r1, s2 on r2) -> (s1 on r2, s2 on r1), rejected if either stop is already
    on the other route. Keeps every route's number of stops and every stop's number of routes. Like the edge-swap
    chain, it is symmetric, so in the long run every table with these totals is equally likely."""
    rng = np.random.default_rng(seed)
    sets = [set(s) for s in route_sets]
    mem = [(s, r) for r, S in enumerate(sets) for s in S]
    orig = set(mem)
    T = swaps_per_membership * len(mem)
    picks = rng.integers(0, len(mem), size=(T, 2))
    for i, j in picks:
        (s1, r1), (s2, r2) = mem[i], mem[j]
        if r1 == r2 or s1 in sets[r2] or s2 in sets[r1]:
            continue
        sets[r1].remove(s1)
        sets[r2].remove(s2)
        sets[r1].add(s2)
        sets[r2].add(s1)
        mem[i], mem[j] = (s2, r1), (s1, r2)
    return sets, sum(x in orig for x in mem) / len(mem)


def stub_matching_pspace(deg, samples, seed) -> dict:
    """Plain stub matching with P-space degrees: loops on one stop (self-loops), loops through two stops (pairs of
    parallel links), and the share of links lost if they are simply deleted ("erased configuration model")."""
    random.seed(seed)
    S, M, lost, multi_pairs, top_loss, low_loss = [], [], [], [], [], []
    k0 = np.asarray(deg, float)
    top, low = k0 >= np.quantile(k0, 0.9), k0 <= np.median(k0)
    for _ in range(samples):
        g = ig.Graph.Degree_Sequence(list(deg), method="configuration")
        loops = np.array(g.is_loop())
        mult = np.array(g.count_multiple())
        S.append(int(loops.sum()))
        M.append(int(round(((mult[~loops] - 1) / 2).sum())))      # a pair joined c times contributes c(c-1)/2
        multi_pairs.append(int((mult[~loops] > 1).sum()))
        g2 = g.copy()
        g2.simplify()
        lost.append(1 - g2.ecount() / g.ecount())
        drop = 1 - np.array(g2.degree(), float) / k0                 # share of each stop's links lost
        top_loss.append(drop[top].mean())
        low_loss.append(drop[low].mean())
    k = np.asarray(deg, float)
    two_m = k.sum()
    nu = (k * (k - 1)).sum() / two_m
    c2 = k * (k - 1) / 2
    S, M = np.array(S), np.array(M)
    log10_p = (-nu / 2 - nu ** 2 / 4) / np.log(10)
    return {"nu": nu, "theory": {"mean_self_loops_limit_nu_over_2": nu / 2, "mean_self_loops_exact": c2.sum() / (two_m - 1),
                                 "mean_double_links_limit_nu2_over_4": nu ** 2 / 4,
                                 "mean_double_links_exact": (c2.sum() ** 2 - (c2 ** 2).sum()) / ((two_m - 1) * (two_m - 3)),
                                 "log10_P_simple_limit": log10_p},
            "simulation": {"samples": samples, "mean_self_loops": S.mean(), "sd_self_loops": S.std(ddof=1),
                           "mean_double_links": M.mean(), "sd_double_links": M.std(ddof=1),
                           "min_self_loops": int(S.min()), "min_double_links": int(M.min()),
                           "mean_share_of_links_lost_if_deleted": float(np.mean(lost)),
                           "mean_degree_loss_top_tenth_of_stops": float(np.mean(top_loss)),
                           "mean_degree_loss_lower_half_of_stops": float(np.mean(low_loss)),
                           "mean_links_in_parallel_bundles": float(np.mean(multi_pairs))}}


# ------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--lspace", required=True, help="output folder of null_models.py (L-space results)")
    ap.add_argument("--partitions", required=True, help="stop_partitions.csv from communities.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--samples", type=int, default=10)
    ap.add_argument("--stub-samples", type=int, default=500)
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    tick = lambda msg: print(f"[{time.time() - t0:6.1f}s] {msg}", flush=True)

    g = nn.load_gtfs(a.gtfs)
    trips = nn.active_trip_ids(g, a.date)
    s2n, nodes_df = nn.merge_stops(g["stops"], nn.MERGE_RADIUS_M)
    rsets = nn.route_node_sets(g, trips, s2n)
    P = nn.build_pspace(rsets, nodes_df)
    h, nodes = nb.to_ig(P, False)
    idx = {v: i for i, v in enumerate(nodes)}
    routes = [{idx[v] for v in s} for s in rsets.values()]
    n, m = h.vcount(), h.ecount()
    sizes = np.array([len(s) for s in routes])
    per_stop = np.bincount([s for S in routes for s in S], minlength=n)
    tick(f"P-space: {n} stops, {m} links from {len(routes)} routes")
    R = {"date": a.date, "samples_per_family": a.samples, "seed": a.seed,
         "routes": {"count": len(routes), "stops_per_route_mean": sizes.mean(), "stops_per_route_min": int(sizes.min()),
                    "stops_per_route_max": int(sizes.max()), "stop_route_memberships": int(sizes.sum()),
                    "routes_per_stop_mean": per_stop.mean(), "routes_per_stop_max": int(per_stop.max()),
                    "stops_on_one_route_only": int((per_stop == 1).sum())}}
    # sanity check: the projection used for the route shuffle gives back the real P-space
    assert sorted(map(tuple, map(sorted, project(routes, n).get_edgelist()))) == \
        sorted(map(tuple, map(sorted, h.get_edgelist())))

    deg = np.array(h.degree())
    R["stub_matching"] = stub_matching_pspace(deg, a.stub_samples, a.seed)
    tick(f"stub matching ({a.stub_samples} samples): nu = {R['stub_matching']['nu']:.1f}")

    rows = []
    Rr, mem_real = battery(h, a.seed)
    rows.append({"family": "real", "sample": 0, **Rr})
    chance = sum(deg[u] * deg[v] for u, v in h.get_edgelist()) / (2 * m * m)
    orig = {tuple(sorted(e)) for e in h.get_edgelist()}
    rng = np.random.default_rng(a.seed)
    kept = {"swap": [], "routes": []}
    for fam in FAMILIES:
        for s in range(a.samples):
            seed = int(rng.integers(1 << 31))
            random.seed(seed)
            if fam == "er":
                r = ig.Graph.Erdos_Renyi(n=n, m=m)
            elif fam == "swap":
                r = h.copy()
                r.rewire(n=10 * m, allowed_edge_types="simple")
                assert r.is_simple() and np.array_equal(np.array(r.degree()), deg)
                kept["swap"].append(sum(tuple(sorted(e)) in orig for e in r.get_edgelist()) / m)
            else:
                sh, k = route_shuffle(routes, seed)
                r = project(sh, n)
                kept["routes"].append(k)
            Rs, _ = battery(r, seed)
            rows.append({"family": fam, "sample": s + 1, **Rs})
        tick(f"battery on {a.samples} graphs: {FAMILIES[fam]}")
    R["swap_chain_check"] = {"share_of_original_links_kept_after_10m_attempts": float(np.mean(kept["swap"])),
                             "chance_level_sum_kukv_over_2m2": float(chance),
                             "route_shuffle_share_of_original_memberships_kept": float(np.mean(kept["routes"]))}
    df = pd.DataFrame(rows)
    df.to_csv(out / "battery_samples.csv", index=False)
    measures = [c for c in df.columns if c not in ("family", "sample")]
    summ = pd.DataFrame({"measure": measures, "real": df.loc[df.family == "real", measures].iloc[0].values})
    for fam in FAMILIES:
        sub = df.loc[df.family == fam, measures]
        summ[f"{fam}_mean"], summ[f"{fam}_sd"] = sub.mean().values, sub.std(ddof=1).values
    summ.to_csv(out / "battery_summary.csv", index=False)
    R["battery"] = {r.measure: {"real": r.real, **{f: {"mean": getattr(r, f"{f}_mean"), "sd": getattr(r, f"{f}_sd")}
                                                   for f in FAMILIES}} for r in summ.itertuples()}

    # P-space communities against the L-space ones and the official areas
    parts = pd.read_csv(a.partitions).set_index("node")
    pc = pd.DataFrame({"node": nodes, "pspace_louvain": mem_real}).set_index("node").join(parts)
    pc[["name", "lat", "lon", "pspace_louvain", "louvain", "district", "colour_corridor"]].to_csv(
        out / "pspace_communities.csv")
    cmp_ = lambda col: {"nmi": ig.compare_communities(list(pd.factorize(pc["pspace_louvain"])[0]),
                                                      list(pd.factorize(pc[col])[0]), method="nmi"),
                        "ari": ig.compare_communities(list(pd.factorize(pc["pspace_louvain"])[0]),
                                                      list(pd.factorize(pc[col])[0]), method="ari")}
    R["pspace_communities"] = {"count": int(pc["pspace_louvain"].nunique()),
                               "sizes": sorted(pc["pspace_louvain"].value_counts().tolist(), reverse=True),
                               "vs_lspace_louvain": cmp_("louvain"), "vs_district": cmp_("district"),
                               "vs_colour_corridor": cmp_("colour_corridor")}

    # the two spaces side by side, with L-space numbers from null_models.py
    Ls = json.loads((Path(a.lspace) / "results.json").read_text(encoding="utf-8"))
    Lb, Lst = Ls["battery"], Ls["stub_matching"]
    B = R["battery"]
    side = {"L": {"links": Lb["links"]["real"], "mean_degree": Lb["mean_degree"]["real"],
                  "nu": Lst["theory"]["nu"], "self_loops_theory": Lst["theory"]["mean_self_loops_exact"],
                  "self_loops_sim": Lst["simulation"]["mean_self_loops"],
                  "double_links_theory": Lst["theory"]["mean_double_links_exact"],
                  "double_links_sim": Lst["simulation"]["mean_double_links"],
                  "P_simple_theory": Lst["theory"]["P_simple_limit"], "P_simple_sim": Lst["simulation"]["P_simple"]},
            "P": {"links": m, "mean_degree": 2 * m / n, "nu": R["stub_matching"]["nu"],
                  "self_loops_theory": R["stub_matching"]["theory"]["mean_self_loops_exact"],
                  "self_loops_sim": R["stub_matching"]["simulation"]["mean_self_loops"],
                  "double_links_theory": R["stub_matching"]["theory"]["mean_double_links_exact"],
                  "double_links_sim": R["stub_matching"]["simulation"]["mean_double_links"],
                  "log10_P_simple_theory": R["stub_matching"]["theory"]["log10_P_simple_limit"]}}
    for sp, path_key, cl_key, src in (("L", "mean_path_stops", "avg_clustering", Lb), ("P", "mean_path", "avg_clustering", B)):
        for k_out, k_in in (("mean_path", path_key), ("clustering", cl_key), ("Q_louvain", "Q_louvain"),
                            ("communities_louvain", "communities_louvain")):
            side[sp][f"{k_out}_real"] = src[k_in]["real"]
            for fam in ("er", "swap"):
                side[sp][f"{k_out}_{fam}"] = src[k_in][fam]["mean"]
        for fam in ("er", "swap"):
            side[sp][f"path_ratio_{fam}"] = side[sp]["mean_path_real"] / side[sp][f"mean_path_{fam}"]
            side[sp][f"clustering_ratio_{fam}"] = side[sp]["clustering_real"] / side[sp][f"clustering_{fam}"]
    side["P"]["mean_path_routes"] = B["mean_path"]["routes"]["mean"]
    side["P"]["clustering_routes"] = B["avg_clustering"]["routes"]["mean"]
    side["P"]["path_ratio_routes"] = side["P"]["mean_path_real"] / side["P"]["mean_path_routes"]
    side["P"]["clustering_ratio_routes"] = side["P"]["clustering_real"] / side["P"]["clustering_routes"]
    R["two_spaces"] = side
    (out / "results.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
    figures(out, df, side)
    write_summary(out, summ, R)
    tick("done")


LABELS = [("links", "Links", 0), ("components", "Connected pieces", 0), ("mean_path", "Mean shortest path (links)", 3),
          ("diameter", "Diameter (links)", 0), ("share_pairs_direct", "Density (share of pairs of stops on a common route)", 3),
          ("share_pairs_within_one_change", "Pairs of stops reachable with at most one change", 3),
          ("share_pairs_within_two_changes", "… with at most two changes", 3),
          ("global_efficiency", "Global efficiency", 3), ("avg_clustering", "Mean clustering", 3),
          ("transitivity", "Transitivity", 3), ("assortativity", "Degree assortativity", 3),
          ("betweenness_gini", "Gini of stop betweenness", 2), ("Q_louvain", "Modularity Q, Louvain", 3),
          ("communities_louvain", "Communities, Louvain", 1), ("Q_leiden", "Modularity Q, Leiden", 3),
          ("communities_leiden", "Communities, Leiden", 1), ("nmi_louvain_vs_leiden", "Agreement of Louvain and Leiden (NMI)", 2),
          ("lambda1_adjacency", "Largest adjacency eigenvalue", 1), ("algebraic_connectivity", "Algebraic connectivity", 3)]


def write_summary(out, summ, R):
    s = summ.set_index("measure")
    fmt = lambda v, d: f"{v:,.{d}f}"
    T, sm, ro, pc = R["two_spaces"], R["stub_matching"], R["routes"], R["pspace_communities"]
    L, P = T["L"], T["P"]
    lines = ["# P-space against random graphs, and the two spaces side by side", "",
             "Written by `code/null_models_pspace.py`. P-space joins two stops when at least one route serves both, "
             f"so each of the {ro['count']} routes is a clique (from {ro['stops_per_route_min']} to "
             f"{ro['stops_per_route_max']} stops, mean {ro['stops_per_route_mean']:.1f}). A shortest path of k links "
             "means k − 1 changes of bus. Each random family: mean ± standard deviation over 10 graphs.", "",
             "## L-space and P-space side by side", "",
             "| | L-space (consecutive stops) | P-space (stops sharing a route) |", "| --- | --- | --- |",
             f"| Links | {L['links']:,.0f} | {P['links']:,.0f} |",
             f"| Mean degree | {L['mean_degree']:.2f} | {P['mean_degree']:.1f} |",
             f"| ν = Σk(k−1)/Σk | {L['nu']:.2f} | {P['nu']:.1f} |",
             f"| Stub matching: self-loops (loop on one stop), theory / simulation | {L['self_loops_theory']:.2f} / "
             f"{L['self_loops_sim']:.2f} | {P['self_loops_theory']:.1f} / {P['self_loops_sim']:.1f} |",
             f"| Stub matching: double links (loop through two stops), theory / simulation | {L['double_links_theory']:.2f} / "
             f"{L['double_links_sim']:.2f} | {P['double_links_theory']:,.0f} / {P['double_links_sim']:,.0f} |",
             f"| P(stub matching gives a simple graph) | {L['P_simple_theory']:.3f} (simulation {L['P_simple_sim']:.3f}) | "
             f"about 10^{P['log10_P_simple_theory']:,.0f} |",
             f"| Mean shortest path: real / ER / configuration | {L['mean_path_real']:.2f} / {L['mean_path_er']:.2f} / "
             f"{L['mean_path_swap']:.2f} stops | {P['mean_path_real']:.3f} / {P['mean_path_er']:.3f} / {P['mean_path_swap']:.3f} links |",
             f"| Mean clustering: real / ER / configuration | {L['clustering_real']:.3f} / {L['clustering_er']:.4f} / "
             f"{L['clustering_swap']:.4f} | {P['clustering_real']:.3f} / {P['clustering_er']:.3f} / {P['clustering_swap']:.3f} |",
             f"| Path ratio real ÷ ER (≈ 1 for a small world) | {L['path_ratio_er']:.2f} | {P['path_ratio_er']:.2f} |",
             f"| Clustering ratio real ÷ ER (≫ 1 for a small world) | {L['clustering_ratio_er']:.0f} | {P['clustering_ratio_er']:.0f} |",
             f"| Modularity Q, Louvain: real / ER / configuration | {L['Q_louvain_real']:.3f} / {L['Q_louvain_er']:.3f} / "
             f"{L['Q_louvain_swap']:.3f} | {P['Q_louvain_real']:.3f} / {P['Q_louvain_er']:.3f} / {P['Q_louvain_swap']:.3f} |",
             f"| Communities, Louvain (real) | {L['communities_louvain_real']:.0f} (34 in `communities.py`, best of 20 runs) | "
             f"{P['communities_louvain_real']:.0f} |", "",
             "## Stub matching in P-space", "",
             f"{sm['simulation']['samples']} samples. Every sample has at least {sm['simulation']['min_self_loops']} self-loops "
             f"and {sm['simulation']['min_double_links']:,} double links, so keeping only simple results is hopeless: "
             f"P(simple) ≈ e^(−ν/2−ν²/4) ≈ 10^{sm['theory']['log10_P_simple_limit']:,.0f}. Deleting the loops and the extra "
             f"copies instead loses {100 * sm['simulation']['mean_share_of_links_lost_if_deleted']:.1f}% of the links, and not "
             f"evenly: the tenth of stops with the highest degree lose {100 * sm['simulation']['mean_degree_loss_top_tenth_of_stops']:.1f}% "
             f"of their links, the lower half {100 * sm['simulation']['mean_degree_loss_lower_half_of_stops']:.1f}%. So the "
             "degrees are no longer kept, and the edge-swap chain is the only one of the two configuration methods that "
             "works here.", "",
             f"Exact finite-m means: self-loops Σ C(k,2)/(2m−1) = {sm['theory']['mean_self_loops_exact']:.1f} (simulation "
             f"{sm['simulation']['mean_self_loops']:.1f} ± {sm['simulation']['sd_self_loops']:.1f}); pairs of parallel links "
             f"((Σ C(k,2))² − Σ C(k,2)²)/((2m−1)(2m−3)) = {sm['theory']['mean_double_links_exact']:,.0f} (simulation "
             f"{sm['simulation']['mean_double_links']:,.0f} ± {sm['simulation']['sd_double_links']:.0f}). The Poisson limits "
             f"ν/2 = {sm['theory']['mean_self_loops_limit_nu_over_2']:.1f} and ν²/4 = "
             f"{sm['theory']['mean_double_links_limit_nu2_over_4']:,.0f} are still close; what changes is the size of the numbers.", "",
             "## The battery of tests in P-space", "",
             "| Measure | Real | ER G(n, m) | Configuration, edge swaps | Route shuffle |", "| --- | --- | --- | --- | --- |"]
    for key, label, d in LABELS:
        r = s.loc[key]
        lines.append(f"| {label} | {fmt(r.real, d)} | " + " | ".join(
            f"{fmt(r[f + '_mean'], d)} ± {fmt(r[f + '_sd'], d)}" for f in FAMILIES) + " |")
    ck = R["swap_chain_check"]
    lines += ["", f"Swap-chain check: after 10m swap attempts {100 * ck['share_of_original_links_kept_after_10m_attempts']:.1f}% "
              f"of the real links are still present, the same as the chance level Σ k_u k_v / (2m²) = "
              f"{100 * ck['chance_level_sum_kukv_over_2m2']:.1f}% (links that a random graph with these degrees would "
              "contain anyway), so the chain has forgotten the real network. Route shuffle: "
              f"{100 * ck['route_shuffle_share_of_original_memberships_kept']:.1f}% of the stop-route pairs are unchanged.", "",
              "## P-space communities", "",
              f"Louvain finds {pc['count']} communities (sizes {', '.join(map(str, pc['sizes']))}). Agreement with the 34 "
              f"L-space communities: NMI {pc['vs_lspace_louvain']['nmi']:.2f}, ARI {pc['vs_lspace_louvain']['ari']:.2f}; "
              f"with the districts: NMI {pc['vs_district']['nmi']:.2f}; with NCT's colour corridors: NMI "
              f"{pc['vs_colour_corridor']['nmi']:.2f}. Saved per stop in `pspace_communities.csv`."]
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def figures(out, df, side):
    short = {"er": "ER\nG(n, m)", "swap": "Config.\nswaps", "routes": "Route\nshuffle"}
    panels = [("mean_path", "Mean shortest path (links)"), ("diameter", "Diameter (links)"),
              ("avg_clustering", "Mean clustering"), ("transitivity", "Transitivity"),
              ("Q_louvain", "Modularity Q (Louvain)"), ("communities_louvain", "Communities (Louvain)"),
              ("assortativity", "Degree assortativity"), ("algebraic_connectivity", "Algebraic connectivity λ₂")]
    fig, axes = plt.subplots(2, 4, figsize=(13, 6.2))
    for ax, (col, title) in zip(axes.ravel(), panels):
        for i, fam in enumerate(FAMILIES):
            v = df.loc[df.family == fam, col].values
            ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v, s=14, color=COLOURS[fam], alpha=0.8)
        ax.axhline(df.loc[df.family == "real", col].iloc[0], color=COLOURS["real"], lw=2)
        ax.set_xticks(range(3), [short[f] for f in FAMILIES], fontsize=8.5)
        ax.set_title(title, fontsize=10)
    fig.suptitle("P-space: real network (black line) against 10 random graphs of each kind (dots)", fontsize=12)
    fig.tight_layout()
    fig.savefig(out / "fig_battery_pspace.png", dpi=200)
    plt.close(fig)

    # the small-world test: is the path about as short as random while clustering is far higher?
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    pts = [("L", "er", "L-space vs ER"), ("L", "swap", "L-space vs configuration"),
           ("P", "er", "P-space vs ER"), ("P", "swap", "P-space vs configuration"), ("P", "routes", "P-space vs route shuffle")]
    offsets = {("L", "swap"): (0, -18, "center"), ("L", "er"): (0, 10, "center")}
    for sp, fam, lab in pts:
        x, y = side[sp][f"path_ratio_{fam}"], side[sp][f"clustering_ratio_{fam}"]
        ax.scatter(x, y, s=70, color=COLOURS[fam], marker="o" if sp == "L" else "s", zorder=3)
        dx, dy, ha = offsets.get((sp, fam), (10, -3, "left"))
        ax.annotate(lab, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=9, ha=ha)
    ax.axvspan(0.8, 1.6, color="#e8f1fb", zorder=0)
    ax.text(0.86, 260, "small world:\npaths about as short\nas random, clustering\nmuch higher", fontsize=8.5,
            color="#1c5cab", va="top")
    ax.axhline(1, color="#bbbbbb", lw=0.8)
    ax.set_yscale("log")
    ax.set_xlim(0.8, 5.6)
    ax.set_ylim(0.8, 300)
    ax.set_xlabel("mean shortest path ÷ that of the random graph")
    ax.set_ylabel("mean clustering ÷ that of the random graph")
    ax.set_title("L-space is long and clustered; P-space is a small world", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "fig_small_world.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
