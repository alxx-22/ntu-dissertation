"""
make_assets.py - crop the analysis figures for the PowerPoint deck.

The figures in outputs/ carry their own titles and captions; on a slide the slide title and text do that job, so the
deck uses copies cropped to the plot. Run from the Dissertation folder, before build_deck.js:
  .venv/bin/python -I presentation/deck/make_assets.py
"""
from pathlib import Path

from PIL import Image, ImageChops

OUT = Path("presentation/deck/assets")
CARD = (252, 252, 250)   # the cards' fill (theme colour lt1, FCFCFA); white figures are tinted to it
# name: (source, crop box (left, top, right, bottom) in pixels, None = keep whole)
CROPS = {
    "cover_network.png": ("outputs/talk_figures/cover_network.png", None),
    "map_routes.png": ("outputs/talk_figures/map_routes.png", None),
    "diameter.png": ("outputs/network_metrics/fig_diameter.png", (640, 216, 2300, 1700)),
    "betweenness_map.png": ("outputs/basics/fig_betweenness_map.png", None),
    "busy_vs_betweenness.png": ("outputs/basics/fig_busy_vs_betweenness.png", None),
    "colour_lines_maps.png": ("outputs/colour_lines/fig_colour_lines_vs_communities.png", (0, 416, 3600, 2080)),   # panel titles go on the slide
    "weighted_graph.png": ("outputs/presentation_figures/fig_weighted_graph.png", (0, 290, 2800, 2000)),
    "random_graphs.png": ("outputs/presentation_figures/fig_random_graphs.png", (0, 120, 3600, 1520)),
    "battery.png": ("outputs/null_models/fig_battery.png", (0, 70, 2600, 1240)),
    "louvain_map.png": ("outputs/communities/fig_louvain_vs_leiden.png", (0, 270, 1200, 1640)),
    "quotient_bus.png": ("outputs/quotient_graph/fig_quotient_graph.png", (0, 330, 1800, 1990)),
    "destinations_map.png": ("outputs/workplace_regions/fig_workplace_destinations.png", (370, 370, 2430, 2300)),
    "regions_panels.png": ("outputs/workplace_regions/fig_workplace_regions.png", (0, 300, 3600, 1800)),
    "edge_betweenness.png": ("outputs/network_metrics/fig_edge_betweenness.png", None),
    "small_world.png": ("outputs/null_models_pspace/fig_small_world.png", None),
    "robustness.png": ("outputs/null_models/fig_robustness.png", None),
    # the three random-graph panels on their own (the slide gives each its title and text)
    "rg_er.png": ("outputs/presentation_figures/fig_random_graphs.png", (0, 255, 1200, 1215)),
    "rg_stubs.png": ("outputs/presentation_figures/fig_random_graphs.png", (1200, 255, 2400, 1215)),
    "rg_swaps.png": ("outputs/presentation_figures/fig_random_graphs.png", (2400, 255, 3600, 1215)),
    "stub_matching.png": ("outputs/null_models/fig_stub_matching.png", (0, 70, 2000, 760)),
    "walking_communities.png": ("outputs/communities/fig_walking_communities.png", (0, 290, 2400, 1640)),
    "commuting_communities.png": ("outputs/communities/fig_commuting.png", (0, 290, 2400, 1640)),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (src, box) in CROPS.items():
        im = Image.open(src).convert("RGB")
        if box:
            im = im.crop(box)
        if im.getpixel((0, 0)) == (255, 255, 255):   # white background: multiply by the card colour so it blends in
            im = ImageChops.multiply(im, Image.new("RGB", im.size, CARD))
        im.save(OUT / name, optimize=True)
        print(f"{name}: {im.size[0]} x {im.size[1]}")


if __name__ == "__main__":
    main()
