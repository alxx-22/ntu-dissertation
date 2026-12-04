// build_deck.js - the 7-slide PowerPoint for the presentation on Monday 7 December 2026.
//
// Same look as the 23 November deck (navy and paper, orange labels, cards). Slides 1-7 are the talk
// (10 minutes); slides 8-11 are backups for questions. Speaker notes carry what to say and the timings.
// Numbers come from the outputs' summary.md files (see "outline - 7 slides.md").
//
// Run from the Dissertation folder, after make_assets.py (needs pptxgenjs: npm install pptxgenjs):
//   NODE_PATH=<folder with node_modules> node presentation/deck/build_deck.js <path to the pptx skill's apply_theme.js>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = "presentation/Nottingham buses against random graphs - 7 slides.pptx";
const A = (f) => path.join("presentation/deck/assets", f);
const THEME = {
  name: "Nottingham buses",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "14213D", lt1: "FCFCFA", dk2: "4A5568", lt2: "F2EFE8",
    accent1: "B4491A", accent2: "2A78D6", accent3: "EB6834", accent4: "1BAF7A", accent5: "F4A06B", accent6: "5F6673",
    hlink: "2A78D6", folHlink: "6250D6",
  },
};
const HEX = THEME.colors;
const SOFT_ON_NAVY = "C9D3E3";
const HAIRLINE = "E2DED5";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.author = "[Your name]";
pres.title = "Nottingham's bus network against random graphs";
const C = pres.SchemeColor;

// ------------------------------------------------------------------ layouts
pres.defineSlideMaster({
  title: "COVER",
  background: { color: HEX.dk1 },
  objects: [
    { placeholder: { options: { name: "eyebrow", type: "body", align: "left", x: 0.6, y: 0.8, w: 7.2, h: 0.35, fontSize: 12, bold: true, color: C.accent5, charSpacing: 2, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", align: "left", x: 0.6, y: 1.25, w: 6.9, h: 2.5, fontSize: 44, bold: true, color: C.background2, margin: 0, valign: "top", lineSpacingMultiple: 0.95 }, text: "" } },
    { placeholder: { options: { name: "subtitle", type: "body", align: "left", x: 0.6, y: 3.85, w: 6.5, h: 0.9, fontSize: 20, color: SOFT_ON_NAVY, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "byline", type: "body", align: "left", x: 0.6, y: 6.2, w: 7.5, h: 0.4, fontSize: 14, color: SOFT_ON_NAVY, margin: 0, valign: "top" }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: HEX.lt2 },
  objects: [
    { placeholder: { options: { name: "eyebrow", type: "body", align: "left", x: 0.6, y: 0.36, w: 10, h: 0.3, fontSize: 12, bold: true, color: C.accent1, charSpacing: 2, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", align: "left", x: 0.6, y: 0.66, w: 12.13, h: 0.7, fontSize: 32, bold: true, color: C.text1, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "source", type: "body", align: "left", x: 1.05, y: 7.0, w: 11.68, h: 0.3, fontSize: 10, color: C.accent6, margin: 0, valign: "top" }, text: "" } },
  ],
  slideNumber: { x: 0.6, y: 7.0, w: 0.4, h: 0.3, fontSize: 10, color: C.accent6, margin: 0 },
});
pres.defineSlideMaster({
  title: "DARK",
  background: { color: HEX.dk1 },
  objects: [
    { placeholder: { options: { name: "eyebrow", type: "body", align: "left", x: 0.6, y: 0.36, w: 10, h: 0.3, fontSize: 12, bold: true, color: C.accent5, charSpacing: 2, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", align: "left", x: 0.6, y: 0.66, w: 12.13, h: 0.7, fontSize: 32, bold: true, color: C.background2, margin: 0, valign: "top" }, text: "" } },
  ],
  slideNumber: { x: 0.6, y: 7.0, w: 0.4, h: 0.3, fontSize: 10, color: SOFT_ON_NAVY, margin: 0 },
});

// ------------------------------------------------------------------ helpers
function card(slide, name, x, y, w, h) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    objectName: name, x, y, w, h, rectRadius: 0.08,
    fill: { color: C.background1 }, line: { color: HAIRLINE, width: 0.75 },
    shadow: { type: "outer", color: HEX.dk1, opacity: 0.08, blur: 6, offset: 1, angle: 90 },
  });
}
// a picture fitted inside a box, keeping its aspect ratio, centred
function picture(slide, name, file, px, py, x, y, w, h, align = "center") {
  const r = px / py;
  let iw = w, ih = w / r;
  if (ih > h) { ih = h; iw = h * r; }
  const ix = align === "left" ? x : x + (w - iw) / 2;
  slide.addImage({ objectName: name, path: A(file), x: ix, y: y + (h - ih) / 2, w: iw, h: ih });
  return { x: ix, y: y + (h - ih) / 2, w: iw, h: ih };
}
// a big number with a short label under it
function stat(slide, name, x, y, w, big, label, opts = {}) {
  slide.addText(big, { objectName: name + " number", isTextBox: true, x, y, w, h: opts.bigH || 0.62, fontSize: opts.size || 34, bold: true, color: opts.color || C.text1, margin: 0, valign: "bottom", fit: "none" });
  slide.addText(label, { objectName: name + " label", isTextBox: true, x, y: y + (opts.bigH || 0.62) + 0.05, w, h: opts.labelH || 0.62, fontSize: opts.labelSize || 13, color: opts.labelColor || C.text2, margin: 0, valign: "top" });
}
function texts(slide, name, x, y, w, h, runs, opts = {}) {
  slide.addText(runs, { objectName: name, isTextBox: true, x, y, w, h, fontSize: 14, color: C.text2, margin: 0, valign: "top", paraSpaceAfter: 6, ...opts });
}
const sup = (t) => ({ text: t, options: { superscript: true } });
const b = (t, extra = {}) => ({ text: t, options: { bold: true, color: C.text1, ...extra } });
const t = (s, extra = {}) => ({ text: s, options: extra });

// ================================================================== the talk
pres.addSection({ title: "Talk (10 minutes)" });

// 1. cover ----------------------------------------------------------
{
  const s = pres.addSlide({ masterName: "COVER", sectionTitle: "Talk (10 minutes)" });
  s.addImage({ objectName: "network backdrop", path: A("cover_network.png"), x: 0, y: 0, w: 13.333, h: 7.5 });
  s.addText("MATH30324 · FINAL-YEAR PROJECT · PRESENTATION", { placeholder: "eyebrow" });
  s.addText("Nottingham's bus network against random graphs", { placeholder: "title" });
  s.addText("What is special about its paths, its communities and the places it serves?", { placeholder: "subtitle" });
  s.addText("[Your name]  ·  Supervisor: [supervisor's name]  ·  7 December 2026", { placeholder: "byline" });
  s.addText("Data: Nottingham City Transport's open timetable (GTFS) for Wednesday 25 November 2026: 4,966 bus trips on 95 routes.", {
    objectName: "data line", isTextBox: true, x: 0.6, y: 6.62, w: 7.6, h: 0.35, fontSize: 11, color: SOFT_ON_NAVY, margin: 0, valign: "top" });
  s.addNotes([
    "About 45 seconds.",
    "Every weekday Nottingham City Transport runs about 5,000 bus trips on 95 routes. Turn the timetable into a graph and you can ask which of its features are special.",
    "To know what is special, you need something to compare it with: random graphs that keep only the network's size, or only every stop's number of links. That comparison runs through the whole talk: first paths and robustness, then communities, then whether the communities follow where people work.",
  ].join("\n\n"));
}

// 2. from timetable to weighted graph -------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Talk (10 minutes)" });
  s.addText("THE GRAPH", { placeholder: "eyebrow" });
  s.addText("From timetable to weighted graph", { placeholder: "title" });
  stat(s, "stops", 0.6, 1.6, 4.1, "1,496", "stops (vertices): the two sides of a road count as one stop", { labelH: 0.45 });
  stat(s, "bus links", 0.6, 2.8, 4.1, "1,911", "bus links: consecutive stops on a trip (2,670 one-way)", { labelH: 0.45 });
  stat(s, "walk links", 0.6, 4.0, 4.1, "10,088", "walking links: stops up to 10 minutes apart on foot (800 m)", { labelH: 0.45 });
  texts(s, "weights", 0.6, 5.25, 4.1, 1.55, [
    b("Weights. "), t("A bus link gets the scheduled minutes between the stops; a walking link, the walking time. The timetable rounds to whole minutes, so 26% of links showed 0 s. Spreading each trip's minutes along the road fixes this (0.3% under 10 s).", { breakLine: true }),
    b("Mean journey between two stops: "), t("39 min by bus, 34 min with walking."),
  ], { fontSize: 13 });
  card(s, "figure card", 5.05, 1.6, 7.68, 5.2);
  picture(s, "weighted graph, city centre", "weighted_graph.png", 2800, 1710, 5.2, 1.72, 7.38, 4.55);
  s.addText("Nottingham city centre: bus links in NCT route colours, walking links grey.", {
    objectName: "figure caption", isTextBox: true, x: 5.3, y: 6.33, w: 7.2, h: 0.35, fontSize: 11, color: C.accent6, margin: 0, valign: "top" });
  s.addText("NCT GTFS timetable, Wed 25 Nov 2026. Walking distances along OpenStreetMap paths: © OpenStreetMap contributors (ODbL).", { placeholder: "source" });
  s.addNotes([
    "About 1 minute 30.",
    "A vertex is a stop. The two sides of a road count as one stop: points with the same name within 200 metres are merged, which gives 1,496 stops.",
    "An edge joins consecutive stops on a trip: 1,911 links, or 2,670 if you keep the direction.",
    "Each bus link is weighted by its scheduled time. The timetable only gives whole minutes, so a quarter of links came out as zero seconds; I spread each trip's minutes along the road distance, which leaves 0.3% under 10 seconds.",
    "Walking links join stops up to 10 minutes apart on foot, measured along OpenStreetMap paths: 10,088 of them.",
    "With these weights the mean journey between two stops is 39 minutes by bus, and 34 if you can also walk.",
  ].join("\n\n"));
}

// 3. random graphs (the maths) ----------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Talk (10 minutes)" });
  s.addText("THE MATHS", { placeholder: "eyebrow" });
  s.addText("Random graphs to compare with", { placeholder: "title" });
  card(s, "figure card", 0.6, 1.55, 12.13, 3.55);
  picture(s, "three random graph models", "random_graphs.png", 3600, 1400, 0.75, 1.62, 11.83, 3.41);
  const cols = [
    ["Erdős–Rényi G(n, m)", [
      t("Keeps only the size: n = 1,496 stops and m = 1,911 links. Every graph with that n and m is equally likely, so the mean degree (2.55) matches the real network.")]],
    ["Configuration model: stub matching", [
      t("ν = Σk(k−1) / Σk = 1.95. Self-loops ≈ Poisson(ν/2) and double links ≈ Poisson(ν²/4), so P(simple) ≈ e"), sup("−ν/2 − ν²/4"),
      t(" = 0.146. "), b("20,000 runs: 0.148."), t(" In P-space ν = 111, so P(simple) ≈ 10"), sup("−1,369"), t(".")]],
    ["Configuration model: edge swaps", [
      t("Each swap keeps every degree. The chain is symmetric, so its long-run distribution is uniform over the simple graphs with these degrees. 10m swaps per sample, 10 samples.")]],
  ];
  cols.forEach(([head, runs], i) => {
    const x = 0.6 + i * 4.13;
    texts(s, "maths " + (i + 1), x, 5.27, 3.87, 1.6, [b(head, { breakLine: true }), ...runs], { fontSize: 13, paraSpaceAfter: 3 });
  });
  s.addText("Erdős and Rényi (1959); Molloy and Reed (1995); van der Hofstad (2017), ch. 7; Fosdick et al. (2018).", { placeholder: "source" });
  s.addNotes([
    "About 1 minute 45. This is the maths slide.",
    "G(n, m) picks one graph from all graphs with n vertices and m edges, each equally likely. It keeps only the size: the same 1,496 stops and 1,911 links.",
    "The configuration model keeps every vertex's degree. Stub matching cuts every edge into two half-edges and rejoins the half-edges at random. That can make self-loops (a loop on one stop) and double links (a loop through two stops). For large graphs their numbers are approximately Poisson, with means ν/2 and ν²/4, where ν = Σk(k−1)/Σk. Here ν = 1.95, which predicts no loops at all in 14.6% of matchings; 20,000 simulations give 14.8%.",
    "If asked about P-space (stops joined when one route serves both): there ν = 111, so a simple graph turns up about once in 10^1,369 tries, and only swaps work.",
    "The Markov-chain method swaps the ends of two edges and rejects any swap that makes a loop or a double link. Every degree is kept. The chain is symmetric, so its long-run distribution is uniform over the simple graphs with these degrees. I take 10 samples, each after 10 m swaps, and run every test on each.",
  ].join("\n\n"));
}

// 4. real against random: paths and robustness --------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Talk (10 minutes)" });
  s.addText("RESULT 1 · PATHS AND ROBUSTNESS", { placeholder: "eyebrow" });
  s.addText("Long, clustered and fragile, unlike random graphs", { placeholder: "title" });
  card(s, "figure card", 0.6, 1.55, 8.55, 5.25);
  picture(s, "eight measures, real against random", "battery.png", 2600, 1170, 0.72, 1.7, 8.31, 4.4);
  s.addText("Black line: the real network. Dots: 10 samples each of G(n, m), the configuration model by swaps, and by stub matching.", {
    objectName: "figure caption", isTextBox: true, x: 0.85, y: 6.17, w: 8.1, h: 0.5, fontSize: 11, color: C.accent6, margin: 0, valign: "top" });
  stat(s, "paths", 9.45, 1.55, 3.28, "33.5 vs 7.5", "stops on a mean shortest path, against G(n, m) (configuration 9.9)", { size: 30, labelH: 0.5 });
  stat(s, "clustering", 9.45, 2.85, 3.28, "≈ 100 ×", "the clustering of random graphs (0.107 against 0.001)", { size: 30, labelH: 0.5 });
  stat(s, "robustness", 9.45, 4.15, 3.28, "11% vs 29%", "of stops lost at random before the network halves (theory 29%)", { size: 30, labelH: 0.5 });
  texts(s, "P-space note", 9.45, 5.55, 3.28, 1.25, [
    b("Stops sharing a route (P-space): "), t("1.67 changes on average; paths only 1.36 × random, clustering 16 × random. A small world."),
  ], { fontSize: 13 });
  s.addText("Same degrees, different behaviour: the difference is geography. Theory: Molloy and Reed (1995); small worlds: Watts and Strogatz (1998).", { placeholder: "source" });
  s.addNotes([
    "About 2 minutes.",
    "On every measure the real network is far from both random models. Mean paths are 33.5 stops against 7.5 for G(n, m) and 9.9 for the configuration model: 3.4 to 4.5 times longer. Clustering is about 100 times higher. One link carries 23% of all shortest paths (by travel time), against 3 to 6% in random graphs.",
    "Robustness: half the network is cut off after 11% of stops fail at random, against 29% for the rewired copies, and configuration-model theory predicts the rewired value exactly. The degrees are the same, so the difference is geography: the network is long chains along roads.",
    "Join stops that share a route instead (P-space) and it becomes a small world: 1.67 changes on average, paths close to random, with clustering 16 times higher.",
  ].join("\n\n"));
}

// 5. communities and the quotient graph -----------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Talk (10 minutes)" });
  s.addText("RESULT 2 · COMMUNITIES", { placeholder: "eyebrow" });
  s.addText("Strong communities, and the communities as one graph", { placeholder: "title" });
  card(s, "communities card", 0.6, 1.55, 4.55, 5.25);
  picture(s, "Louvain communities", "louvain_map.png", 1200, 1370, 0.72, 1.65, 4.31, 5.05);
  card(s, "quotient card", 5.35, 1.55, 4.75, 5.25);
  picture(s, "quotient graph", "quotient_bus.png", 1800, 1600, 5.47, 1.65, 4.51, 4.6);
  s.addText("Each community becomes one vertex; darker = bigger share of Q.", {
    objectName: "quotient caption", isTextBox: true, x: 5.55, y: 6.3, w: 4.4, h: 0.4, fontSize: 11, color: C.accent6, margin: 0, valign: "top" });
  texts(s, "modularity", 10.35, 1.55, 2.38, 0.9, [
    b("Q = Σ", { color: C.text1 }), t("c", { subscript: true, bold: true, color: C.text1 }),
    b(" [ l"), t("c", { subscript: true, bold: true, color: C.text1 }), b("/m − (d"), t("c", { subscript: true, bold: true, color: C.text1 }), b("/2m)² ]", { breakLine: true }),
    t("links inside minus the share expected by chance", { fontSize: 11 }),
  ], { fontSize: 14 });
  stat(s, "real Q", 10.35, 2.45, 2.38, "0.93", "Louvain, 34 communities (Leiden 0.93, 37; agreement NMI 0.89)", { size: 30, labelH: 0.75, labelSize: 12 });
  stat(s, "random Q", 10.35, 3.9, 2.38, "0.71–0.77", "random graphs, where the two methods disagree (NMI 0.53–0.59)", { size: 26, labelH: 0.75, labelSize: 12 });
  texts(s, "quotient facts", 10.35, 5.35, 2.38, 1.45, [
    b("Quotient graph: "), t("34 vertices, 54 edges. Self-loops keep Q exactly (0.9274); the city centre is the hub; every merge lowers Q."),
  ], { fontSize: 12 });
  s.addText("Louvain: Blondel et al. (2008). Leiden: Traag et al. (2019). Modularity: Newman and Girvan (2004).", { placeholder: "source" });
  s.addNotes([
    "About 1 minute 45.",
    "Modularity Q is the share of links inside groups minus the share you would expect by chance with the same degrees. Louvain finds 34 communities with Q = 0.927; Leiden finds 37 with 0.929, and the two agree closely (NMI 0.89). On random graphs they disagree (NMI about 0.55), because there is no real structure to find, and the best they reach is Q = 0.71 to 0.77. With 10-minute walks added, neighbouring communities merge into 22 (NMI 0.79 with the bus-only ones). The directed network gives Q = 0.916.",
    "Right: the quotient graph. Each community becomes one vertex, the edge between two communities is weighted by the number of bus links between them, and a self-loop holds the links inside. Each vertex then has strength d_c and the total weight is still m, so the quotient graph has exactly the same modularity, 0.9274. The city centre is the hub (betweenness 0.39), and merging any two neighbouring communities would lower Q, so the partition is a local optimum. This is exactly the step Louvain repeats: in one run its levels went 1,496 stops, 576, 217, 74, then 37 groups (the best of 20 runs ends at 34).",
    "If asked: the merge gain is ΔQ = e_cd/m − d_c d_d/(2m²). It depends on m, the size of the whole network, which is the mechanism behind modularity's resolution limit (Fortunato and Barthélemy 2007).",
  ].join("\n\n"));
}

// 6. do the communities follow where people work? ---------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Talk (10 minutes)" });
  s.addText("RESULT 3 · REGIONS", { placeholder: "eyebrow" });
  s.addText("Do the communities follow where people work?", { placeholder: "title" });
  card(s, "destinations card", 0.6, 1.55, 5.15, 5.25);
  picture(s, "official destinations", "destinations_map.png", 2060, 1930, 0.7, 1.62, 4.95, 4.62);
  s.addText("36 destinations: the census workplace zones with at least 750 commuters, coloured by the ONS workplace classification.", {
    objectName: "destinations caption", isTextBox: true, x: 0.8, y: 6.27, w: 4.75, h: 0.48, fontSize: 11, color: C.accent6, margin: 0, valign: "top" });
  card(s, "regions card", 5.95, 1.55, 6.78, 3.05);
  picture(s, "catchments, communities, k-means", "regions_panels.png", 3600, 1500, 6.05, 1.62, 6.58, 2.9);
  stat(s, "Q catchments", 5.95, 4.75, 2.1, "0.83", "Q: each stop joins the destination it reaches soonest", { size: 30, labelH: 0.75, labelSize: 12 });
  stat(s, "Q kmeans", 8.3, 4.75, 2.1, "0.87", "Q: 36 plain distance clusters (k-means)", { size: 30, labelH: 0.75, labelSize: 12 });
  stat(s, "Q communities", 10.65, 4.75, 2.08, "0.93", "Q: the bus network's own 34 communities", { size: 30, labelH: 0.75, labelSize: 12 });
  texts(s, "message", 5.95, 6.25, 6.78, 0.6, [
    b("Communities follow geography, not destinations: "), t("they match the catchments no better than k-means (NMI 0.73 against 0.74)."),
  ], { fontSize: 13 });
  s.addText("Source: ONS, 2011 Census (WP703EW, workplace zones, COWZ), OGL v3.0. Contains OS data © Crown copyright and database right. Names: © OpenStreetMap contributors.", { placeholder: "source" });
  s.addNotes([
    "About 1 minute 30.",
    "Do the communities follow where people go? For the destinations I used official data only: the 2011 Census workplace zones from the ONS. The census counts everyone who works in each zone and how they travel there, and the ONS classifies each zone as, for example, healthcare, large scale education, offices or retail.",
    "One rule picks the destinations: a workplace zone with at least 750 commuters, which is a single big site or a dense block of jobs; touching zones are merged. That gives 36 destinations, including QMC and University Park, City Hospital, the city-centre offices, Victoria Centre, NTU's campuses and the business parks. They take 28% of commuters and 32% of bus commuters near the network.",
    "Each stop joins the destination it reaches soonest by bus and walking. These catchments score Q = 0.83. But 36 plain k-means regions score 0.87, and both agree with the communities equally (NMI 0.73 against 0.74). The same holds for any threshold from 500 to 1,500 commuters. So the communities are about geography, not destinations.",
    "If asked why the panel says 34 catchments: the two destinations in Loughborough are no stop's nearest, so 34 of the 36 get stops. k-means uses 36 regions, so it is not helped by having fewer parts.",
    "If asked why 2011: the 2021 census was taken during a lockdown, so the ONS advises care with its travel-to-work data. Workplace data count workers, not students, so campuses appear through their staff.",
  ].join("\n\n"));
}

// 7. what it shows and what comes next ------------------------------------------
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Talk (10 minutes)" });
  s.addText("TAKE-HOME AND PLAN", { placeholder: "eyebrow" });
  s.addText("What it shows, and what comes next", { placeholder: "title" });
  const points = [
    "Stop to stop, the network is long, chain-like and clustered, far from random graphs with the same size or degrees. The difference is geography.",
    "Its communities are real (Q 0.93 against 0.71–0.77 for random graphs) and mostly geographic: regions around where people work do no better than plain distance.",
    "Route to route it is a small world: 1.67 changes on average.",
  ];
  points.forEach((p, i) => {
    const y = 1.75 + i * 1.55;
    s.addText(String(i + 1), { objectName: `point ${i + 1} number`, isTextBox: true, x: 0.6, y, w: 0.55, h: 0.7, fontSize: 36, bold: true, color: C.accent5, margin: 0, valign: "top" });
    s.addText(p, { objectName: `point ${i + 1}`, isTextBox: true, x: 1.25, y: y + 0.05, w: 5.6, h: 1.3, fontSize: 16, color: C.background2, margin: 0, valign: "top" });
  });
  // plan: a dated timeline
  s.addText("NEXT", { objectName: "plan heading", isTextBox: true, x: 7.55, y: 1.65, w: 4, h: 0.35, fontSize: 12, bold: true, color: C.accent5, charSpacing: 2, margin: 0 });
  const plan = [
    ["Dec–Jan", "Add the NET tram as a second layer: how many journeys get faster, and how much more robust is it?"],
    ["January", "Time of day, and waiting times at changes, so a change costs minutes"],
    ["Jan–Feb", "Write up the proofs: Poisson loop counts, the uniform swap chain, why the quotient graph keeps Q"],
    ["February", "Weight the destinations by jobs; the hierarchy of quotient graphs"],
    ["5 Mar · 14 Apr", "Poster · dissertation"],
  ];
  s.addShape(pres.shapes.LINE, { objectName: "timeline line", x: 7.68, y: 2.29, w: 0, h: 0.9 * (plan.length - 1), line: { color: SOFT_ON_NAVY, width: 1 } });   // dot centre to dot centre
  plan.forEach(([when, what], i) => {
    const y = 2.15 + i * 0.9;
    s.addShape(pres.shapes.OVAL, { objectName: `timeline dot ${i + 1}`, x: 7.6, y: y + 0.06, w: 0.16, h: 0.16, fill: { color: i === plan.length - 1 ? C.accent5 : C.background2 }, line: { color: HEX.dk1, width: 0 } });
    s.addText(when, { objectName: `plan ${i + 1} when`, isTextBox: true, x: 7.95, y, w: 1.45, h: 0.3, fontSize: 13, bold: true, color: C.accent5, margin: 0, valign: "top" });
    s.addText(what, { objectName: `plan ${i + 1}`, isTextBox: true, x: 9.45, y, w: 3.3, h: 0.8, fontSize: 13, color: C.background2, margin: 0, valign: "top" });
  });
  s.addText("Thank you. Questions?", { objectName: "closing", isTextBox: true, x: 0.6, y: 6.55, w: 5, h: 0.4, fontSize: 16, color: SOFT_ON_NAVY, margin: 0 });
  s.addNotes([
    "About 45 seconds.",
    "Three things to remember. One: stop to stop, the network is long, chain-like and clustered, far from random graphs with the same size or degrees, and the difference is geography. Two: its communities are real, and mostly geographic. Three: route to route it is a small world.",
    "Next: the NET tram as a second layer, then time of day and waiting times. In parallel, writing up the proofs: the Poisson loop counts, why the swap chain samples uniformly, why the quotient graph keeps Q, and the resolution limit. Poster on 5 March, dissertation on 14 April.",
  ].join("\n\n"));
}

// ================================================================== backups
pres.addSection({ title: "Backup slides" });
function backup(title, eyebrow, file, px, py, text, source, notes) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Backup slides" });
  s.addText(eyebrow, { placeholder: "eyebrow" });
  s.addText(title, { placeholder: "title" });
  card(s, "figure card", 0.6, 1.55, 8.3, 5.25);
  picture(s, title, file, px, py, 0.72, 1.67, 8.06, 5.01);
  texts(s, "text", 9.2, 1.6, 3.53, 5.1, text, { fontSize: 14, paraSpaceAfter: 10 });
  s.addText(source, { placeholder: "source" });
  s.addNotes(notes);
  return s;
}
backup("Which links matter?", "BACKUP · CENTRALITY", "edge_betweenness.png", 2400, 1800, [
  b("Edge betweenness: "), t("the share of all shortest paths that use a link.", { breakLine: true }),
  b("By travel time: "), t("the busiest link carries 23% of shortest paths, against 3% in G(n, m) and 5–6% in the configuration models.", { breakLine: true }),
  b("By road distance (map): "), t("each of the four links from Victoria Centre to Trent Bridge carries a quarter of all shortest paths. Everything between north and south has to cross the river."),
], "Map: shortest paths by road distance. Random graphs: shortest paths in minutes, with the real link times in a random order.",
"If asked which links matter: the corridor from Victoria Centre to the Trent crossing. By road distance its four links each carry 25 to 27% of all shortest paths; by travel time the busiest link carries 23%, against 3% in G(n, m) and 5 to 6% in the configuration models, which get the real link times in a random order.");
backup("P-space is a small world", "BACKUP · ONE SPACE, TWO SPACES", "small_world.png", 1440, 960, [
  b("L-space: "), t("stops joined when consecutive on a trip (1,911 links). Paths 4.4 × random, clustering 100 × random: not a small world.", { breakLine: true }),
  b("P-space: "), t("stops joined when one route serves both (60,116 links; each route is a clique). Paths 1.36 × random, clustering 16 × random: a small world. A path of k links means k − 1 changes.", { breakLine: true }),
  t("Against random route assignments that keep every route's length: paths 1.37 ×, clustering 1.24 ×."),
], "L-space and P-space: von Ferber et al. (2009). Small worlds: Watts and Strogatz (1998).",
"If the supervisor's 'one space, two space' meant L-space and P-space: this is the same comparison in P-space. Only swaps work there, because stub matching essentially never gives a simple graph (P ≈ 10^-1,369).");
backup("Random failures: real against theory", "BACKUP · ROBUSTNESS", "robustness.png", 1300, 840, [
  b("Random failures: "), t("remove stops at random and track the largest connected piece.", { breakLine: true }),
  t("Real network: halves after 11% of stops are removed.", { breakLine: true }),
  t("Rewired copies (same degrees): about 29%, exactly what configuration-model theory predicts from κ = Σk² / Σk = 2.95, with collapse at f"),
  t("c", { subscript: true }), t(" = 1 − 1/(κ − 1) = 0.49."),
], "Theory: Molloy and Reed (1995).",
"If asked about robustness: the theory is right for random graphs with these degrees; the real network is more fragile because of its chains along roads.");

// references
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Backup slides" });
  s.addText("REFERENCES", { placeholder: "eyebrow" });
  s.addText("References", { placeholder: "title" });
  const refs = [
    "Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', Journal of Statistical Mechanics, P10008.",
    "Erdős, P. and Rényi, A. (1959) 'On random graphs I', Publicationes Mathematicae Debrecen, 6, pp. 290–297.",
    "Fortunato, S. and Barthélemy, M. (2007) 'Resolution limit in community detection', PNAS, 104(1), pp. 36–41.",
    "Fosdick, B. K., Larremore, D. B., Nishimura, J. and Ugander, J. (2018) 'Configuring random graph models with fixed degree sequences', SIAM Review, 60(2), pp. 315–355.",
    "Molloy, M. and Reed, B. (1995) 'A critical point for random graphs with a given degree sequence', Random Structures & Algorithms, 6(2–3), pp. 161–180.",
    "Newman, M. E. J. and Girvan, M. (2004) 'Finding and evaluating community structure in networks', Physical Review E, 69, 026113.",
    "Traag, V. A., Waltman, L. and van Eck, N. J. (2019) 'From Louvain to Leiden: guaranteeing well-connected communities', Scientific Reports, 9, 5233.",
    "van der Hofstad, R. (2017) Random Graphs and Complex Networks, Volume 1. Cambridge University Press.",
    "von Ferber, C., Holovatch, T., Holovatch, Yu. and Palchykov, V. (2009) 'Public transport networks: empirical analysis and modeling', European Physical Journal B, 68, pp. 261–275.",
    "Watts, D. J. and Strogatz, S. H. (1998) 'Collective dynamics of \"small-world\" networks', Nature, 393, pp. 440–442.",
    "Data: Nottingham City Transport GTFS timetable (25 Nov 2026); Office for National Statistics, 2011 Census (WP703EW; workplace zones; Classification of Workplace Zones), Open Government Licence v3.0; © OpenStreetMap contributors (ODbL).",
  ];
  s.addText(refs.map((r, i) => ({ text: r, options: { breakLine: i < refs.length - 1 } })), {
    objectName: "reference list", isTextBox: true, x: 0.6, y: 1.55, w: 12.13, h: 5.3, fontSize: 12, color: C.text2, margin: 0, valign: "top", paraSpaceAfter: 5 });
  s.addNotes("CHECK EVERY REFERENCE before the talk: none has been verified against the original (authors, year, title, journal, pages).");
}

// ------------------------------------------------------------------ write, then apply the theme colours
(async () => {
  await pres.writeFile({ fileName: OUT });
  const applyThemePath = process.argv[2];
  if (applyThemePath) {
    const { applyTheme } = require(path.resolve(applyThemePath));
    await applyTheme(OUT, THEME);
  } else {
    console.warn("No apply_theme.js given: scheme colours will show Office's stock palette.");
  }
  console.log("wrote " + OUT);
})();
