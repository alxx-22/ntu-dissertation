"""
osm_extract.py - places and candidate commuter destinations from the OpenStreetMap extract already in the repo.

Writes, for the area around the bus network:
  osm_places.csv             named places (city, town, suburb, village, quarter, neighbourhood) as points;
                             used to name communities (quotient_graph.py) and to find the Lace Market
  osm_target_candidates.csv  every named feature that could be a commuter destination, with its category, area in
                             hectares and centre: universities and colleges, hospitals, shopping centres (shop=mall),
                             retail parks (landuse=retail), office and commercial areas (landuse=commercial, office=*,
                             building=office), industrial estates (landuse=industrial), and quarters such as the Lace Market
  osm_target_polygons.json   the outline of each area feature (outer rings, in degrees), to find the stops that serve it
target_regions.py chooses the destinations from the candidates.

Areas and centres are worked out on the British National Grid (metres) with the shoelace formula. OpenStreetMap is
edited by volunteers, so coverage and tagging vary: check the chosen list by eye (commuter_targets.csv).

Run from the Dissertation folder (about 1 minute):
  .venv/bin/python -I code/osm_extract.py --osm data/raw/osm_geofabrik/nottinghamshire-latest.osm.pbf
      --metrics outputs/network_metrics --out outputs/osm_extract
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import numpy as np
import osmium
import pandas as pd
from pyproj import Transformer

import network_build as nb

TO_BNG = Transformer.from_crs("EPSG:4326", "EPSG:27700", always_xy=True)
PLACE_TYPES = {"city", "town", "suburb", "village", "quarter", "neighbourhood"}


def category(t) -> str | None:
    amenity, landuse = t.get("amenity"), t.get("landuse")
    if amenity == "university":
        return "university"
    if amenity == "college":
        return "college"
    if amenity == "hospital" or t.get("healthcare") == "hospital":
        return "hospital"
    if t.get("shop") == "mall":
        return "shopping_centre"
    if landuse == "retail":
        return "retail_area"
    if landuse == "commercial":
        return "commercial_area"
    if "office" in t or t.get("building") == "office":
        return "office"
    if landuse == "industrial":
        return "industrial_area"
    if t.get("place") in ("quarter", "neighbourhood"):
        return "quarter"
    return None


def ring_xy(ring):
    lon = np.array([n.lon for n in ring])
    lat = np.array([n.lat for n in ring])
    return lon, lat


def shoelace(x, y):
    """Signed area and centroid of a closed ring (first point may or may not repeat)."""
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    cross = x * y1 - x1 * y
    A = cross.sum() / 2
    if A == 0:
        return 0.0, float(x.mean()), float(y.mean())
    return A, float(((x + x1) * cross).sum() / (6 * A)), float(((y + y1) * cross).sum() / (6 * A))


class Extract(osmium.SimpleHandler):
    def __init__(self, bbox):
        super().__init__()
        self.lat0, self.lat1, self.lon0, self.lon1 = bbox
        self.places, self.cands, self.polys = [], [], {}

    def inside(self, la, lo):
        return self.lat0 <= la <= self.lat1 and self.lon0 <= lo <= self.lon1

    def node(self, n):
        t = n.tags
        if "name" not in t or not n.location.valid():
            return
        la, lo = n.location.lat, n.location.lon
        if not self.inside(la, lo):
            return
        if t.get("place") in PLACE_TYPES:
            self.places.append({"name": t["name"], "place": t["place"], "lat": la, "lon": lo, "osm": f"node/{n.id}"})
        c = category(t)
        if c:
            self.cands.append({"name": t["name"], "category": c, "geometry": "point", "area_ha": 0.0, "lat": la, "lon": lo,
                               "osm": f"node/{n.id}", "operator": t.get("operator", ""), "tags": tagstr(t)})

    def area(self, a):
        t = a.tags
        c = category(t)
        if c is None or "name" not in t:
            return
        total, cx, cy, rings = 0.0, 0.0, 0.0, []
        try:
            for outer in a.outer_rings():
                lon, lat = ring_xy(outer)
                x, y = TO_BNG.transform(lon, lat)
                A, gx, gy = shoelace(np.asarray(x), np.asarray(y))
                A = abs(A)
                for inner in a.inner_rings(outer):
                    ilon, ilat = ring_xy(inner)
                    ix, iy = TO_BNG.transform(ilon, ilat)
                    Ai, hx, hy = shoelace(np.asarray(ix), np.asarray(iy))
                    Ai = abs(Ai)
                    gx, gy = (A * gx - Ai * hx) / (A - Ai), (A * gy - Ai * hy) / (A - Ai)
                    A -= Ai
                cx, cy = cx + A * gx, cy + A * gy
                total += A
                step = max(1, len(lon) // 300)
                rings.append([[round(float(p), 6), round(float(q), 6)] for p, q in zip(lon[::step], lat[::step])])
        except Exception:                                         # broken multipolygons are skipped
            return
        if total <= 0:
            return
        lo, la = Transformer.from_crs("EPSG:27700", "EPSG:4326", always_xy=True).transform(cx / total, cy / total)
        if not self.inside(la, lo):
            return
        oid = f"{'way' if a.from_way() else 'relation'}/{a.orig_id()}"
        self.cands.append({"name": t["name"], "category": c, "geometry": "area", "area_ha": total / 1e4, "lat": la, "lon": lo,
                           "osm": oid, "operator": t.get("operator", ""), "tags": tagstr(t)})
        self.polys[oid] = rings
        if t.get("place") in PLACE_TYPES:
            self.places.append({"name": t["name"], "place": t["place"], "lat": la, "lon": lo, "osm": oid})


def tagstr(t) -> str:
    keep = ("amenity", "healthcare", "shop", "landuse", "office", "building", "place")
    return ";".join(f"{k}={t[k]}" for k in keep if k in t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--osm", required=True)
    ap.add_argument("--metrics", required=True, help="output folder of network_metrics.py (for the stops' extent)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--margin-deg", type=float, default=0.03, help="about 3 km around the stops")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    U, _, _ = nb.load_saved_graphs(a.metrics)
    lat = np.array([d["lat"] for _, d in U.nodes(data=True)])
    lon = np.array([d["lon"] for _, d in U.nodes(data=True)])
    bbox = (lat.min() - a.margin_deg, lat.max() + a.margin_deg, lon.min() - a.margin_deg, lon.max() + a.margin_deg)
    h = Extract(bbox)
    h.apply_file(a.osm, locations=True)
    places = pd.DataFrame(h.places).drop_duplicates(["name", "place", "osm"])
    cands = pd.DataFrame(h.cands).sort_values(["category", "area_ha"], ascending=[True, False])
    places.to_csv(out / "osm_places.csv", index=False)
    cands.to_csv(out / "osm_target_candidates.csv", index=False)
    (out / "osm_target_polygons.json").write_text(json.dumps(h.polys), encoding="utf-8")
    print(f"[{time.time() - t0:5.1f}s] {len(places)} places, {len(cands)} candidates "
          f"({cands.category.value_counts().to_dict()})")


if __name__ == "__main__":
    main()
