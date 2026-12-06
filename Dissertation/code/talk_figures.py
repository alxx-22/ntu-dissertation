"""
talk_figures.py - redraw the first-look results at slide size for the December talk.

Run from the Dissertation folder, after first_look.py:
    .venv\\Scripts\\python.exe -I code\\talk_figures.py --gtfs data\\raw\\nct_gtfs_2026-11-23\\gtfs --first-look outputs\\first_look --out outputs\\talk_figures

Each image is drawn at twice its size on a 1920 x 1080 slide, so it stays sharp on a projector.
Sizes in this file are slide pixels; no text is smaller than 24 slide pixels.
Colours match the slide deck (paper background, navy ink, blue/orange/aqua series).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import patheffects
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap, to_rgba
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.transforms import IdentityTransform

import nottnet as nn

DPI = 200                      # 100 slide px per inch, so 2 image px per slide px
PT = 0.72                      # slide px -> points
PAPER, CARD, INK, INK2, MUTED = "#F2EFE8", "#FCFCFA", "#14213D", "#4A5568", "#5F6673"
GRID, AXIS, OTHER = "#E3E0D7", "#C3C2B7", "#C9CED6"
BLUE, ORANGE, AQUA = "#2A78D6", "#EB6834", "#1BAF7A"          # categorical slots 1-3
SEQ = LinearSegmentedColormap.from_list("seq_blue", ["#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"])
CENTRE = (52.9534, -1.1500)    # Old Market Square, approx.
KM_PER_DEG = 111.32
COS0 = np.cos(np.radians(CENTRE[0]))

_FONTS = {f.name for f in matplotlib.font_manager.fontManager.ttflist}
plt.rcParams.update({
    # Arial on Windows; on Linux its metric twin Liberation Sans (asking for a missing font floods the log)
    "font.family": [f for f in ("Arial", "Liberation Sans", "DejaVu Sans") if f in _FONTS] or ["DejaVu Sans"],
    "font.size": 24 * PT,
    "text.color": INK2,
    "axes.labelcolor": INK2,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "xtick.labelsize": 24 * PT, "ytick.labelsize": 24 * PT,
    "xtick.major.size": 0, "ytick.major.size": 0,
    "xtick.major.pad": 10 * PT, "ytick.major.pad": 12 * PT,
    "axes.edgecolor": AXIS, "axes.linewidth": 2 * PT,
    "mathtext.fontset": "cm",
})

SHORT = {
    "Trent Bridge, Victoria Embknt": "Trent Bridge",
    "Western Blvd, The Crown": "Western Blvd",
    "Radcliffe Road, Cyril Road": "Radcliffe Rd",
    "Forest Recreation Ground": "Forest Rec Ground",
}


def short(name: str) -> str:
    return SHORT.get(name, name.replace(" Street", " St").replace(" Road", " Rd"))


# ------------------------------------------------------------------------------ helpers
def new_fig(w, h, bg):
    return plt.figure(figsize=(w / 100, h / 100), dpi=DPI, facecolor=bg)


def save(fig, path, sizes, w, h):
    fig.savefig(path, dpi=DPI, facecolor=fig.get_facecolor())
    plt.close(fig)
    sizes[Path(path).name] = [w, h]


def ax_px(fig, w, h, left, bottom, right, top):
    return fig.add_axes([left / w, bottom / h, (w - left - right) / w, (h - bottom - top) / h])


def halo(t, bg, width=7):
    t.set_path_effects([patheffects.withStroke(linewidth=width * PT, foreground=bg)])
    return t


def km(lat, lon):
    return (np.asarray(lon, float) - CENTRE[1]) * COS0 * KM_PER_DEG, (np.asarray(lat, float) - CENTRE[0]) * KM_PER_DEG


class MapFrame:
    """Axes filling the figure, with the city centre (0, 0 km) drawn at pixel `origin` (from the top left)."""

    def __init__(self, fig, w, h, origin, px_per_km):
        self.w, self.h, self.ox, self.oy, self.k = w, h, origin[0], origin[1], px_per_km
        self.ax = fig.add_axes([0, 0, 1, 1])
        self.ax.set_axis_off()
        self.lims()

    def lims(self):
        self.ax.set_xlim(-self.ox / self.k, (self.w - self.ox) / self.k)
        self.ax.set_ylim(-(self.h - self.oy) / self.k, self.oy / self.k)

    def px(self, x, y):          # km -> slide px (y down)
        return self.ox + x * self.k, self.oy - y * self.k

    def km(self, px, py):        # slide px -> km
        return (px - self.ox) / self.k, (self.oy - py) / self.k


def edges_km(G):
    ok = {n for n in G.nodes if np.isfinite(G.nodes[n]["lat"])}
    E = [(u, v) for u, v in G.edges if u in ok and v in ok]
    xy = {n: km(G.nodes[n]["lat"], G.nodes[n]["lon"]) for n in ok}
    segs = np.array([[xy[u], xy[v]] for u, v in E], float)
    trips = np.array([G[u][v]["trips"] for u, v in E], float)
    return E, segs, trips


def backing(m: MapFrame, box, bg):
    """A soft panel (slide-px box) that keeps a key or scale bar readable over the map."""
    (x0, y1), (x1, y0) = m.km(box[0], box[1]), m.km(box[2], box[3])
    m.ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={12 / m.k}",
                                  facecolor=bg, alpha=0.92, edgecolor="none", zorder=7))


def scale_bar(m: MapFrame, km_len, bg):
    x1p, yp = m.w - 64, m.h - 64
    x0p = x1p - km_len * m.k
    backing(m, (x0p - 24, yp - 68, x1p + 24, yp + 24), bg)
    (x0, y), (x1, _) = m.km(x0p, yp), m.km(x1p, yp)
    m.ax.plot([x0, x1], [y, y], color=INK, lw=4 * PT, solid_capstyle="butt", zorder=7)
    tx, ty = m.km((x0p + x1p) / 2, yp - 12)
    halo(m.ax.text(tx, ty, f"{km_len:g} km", ha="center", va="bottom", fontsize=24 * PT, color=INK, zorder=7), bg)
    return (x0p - 8, yp - 48, x1p + 8, yp + 8)


def place_labels(m: MapFrame, items, bg, placed, fs=24, bold=True):
    """items: (x_km, y_km, text). Tries six positions; keeps labels inside the frame and apart from each other.
    Returns the texts that were placed."""
    done = []
    for x, y, text in items:
        px, py = m.px(x, y)
        tw, th = (0.60 if bold else 0.55) * fs * len(text) + 8, fs * 1.3
        for dx, dy in [(26, -26), (-26, -26), (26, 26), (-26, 26), (34, 0), (-34, 0), (40, -48), (-40, -48), (40, 48), (-40, 48)]:
            ha = "left" if dx > 0 else "right"
            va = "bottom" if dy < 0 else ("top" if dy > 0 else "center")
            x0 = px + dx if ha == "left" else px + dx - tw
            y0 = py + dy - th if va == "bottom" else (py + dy if va == "top" else py - th / 2)
            box = (x0, y0, x0 + tw, y0 + th)
            inside = box[0] >= 24 and box[2] <= m.w - 24 and box[1] >= 24 and box[3] <= m.h - 24
            clash = any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in placed)
            if inside and not clash:
                placed.append(box)
                t = m.ax.annotate(text, (x, y), xytext=(dx * PT, -dy * PT), textcoords="offset points", ha=ha, va=va,
                                  fontsize=fs * PT, fontweight="bold" if bold else "normal", color=INK, zorder=8,
                                  arrowprops=dict(arrowstyle="-", color=INK, lw=1.5 * PT, shrinkA=0, shrinkB=5 * PT))
                halo(t, bg)
                done.append(text)
                break
        else:
            print(f"  (no room for label '{text}')")
    return done


def rounded_bars(fig, ax, xs, heights, colours, width_px=24, radius_px=4, z=3):
    """Bars with a 4 px rounded data end and a square base (drawn in image pixels)."""
    fig.canvas.draw()
    s = DPI / 100                                           # image px per slide px
    for x, hgt, c in zip(xs, heights, colours):
        (xp, y0), (_, y1) = ax.transData.transform([(x, 0), (x, hgt)])
        if y1 - y0 < 0.5:
            continue
        bw, r = width_px * s, min(radius_px * s, (y1 - y0) / 2)
        for p in (FancyBboxPatch((xp - bw / 2, y0), bw, y1 - y0, boxstyle=f"round,pad=0,rounding_size={r}"),
                  Rectangle((xp - bw / 2, y0), bw, min(r, y1 - y0))):
            p.set_transform(IdentityTransform())
            p.set(facecolor=c, edgecolor="none", zorder=z, clip_on=False)
            ax.add_patch(p)


def crossing(f, S, level=0.5):
    f, S = np.asarray(f, float), np.asarray(S, float)
    for i in range(1, len(S)):
        if S[i] < level <= S[i - 1]:
            return f[i - 1] + (S[i - 1] - level) * (f[i] - f[i - 1]) / (S[i - 1] - S[i])
    return float("nan")


# ------------------------------------------------------------------------------ figures
def cover_map(G, path, sizes):
    """Navy cover backdrop: every link of the network, brighter where more buses run."""
    w, h = 1920, 1080
    fig = new_fig(w, h, INK)
    m = MapFrame(fig, w, h, (1420, 550), 64)
    E, segs, trips = edges_km(G)
    s = np.sqrt(trips / trips.max())
    o = np.argsort(trips)
    cols = np.tile(to_rgba("#B8CBE6"), (len(E), 1))
    cols[:, 3] = 0.28 + 0.67 * s
    m.ax.add_collection(LineCollection(segs[o], colors=cols[o], linewidths=(0.8 + 5.4 * s[o]) * PT,
                                       capstyle="round", joinstyle="round"))
    clear = np.clip((np.linspace(0, w, 960) - 640) / (1260 - 640), 0, 1)       # 0 = navy, 1 = see-through
    fade = np.zeros((2, 960, 4))
    fade[..., :3] = to_rgba(INK)[:3]
    fade[..., 3] = 0.95 * (1 - clear)
    m.ax.imshow(fade, extent=(*m.ax.get_xlim(), *m.ax.get_ylim()), aspect="auto", zorder=5, interpolation="bilinear")
    m.lims()
    save(fig, path, sizes, w, h)


def route_map(G, route_colours, path, sizes):
    """Right-hand map panel for 'Why Nottingham's buses?': links in NCT route colours, width = buses per day."""
    w, h = 920, 1080
    fig = new_fig(w, h, CARD)
    m = MapFrame(fig, w, h, (470, 500), 64)
    E, segs, trips = edges_km(G)
    s = np.sqrt(trips / trips.max())
    cols = []
    for u, v in E:
        c = route_colours.get(G[u][v]["route_id"])
        c = str(c).strip() if isinstance(c, str) else ""
        cols.append("#" + c if len(c) == 6 and c.upper() != "FFFFFF" else "#AEB6C2")
    o = np.argsort(trips)
    m.ax.add_collection(LineCollection(segs[o], colors=np.array(cols)[o], linewidths=(1.4 + 6.2 * s[o]) * PT,
                                       capstyle="round", joinstyle="round"))
    m.ax.scatter([0], [0], s=(22 * PT) ** 2, facecolor="none", edgecolor=INK, linewidths=3.5 * PT, zorder=6)
    placed = [scale_bar(m, 2, CARD)]
    place_labels(m, [(0, 0, "City centre")], CARD, placed)
    save(fig, path, sizes, w, h)


def betweenness_map(G, cen, path, sizes, label_stops=None):
    """Right-hand map panel for 'Which stops matter?': stops sized and shaded by betweenness.
    label_stops: full stop names to label; by default, the 10 most central stops at least 450 m apart."""
    w, h = 920, 1080
    fig = new_fig(w, h, CARD)
    top = cen.nlargest(10, "betweenness_time")
    X, Y = km(top.lat.values, top.lon.values)
    X, Y = np.append(X, 0.0), np.append(Y, 0.0)                               # keep the city centre in view
    k = min((w - 300) / np.ptp(X), (h - 520) / np.ptp(Y), 150)
    cx, cy = (X.max() + X.min()) / 2, (Y.max() + Y.min()) / 2
    m = MapFrame(fig, w, h, (w / 2 - cx * k, h / 2 - 40 + cy * k), k)
    E, segs, trips = edges_km(G)
    s = np.sqrt(trips / trips.max())
    m.ax.add_collection(LineCollection(segs, colors="#C6CCD5", linewidths=(1.0 + 3.6 * s) * PT, capstyle="round", zorder=1))
    b = cen.betweenness_time.values
    r = b / b.max()
    x, y = km(cen.lat.values, cen.lon.values)
    o = np.argsort(b)
    d = 4 + 30 * r ** 0.85
    m.ax.scatter(x[o], y[o], s=(d[o] * PT) ** 2, c=SEQ(r[o]), edgecolors=CARD, linewidths=2 * PT, zorder=3)
    m.ax.scatter([0], [0], s=(26 * PT) ** 2, facecolor="none", edgecolor=INK, linewidths=3.5 * PT, zorder=6)

    # colour key, bottom left
    kx, ky, kw, kh = 64, h - 64 - 18, 300, 18
    backing(m, (kx - 24, ky - 76, kx + kw + 24, h - 20), CARD)
    kax = fig.add_axes([kx / w, (h - ky - kh) / h, kw / w, kh / h])
    kax.imshow(np.linspace(0, 1, 256)[None, :], cmap=SEQ, aspect="auto", extent=(0, b.max(), 0, 1))
    kax.set_yticks([])
    kax.set_xticks([0, 0.1, 0.2])
    kax.set_xticklabels(["0", "0.1", "0.2"])
    kax.tick_params(axis="x", pad=6 * PT, colors=INK2)
    for sp in kax.spines.values():
        sp.set_visible(False)
    fig.text(kx / w, (h - ky + 14) / h, "Betweenness", fontsize=24 * PT, color=INK, fontweight="bold", va="bottom")
    placed = [(kx - 24, ky - 76, kx + kw + 24, h - 20), scale_bar(m, 1, CARD)]
    for i in np.argsort(b)[-40:]:                                             # keep labels off the big stops
        px, py = m.px(x[i], y[i])
        rr = d[i] / 2 + 2
        placed.append((px - rr, py - rr, px + rr, py + rr))

    items, chosen = [(0.0, 0.0, "City centre")], []
    for _, row in top.iterrows():                                              # label within the 10 most central
        if label_stops is not None:
            continue
        if all(nn.haversine_m(row.lat, row.lon, q.lat, q.lon) > 450 for q in chosen):
            chosen.append(row)
            xx, yy = km(row.lat, row.lon)
            items.append((float(xx), float(yy), short(row["name"])))
    for name in label_stops or []:
        row = cen[cen.name == name].iloc[0]
        xx, yy = km(row.lat, row.lon)
        items.append((float(xx), float(yy), short(name)))
    labelled = place_labels(m, items, CARD, placed)
    save(fig, path, sizes, w, h)
    return labelled


def scatter_busy(cen, path, sizes):
    """Buses per day through each stop against its betweenness."""
    w, h = 808, 420
    fig = new_fig(w, h, PAPER)
    ax = ax_px(fig, w, h, left=78, bottom=70, right=24, top=56)
    ax.set_facecolor(PAPER)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=2 * PT)
    ax.set_axisbelow(True)
    x, y = cen.strength_buses_per_day.values / 2, cen.betweenness_time.values   # strength counts each bus twice, in and out
    ax.scatter(x, y, s=(8 * PT) ** 2, color="#A3B1C4", alpha=0.75, linewidths=0, zorder=2)
    ax.set_xlim(0, 1200)
    ax.set_ylim(0, 0.30)
    ax.set_xticks([0, 250, 500, 750, 1000])
    ax.set_xticklabels(["0", "250", "500", "750", "1,000"])
    ax.set_yticks([0, 0.1, 0.2, 0.3])
    ax.set_yticklabels(["0", "0.1", "0.2", "0.3"])
    fig.text(78 / w, (h - 22) / h, "Betweenness", fontsize=24 * PT, color=INK2, va="top")
    fig.text((w - 24) / w, 6 / h, "Buses a day through the stop", fontsize=24 * PT, color=INK2, ha="right", va="bottom")

    def mark(name_mask, text, xytext, ha):
        sel = cen[name_mask]
        ax.scatter(sel.strength_buses_per_day / 2, sel.betweenness_time, s=(13 * PT) ** 2, color=INK,
                   edgecolors=PAPER, linewidths=2.5 * PT, zorder=4)
        top = sel.sort_values("betweenness_time").iloc[-1]
        t = ax.annotate(text, (top.strength_buses_per_day / 2, top.betweenness_time), xytext=xytext, textcoords="offset points",
                        ha=ha, va="center", fontsize=24 * PT, color=INK, zorder=5,
                        arrowprops=dict(arrowstyle="-", color=INK, lw=1.5 * PT, shrinkA=2, shrinkB=7 * PT))
        halo(t, PAPER)

    mark(cen.name == "Trent Bridge, Victoria Embknt", "Trent Bridge", (-44 * PT, 0), "right")
    mark(cen.name == "Cricket Ground", "Cricket Ground", (-44 * PT, 0), "right")
    mark(cen.name == "Priory Road", "Priory Rd: 43 buses a day", (44 * PT, 0), "left")
    busiest = cen.strength_buses_per_day >= cen.strength_buses_per_day.max()
    mark(busiest, f"{int(busiest.sum())} busiest stops", (-34 * PT, 76 * PT), "right")
    save(fig, path, sizes, w, h)


def bars(values, labels, highlight, value_text, xlabel, path, sizes, ymax, yticks):
    """Small bar chart for the two cards on 'Is it a small world?' (one series, one bar highlighted)."""
    w, h = 736, 270
    fig = new_fig(w, h, CARD)
    ax = ax_px(fig, w, h, left=72, bottom=68, right=8, top=40)
    ax.set_facecolor(CARD)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=2 * PT)
    ax.set_axisbelow(True)
    xs = np.arange(len(values))
    ax.set_xlim(-0.6, len(values) - 0.4)
    ax.set_ylim(0, ymax)
    ax.set_xticks(xs)
    ax.set_xticklabels(labels)
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{t:.0%}" for t in yticks])
    rounded_bars(fig, ax, xs, values, [BLUE if i == highlight else OTHER for i in xs], width_px=28)
    ax.annotate(value_text, (highlight, values[highlight]), xytext=(0, 10 * PT), textcoords="offset points",
                ha="center", va="bottom", fontsize=24 * PT, fontweight="bold", color=INK)
    fig.text((w - 8) / w, 4 / h, xlabel, fontsize=24 * PT, color=INK2, ha="right", va="bottom")
    save(fig, path, sizes, w, h)


def robustness(rc, fine, theory_S, f_c, path, sizes):
    w, h = 960, 520
    fig = new_fig(w, h, PAPER)
    ax = ax_px(fig, w, h, left=86, bottom=70, right=30, top=56)
    ax.set_facecolor(PAPER)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=2 * PT)
    ax.set_axisbelow(True)
    f = rc.fraction_removed.values
    lw = 3.5 * PT
    ax.fill_between(f, rc["S random (5th pct)"], rc["S random (95th pct)"], color=BLUE, alpha=0.10, linewidth=0, zorder=1)
    ax.plot(fine, theory_S, color=INK, lw=lw, zorder=3)
    ax.plot(f, rc["S random on degree-preserving null"], color=BLUE, lw=lw, ls=(0, (1.2, 1.8)), dash_capstyle="round", zorder=4)
    ax.plot(f, rc["S Random failure (mean)"], color=BLUE, lw=lw, zorder=4)
    ax.plot(f, rc["S Degree attack"], color=ORANGE, lw=lw, zorder=4)
    ax.plot(f, rc["S Betweenness attack (recalculated)"], color=AQUA, lw=lw, zorder=4)
    ax.axhline(0.5, color=MUTED, lw=2 * PT, ls=(0, (3, 3)), zorder=2)
    ax.plot([f_c, f_c], [0, 0.22], color=INK, lw=2 * PT, zorder=2)
    ax.annotate(f"$f_c$ = {f_c:.2f}", (f_c, 0.22), xytext=(0, 8 * PT), textcoords="offset points", ha="center", va="bottom",
                fontsize=24 * PT, color=INK)
    marks = {
        "degree": (crossing(f, rc["S Degree attack"]), ORANGE, (-14, -16), "right", "top"),
        "between": (crossing(f, rc["S Betweenness attack (recalculated)"]), AQUA, (12, 14), "left", "bottom"),
        "random": (crossing(f, rc["S Random failure (mean)"]), BLUE, (14, 14), "left", "bottom"),
        "theory": (crossing(fine, theory_S), INK, (14, 14), "left", "bottom"),
    }
    for key, (val, col, (dx, dy), ha, va) in marks.items():
        ax.scatter([val], [0.5], s=(15 * PT) ** 2, color=col, edgecolors=PAPER, linewidths=3 * PT, zorder=6)
        halo(ax.annotate(f"{val:.0%}", (val, 0.5), xytext=(dx * PT, dy * PT), textcoords="offset points", ha=ha, va=va,
                         fontsize=24 * PT, fontweight="bold", color=INK, zorder=7), PAPER)
    ax.set_xlim(0, 0.6)
    ax.set_ylim(0, 1.02)
    ax.set_xticks(np.arange(0, 0.61, 0.1))
    ax.set_xticklabels([f"{t:.0%}" for t in np.arange(0, 0.61, 0.1)])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])
    fig.text(86 / w, (h - 20) / h, "Stops still in the main connected network", fontsize=24 * PT, color=INK2, va="top")
    fig.text((w - 30) / w, 6 / h, "Stops removed", fontsize=24 * PT, color=INK2, ha="right", va="bottom")
    save(fig, path, sizes, w, h)
    return {k: float(v[0]) for k, v in marks.items()}


def equation(tex, path, sizes, px=44):
    fig = plt.figure(figsize=(0.1, 0.1), dpi=DPI)
    fig.text(0, 0, tex, fontsize=px * PT, color=INK)
    fig.savefig(path, dpi=DPI, transparent=True, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    img = plt.imread(path)
    sizes[Path(path).name] = [round(img.shape[1] / 2), round(img.shape[0] / 2)]


# ------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gtfs", required=True)
    ap.add_argument("--first-look", required=True, help="folder written by first_look.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="20261125")
    ap.add_argument("--merge-radius", type=float, default=nn.MERGE_RADIUS_M)
    a = ap.parse_args()
    out, fl = Path(a.out), Path(a.first_look)
    out.mkdir(parents=True, exist_ok=True)

    g = nn.load_gtfs(a.gtfs)
    trips = nn.active_trip_ids(g, a.date)
    stop_to_node, nodes = nn.merge_stops(g["stops"], a.merge_radius)
    L = nn.build_lspace(g, trips, stop_to_node, nodes)
    P = nn.build_pspace(nn.route_node_sets(g, trips, stop_to_node), nodes)
    cen = pd.read_csv(fl / "stop_centralities.csv")
    rc = pd.read_csv(fl / "robustness_curves.csv")
    stats = pd.read_csv(fl / "network_statistics.csv", index_col=0)

    # the rebuilt graphs must be the ones first_look.py analysed
    assert (L.number_of_nodes(), L.number_of_edges()) == tuple(stats.loc["L-space (stops merged)", ["nodes", "edges"]].astype(int))
    assert P.number_of_edges() == int(stats.loc["P-space", "edges"])
    assert all(L.nodes[r.node]["name"] == r.name for r in cen.itertuples()), "stop ids differ from first_look.py"

    sizes, facts = {}, {}
    route_colours = dict(zip(g["routes"]["route_id"], g["routes"]["route_color"]))
    cover_map(L, out / "cover_network.png", sizes)
    route_map(L, route_colours, out / "map_routes.png", sizes)
    facts["map_labels"] = betweenness_map(L, cen, out / "map_betweenness.png", sizes)
    scatter_busy(cen, out / "scatter_busy_vs_betweenness.png", sizes)

    deg = np.array([d for _, d in L.degree()])
    share = np.array([np.mean(deg == k) for k in range(1, deg.max() + 1)])
    bars(share, [str(k) for k in range(1, deg.max() + 1)], 1, f"{share[1]:.0%}", "Neighbours of a stop (degree)",
         out / "bars_degree.png", sizes, ymax=0.72, yticks=[0, 0.2, 0.4, 0.6])
    lam = deg.mean()
    facts["degree_share"] = {int(k): round(float(s), 4) for k, s in zip(range(1, deg.max() + 1), share)}
    facts["poisson_share_k2"] = round(float(np.exp(-lam) * lam ** 2 / 2), 4)

    hist = nn.to_igraph(P)[0].path_length_hist(directed=False)
    counts = {int(lo): int(c) for lo, hi, c in hist.bins()}
    total = sum(counts.values()) + getattr(hist, "unconnected", 0)
    changes = np.array([counts.get(d, 0) / total for d in range(1, max(counts) + 1)])
    facts["changes_share"] = {d - 1: round(float(s), 4) for d, s in zip(range(1, max(counts) + 1), changes)}
    facts["at_most_one_change"] = round(float(changes[:2].sum()), 4)
    hi = int(np.argmax(changes))
    bars(changes, [str(c) for c in range(len(changes))], hi, f"{changes[hi]:.0%}", "Changes of bus needed",
         out / "bars_changes.png", sizes, ymax=0.72, yticks=[0, 0.2, 0.4, 0.6])

    fine = np.linspace(0, 0.6, 601)
    theory_S, f_c = nn.percolation_theory(deg, fine)
    facts["f50"] = robustness(rc, fine, theory_S, f_c, out / "robustness.png", sizes)
    facts["f50"]["rewired"] = crossing(rc.fraction_removed, rc["S random on degree-preserving null"])
    facts["f_c"] = float(f_c)

    eqs = {
        "eq_betweenness.png": r"$b(v)=\sum_{s\neq v\neq t}\,\dfrac{\sigma_{st}(v)}{\sigma_{st}}$",
        "eq_subgraph.png": r"$SC(v)=\left(e^{A}\right)_{vv}=\sum_{k=0}^{\infty}\dfrac{\left(A^{k}\right)_{vv}}{k!}$",
        "eq_genfun.png": r"$G_0(x)=\sum_{k}\,p_k\,x^{k},\qquad G_1(x)=\dfrac{G_0^{\prime}(x)}{G_0^{\prime}(1)}$",
        "eq_giant.png": r"$u=1-\phi+\phi\,G_1(u),\qquad S=\phi\,\left[1-G_0(u)\right]$",
        "eq_fc.png": r"$f_c=1-\dfrac{1}{\kappa-1},\qquad \kappa=\dfrac{\langle k^2\rangle}{\langle k\rangle}$",
    }
    for name, tex in eqs.items():
        equation(tex, out / name, sizes)

    manifest = {"slide_px_sizes": sizes, "facts": facts}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=1))


if __name__ == "__main__":
    main()
