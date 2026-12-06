"""
null_models.py - the real bus network against random graphs (latest supervisor meeting, December 2026).

Compares the real L-space bus network (1,964 stops, 2,474 links; built by network_metrics.py) with
  * 10 Erdos-Renyi graphs G(n, m): the same number of stops n and links m, every such graph equally likely;
  * 10 configuration-model graphs from the Markov-chain method: start from the real network and swap the ends of
    two links, 10m times (a-b, c-d -> a-d, c-b, rejecting any swap that makes a self-loop or a double link);
  * 10 configuration-model graphs from stub matching ("cut every link and rejoin the ends at random"), keeping only
    results with no self-loops or double links. These are exactly uniform, so they check the Markov chain.
Every graph gets the same battery of tests: components; shortest paths and diameter in stops and in minutes;
efficiency; clustering; assortativity; betweenness concentration; modularity by Louvain and by Leiden; the largest
adjacency eigenvalue and its localisation; algebraic connectivity; and robustness (the share of stops removed
before the largest connected piece falls to half the stops).

Bus links are weighted by smoothed scheduled times (network_build.py). Random graphs have no timetable, so they get
the real link times in a random order.

It also checks two pieces of theory by simulation:
  * stub matching: the numbers of self-loops and double links are close to Poisson with means nu/2 and nu^2/4, where
    nu = sum k(k-1) / sum k, so P(no loops at all) is about exp(-nu/2 - nu^2/4);
  * edge swaps: the share of original links still present after t swaps per link decays like exp(-2t).

Run from the Dissertation folder (about 5 minutes):
  .venv/bin/python -I code/null_models.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --metrics outputs/network_metrics
      --out outputs/null_models
"""
from __future__ import annotations

import argparse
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
import networkx as nx
import numpy as np
import pandas as pd
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.stats import poisson

import network_build as nb
import nottnet as nn

FRACTIONS = np.round(np.arange(0, 0.6001, 0.01), 2)
FAMILIES = {"er": "Erdős–Rényi G(n, m)", "swap": "Configuration: edge swaps (Markov chain)",
            "exact": "Configuration: stub matching, simple only"}
_fonts = {f.name for f in matplotlib.font_manager.fontManager.ttflist}   # Arial on Windows, its Linux twin otherwise
plt.rcParams.update({"font.family": [f for f in ("Arial", "Liberation Sans", "DejaVu Sans") if f in _fonts],
                     "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def interp_crossing(f, S, level=0.5):
    """Removal fraction at which S first falls below `level` (linear interpolation)."""
    for i in range(1, len(S)):
        if S[i] < level <= S[i - 1]:
            return float(f[i - 1] + (S[i - 1] - level) * (f[i] - f[i - 1]) / (S[i - 1] - S[i]))
    return float("nan")


def gini(x):
    x = np.sort(np.asarray(x, float))
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum())) if x.sum() > 0 else 0.0


# ------------------------------------------------------------------------------ the battery of tests
def battery(h: ig.Graph, seed: int, runs: int) -> tuple[dict, dict]:
    """Every test on one undirected simple graph with link times in minutes-to-be (edge attribute t_s, seconds)."""
    rng = np.random.default_rng(seed)
    random.seed(seed)                                            # igraph draws from Python's random module
    n, m = h.vcount(), h.ecount()
    deg = np.array(h.degree())
    R = {"nodes": n, "links": m, "mean_degree": 2 * m / n, "max_degree": int(deg.max())}
    comps = h.connected_components()
    gi = np.array(max(comps, key=len))
    R["components"] = len(comps)
    R["giant_fraction"] = len(gi) / n

    # shortest paths in the largest connected piece, in stops and in minutes
    Dh = np.array(h.distances(), float)
    Dt = np.array(h.distances(weights="t_s"), float) / 60
    iu = np.triu_indices(len(gi), 1)
    sh, st = Dh[np.ix_(gi, gi)][iu], Dt[np.ix_(gi, gi)][iu]
    R.update(mean_path_stops=sh.mean(), diameter_stops=sh.max(), mean_path_minutes=st.mean(), diameter_minutes=st.max())
    with np.errstate(divide="ignore"):
        inv = 1 / Dh
    inv[~np.isfinite(inv)] = 0
    np.fill_diagonal(inv, 0)
    R["global_efficiency"] = inv.sum() / (n * (n - 1))

    # clustering and mixing
    R["avg_clustering"] = h.transitivity_avglocal_undirected(mode="zero")
    R["transitivity"] = h.transitivity_undirected()
    R["assortativity"] = h.assortativity_degree(directed=False)

    # betweenness: how concentrated are the shortest paths?
    b = np.array(h.betweenness(directed=False)) / ((n - 1) * (n - 2) / 2)
    eb_h = np.array(h.edge_betweenness(directed=False)) / (n * (n - 1) / 2)
    eb_t = np.array(h.edge_betweenness(directed=False, weights="t_s")) / (n * (n - 1) / 2)
    R.update(betweenness_gini=gini(b), betweenness_max=b.max(), top_link_share_of_paths_stops=eb_h.max(),
             top_link_share_of_paths_minutes=eb_t.max(), edge_betweenness_gini_minutes=gini(eb_t))

    # communities, unweighted: best of five runs of each method
    lou = max((h.community_multilevel() for _ in range(5)), key=lambda p: p.modularity)
    lei = max((h.community_leiden(objective_function="modularity", n_iterations=-1) for _ in range(5)),
              key=lambda p: p.modularity)
    R.update(Q_louvain=lou.modularity, communities_louvain=len(lou), Q_leiden=lei.modularity, communities_leiden=len(lei),
             nmi_louvain_vs_leiden=ig.compare_communities(lou, lei, method="nmi"))

    # spectra: largest adjacency eigenvalue (and how localised its eigenvector is), algebraic connectivity
    A = sparse.csr_matrix(h.get_adjacency_sparse(), dtype=float)
    val, vec = eigsh(A, k=1, which="LA")
    x = vec[:, 0] / np.linalg.norm(vec[:, 0])
    Ag = A[gi][:, gi]
    L = np.diag(np.asarray(Ag.sum(1)).ravel()) - Ag.toarray()
    R.update(lambda1_adjacency=float(val[0]), eigenvector_ipr=float((x ** 4).sum()),
             algebraic_connectivity=float(np.linalg.eigvalsh(L)[1]))

    # robustness: remove stops at random, by degree, or by betweenness (highest first, random tie-break)
    S_rand = np.mean([nn.removal_curve(h, list(rng.permutation(n)), FRACTIONS, efficiency=False)[0]
                      for _ in range(runs)], axis=0)
    tie = rng.random(n)
    S_deg = nn.removal_curve(h, list(np.lexsort((tie, -deg))), FRACTIONS, efficiency=False)[0]
    S_btw = nn.removal_curve(h, list(np.lexsort((tie, -b))), FRACTIONS, efficiency=False)[0]
    fine = np.linspace(0, 0.95, 191)
    S_th, f_c = nn.percolation_theory(deg, fine)
    R.update(f50_random=interp_crossing(FRACTIONS, S_rand), f50_degree_attack=interp_crossing(FRACTIONS, S_deg),
             f50_betweenness_attack=interp_crossing(FRACTIONS, S_btw), f50_random_theory=interp_crossing(fine, S_th),
             f_c_theory=float(f_c))
    return R, {"random": S_rand, "degree": S_deg, "betweenness": S_btw}


# ------------------------------------------------------------------------------ random graphs
def er_graph(n, m, seed):
    return nx.gnm_random_graph(n, m, seed=seed)


def swap_graph(G, seed, swaps_per_link=10):
    H = nx.Graph()
    H.add_nodes_from(G)
    H.add_edges_from(G.edges())
    m = H.number_of_edges()
    nx.double_edge_swap(H, nswap=swaps_per_link * m, max_tries=100 * m, seed=seed)
    return H


def exact_config_graph(deg, seed):
    """Stub matching, repeated until the result is simple: an exactly uniform simple graph with these degrees."""
    random.seed(seed)
    for attempt in range(1, 100_000):
        g = ig.Graph.Degree_Sequence(list(deg), method="configuration")
        if g.is_simple():
            return g, attempt
    raise RuntimeError("no simple graph found")


def stub_matching_stats(deg, samples, seed):
    """Self-loops S and double links M (pairs of parallel links) in plain stub matching, against Poisson theory."""
    random.seed(seed)
    S, M = np.zeros(samples, int), np.zeros(samples, int)
    for i in range(samples):
        g = ig.Graph.Degree_Sequence(list(deg), method="configuration")
        loops = np.array(g.is_loop())
        mult = np.array(g.count_multiple())
        S[i] = loops.sum()
        M[i] = int(round(((mult[~loops] - 1) / 2).sum()))      # a pair joined c times contributes c(c-1)/2
    k = np.asarray(deg, float)
    two_m = k.sum()
    nu = (k * (k - 1)).sum() / two_m
    c2 = k * (k - 1) / 2
    theory = {"nu": nu, "mean_self_loops_limit_nu_over_2": nu / 2, "mean_double_links_limit_nu2_over_4": nu ** 2 / 4,
              "mean_self_loops_exact": c2.sum() / (two_m - 1),
              "mean_double_links_exact": (c2.sum() ** 2 - (c2 ** 2).sum()) / ((two_m - 1) * (two_m - 3)),
              "P_simple_limit": float(np.exp(-nu / 2 - nu ** 2 / 4))}
    sim = {"samples": samples, "mean_self_loops": S.mean(), "var_self_loops": S.var(), "mean_double_links": M.mean(),
           "var_double_links": M.var(), "P_simple": float(((S == 0) & (M == 0)).mean()),
           "P_no_self_loop": float((S == 0).mean()), "P_no_double_link": float((M == 0).mean())}
    kmax = int(max(S.max(), M.max(), 6))
    table = pd.DataFrame({"count": np.arange(kmax + 1),
                          "self_loops_share": np.bincount(S, minlength=kmax + 1) / samples,
                          "self_loops_poisson": poisson.pmf(np.arange(kmax + 1), nu / 2),
                          "double_links_share": np.bincount(M, minlength=kmax + 1) / samples,
                          "double_links_poisson": poisson.pmf(np.arange(kmax + 1), nu ** 2 / 4)})
    return theory, sim, table


def swap_convergence(G, seed):
    """Run one swap chain and record what is left of the original network after t swaps per link."""
    H = nx.Graph()
    H.add_nodes_from(G)
    H.add_edges_from(G.edges())
    orig = {frozenset(e) for e in G.edges()}
    m = H.number_of_edges()
    # chance level: a random graph with these degrees contains a given link u-v with probability about k_u k_v / 2m
    chance = sum(G.degree(u) * G.degree(v) for u, v in G.edges()) / (2 * m * m)
    rs = np.random.default_rng(seed)
    checkpoints = list(np.round(np.arange(0, 3.01, 0.1), 2)) + [4, 5, 6, 8, 10, 15, 20]
    done, rows = 0, []
    for t in checkpoints:
        target = int(round(t * m))
        if target > done:
            nx.double_edge_swap(H, nswap=target - done, max_tries=100 * (target - done), seed=int(rs.integers(1 << 31)))
            done = target
        h, _ = nb.to_ig(H, False)
        rows.append({"swaps_per_link": t, "share_of_original_links_kept": sum(frozenset(e) in orig for e in H.edges()) / m,
                     "theory_exp_minus_2t": float(np.exp(-2 * t)), "chance_level": chance,
                     "theory_with_chance_level": float(chance + (1 - chance) * np.exp(-2 * t)),
                     "mean_path_stops": h.connected_components().giant().average_path_length(),
                     "transitivity": h.transitivity_undirected(), "assortativity": h.assortativity_degree(directed=False)})
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------------ real-network extras (no nulls)
def mean_minutes(h: ig.Graph, weight: str, directed: bool) -> dict:
    if directed:
        part = h.connected_components(mode="strong")
        g = part.giant()
    else:
        g = h.connected_components().giant()
    d = np.array(g.distances(weights=weight, mode="out"), float) / 60
    off = ~np.eye(g.vcount(), dtype=bool)
    return {"stops": g.vcount(), "mean_minutes": float(d[off].mean()), "max_minutes": float(d[off].max())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--metrics", required=True, help="output folder of network_metrics.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--samples", type=int, default=10)
    ap.add_argument("--runs", type=int, default=30, help="random-failure runs per graph")
    ap.add_argument("--stub-samples", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    tick = lambda msg: print(f"[{time.time() - t0:6.1f}s] {msg}", flush=True)

    U, D, W = nb.load_saved_graphs(a.metrics)
    times, tinfo = nb.smoothed_link_times(a.gtfs, a.date, D)
    nb.add_smoothed_times(U, D, times)
    n, m = U.number_of_nodes(), U.number_of_edges()
    real_times = np.array([d["t_s"] for *_, d in U.edges(data=True)])
    tick(f"network: {n} stops, {m} links; smoothed times ready")
    R = {"date": a.date, "n": n, "m": m, "samples_per_family": a.samples, "random_failure_runs": a.runs, "seed": a.seed,
         "time_weights": tinfo}

    # real network only: mean journey times by bus, by bus in the direction of travel, and by bus plus walking
    hU, nodesU = nb.to_ig(U, False, ("t_s", "time_s"))
    hD, _ = nb.to_ig(D, True, ("t_s", "time_s"))
    hW, _ = nb.to_ig(nb.bus_walk_graph(D, W), True, ("t_s",))
    R["real_journey_minutes"] = {
        "undirected_bus_smoothed": mean_minutes(hU, "t_s", False),
        "undirected_bus_raw_timetable": mean_minutes(hU, "time_s", False),
        "directed_bus_smoothed": mean_minutes(hD, "t_s", True),
        "directed_bus_raw_timetable": mean_minutes(hD, "time_s", True),
        "directed_bus_plus_walking_smoothed": mean_minutes(hW, "t_s", True),
    }
    tick("journey times on the real network done")

    # stub-matching theory against simulation, and the swap chain's loss of memory
    deg = np.array(hU.degree())
    theory, sim, table = stub_matching_stats(deg, a.stub_samples, a.seed)
    R["stub_matching"] = {"theory": theory, "simulation": sim}
    table.to_csv(out / "stub_matching_counts.csv", index=False)
    tick(f"stub matching: {a.stub_samples} samples, P(simple) {sim['P_simple']:.3f} vs theory {theory['P_simple_limit']:.3f}")
    conv = swap_convergence(U, a.seed)
    conv.to_csv(out / "swap_convergence.csv", index=False)
    tick("swap-chain convergence done")

    # the battery: real network, then each family of random graphs
    rows, curves = [], {}
    Rr, Cr = battery(hU, a.seed, a.runs)
    rows.append({"family": "real", "sample": 0, **Rr})
    curves["real"] = Cr
    tick("battery on the real network done")
    rng = np.random.default_rng(a.seed)
    attempts = []
    for fam in FAMILIES:
        cs = []
        for s in range(a.samples):
            seed = int(rng.integers(1 << 31))
            if fam == "er":
                h, _ = nb.to_ig(er_graph(n, m, seed), False)
            elif fam == "swap":
                h, _ = nb.to_ig(swap_graph(U, seed), False)
            else:
                h, k = exact_config_graph(deg, seed)
                attempts.append(k)
            h.es["t_s"] = list(rng.permutation(real_times))      # real link times, placed at random
            Rs, Cs = battery(h, seed, a.runs)
            rows.append({"family": fam, "sample": s + 1, **Rs})
            cs.append(Cs)
        curves[fam] = {k: np.mean([c[k] for c in cs], axis=0) for k in cs[0]}
        tick(f"battery on 10 graphs: {FAMILIES[fam]}")
    R["stub_matching"]["simulation"]["attempts_per_simple_graph"] = attempts
    df = pd.DataFrame(rows)
    df.to_csv(out / "battery_samples.csv", index=False)

    measures = [c for c in df.columns if c not in ("family", "sample")]
    summ = pd.DataFrame({"measure": measures, "real": df.loc[df.family == "real", measures].iloc[0].values})
    for fam in FAMILIES:
        sub = df.loc[df.family == fam, measures]
        summ[f"{fam}_mean"], summ[f"{fam}_sd"] = sub.mean().values, sub.std(ddof=1).values
    summ["real_over_swap_mean"] = summ["real"] / summ["swap_mean"]
    summ.to_csv(out / "battery_summary.csv", index=False)
    R["battery"] = {r.measure: {"real": r.real, **{f: {"mean": getattr(r, f"{f}_mean"), "sd": getattr(r, f"{f}_sd")}
                                                   for f in FAMILIES}} for r in summ.itertuples()}
    pd.DataFrame({"fraction_removed": FRACTIONS, **{f"S {fam} {k}": v for fam, c in curves.items() for k, v in c.items()}}
                 ).to_csv(out / "robustness_curves.csv", index=False)
    (out / "results.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
    figures(out, df, summ, table, theory, sim, conv, curves, deg)
    write_summary(out, summ, R)
    tick("done")


LABELS = [("components", "Connected pieces", 1), ("giant_fraction", "Largest piece (share of stops)", 3),
          ("mean_path_stops", "Mean shortest path (stops)", 1), ("mean_path_minutes", "Mean shortest path (minutes)", 1),
          ("diameter_stops", "Diameter (stops)", 0), ("diameter_minutes", "Diameter (minutes)", 0),
          ("global_efficiency", "Global efficiency", 3), ("avg_clustering", "Mean clustering", 4),
          ("transitivity", "Transitivity", 4), ("assortativity", "Degree assortativity", 3),
          ("betweenness_gini", "Gini of stop betweenness", 2), ("top_link_share_of_paths_minutes",
                                                                 "Share of shortest paths (minutes) on the top link", 3),
          ("Q_louvain", "Modularity Q, Louvain", 3), ("communities_louvain", "Communities, Louvain", 0),
          ("Q_leiden", "Modularity Q, Leiden", 3), ("communities_leiden", "Communities, Leiden", 0),
          ("nmi_louvain_vs_leiden", "Agreement of Louvain and Leiden (NMI)", 2),
          ("lambda1_adjacency", "Largest adjacency eigenvalue", 2), ("eigenvector_ipr", "Its localisation (IPR)", 3),
          ("algebraic_connectivity", "Algebraic connectivity", 4),
          ("f50_random", "Share removed at random to halve the network", 3),
          ("f50_degree_attack", "… removing the highest degree first", 3),
          ("f50_betweenness_attack", "… removing the highest betweenness first", 3),
          ("f50_random_theory", "… at random, configuration-model theory", 3)]


def write_summary(out, summ, R):
    s = summ.set_index("measure")
    fmt = lambda v, d: f"{v:,.{d}f}"
    lines = ["# Real network against random graphs", "",
             f"Written by `code/null_models.py`. Real: Nottingham's bus network (L-space, {R['n']:,} stops, {R['m']:,} links). "
             "Each random family: mean ± standard deviation over 10 graphs. Times are smoothed scheduled minutes "
             "(see `code/network_build.py`); random graphs get the real link times in a random order.", "",
             "| Measure | Real | ER G(n, m) | Configuration, edge swaps | Configuration, stub matching (simple only) |",
             "| --- | --- | --- | --- | --- |"]
    for key, label, d in LABELS:
        r = s.loc[key]
        lines.append(f"| {label} | {fmt(r.real, d)} | " + " | ".join(
            f"{fmt(r[f + '_mean'], d)} ± {fmt(r[f + '_sd'], d)}" for f in FAMILIES) + " |")
    st, si = R["stub_matching"]["theory"], R["stub_matching"]["simulation"]
    j = R["real_journey_minutes"]
    lines += ["", "## Stub matching: theory against 20,000 simulations", "",
              f"With ν = Σk(k−1)/Σk = {st['nu']:.3f}:", "",
              "| | Theory | Simulation |", "| --- | --- | --- |",
              f"| Mean self-loops | ν/2 = {st['mean_self_loops_limit_nu_over_2']:.3f} (exact {st['mean_self_loops_exact']:.3f}) "
              f"| {si['mean_self_loops']:.3f} (variance {si['var_self_loops']:.3f}) |",
              f"| Mean double links | ν²/4 = {st['mean_double_links_limit_nu2_over_4']:.3f} (exact "
              f"{st['mean_double_links_exact']:.3f}) | {si['mean_double_links']:.3f} (variance {si['var_double_links']:.3f}) |",
              f"| P(simple graph) | e^(−ν/2−ν²/4) = {st['P_simple_limit']:.3f} | {si['P_simple']:.3f} |", "",
              "## Journey times on the real network (mean over all pairs of stops, no waiting time)", "",
              "| Graph | Stops | Mean minutes | Longest minutes |", "| --- | --- | --- | --- |"]
    names = {"undirected_bus_smoothed": "Bus, either direction (smoothed times)",
             "undirected_bus_raw_timetable": "Bus, either direction (raw whole-minute times)",
             "directed_bus_smoothed": "Bus, direction of travel (smoothed)",
             "directed_bus_raw_timetable": "Bus, direction of travel (raw)",
             "directed_bus_plus_walking_smoothed": "Bus in direction of travel, plus walks of up to 10 minutes"}
    for k, v in j.items():
        lines.append(f"| {names[k]} | {v['stops']:,} | {v['mean_minutes']:.1f} | {v['max_minutes']:.0f} |")
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ------------------------------------------------------------------------------ figures
def figures(out, df, summ, table, theory, sim, conv, curves, deg):
    colours = {"real": "#111111", "er": "#d95f02", "swap": "#1b9e77", "exact": "#7570b3"}
    short = {"er": "ER\nG(n, m)", "swap": "Config.\nswaps", "exact": "Config.\nstub match"}
    panels = [("mean_path_stops", "Mean shortest path (stops)"), ("mean_path_minutes", "Mean shortest path (minutes)"),
              ("diameter_stops", "Diameter (stops)"), ("avg_clustering", "Mean clustering"),
              ("Q_louvain", "Modularity Q (Louvain)"), ("top_link_share_of_paths_minutes", "Share of paths on top link"),
              ("f50_random", "Random failures to halve network"), ("algebraic_connectivity", "Algebraic connectivity λ₂")]
    fig, axes = plt.subplots(2, 4, figsize=(13, 6.2))
    for ax, (col, title) in zip(axes.ravel(), panels):
        for i, fam in enumerate(FAMILIES):
            v = df.loc[df.family == fam, col].values
            ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v, s=14, color=colours[fam], alpha=0.8)
        ax.axhline(df.loc[df.family == "real", col].iloc[0], color=colours["real"], lw=2)
        ax.set_xticks(range(3), [short[f] for f in FAMILIES], fontsize=8.5)
        ax.set_title(title, fontsize=10)
        if col == "algebraic_connectivity":
            ax.set_yscale("log")
    fig.suptitle("Real network (black line) against 10 random graphs of each kind (dots)", fontsize=12)
    fig.tight_layout()
    fig.savefig(out / "fig_battery.png", dpi=200)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    for ax, key, mean, label in ((axes[0], "self_loops", theory["nu"] / 2, "self-loops"),
                                 (axes[1], "double_links", theory["nu"] ** 2 / 4, "double links")):
        t = table[table["count"] <= 6]
        ax.bar(t["count"] - 0.2, t[f"{key}_share"], width=0.4, color="#1b9e77", label="stub matching, 20,000 samples")
        ax.bar(t["count"] + 0.2, t[f"{key}_poisson"], width=0.4, color="#bbbbbb", label=f"Poisson, mean {mean:.2f}")
        ax.set_xlabel(f"number of {label}")
        ax.set_ylabel("share of samples")
        ax.legend(frameon=False, fontsize=9)
    fig.suptitle(f"Stub matching: P(simple) = {sim['P_simple']:.3f} in simulation, "
                 f"e^(−ν/2−ν²/4) = {theory['P_simple_limit']:.3f} in theory (ν = {theory['nu']:.2f})", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "fig_stub_matching.png", dpi=200)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    c = conv[conv["swaps_per_link"] <= 6]
    axes[0].semilogy(c["swaps_per_link"], c["share_of_original_links_kept"].clip(lower=1e-4), "o-", ms=3, color="#1b9e77",
                     label="simulation")
    axes[0].semilogy(c["swaps_per_link"], c["theory_with_chance_level"], "--", color="#555555",
                     label=f"e^(−2t), levelling off at chance ({c['chance_level'].iloc[0]:.4f})")
    axes[0].set_xlabel("swaps per link, t")
    axes[0].set_ylabel("share of original links still present")
    axes[0].legend(frameon=False)
    axes[1].plot(conv["swaps_per_link"], conv["mean_path_stops"], "o-", ms=3, color="#1b9e77")
    axes[1].set_xscale("symlog", linthresh=1)
    axes[1].set_xlabel("swaps per link, t")
    axes[1].set_ylabel("mean shortest path (stops)")
    fig.suptitle("The swap chain forgets the real network after a few swaps per link", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "fig_swap_convergence.png", dpi=200)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.plot(FRACTIONS, curves["real"]["random"], color=colours["real"], lw=2, label="real network")
    for fam in FAMILIES:
        ax.plot(FRACTIONS, curves[fam]["random"], color=colours[fam], lw=1.5, label=FAMILIES[fam] + " (mean of 10)")
    fine = np.linspace(0, 0.6, 121)
    ax.plot(fine, nn.percolation_theory(deg, fine)[0], "--", color="#555555", label="configuration-model theory")
    ax.axhline(0.5, color="#bbbbbb", lw=0.8)
    ax.set_xlabel("share of stops removed at random")
    ax.set_ylabel("largest connected piece (share of stops)")
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig_robustness.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
