"""
get_census_workplaces.py - download the official workplace data used for the commuter destinations.

All of it is from the Office for National Statistics (ONS), under the Open Government Licence v3.0, and covers the
area around the bus network (the stops' extent plus about 3 km):

  wz2011_centroids.csv        2011 Census workplace zones (WZs): code and population-weighted centroid (British National
                              Grid metres and degrees). ONS Open Geography portal, layer
                              Workplace_Zones_Dec_2011_PWC_in_England_and_Wales_2022.
  wz2011_classification.csv   each WZ's group in the ONS Classification of Workplace Zones (COWZ, 2011), for example
                              G3 "Large scale education" or A5 "Shop until you drop", with its MSOA and local authority.
                              Layer WZ11_MSOA11_LAD17_GB_LU_Classification.
  wz2011_boundaries.geojson   the WZ outlines (generalised, clipped to the coastline), in degrees.
                              Layer Workplace_Zones_Dec_2011_GCB_in_England_and_Wales_2022.
  wp703ew_wz2011.csv          2011 Census table WP703EW, method of travel to work (workplace population), for every WZ
                              in the file above: everyone who works there, by how they get there. From Nomis
                              (dataset NM_1318_1).
  msoa2011_names_hocl.csv     readable MSOA names from the House of Commons Library, used only as labels.

A WZ is the census's unit for where people work: about 200 to 625 workers each, smaller where jobs are dense.

Run from the Dissertation folder (about 1 minute; needs the network to allow www.nomisweb.co.uk and services1.arcgis.com):
  .venv/bin/python -I code/get_census_workplaces.py --metrics outputs/network_metrics --out data/raw/census_workplace_2011
"""
from __future__ import annotations

import argparse
import io
import json
import sys
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I does not add the script folder

import numpy as np
import pandas as pd
import requests
from pyproj import Transformer

import network_build as nb

ARCGIS = "https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services"
LAYERS = {"centroids": "Workplace_Zones_Dec_2011_PWC_in_England_and_Wales_2022",
          "boundaries": "Workplace_Zones_Dec_2011_GCB_in_England_and_Wales_2022",
          "classification": "WZ11_MSOA11_LAD17_GB_LU_Classification_a32e14bc85dc43ca8c3903b3051bd6a7"}
NOMIS = "https://www.nomisweb.co.uk/api/v01/dataset/NM_1318_1.data.csv"
HOCL = "https://houseofcommonslibrary.github.io/msoanames/MSOA-Names-Latest.csv"   # 2011 MSOAs, version 1.21
TO_WGS = Transformer.from_crs("EPSG:27700", "EPSG:4326", always_xy=True)


def get(url, params, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, params=params, timeout=120)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** (k + 1))


def post(url, data, tries=4):
    for k in range(tries):
        try:
            r = requests.post(url, data=data, timeout=120)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** (k + 1))


def arcgis_bbox(layer, bbox, out_sr, fmt="json", fields="*"):
    """Every feature of an ONS layer that meets the box (lon0, lat0, lon1, lat1), page by page."""
    feats, offset = [], 0
    while True:
        p = {"geometry": json.dumps({"xmin": bbox[0], "ymin": bbox[1], "xmax": bbox[2], "ymax": bbox[3],
                                     "spatialReference": {"wkid": 4326}}),
             "geometryType": "esriGeometryEnvelope", "inSR": 4326, "spatialRel": "esriSpatialRelIntersects",
             "outFields": fields, "outSR": out_sr, "f": fmt, "resultOffset": offset, "resultRecordCount": 1000,
             "orderByFields": "OBJECTID"}
        d = get(f"{ARCGIS}/{layer}/FeatureServer/0/query", p).json()
        if "error" in d:
            raise RuntimeError(d["error"])
        batch = d.get("features", [])
        feats += batch
        if not batch or not (d.get("exceededTransferLimit") or d.get("properties", {}).get("exceededTransferLimit")):
            return feats
        offset += len(batch)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--metrics", required=True, help="output folder of network_metrics.py (for the stops' extent)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--margin-deg", type=float, default=0.03)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    U, _, _ = nb.load_saved_graphs(a.metrics)
    lat = np.array([d["lat"] for _, d in U.nodes(data=True)])
    lon = np.array([d["lon"] for _, d in U.nodes(data=True)])
    m = a.margin_deg
    bbox = (lon.min() - m, lat.min() - m, lon.max() + m, lat.max() + m)

    # 1. centroids
    feats = arcgis_bbox(LAYERS["centroids"], bbox, 27700, fields="wz11cd")
    C = pd.DataFrame({"wz11cd": [f["attributes"]["wz11cd"] for f in feats],
                      "x": [f["geometry"]["x"] for f in feats], "y": [f["geometry"]["y"] for f in feats]})
    C["lon"], C["lat"] = TO_WGS.transform(C.x.values, C.y.values)
    C = C.drop_duplicates("wz11cd").sort_values("wz11cd")
    C.to_csv(out / "wz2011_centroids.csv", index=False, float_format="%.6f")
    print(f"[{time.time() - t0:5.1f}s] {len(C)} workplace zones in the box")

    # 2. classification, by code
    codes = list(C.wz11cd)
    rows = []
    for i in range(0, len(codes), 200):
        where = "WZ11CD IN (" + ",".join(f"'{c}'" for c in codes[i:i + 200]) + ")"
        d = post(f"{ARCGIS}/{LAYERS['classification']}/FeatureServer/0/query",
                 {"where": where, "outFields": "WZ11CD,WZC11CD,WZC11NM,MSOA11CD,MSOA11NM,LAD17CD,LAD17NM",
                  "returnGeometry": "false", "f": "json"}).json()
        rows += [f["attributes"] for f in d.get("features", [])]
    K = pd.DataFrame(rows).drop_duplicates("WZ11CD")
    K.columns = [c.lower() for c in K.columns]
    K.sort_values("wz11cd").to_csv(out / "wz2011_classification.csv", index=False)
    print(f"[{time.time() - t0:5.1f}s] classification for {len(K)} zones")

    # 3. boundaries
    feats = arcgis_bbox(LAYERS["boundaries"], bbox, 4326, fmt="geojson", fields="wz11cd")
    gj = {"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {"wz11cd": f["properties"]["wz11cd"]}, "geometry": f["geometry"]} for f in feats]}
    (out / "wz2011_boundaries.geojson").write_text(json.dumps(gj), encoding="utf-8")
    print(f"[{time.time() - t0:5.1f}s] {len(feats)} outlines")

    # 4. WP703EW for the zones in the box, asked for by their codes, 100 at a time
    parts = []
    for i in range(0, len(codes), 100):
        r = get(NOMIS, {"geography": ",".join(codes[i:i + 100]), "transport_powpew11": ",".join(map(str, range(12))),
                        "measures": "20100", "select": "geography_code,transport_powpew11,obs_value"})
        parts.append(pd.read_csv(io.StringIO(r.text)))
    W = pd.concat(parts, ignore_index=True)
    W.columns = [c.lower() for c in W.columns]
    assert set(W.geography_code) == set(codes), "Nomis did not return every zone"
    wide = W.pivot_table(index="geography_code", columns="transport_powpew11", values="obs_value", aggfunc="sum")
    names = {0: "all_workers", 1: "work_mainly_at_home", 2: "metro_light_rail_tram", 3: "train", 4: "bus", 5: "taxi",
             6: "motorcycle", 7: "car_driver", 8: "car_passenger", 9: "bicycle", 10: "on_foot", 11: "other"}
    wide = wide.rename(columns=names).reset_index().rename(columns={"geography_code": "wz11cd"})
    wide.to_csv(out / "wp703ew_wz2011.csv", index=False)
    print(f"[{time.time() - t0:5.1f}s] WP703EW for {len(wide)} zones, {int(wide.all_workers.sum()):,} workers")

    # 5. readable MSOA names (House of Commons Library), used only to label the destinations
    r = get(HOCL, {})
    names = pd.read_csv(io.StringIO(r.content.decode("utf-8-sig")))
    names = names[names.msoa11cd.isin(set(K.msoa11cd))][["msoa11cd", "msoa11nm", "msoa11hclnm", "Laname"]]
    names.to_csv(out / "msoa2011_names_hocl.csv", index=False)
    print(f"[{time.time() - t0:5.1f}s] names for {len(names)} MSOAs")

    readme = f"""# 2011 Census workplace zones around the bus network

Downloaded on {date.today():%d %B %Y} by `code/get_census_workplaces.py`, for the box {bbox[0]:.4f} to {bbox[2]:.4f} E,
{bbox[1]:.4f} to {bbox[3]:.4f} N (the stops' extent plus {m} degrees). Used by `code/workplace_regions.py`.

| File | What | Source |
| --- | --- | --- |
| `wz2011_centroids.csv` | {len(C)} workplace zones (WZs): code and population-weighted centroid | ONS Open Geography portal, `{LAYERS['centroids']}` |
| `wz2011_classification.csv` | Each WZ's group in the ONS Classification of Workplace Zones (COWZ), its MSOA and local authority | ONS Open Geography portal, `{LAYERS['classification'].split('_a32e')[0]}` |
| `wz2011_boundaries.geojson` | WZ outlines, generalised and clipped to the coastline, in degrees | ONS Open Geography portal, `{LAYERS['boundaries']}` |
| `msoa2011_names_hocl.csv` | Readable names of the MSOAs (for example "Lenton & Dunkirk"), used only as labels | House of Commons Library, MSOA Names 1.21 (Open Parliament Licence) |
| `wp703ew_wz2011.csv` | 2011 Census table WP703EW, method of travel to work (workplace population): everyone who works in the WZ, by how they travel there. `all_workers` includes `work_mainly_at_home` | Nomis, dataset NM_1318_1 |

Licence: Open Government Licence v3.0. Credit on any slide or figure: "Source: Office for National Statistics,
2011 Census. Contains OS data © Crown copyright and database right."

The workplace zones were designed for the 2011 Census, so they and the classification describe 2011. Census 2021 took
place during a lockdown, which is why the ONS advises care with its travel-to-work results.
"""
    (out / "README.md").write_text(readme, encoding="utf-8")


if __name__ == "__main__":
    main()
