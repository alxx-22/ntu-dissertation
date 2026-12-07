// build_deck.js - the 9-slide PowerPoint for the presentation on Monday 7 December 2026.
//
// Same look as the 23 November deck (navy and paper, orange labels, cards). Slides 1-9 are the talk (10 minutes,
// about a minute a slide): a high-level first look (the graph, its shape, which stops matter, central against busy),
// then the maths (random graphs), the two results and what comes next. Slides 10 and 11 are what's next (communities
// with walking and commuting; the quotient graph), and slide 12 has the references. Other backups are switched off
// (ALL_BACKUPS, below).
// Speaker notes carry what to say and the timings.
//
// Formulas are LaTeX, typeset by make_equations.js from equations.js into assets/eq_*.png.
// Numbers come from the outputs' summary.md files; the charts read outputs/basics/results.json,
// outputs/null_models/results.json and outputs/colour_lines/results.json directly.
//
// Run from the Dissertation folder, after make_assets.py and make_equations.js (needs pptxgenjs):
//   NODE_PATH=<folder with node_modules> node presentation/deck/build_deck.js <path to the pptx skill's apply_theme.js>
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = "presentation/Nottingham buses against random graphs - 9 slides.pptx";
const A = (f) => path.join("presentation/deck/assets", f);
const BASICS = JSON.parse(fs.readFileSync("outputs/basics/results.json", "utf8"));
const NULLS = JSON.parse(fs.readFileSync("outputs/null_models/results.json", "utf8")).battery;
const LINES = JSON.parse(fs.readFileSync("outputs/colour_lines/results.json", "utf8"));
const EQS = JSON.parse(fs.readFileSync(A("equations.json"), "utf8"));
const EQ_SRC = require(path.resolve("presentation/deck/equations.js"));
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
const GREY_BAR = "A3B1C4";   // the analysis figures' grey for "other" series
const PALE_BAR = "D5D9DF";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.author = "[Your name]";
pres.title = "Nottingham's bus network against random graphs";
pres.subject = "MATH30324 Project and Professional Skills: presentation";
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
// a LaTeX formula (typeset by make_equations.js) at a font size in points; left-aligned at x, or centred in opts.w
function eq(slide, key, x, y, pt, opts = {}) {
  const e = EQS[key];
  const s = pt / 72 / e.em;   // inches per pixel
  const w = e.w * s, h = e.h * s;
  const ix = opts.w ? x + (opts.w - w) / 2 : x;
  slide.addImage({ objectName: "formula: " + key, path: A(e.file), x: ix, y, w, h, altText: EQ_SRC[key].alt });
  return { x: ix, y, w, h };
}
// a big number with a short label under it
function stat(slide, name, x, y, w, big, label, opts = {}) {
  slide.addText(big, { objectName: name + " number", isTextBox: true, x, y, w, h: opts.bigH || 0.62, fontSize: opts.size || 34, bold: true, color: opts.color || C.text1, margin: 0, valign: "bottom", fit: "none" });
  slide.addText(label, { objectName: name + " label", isTextBox: true, x, y: y + (opts.bigH || 0.62) + 0.05, w, h: opts.labelH || 0.62, fontSize: opts.labelSize || 13, color: opts.labelColor || C.text2, margin: 0, valign: "top" });
}
function texts(slide, name, x, y, w, h, runs, opts = {}) {
  slide.addText(runs, { objectName: name, isTextBox: true, x, y, w, h, fontSize: 14, color: C.text2, margin: 0, valign: "top", paraSpaceAfter: 6, ...opts });
}
function caption(slide, name, text, x, y, w, h) {
  slide.addText(text, { objectName: name, isTextBox: true, x, y, w, h, fontSize: 11, color: C.accent6, margin: 0, valign: "top" });
}
const sup = (s, extra = {}) => ({ text: s, options: { superscript: true, ...extra } });
// Subscripts sit 25% below the line, PowerPoint's own setting (pptxgenjs's "subscript" uses 40%, which pushes the next line down).
// pptxgenjs writes baseline × 50 into the file, so -500 is -25%.
const sub = (s, extra = {}) => ({ text: s, options: { baseline: -500, ...extra } });
const b = (s, extra = {}) => ({ text: s, options: { bold: true, color: C.text1, ...extra } });
const t = (s, extra = {}) => ({ text: s, options: extra });
// chart text in the theme's body font, quiet axes
const CHART_TEXT = { catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", titleFontFace: "+mn-lt" };
// a one-series bar chart, one colour per bar, values printed on the bars
function bars(slide, name, labels, values, colours, x, y, w, h, opts = {}) {
  slide.addChart(pres.charts.BAR, [{ name, labels, values }], {
    objectName: name, x, y, w, h, ...CHART_TEXT,
    barDir: opts.barDir || "col", barGapWidthPct: opts.gap || 50, chartColors: colours, catAxisOrientation: opts.barDir === "bar" ? "maxMin" : "minMax",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: opts.format || "0.0", dataLabelColor: HEX.dk1, dataLabelFontSize: 11, dataLabelFontBold: true,
    showTitle: !!opts.title, title: opts.title || "", titleFontSize: 12, titleColor: HEX.dk1, titleBold: true,
    showLegend: false, catAxisLabelColor: HEX.dk2, catAxisLabelFontSize: opts.labelSize || 10, catAxisLineShow: true, catAxisLineColor: "C3C2B7",
    valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: opts.max, valGridLine: { style: "none" }, catGridLine: { style: "none" },
  });
}
const notes = (...paras) => paras.join("\n\n");

// ================================================================== the talk
const TALK = "Talk (10 minutes)";
pres.addSection({ title: TALK });

// 1. cover ----------------------------------------------------------
{
  const s = pres.addSlide({ masterName: "COVER", sectionTitle: TALK });
  s.addImage({ objectName: "network backdrop", path: A("cover_network.png"), x: 0, y: 0, w: 13.333, h: 7.5 });
  s.addText("MATH30324 · FINAL-YEAR PROJECT · PRESENTATION", { placeholder: "eyebrow" });
  s.addText("Nottingham's bus network against random graphs", { placeholder: "title" });
  s.addText("Which of its features are special, and do its communities follow NCT's colour lines?", { placeholder: "subtitle" });
  s.addText("[Your name]  ·  Supervisor: [supervisor's name]  ·  7 December 2026", { placeholder: "byline" });
  s.addText("Data: Nottingham City Transport's open timetable (GTFS) for Wednesday 25 November 2026: 4,966 bus trips on 95 routes.", {
    objectName: "data line", isTextBox: true, x: 0.6, y: 6.62, w: 7.6, h: 0.35, fontSize: 11, color: SOFT_ON_NAVY, margin: 0, valign: "top" });
  s.addNotes(notes(
    "About 25 seconds.",
    "Every weekday Nottingham City Transport runs about 5,000 bus trips on 95 routes. I turn the timetable into a graph and ask two questions. Which of its features are special, compared with random graphs? And do its communities follow NCT's colour lines?",
    "First a high-level look at the network, then the maths, then two results and what comes next.",
  ));
}

// 2. from timetable to graph ------------------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("THE DATA · FROM TIMETABLE TO GRAPH", { placeholder: "eyebrow" });
  s.addText("From a bus timetable to a weighted graph", { placeholder: "title" });
  card(s, "map card", 0.6, 1.55, 3.95, 5.3);
  picture(s, "the network in NCT route colours", "map_routes.png", 1840, 2160, 0.7, 1.63, 3.75, 4.6);
  caption(s, "map caption", "The whole network: 95 routes in NCT's own colours; thicker = more buses.", 0.78, 6.3, 3.6, 0.45);
  const steps = [
    ["1,964", "stops (vertices). Points with the same name within 35 m, about the median gap between such points, are\u00A0one\u00A0stop", C.text1],
    ["2,474", "links (edges): consecutive stops on any trip. Undirected, though 91% are served one way only", C.text1],
    ["minutes", "each link's weight: its scheduled time, with the timetable's whole minutes spread along the road", C.text1],
    ["16,334", "walking links between stops up to 10 minutes apart on foot: built, and the next layer to add", C.accent1],
  ];
  steps.forEach(([big, label, colour], i) => stat(s, "step " + (i + 1), 4.8 + i * 2.0, 1.55, 1.85, big, label,
    { size: 26, bigH: 0.48, labelH: 1.35, labelSize: 12, color: colour }));
  card(s, "close-up card", 4.8, 3.55, 7.93, 3.3);
  picture(s, "weighted graph, city centre", "weighted_graph.png", 2800, 1710, 4.9, 3.62, 5.25, 3.16);
  texts(s, "close-up text", 10.3, 3.72, 2.3, 3.0, [
    b("City centre, close up. ", { breakLine: true }),
    t("Coloured: bus links, weighted by scheduled minutes. Grey: walking links.", { breakLine: true }),
    b("Why minutes: "), t("shortest paths should follow travel time. The timetable rounds to whole minutes, so 20% of links showed 0 s; now 0.3% are under 10 s."),
  ], { fontSize: 12, paraSpaceAfter: 8 });
  s.addText("NCT GTFS timetable, Wed 25 Nov 2026. Walking distances along OpenStreetMap paths: © OpenStreetMap contributors (ODbL).", { placeholder: "source" });
  s.addNotes(notes(
    "About 1 minute 10.",
    "The data is NCT's open timetable for one weekday: 4,966 trips on 95 routes, in NCT's own colours.",
    "A vertex is a stop. The two sides of a road usually share a name, so points with the same name within 35 metres are one stop. 35 metres is about the median distance from a point to its nearest same-name point, so facing stops merge and staggered ones stay apart. That gives 1,964 stops: Woodborough Road's two poles, 18 metres apart, become one stop with 999 buses a day.",
    "An edge joins consecutive stops on any trip: 2,474 links. 91% are served one way only, mostly because the two sides of a road are separate stops. I treat links as undirected: the questions are about which stops are joined, and a directed check gives almost the same communities.",
    "Each link is weighted by its scheduled minutes, spread along the road, so shortest paths follow travel time.",
    "The 16,334 walking links, between stops up to ten minutes apart on foot, are built; adding them is the next step.",
    "If asked why so many links are one way: for half of them the buses back run between the same-name stops on the other side of the road, more than 35 metres away; for 80%, between stops within 150 metres of each end.",
  ));
}

// 3. first look: shape and distance ---------------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("FIRST LOOK · SHAPE AND DISTANCE", { placeholder: "eyebrow" });
  s.addText("Long chains along roads", { placeholder: "title" });
  // degree distribution against the Poisson degrees of G(n, m), native chart
  const share = BASICS.degree.share, pois = BASICS.degree.poisson_share;
  const ks = [0, 1, 2, 3, 4, 5, 6];
  const labels = [...ks.map(String), "7+"];
  const real = [...ks.map((k) => share[k]), 1 - ks.reduce((a, k) => a + share[k], 0)];
  const rand = [...ks.map((k) => pois[k]), 1 - ks.reduce((a, k) => a + pois[k], 0)];
  card(s, "degree card", 0.6, 1.55, 6.35, 3.45);
  s.addChart([
    { type: pres.charts.BAR, data: [{ name: "Nottingham: share of stops with k neighbours", labels, values: real }],
      options: { barDir: "col", barGapWidthPct: 45, chartColors: [HEX.accent2], showValue: false } },
    { type: pres.charts.LINE, data: [{ name: "Random graph G(n, m): Poisson, mean " + BASICS.degree.mean.toFixed(2), labels, values: rand }],
      options: { chartColors: [HEX.accent3], lineSize: 2, lineDataSymbol: "circle", lineDataSymbolSize: 6, showValue: false } },
  ], {
    objectName: "degree distribution chart", x: 0.7, y: 1.62, w: 6.15, h: 3.3, ...CHART_TEXT,
    showTitle: true, title: Math.round(100 * share[2]) + "% of stops have exactly two neighbours", titleFontSize: 13, titleColor: HEX.dk1, titleBold: true,
    showLegend: true, legendPos: "b", legendFontSize: 10, legendColor: HEX.dk2,
    catAxisLabelColor: HEX.dk2, catAxisLabelFontSize: 10, catAxisLineShow: true, catAxisLineColor: "C3C2B7",
    showCatAxisTitle: true, catAxisTitle: "k, the number of neighbours (degree)", catAxisTitleFontSize: 10, catAxisTitleColor: HEX.dk2,
    valAxisMinVal: 0, valAxisMaxVal: 0.8, valAxisMajorUnit: 0.2, valAxisLabelFormatCode: "0%", valAxisLabelColor: HEX.dk2, valAxisLabelFontSize: 9,
    valAxisLineShow: false, valGridLine: { color: HAIRLINE, size: 0.5 }, catGridLine: { style: "none" },
  });
  card(s, "poisson card", 0.6, 5.15, 6.35, 1.7);
  texts(s, "poisson heading", 0.8, 5.23, 5.95, 0.3, [b("Why Poisson, not binomial?")], { fontSize: 12.5 });
  eq(s, "poisson", 0.8, 5.53, 12);
  texts(s, "poisson text", 0.8, 6.12, 5.95, 0.7, [
    t("Each stop links to each of the other n − 1 stops with chance p = 0.0013, so its degree is binomial. With n large and p small that tends to the Poisson with the same mean; here they differ by at most 0.0002."),
  ], { fontSize: 11 });
  card(s, "diameter card", 7.15, 1.55, 5.58, 5.3);
  picture(s, "the diameter", "diameter.png", 1660, 1484, 7.25, 1.62, 5.38, 3.75);
  [["102", "stops on the longest shortest path: the diameter"], ["34.2", "stops on an average shortest path"],
   ["32.3", "minutes on an average journey, with no waiting"]].forEach(([big, label], i) =>
    stat(s, "path stat " + (i + 1), 7.4 + i * 1.78, 5.45, 1.6, big, label, { size: 26, bigH: 0.48, labelH: 0.85, labelSize: 11.5 }));
  s.addText("Shortest paths by scheduled time, with no waiting. In km and minutes the diameter ends at Fernwood, near Newark (63.7 km, 102 min). Random graphs: Erdős and Rényi (1959).", { placeholder: "source" });
  s.addNotes(notes(
    "About 1 minute 10.",
    "A stop's degree is its number of neighbours. 67% of stops have exactly two: you arrive from one stop and leave to the next. So the network is long chains along roads, joined at junctions.",
    "The orange line is a random graph with the same number of stops and links, the Erdős–Rényi graph. Its degrees are Poisson with mean 2.52: only a quarter of stops would have two neighbours, and 8% would have none, which a bus network cannot have.",
    "Why Poisson and not binomial? In a random graph each stop links to each of the other 1,963 stops with a small chance p, so its degree is binomial. With n large and p small that tends to the Poisson with the same mean; here they differ by at most 0.0002.",
    "Right: the diameter, the longest shortest path, is 102 stops, from Loughborough to Miners Welfare. An average shortest path is 34.2 stops, about 32 minutes without waiting: Clifton Library to Arnold High Street, for example, is 35 stops.",
    "If asked: strictly, in G(n, m) a degree is hypergeometric, because m is fixed; binomial is the G(n, p) version. All three agree to 4 decimal places here.",
  ));
}

// 4. which stops matter: betweenness --------------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("FIRST LOOK · WHICH STOPS MATTER", { placeholder: "eyebrow" });
  s.addText("Two corridors carry the shortest paths", { placeholder: "title" });
  card(s, "map card", 0.6, 1.55, 4.6, 5.3);
  const m = picture(s, "betweenness map", "betweenness_map.png", 1840, 2160, 0.7, 1.62, 4.4, 5.16);
  s.addText("Outer ring road (A6514)", { objectName: "ring road map label", isTextBox: true, x: m.x + 0.4 * m.w + 0.125, y: m.y + 0.305 * m.h - 0.07, w: 1.2, h: 0.38,
    fontSize: 10.5, bold: true, color: C.accent1, fill: { color: C.background1, transparency: 10 }, margin: 0.02, align: "center", valign: "middle" });
  // the definition, with a toy example
  texts(s, "betweenness heading", 5.45, 1.55, 3.6, 0.3, [b("Betweenness of a stop v")], { fontSize: 13 });
  eq(s, "betweenness", 5.45, 1.9, 17);
  texts(s, "betweenness symbols", 5.45, 3.0, 3.6, 1.05, [
    t("σ"), sub("st"), t(": the number of shortest paths from s to t; σ"), sub("st"), t("(v): how many of them pass through v. Dividing by the number of pairs makes b(v) a share from 0 to 1."),
  ], { fontSize: 12 });
  const xs = [5.75, 6.45, 7.15, 7.85, 8.55], yc = 4.38, d = 0.34;
  s.addShape(pres.shapes.LINE, { objectName: "toy road", x: xs[0], y: yc, w: xs[4] - xs[0], h: 0, line: { color: HEX.dk1, width: 1.5 } });
  "ABCDE".split("").forEach((L, i) => {
    s.addShape(pres.shapes.OVAL, { objectName: "toy stop " + L, x: xs[i] - d / 2, y: yc - d / 2, w: d, h: d, fill: { color: i === 2 ? C.accent3 : C.text1 }, line: { color: C.background1, width: 1 } });
    s.addText(L, { objectName: "toy label " + L, isTextBox: true, x: xs[i] - d / 2, y: yc - d / 2, w: d, h: d, fontSize: 11, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0 });
  });
  texts(s, "toy example", 5.45, 4.72, 3.6, 1.2, [
    b("Five stops on a road: "), t("C is on the paths A–D, A–E, B–D and B–E, 4 of the 6 pairs of other stops, so b(C) = 4/6. An end stop scores 0."),
  ], { fontSize: 12 });
  // what it shows
  stat(s, "ring road", 9.4, 1.55, 3.33, "0.26", "Western Blvd, on the outer ring road (A6514) 3 km north-west of the centre: a quarter of all shortest paths pass through it",
    { size: 30, bigH: 0.55, labelH: 1.05, labelSize: 12 });
  stat(s, "Trent Bridge", 9.4, 3.3, 3.33, "0.19", "Trent Bridge: the main way over the river to West Bridgford and the south; a fifth of all shortest paths", { size: 30, bigH: 0.55, labelH: 0.8, labelSize: 12 });
  texts(s, "why", 9.4, 4.85, 3.33, 1.95, [
    b("Why: "), t("the ring road is the quick way between suburbs that avoids the city centre, and journeys between north and south must cross the Trent. Close either and many journeys get longer."),
  ], { fontSize: 12 });
  s.addText("Shortest paths by scheduled time, with no waiting. Map: bigger, darker stop = higher betweenness. Betweenness: Freeman (1977).", { placeholder: "source" });
  s.addNotes(notes(
    "About 1 minute 5.",
    "Which stops matter for getting around? Betweenness: for every pair of other stops, take the shortest paths between them by travel time, and count the share that pass through v. Dividing by the number of pairs makes it a share from 0 to 1.",
    "A toy example: five stops on a road. The middle stop C lies on the paths A–D, A–E, B–D and B–E: 4 of the 6 pairs, so b(C) is 4 over 6. An end stop scores zero.",
    "In Nottingham two corridors stand out: the outer ring road, the A6514, the dark arc to the north-west and north of the centre; and the Trent Bridge crossing. A quarter of all shortest paths pass through Western Boulevard on the ring road, and a fifth over Trent Bridge.",
    "The ring road is the quick way between suburbs that avoids the centre; Trent Bridge is the main way over the river to the south. Close either and many journeys get longer.",
  ));
}

// 5. central is not busy: rank correlation ------------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("FIRST LOOK · CENTRAL IS NOT BUSY", { placeholder: "eyebrow" });
  s.addText("The central stops are not the busy stops", { placeholder: "title" });
  card(s, "scatter card", 0.6, 1.55, 7.55, 4.2);
  picture(s, "buses a day against betweenness", "busy_vs_betweenness.png", 1616, 840, 0.7, 1.65, 7.35, 4.0);
  texts(s, "why", 0.6, 5.95, 7.55, 0.9, [
    b("Why: "), t("betweenness counts where shortest paths could go; buses a day count where NCT runs its buses. With no waiting time, a link with 65 buses a day is as fast as one with 1,000, which flatters the ring road. Waiting times are next."),
  ], { fontSize: 12.5 });
  texts(s, "spearman heading", 8.45, 1.55, 4.28, 0.3, [b("Spearman's rank correlation")], { fontSize: 13 });
  eq(s, "spearman", 8.45, 1.88, 13.5);
  texts(s, "spearman text", 8.45, 2.98, 4.28, 1.3, [
    t("Rank the 1,964 stops twice: R"), sub("i"), t(" by betweenness, S"), sub("i"), t(" by buses a day; tied stops share the average rank. ρ is the correlation of the two rankings: 1 = the same order, 0 = no relation. Ranks, because both are very skewed."),
  ], { fontSize: 12 });
  const S = BASICS.betweenness;
  [[S.spearman_with_buses_per_day, "with buses a day: weak"], [S.spearman_with_first_look, "with the first look's betweenness: robust"],
   [S.spearman_with_km_from_centre, "with distance from the centre: very weak"]].forEach(([v, label], i) =>
    stat(s, "rank stat " + (i + 1), 8.45 + i * 1.47, 4.3, 1.35, v.toFixed(2).replace("-", "−"), label, { size: 24, bigH: 0.45, labelH: 0.8, labelSize: 11 }));
  texts(s, "busiest", 8.45, 5.7, 4.28, 1.15, [
    b("The busiest stops "), t("(Woodborough Rd by Victoria Centre, 999 buses a day; Forest Rd, 702; Victoria Centre J1, 696) score 0.02 or less; the top ring-road stop scores 0.26 with 65 buses a day."),
  ], { fontSize: 12 });
  s.addText("Buses a day: departures in the timetable for Wed 25 Nov 2026. Betweenness by scheduled time (code/basics_figures.py).", { placeholder: "source" });
  s.addNotes(notes(
    "About 55 seconds.",
    "Are these the busy stops? No. The busiest, Woodborough Road by Victoria Centre, has 999 buses a day but betweenness of only 0.02. The top ring-road stop has 65 buses a day and 0.26.",
    "Across all stops I use Spearman's rank correlation: the ordinary correlation of the two rankings, with tied stops sharing the average of their ranks. It is 0.25, a weak relation.",
    "It is robust: with the first look's whole-minute times the ranking hardly changes (0.91).",
    "Why: betweenness counts where shortest paths could go; buses a day count where NCT runs buses. With no waiting time, a link with 65 buses a day counts as fast as one with 1,000. Waiting times are next. For an operator, high betweenness with few buses marks a weak point.",
    "If asked about the formula: 155 stops lie on no shortest path, so there are many ties. With ties, rho is the ordinary correlation of the average ranks; the shortcut 1 − 6Σd²/(n(n² − 1)) only holds without ties. Ranks, because both measures are very skewed.",
  ));
}

// 6. random graphs (the maths) ---------------------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("THE MATHS · RANDOM GRAPHS TO COMPARE WITH", { placeholder: "eyebrow" });
  s.addText("Three ways to make a random Nottingham", { placeholder: "title" });
  const cols = [
    { head: "Erdős–Rényi G(n, m)", keeps: "KEEPS THE SIZE: n AND m", pic: "rg_er.png", eqs: [["er_column", 12]], text: [
      t("Every graph with n = 1,964 stops and m = 2,474 links is equally likely: choose m of the n(n − 1)/2 pairs at random. m is fixed, so the degrees always add up to 2m and the mean is exactly 2.52. One stop's degree is almost exactly binomial, so close to Poisson (slide 3)."),
    ] },
    { head: "Configuration model: stub matching", keeps: "KEEPS EVERY DEGREE", pic: "rg_stubs.png", eqs: [["nu", 12], ["loops", 11.5], ["p_simple", 12]], text: [
      t("Cut each link into two stubs and pair all 4,948 at random. A self-loop adds 2 to its stop's degree, so degrees are kept, but the graph may not be simple: redo until it is (16% of tries are)."),
    ] },
    { head: "Configuration model: edge swaps", keeps: "KEEPS EVERY DEGREE, ALWAYS SIMPLE", pic: "rg_swaps.png", eqs: [["swap_rule", 13], ["swap_uniform", 12]], text: [
      t("Rewire two links a–b and c–d to a–d and c–b; skip a swap that would make a loop or a double link. Degrees never change. Each swap is as likely as the swap back, and swaps link every simple graph with these degrees to every other, so in the long run all are equally likely. 10 swaps per link; 10 samples."),
    ] },
  ];
  cols.forEach((c, i) => {
    const x = 0.6 + i * 4.1, w = 3.93, ix = x + 0.18, iw = w - 0.36;
    card(s, "model card " + (i + 1), x, 1.55, w, 5.3);
    s.addText(c.head, { objectName: "model " + (i + 1) + " title", isTextBox: true, x: ix, y: 1.66, w: iw, h: 0.3, fontSize: 14, bold: true, color: C.text1, margin: 0, valign: "top" });
    s.addText(c.keeps, { objectName: "model " + (i + 1) + " keeps", isTextBox: true, x: ix, y: 1.98, w: iw, h: 0.25, fontSize: 10.5, bold: true, color: C.accent1, charSpacing: 1, margin: 0, valign: "top" });
    picture(s, c.head, c.pic, 1200, 960, ix, 2.28, iw, 2.05);
    let y = 4.38;
    c.eqs.forEach(([key, pt]) => { y += eq(s, key, ix, y, pt, { w: iw }).h + 0.03; });
    texts(s, "model " + (i + 1) + " text", ix, y + 0.04, iw, 6.8 - y, c.text, { fontSize: 11 });
  });
  s.addText("Erdős and Rényi (1959); Molloy and Reed (1995); van der Hofstad (2017), ch. 7; Fosdick et al. (2018). Simulations: code/null_models.py.", { placeholder: "source" });
  s.addNotes(notes(
    "About 1 minute 30. This is the maths slide.",
    "To know which features are special I need random graphs to compare with. Three of them.",
    "Erdős–Rényi G(n, m): every graph with 1,964 stops and 2,474 links is equally likely. m is fixed, so the degrees add up to 2m and the mean degree is exactly 2.52.",
    "The configuration model keeps every stop's own degree. Stub matching: cut each link into two stubs, 4,948 of them, and pair them at random. A stub can pair with one of its own stop, a self-loop, which counts 2 towards the degree, so degrees are kept but the graph may not be simple. The numbers of self-loops and double links are about Poisson, with means ν over 2 and ν squared over 4 (van der Hofstad, chapter 7), where ν is 1.89. So about 16% of tries are simple: 0.159 in theory, 0.161 in 20,000 runs. I keep only those.",
    "Edge swaps: rewire two links a–b and c–d to a–d and c–b, skipping any swap that makes a loop or a double link. Each swap is as likely as the swap back, and swaps can turn any simple graph with these degrees into any other, so in the long run all are equally likely. 10 swaps per link, 10 samples of each model.",
    "If asked whether networkx's swaps are exactly uniform: it counts only the swaps that go ahead, which can favour one graph over another by at most 0.22% here. The proofs are in the answers sheet, note 5.",
    "If asked about ν: arrive at a stop along a random link; ν = ⟨k²⟩/⟨k⟩ − 1 is the mean number of onward links.",
    "If asked about direction: the models are undirected, like the graph.",
  ));
}

// 7. real against random: paths and triangles -----------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("RESULT 1 · REAL AGAINST RANDOM", { placeholder: "eyebrow" });
  s.addText("Longer paths and far more triangles than chance", { placeholder: "title" });
  const fam = ["real", "er", "swap", "exact"];
  const famLabels = ["Nottingham", "Same size: G(n, m)", "Same degrees: swaps", "Same degrees: stubs"];
  const famColours = [HEX.dk1, GREY_BAR, GREY_BAR, GREY_BAR];
  const val = (key, f) => (f === "real" ? NULLS[key].real : NULLS[key][f].mean);
  // paths
  card(s, "paths card", 0.6, 1.55, 6.0, 5.3);
  texts(s, "paths heading", 0.8, 1.65, 5.6, 0.3, [b("Mean shortest path, in stops: 4.3 × longer")], { fontSize: 14 });
  bars(s, "mean shortest path chart", famLabels, fam.map((f) => val("mean_path_stops", f)), famColours, 0.75, 1.95, 5.7, 2.75, { max: 40, format: "0.0" });
  eq(s, "mean_path", 0.8, 4.78, 14);
  eq(s, "path_random", 2.95, 4.81, 14);
  texts(s, "paths text", 0.8, 5.55, 5.6, 1.25, [
    t("Estimates. Random links are shortcuts: the stops within d links grow like 2.52"), sup("d"), t(", so ln n / ln⟨k⟩ ≈ 8 links reach everyone. Bus links only join neighbouring stops, so the number within d links grows like d along a road or d"), sup("2"),
    t(" across a map, and paths grow like √n ≈ 44, not ln n."),
  ], { fontSize: 12 });
  // triangles
  card(s, "triangles card", 6.73, 1.55, 6.0, 5.3);
  texts(s, "triangles heading", 6.93, 1.65, 5.6, 0.3, [b("Clustering: 30 to 80 × random")], { fontSize: 14 });
  bars(s, "clustering chart", famLabels, fam.map((f) => val("avg_clustering", f)), famColours, 6.88, 1.95, 5.7, 2.75, { max: 0.035, format: "0.0000" });
  eq(s, "clustering", 6.93, 4.78, 14);
  eq(s, "triangles", 8.85, 4.8, 12);
  texts(s, "triangles text", 6.93, 5.55, 5.6, 1.25, [
    t("C: of the pairs of a stop's neighbours, the share that are linked themselves (t"), sub("i"), t(" triangles at stop i). Nottingham has 54 triangles, mostly loops in estates and town centres: Clifton's Lark Hill and Bransdale Road; Arnold High St and Croft Rd; Queens Drive Park and Ride."),
  ], { fontSize: 12 });
  s.addText("Grey bars: means of 10 random graphs of each kind. Same degrees, different behaviour: the difference is geography. Small worlds: Watts and Strogatz (1998).", { placeholder: "source" });
  s.addNotes(notes(
    "About 1 minute.",
    "Now the real network against them. Mean shortest path: 34.2 stops, against 7.9 in G(n, m) and 10.8 with the same degrees: up to 4.3 times longer.",
    "Why, as a rough estimate: in a random graph the number of stops within d links grows like 2.52 to the power d, so about 8 links reach everyone. Along roads it grows like d, or d squared on a map, so paths grow more like the square root of n.",
    "Clustering: of the pairs of a stop's neighbours, the share that are linked themselves. Real 0.028, random 0.0004 to 0.001: 30 to 80 times more. Nottingham has 54 triangles, against about 3, or 1 with the same degrees, expected by chance: mostly loops in estates and town centres, such as Clifton's Lark Hill or Arnold High Street.",
    "Same degrees, different behaviour: the difference is geography.",
    "If asked about robustness: the real network also falls apart faster under random failures (half the network after 14% of stops, against 28% for random graphs with the same degrees). That is next, with targeted closures.",
  ));
}

// 8. communities against NCT's colour lines ---------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: TALK });
  s.addText("RESULT 2 · COMMUNITIES AGAINST NCT'S COLOUR LINES", { placeholder: "eyebrow" });
  s.addText("Real communities, but not NCT's colour lines", { placeholder: "title" });
  const S = LINES.scores, R = LINES.random_graph_Q;
  card(s, "maps card", 0.6, 1.55, 7.3, 3.75);
  [["NCT's colour lines: Q = " + S.colour_lines.Q.toFixed(2), 0.7], ["The 34 communities: Q = " + S.communities.Q.toFixed(2), 4.25]].forEach(([head, x], i) =>
    s.addText(head, { objectName: "map title " + (i + 1), isTextBox: true, x, y: 1.63, w: 3.55, h: 0.3, fontSize: 13, bold: true, color: C.text1, align: "center", margin: 0, valign: "top" }));
  picture(s, "colour lines and communities", "colour_lines_maps.png", 3600, 1664, 0.7, 1.97, 7.1, 3.25);
  caption(s, "maps caption", "Left: each stop in the colour of its busiest route (grey: no colour). Right: each community in the colour of the line most of its stops are on.", 0.7, 5.36, 7.2, 0.45);
  // a very short history of the methods
  const lit = [["2002", "Girvan & Newman", "split by cutting the most-between links"], ["2004", "Newman & Girvan", "modularity Q scores a split"],
    ["2008", "Blondel et al.", "Louvain: fast, greedy Q"], ["2019", "Traag et al.", "Leiden: always connected"]];
  lit.forEach(([year, who, what], i) => {
    const x = 0.6 + i * 1.87;
    card(s, "history " + (i + 1), x, 5.88, 1.7, 0.97);
    s.addText([b(year, { color: C.accent1, breakLine: true }), b(who, { breakLine: true }), t(what, { fontSize: 10 })], {
      objectName: "history " + (i + 1) + " text", isTextBox: true, x: x + 0.1, y: 5.93, w: 1.52, h: 0.88, fontSize: 11, color: C.text2, margin: 0, valign: "top" });
    if (i < lit.length - 1) s.addText("→", { objectName: "history arrow " + (i + 1), isTextBox: true, x: x + 1.7, y: 6.18, w: 0.17, h: 0.35, fontSize: 13, bold: true, color: C.accent1, align: "center", margin: 0, valign: "middle" });
  });
  // modularity, Louvain, and the scores with 16 parts
  eq(s, "modularity", 8.15, 1.5, 17);
  texts(s, "modularity text", 8.15, 2.5, 4.58, 0.85, [
    t("l"), sub("c"), t(": links inside community c; d"), sub("c"), t(": its stops' degrees added up. Links inside the 34 communities: " + (100 * S.communities.inside).toFixed(1) + "%; expected by chance: " + (100 * S.communities.expected).toFixed(1) + "%. Random graphs reach only "),
    t(R.er.toFixed(2) + "–" + R.configuration.toFixed(2) + "."),
  ], { fontSize: 12 });
  texts(s, "louvain", 8.15, 3.4, 4.58, 1.45, [
    b("How Louvain works. "), t("Each stop starts alone; move a stop into a neighbour's community whenever Q rises, so stops along a road join up. Then squash each community into one vertex and repeat. One run: 1,964 → 775 → 291 → 86 → 36 → 34 groups."),
  ], { fontSize: 12 });
  // The three splits with as many parts as the colour lines (15 colours and "no colour"); Louvain's resolution is lowered until it gives 16.
  texts(s, "Q with 16 parts heading", 8.15, 5.0, 4.58, 0.3, [b("Each split into 16 parts")], { fontSize: 12 });
  const q16 = [["Louvain", S.louvain_K.Q], ["Geographical k-means", S.kmeans_K.Q], ["NCT colour lines", S.colour_lines.Q]];
  s.addTable([
    ["Method", "Score (Q)"].map((h, j) => ({ text: h, options: { bold: true, color: C.text1, fill: { color: HEX.lt2 }, align: j ? "center" : "left", valign: "middle" } })),
    ...q16.map(([who, q], i) => [who, q.toFixed(2)].map((cell, j) => ({ text: cell, options: {
      bold: i === 2, color: i === 2 ? C.accent3 : C.text2, fill: { color: HEX.lt1 }, align: j ? "center" : "left", valign: "middle" } }))),
  ], { objectName: "Q with 16 parts table", x: 8.15, y: 5.35, w: 4.58, colW: [3.2, 1.38], fontSize: 12, margin: 0.05,
    border: { type: "solid", pt: 0.5, color: HAIRLINE }, rowH: 0.34 });
  s.addText("Colour lines: each stop takes its busiest route's GTFS colour. Girvan and Newman (2002); Newman and Girvan (2004); Blondel et al. (2008); Traag et al. (2019).", { placeholder: "source" });
  s.addNotes(notes(
    "About 1 minute 30.",
    "Communities are groups of stops with many links inside and few between. Modularity Q scores a split: the share of links inside the groups, minus the share expected by chance with the same degrees. 96% of links lie inside the 34 communities, against 3.6% by chance: Q = 0.92. A random graph's best split reaches only 0.72 to 0.78, so these communities are real.",
    "Louvain finds them: every stop starts alone; move a stop into a neighbour's community whenever Q rises. When no move helps, squash each community into one vertex and repeat: 1,964 stops, then 775 groups, 291, 86, 36 and 34.",
    "It builds on Girvan and Newman, 2002, who cut the links with the highest betweenness, and Newman and Girvan, 2004, who introduced Q. Leiden, 2019, also guarantees connected communities.",
    "Do the communities follow NCT's colour lines? Give each stop its busiest route's colour and score the colours as a split: Q = 0.77, worse than plain distance clusters with the same 16 parts (0.86) and Louvain forced to 16 (0.90). A colour line is long and crosses many areas, so it gets cut up. The colours group routes by corridor; the communities are areas.",
    "If asked whether this depends on direction: a directed check finds 31 communities that agree closely with these 34 (NMI 0.84).",
  ));
}

// 9. take-home and what's next ------------------------------------------------------
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: TALK });
  s.addText("TAKE-HOME AND NEXT", { placeholder: "eyebrow" });
  s.addText("What it shows, and what comes next", { placeholder: "title" });
  const points = [
    "Stop to stop, Nottingham's buses are long chains along roads: paths 4.3 × longer and 30 to 80 × more clustering than random graphs with the same size or degrees. The difference is geography.",
    "Shortest paths squeeze through two corridors, the ring road (a quarter of all paths) and Trent Bridge (a fifth), and those are not the busy stops.",
    "The network has real, geographic communities (Q 0.92); NCT's colour lines group routes by corridor, not\u00A0by\u00A0area\u00A0(0.77).",
  ];
  points.forEach((p, i) => {
    const y = 1.7 + i * 1.42;
    s.addText(String(i + 1), { objectName: `point ${i + 1} number`, isTextBox: true, x: 0.6, y, w: 0.55, h: 0.7, fontSize: 36, bold: true, color: C.accent5, margin: 0, valign: "top" });
    s.addText(p, { objectName: `point ${i + 1}`, isTextBox: true, x: 1.25, y: y + 0.05, w: 5.65, h: 1.1, fontSize: 15, color: C.background2, margin: 0, valign: "top" });
  });
  s.addText([b("For an operator: ", { color: C.accent5 }), t("stops with high betweenness but few buses, and the 108 links between communities, are where a closure hurts most and where interchanges could go.")], {
    objectName: "so what", isTextBox: true, x: 0.6, y: 5.75, w: 6.3, h: 0.62, fontSize: 12.5, color: SOFT_ON_NAVY, margin: 0, valign: "top" });
  s.addText("Thank you. Questions?", { objectName: "closing", isTextBox: true, x: 0.6, y: 6.45, w: 5, h: 0.35, fontSize: 16, color: SOFT_ON_NAVY, margin: 0 });
  s.addText("NEXT", { objectName: "next heading", isTextBox: true, x: 7.45, y: 1.65, w: 4, h: 0.35, fontSize: 12, bold: true, color: C.accent5, charSpacing: 2, margin: 0 });
  const next = [
    ["The walking layer", "16,334 walking links: journeys, betweenness, communities"],
    ["Waiting and transfer times", "time of day, and waiting at changes"],
    ["Communities, further", "quotient graph, census commuting zones, directed case"],
    ["Comparing splits", "how far two splits agree: NMI and the adjusted Rand index"],
    ["Random failures and closures", "how fast the network falls apart, against theory"],
    ["Proofs", "Poisson loop counts, the swap chain, the quotient graph's Q"],
  ];
  next.forEach(([head, what], i) => {
    const y = 2.1 + i * 0.78;
    s.addShape(pres.shapes.OVAL, { objectName: `next dot ${i + 1}`, x: 7.47, y: y + 0.08, w: 0.13, h: 0.13, fill: { color: C.accent5 }, line: { color: HEX.dk1, width: 0 } });
    s.addText(head, { objectName: `next ${i + 1} heading`, isTextBox: true, x: 7.75, y, w: 4.98, h: 0.28, fontSize: 13, bold: true, color: C.background2, margin: 0, valign: "top" });
    s.addText(what, { objectName: `next ${i + 1}`, isTextBox: true, x: 7.75, y: y + 0.29, w: 4.98, h: 0.42, fontSize: 11.5, color: SOFT_ON_NAVY, margin: 0, valign: "top" });
  });
  s.addNotes(notes(
    "About 45 seconds.",
    "Three things to take home. One: the buses are long chains along roads, far from random graphs with the same size or degrees; the difference is geography. Two: shortest paths squeeze through the ring road and Trent Bridge, which are not the busy stops. Three: the communities are real and geographic, and NCT's colour lines do not follow them.",
    "For an operator, high-betweenness stops with few buses, and the 108 links between communities, are where a closure would hurt most.",
    "Next: the walking layer, waiting times, the quotient graph and commuting zones, comparing splits, random failures, and the proofs. Thank you.",
  ));
}

// ================================================================== backups
// Only the two what's-next slides (walking and commuting; the quotient graph) and the references are in the deck.
// The other backups stay here, switched off: set ALL_BACKUPS to true to put them back.
const ALL_BACKUPS = false;
const BACKUP = "What's next";
pres.addSection({ title: BACKUP });
function backup(title, eyebrow, file, px, py, text, source, noteText) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText(eyebrow, { placeholder: "eyebrow" });
  s.addText(title, { placeholder: "title" });
  card(s, "figure card", 0.6, 1.55, 8.3, 5.25);
  picture(s, title, file, px, py, 0.72, 1.67, 8.06, 5.01);
  texts(s, "text", 9.2, 1.6, 3.53, 5.1, text, { fontSize: 14, paraSpaceAfter: 10 });
  s.addText(source, { placeholder: "source" });
  s.addNotes(noteText);
  return s;
}
// a small native table: first row is the header
function table(slide, name, rows, x, y, colW, opts = {}) {
  const fs_ = opts.fontSize || 11;
  slide.addTable(rows.map((r, i) => r.map((cell, j) => ({
    text: cell, options: { bold: i === 0 || (opts.boldFirstCol && j === 0), color: i === 0 ? C.text1 : C.text2, fill: { color: i === 0 ? HEX.lt2 : HEX.lt1 },
      align: j === 0 ? "left" : "center", valign: "middle" } }))), {
    objectName: name, x, y, w: colW.reduce((a, c) => a + c, 0), colW, fontSize: fs_, margin: 0.05,
    border: { type: "solid", pt: 0.5, color: HAIRLINE }, rowH: opts.rowH || 0.32 });
}

// 10. two modelling choices: merging stops, and direction ---------------------------
if (ALL_BACKUPS) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("BACKUP · MODELLING CHOICES", { placeholder: "eyebrow" });
  s.addText("Two modelling choices: merging stops, and direction", { placeholder: "title" });
  card(s, "merging card", 0.6, 1.55, 6.0, 5.3);
  texts(s, "merging heading", 0.8, 1.65, 5.6, 0.3, [b("Merging stops with the same name")], { fontSize: 14 });
  table(s, "merging table", [
    ["Rule", "Stops", "Links", "Diameter", "Mean path", "Clustering"],
    ["Same name ≤ 35 m (used)", "1,964", "2,474", "102", "34.2", "0.028"],
    ["No merging", "2,414", "2,708", "111", "37.1", "0.007"],
    ["Same name ≤ 50 m", "1,815", "2,325", "102", "34.0", "0.041"],
    ["Same name ≤ 100 m", "1,588", "2,036", "102", "33.9", "0.079"],
    ["Same name ≤ 200 m", "1,496", "1,911", "102", "33.5", "0.107"],
    ["35 m, plus any ≤ 100 m", "1,263", "1,581", "98", "30.6", "0.099"],
  ], 0.8, 2.02, [1.94, 0.58, 0.58, 0.74, 0.8, 0.96], { fontSize: 10.5, rowH: 0.3 });
  texts(s, "merging text", 0.8, 4.5, 5.6, 2.3, [
    b("Why merge: "), t("a passenger thinks of two stops facing each other across a road as one place.", { breakLine: true }),
    b("Why 35 m: "), t("it is about the median distance from a stop point to the nearest point with the same name (36.7 m). It joins stops that face each other and keeps staggered or distant same-name points apart.", { breakLine: true }),
    b("Robust: "), t("from 35 m to 200 m the diameter stays 102 stops and the mean path 33.5–34.2. Clustering grows with the radius, because merging closes loops; with no merging it almost vanishes."),
  ], { fontSize: 12, paraSpaceAfter: 6 });
  card(s, "direction card", 6.73, 1.55, 6.0, 5.3);
  texts(s, "direction heading", 6.93, 1.65, 5.6, 0.3, [b("Direction")], { fontSize: 14 });
  table(s, "direction table", [
    ["", "Undirected (the talk)", "Directed check"],
    ["Links", "2,474", "2,687 arcs; 91% of links one way"],
    ["Connected", "1 piece", "8 strong pieces; largest 1,957"],
    ["Mean journey", "32.3 min", "44.1 min; 34.9 with walking"],
    ["Communities", "34 (Q = 0.92)", "31; NMI 0.84 with the 34"],
  ], 6.93, 2.05, [1.25, 1.65, 2.7], { boldFirstCol: true, rowH: 0.34 });
  texts(s, "direction text", 6.93, 3.95, 5.6, 2.85, [
    b("Why undirected: "), t("the questions are about shape, which stops are joined, so a link counts once whichever way its buses run. The random-graph models, modularity and Louvain are then the standard undirected ones.", { breakLine: true }),
    b("Why 91% one way: "), t("where the stops on the two sides of a road are more than 35 m apart, each side carries one direction; one-way streets and loops add more.", { breakLine: true }),
    b("What direction changes: "), t("journey times. Keeping to the direction of travel adds 12 minutes to an average journey; walking across the road wins most of it back. That belongs with waiting times, next."),
  ], { fontSize: 12, paraSpaceAfter: 6 });
  s.addText("Merging: code/merge_radius.py and code/first_look.py (sensitivity). Direction: code/communities.py and code/null_models.py; the directed check uses Leicht and Newman (2008).", { placeholder: "source" });
  s.addNotes(notes(
    "If asked why stops are merged, why 35 metres, or why the graph is undirected when 91% of links are one way.",
    "Merging: stops facing each other across a road carry the same name, and for a passenger they are one place. 35 metres is about the median distance from a stop point to the nearest point with the same name: 36.7 metres over the 1,848 points that share a name. So the rule joins facing pairs and leaves staggered or distant points apart. Without merging, a two-way road becomes two strands that meet only at the ends, so triangles almost vanish (clustering 0.007) and paths get longer (diameter 111). From 35 to 200 metres the diameter stays 102 and the mean path 33.5 to 34.2; clustering grows with the radius, because merging closes loops. Bus-station stands with different names, such as Bulwell's stands A to H, stay separate under every rule.",
    "Direction: 2,261 of the 2,474 links are served one way only, mostly because the stops on the two sides of a road are more than 35 metres apart, so each side carries one direction. Treated as arcs there are 2,687; the network splits into 8 strongly connected pieces, but the largest holds 1,957 of the 1,964 stops. A directed version of Louvain finds 31 communities that agree with the undirected 34 at NMI 0.84, so the communities hardly depend on direction. Journey times do: 44.1 minutes in the direction of travel against 32.3 either way, and 34.9 once you can walk across the road.",
  ));
}

// 11. why Poisson, not binomial ---------------------------------------------------------
if (ALL_BACKUPS) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("BACKUP · POISSON AGAINST BINOMIAL", { placeholder: "eyebrow" });
  s.addText("Why Poisson, not binomial?", { placeholder: "title" });
  card(s, "limit card", 0.6, 1.55, 12.13, 1.2);
  eq(s, "binomial_limit", 0.6, 1.75, 18, { w: 12.13 });
  card(s, "table card", 0.6, 2.95, 5.4, 3.9);
  texts(s, "table heading", 0.8, 3.05, 5.0, 0.3, [b("Share of stops with degree k")], { fontSize: 13 });
  const pk = [[0.0804, 0.0805], [0.2028, 0.2028], [0.2556, 0.2555], [0.2147, 0.2146], [0.1352, 0.1351], [0.0681, 0.0681], [0.0285, 0.0286], [0.0103, 0.0103]];
  table(s, "binomial against Poisson table", [
    ["k", "Binomial(1963, p)", "Poisson(2.52)", "Nottingham"],
    ...pk.map(([bi, po], k) => [String(k), bi.toFixed(4), po.toFixed(4), BASICS.degree.share[k].toFixed(3)]),
  ], 0.8, 3.42, [0.5, 1.6, 1.4, 1.3], { rowH: 0.36 });
  texts(s, "reasons", 6.3, 3.0, 6.43, 3.85, [
    b("Exact: "), t("in G(n, p) a stop's degree is Binomial(n − 1, p); in G(n, m) it is hypergeometric, which is closer still.", { breakLine: true }),
    b("1. The same numbers. "), t("With n = 1,964 and p = 0.0013 the two differ by at most 0.0002 (table).", { breakLine: true }),
    b("2. One parameter. "), t("The Poisson needs only the mean λ = 2.52; n and p drop out in the limit.", { breakLine: true }),
    b("3. Cleaner theory. "), t("For Poisson degrees ν = λ, so Molloy and Reed's condition for a giant component, ν > 1, becomes λ > 1; sums of independent Poissons are Poisson.", { breakLine: true }),
    b("4. The proof in two lines. "), t("With p = λ/(n − 1): C(n − 1, k)/(n − 1)"), sup("k"), t(" → 1/k! and (1 − λ/(n − 1))"), sup("n−1−k"), t(" → e"), sup("−λ"), t("."),
  ], { fontSize: 12.5, paraSpaceAfter: 9 });
  s.addText("p = m / C(n, 2) = 0.0012834, so (n − 1)p = 2m/n = 2.519. Poisson limit (law of small numbers); random graphs: Erdős and Rényi (1959); giant component: Molloy and Reed (1995).", { placeholder: "source" });
  s.addNotes(notes(
    "If asked why the comparison on slide 3 is Poisson rather than binomial.",
    "In a random graph each of the other n − 1 stops is linked to a given stop independently with chance p, so the degree is exactly binomial (in G(n, m), with m fixed, it is hypergeometric, which is even closer). With p = λ/(n − 1) and n large, the binomial coefficient over (n − 1)^k tends to 1/k!, and (1 − λ/(n − 1))^(n−1−k) tends to e^(−λ), which gives the Poisson.",
    "Here n = 1,964 and p = 0.0013, so the largest difference over all k is 0.00015: the table shows they are the same to three decimals. The Poisson is used because it needs only the mean, and the theory is cleaner: for Poisson degrees ν equals the mean, so by Molloy and Reed's condition a giant component appears exactly when the mean degree passes 1.",
  ));
}

// 12. stub matching and nu ----------------------------------------------------------------
if (ALL_BACKUPS) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("BACKUP · STUB MATCHING AND ν", { placeholder: "eyebrow" });
  s.addText("Stub matching: theory against 20,000 runs", { placeholder: "title" });
  card(s, "figure card", 0.6, 1.55, 7.6, 3.15);
  picture(s, "self-loops and double links against Poisson", "stub_matching.png", 2000, 690, 0.7, 1.63, 7.4, 2.75);
  caption(s, "figure caption", "Green: counts in 20,000 stub matchings of the real degrees. Grey: Poisson with means ν/2 = 0.95 and ν²/4 = 0.90. P(simple) = 0.161 (theory 0.159).", 0.75, 4.75, 7.3, 0.5);
  card(s, "formula card", 0.6, 5.3, 7.6, 1.55);
  eq(s, "loops_mean", 0.8, 5.36, 12.5);
  eq(s, "excess", 0.8, 6.0, 12.5);
  texts(s, "explanation", 8.45, 1.55, 4.28, 5.3, [
    b("What ν means. "), t("Follow a random link to a stop. A stop with k links is reached k times as often, and has k − 1 links onwards. So the mean number of onward links is ν = 1.89: how many new stops one more step reaches. ν > 1 means a giant component (Molloy and Reed 1995).", { breakLine: true }),
    b("Self-loops. "), t("A stop with k stubs has k(k − 1)/2 pairs of its own stubs, each matched together with chance 1/(2m − 1). Adding up gives ν/2. A self-loop adds 2 to its stop's degree, so degrees are kept; deleting it would change them, so we redo instead.", { breakLine: true }),
    b("Double links: "), t("two stops each need a pair of stubs matched across, about (ν/2)² = ν²/4.", { breakLine: true }),
    b("Poisson: "), t("that both counts tend to independent Poissons is a theorem (van der Hofstad 2017, ch. 7); the two means are proved in the answers sheet."),
  ], { fontSize: 12, paraSpaceAfter: 9 });
  s.addText("code/null_models.py: 20,000 stub matchings of the real degree sequence. Molloy and Reed (1995); van der Hofstad (2017), ch. 7.", { placeholder: "source" });
  s.addNotes(notes(
    "If asked for more on ν, stub matching or self-loops.",
    "ν is the mean excess degree: arrive at a stop along a random link; stops with more links are reached more often (in proportion to k), and the arriving link is not onward, so the mean onward degree is Σ k(k − 1) p_k / ⟨k⟩ = ⟨k²⟩/⟨k⟩ − 1. It is the branching factor of a breadth-first search, which is why ν > 1 gives a giant component.",
    "Self-loops: each pair of a stop's own stubs is matched together with chance 1/(2m − 1); summing over stops gives Σ k(k − 1)/(2(2m − 1)) ≈ ν/2. A self-loop uses two of the stop's stubs, so it adds 2 to the degree: the multigraph keeps every degree exactly. Erasing loops would change degrees, which is why the method rejects and redoes (or uses swaps). The counts of loops and double links are approximately independent Poisson variables (van der Hofstad 2017, chapter 7), so P(simple) ≈ e^(−ν/2 − ν²/4).",
  ));
}

// 13. what's next: communities with walking, and commuting zones ---------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("WHAT'S NEXT · COMMUNITIES WITH WALKING AND COMMUTING", { placeholder: "eyebrow" });
  s.addText("First looks: walking links and commuting zones", { placeholder: "title" });
  [["walking card", "walking_communities.png", 0.6], ["commuting card", "commuting_communities.png", 6.76]].forEach(([name, file, x]) => {
    card(s, name, x, 1.55, 5.97, 3.6);
    picture(s, name.replace(" card", " maps"), file, 2400, 1350, x + 0.1, 1.62, 5.77, 3.46);
  });
  texts(s, "walking text", 0.6, 5.3, 5.97, 1.55, [
    b("The walking layer: "), t("adding walks of up to 10 minutes merges neighbouring communities, 34 → 25 (Q 0.87; NMI 0.79 with the bus-only split). Next: the full two-layer network, with journeys and betweenness."),
  ], { fontSize: 12.5 });
  texts(s, "commuting text", 6.76, 5.3, 5.97, 1.55, [
    b("Commuting zones: "), t("Louvain on 2011 census bus-commuting flows gives 5 zones. On the bus graph they score Q = 0.70, between 5 plain-distance regions (0.61) and Louvain forced to 5 communities (0.75). Next: compare them properly."),
  ], { fontSize: 12.5 });
  s.addText("Commuting: ONS 2011 Census (WU03EW), Open Government Licence v3.0. Walking distances: © OpenStreetMap contributors (ODbL). code/communities.py.", { placeholder: "source" });
  s.addNotes(notes(
    "If asked about walking or commuting (both on the supervisor's list, and both next).",
    "Walking: with walks of up to 10 minutes added, Louvain finds 25 communities instead of 34 (Q 0.870); neighbouring communities merge, and the split agrees with the bus-only one at NMI 0.79. With walks of up to 5 minutes it finds 34 (NMI 0.80).",
    "Commuting: Louvain on the census flows of bus commuters between neighbourhoods gives 5 zones. On the bus graph they score 0.70: better than 5 plain-distance regions (0.61), below Louvain forced to 5 communities (0.75). Bus commuting follows the network more than plain geography, but it is not the network's own split.",
  ));
}

// 14. what's next: the quotient graph -------------------------------------------------------
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("WHAT'S NEXT · THE QUOTIENT GRAPH", { placeholder: "eyebrow" });
  s.addText("The communities as one graph", { placeholder: "title" });
  card(s, "communities card", 0.6, 1.55, 4.55, 5.25);
  picture(s, "Louvain communities", "louvain_map.png", 1200, 1370, 0.72, 1.65, 4.31, 5.05);
  card(s, "quotient card", 5.35, 1.55, 4.75, 5.25);
  picture(s, "quotient graph", "quotient_bus.png", 1800, 1660, 5.47, 1.65, 4.51, 4.6);
  caption(s, "quotient caption", "Each community becomes one vertex; darker = bigger share\u00A0of\u00A0Q.", 5.55, 6.3, 4.4, 0.4);
  eq(s, "modularity", 10.35, 1.55, 12.5);
  stat(s, "real Q", 10.35, 2.45, 2.38, "0.92", "Louvain, 34 communities (Leiden 0.92, 35)", { size: 30, labelH: 0.55, labelSize: 12 });
  stat(s, "random Q", 10.35, 3.75, 2.38, "0.72–0.78", "the best split in random graphs", { size: 26, labelH: 0.5, labelSize: 12 });
  texts(s, "quotient facts", 10.35, 5.0, 2.38, 1.8, [
    b("Quotient graph: "), t("34 vertices, 61 edges. Self-loops keep Q exactly (0.9207); the city centre is the hub; every merge lowers\u00A0Q."),
  ], { fontSize: 12 });
  s.addText("Louvain: Blondel et al. (2008). Leiden: Traag et al. (2019). Modularity: Newman and Girvan (2004). code/quotient_graph.py.", { placeholder: "source" });
  s.addNotes(notes(
    "Next on the supervisor's list: the quotient graph.",
    "Each community becomes one vertex, the edge between two communities is weighted by the number of bus links between them, and a self-loop holds the links inside. Each vertex then has strength d_c and the total weight is still m, so the quotient graph has exactly the same modularity, 0.9207. The city centre is the hub (betweenness 0.40), and merging any two neighbouring communities would lower Q, so the split is a local optimum. This is exactly the step Louvain repeats: in one run its levels went 1,964 stops, 775, 291, 86, 36, then 34 groups.",
    "If asked: the merge gain is ΔQ = e_cd/m − d_c d_d/(2m²). It depends on m, the size of the whole network, which is the mechanism behind modularity's resolution limit (Fortunato and Barthélemy 2007).",
  ));
}

// 15. what's next: comparing splits -------------------------------------------------------------
if (ALL_BACKUPS) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("WHAT'S NEXT · COMPARING SPLITS", { placeholder: "eyebrow" });
  s.addText("Every split of the stops, scored on the same graph", { placeholder: "title" });
  const S = LINES.scores, R = LINES.random_graph_Q;
  const row = (label, key) => label + " (" + S[key].parts + ")";
  const rows = [
    [row("Louvain communities, the network's own", "communities"), S.communities.Q, HEX.dk1],
    [row("Louvain forced to 16 communities", "louvain_K"), S.louvain_K.Q, GREY_BAR],
    [row("k-means, plain distance", "kmeans_34"), S.kmeans_34.Q, GREY_BAR],
    [row("k-means, plain distance", "kmeans_K"), S.kmeans_K.Q, GREY_BAR],
    [row("Catchments of the workplace destinations", "catchments"), S.catchments.Q, HEX.accent2],
    [row("Colour lines, each uncoloured route on its own", "colour_lines_split"), S.colour_lines_split.Q, HEX.accent5],
    [row("Louvain forced to 5 communities", "louvain_5"), S.louvain_5.Q, GREY_BAR],
    ["Random graphs, same degrees: best split", R.configuration, PALE_BAR],
    [row("Census areas, MSOAs", "msoas"), S.msoas.Q, GREY_BAR],
    [row("NCT colour lines", "colour_lines"), S.colour_lines.Q, HEX.accent3],
    ["Random graphs, same size: best split", R.er, PALE_BAR],
    [row("Bus-commuting zones, 2011 census", "commuting_bus"), S.commuting_bus.Q, HEX.accent4],
    [row("Local authority districts", "districts"), S.districts.Q, GREY_BAR],
    [row("k-means, plain distance", "kmeans_5"), S.kmeans_5.Q, GREY_BAR],
  ].sort((p, q) => q[1] - p[1]);
  card(s, "chart card", 0.6, 1.55, 8.3, 5.25);
  bars(s, "every split chart", rows.map((r) => r[0]), rows.map((r) => r[1]), rows.map((r) => r[2]), 0.7, 1.62, 8.1, 5.1,
    { barDir: "bar", max: 1.05, format: "0.00", gap: 35, labelSize: 10 });
  eq(s, "modularity", 9.2, 1.55, 12.5);
  texts(s, "text", 9.2, 2.35, 3.53, 2.4, [
    b("Q scores any split "), t("on the same 2,474 links (number of parts in brackets).", { breakLine: true }),
    b("Few big parts score low. "), t("Districts keep 97% of links inside, but Nottingham city is half the network, so chance alone puts 33% inside: Q = 0.64."),
  ], { fontSize: 12, paraSpaceAfter: 8 });
  texts(s, "next heading", 9.2, 4.8, 3.53, 0.3, [b("Next: how far two splits agree", { color: C.accent1 })], { fontSize: 12 });
  eq(s, "nmi", 9.2, 5.12, 12.5);
  texts(s, "nmi text", 9.2, 5.75, 3.53, 1.1, [
    t("1 = the same split, 0 = unrelated. First values: colour lines against communities 0.57. The adjusted Rand index counts pairs of stops instead."),
  ], { fontSize: 11 });
  s.addText("Every Q from code/colour_lines.py (outputs/colour_lines/partition_scores.csv); random graphs from code/null_models.py. NMI: Danon et al. (2005); adjusted Rand index: Hubert and Arabie (1985).", { placeholder: "source" });
  s.addNotes(notes(
    "If asked how the other splits compare, including the official areas on the supervisor's list (districts and MSOAs). Q depends on the number and size of the parts, so the fair comparisons are at the same number of parts, as on slide 8.",
    "Next: measure how far two splits agree. NMI, normalised mutual information, is 1 for identical splits and 0 for unrelated ones; the adjusted Rand index counts the pairs of stops that two splits put together or apart, corrected for chance. First values: NCT's colour lines against the communities, NMI 0.57 (ARI 0.19).",
  ));
}

// 16. what's next: random failures --------------------------------------------------------------
if (ALL_BACKUPS) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("WHAT'S NEXT · RANDOM FAILURES", { placeholder: "eyebrow" });
  s.addText("Random failures: real against theory", { placeholder: "title" });
  card(s, "figure card", 0.6, 1.55, 8.3, 5.25);
  picture(s, "random failures", "robustness.png", 1300, 840, 0.72, 1.67, 8.06, 5.01);
  texts(s, "text", 9.2, 1.6, 3.53, 2.5, [
    b("Random failures: "), t("remove stops at random and track the largest connected piece.", { breakLine: true }),
    b("Real network: "), t("halves after 14% of stops are removed.", { breakLine: true }),
    b("Rewired copies (same degrees): "), t("about 28%, just what configuration-model theory predicts. Collapse:"),
  ], { fontSize: 13, paraSpaceAfter: 8 });
  eq(s, "critical_fraction", 9.2, 3.45, 14);
  texts(s, "next", 9.2, 4.9, 3.53, 1.6, [
    b("Next: ", { color: C.accent1 }), t("targeted closures (2% by highest degree, 9% by betweenness halve it), real corridors such as Trent Bridge, and whether walking links help."),
  ], { fontSize: 12 });
  s.addText("Theory: Molloy and Reed (1995); Cohen et al. (2000); Callaway et al. (2000). code/null_models.py (30 random orders per curve).", { placeholder: "source" });
  s.addNotes(notes(
    "If asked about robustness (next on the list).",
    "The theory is right for random graphs with these degrees: from κ = ⟨k²⟩/⟨k⟩ = 2.89 it predicts total collapse at f_c = 1 − 1/(κ − 1) = 0.47 (Cohen et al. 2000) and half the network gone at 28% (Callaway et al. 2000), which the rewired copies match. The real network halves after only 14%. The degrees are the same, so the cause is the wiring: real links follow roads, in corridors joined at a few points, so there are few ways round a failure. It is not the chains of two-neighbour stops: they are no longer than in the rewired copies (2.01 against 2.16 stops on average). Targeted removal is worse: 2% by highest degree, 9% by highest betweenness. Next: closures of real corridors (Trent Bridge, the ring road), and whether walking links make the network more robust.",
  ));
}

// 17. do the communities follow where people work? ---------------------------
if (ALL_BACKUPS) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: BACKUP });
  s.addText("BACKUP · REGIONS AROUND WORKPLACES", { placeholder: "eyebrow" });
  s.addText("Do the communities follow where people work?", { placeholder: "title" });
  card(s, "destinations card", 0.6, 1.55, 5.15, 5.25);
  picture(s, "official destinations", "destinations_map.png", 2060, 1930, 0.7, 1.62, 4.95, 4.62);
  caption(s, "destinations caption", "36 destinations: the census workplace zones with at least 750 commuters, coloured by the ONS workplace classification.", 0.8, 6.27, 4.75, 0.48);
  card(s, "regions card", 5.95, 1.55, 6.78, 3.05);
  picture(s, "catchments, communities, k-means", "regions_panels.png", 3600, 1500, 6.05, 1.62, 6.58, 2.9);
  stat(s, "Q catchments", 5.95, 4.75, 2.1, "0.84", "Q: each stop joins the destination it reaches soonest", { size: 30, labelH: 0.75, labelSize: 12 });
  stat(s, "Q kmeans", 8.3, 4.75, 2.1, "0.87", "Q: 36 plain distance clusters (k-means)", { size: 30, labelH: 0.75, labelSize: 12 });
  stat(s, "Q communities", 10.65, 4.75, 2.08, "0.92", "Q: the bus network's own 34 communities", { size: 30, labelH: 0.75, labelSize: 12 });
  texts(s, "message", 5.95, 6.25, 6.78, 0.6, [
    b("Communities follow geography, not destinations: "), t("they agree more with 36 k-means regions than with the catchments (NMI 0.76 against 0.69)."),
  ], { fontSize: 13 });
  s.addText("Source: ONS, 2011 Census (WP703EW, workplace zones, COWZ), OGL v3.0. Contains OS data © Crown copyright and database right. Names: © OpenStreetMap contributors.", { placeholder: "source" });
  s.addNotes(notes(
    "If asked whether the communities follow where people work.",
    "For the destinations I used official data only: the 2011 Census workplace zones from the ONS. The census counts everyone who works in each zone and how they travel there, and the ONS classifies each zone as, for example, healthcare, large scale education, offices or retail.",
    "One rule picks the destinations: a workplace zone with at least 750 commuters, which is a single big site or a dense block of jobs; touching zones are merged. That gives 36 destinations, including QMC and University Park, City Hospital, the city-centre offices, Victoria Centre, NTU's campuses and the business parks. They take 28% of commuters and 32% of bus commuters near the network.",
    "Each stop joins the destination it reaches soonest by bus and walking. These catchments score Q = 0.84. But 36 plain k-means regions score 0.87, and the communities agree more with the k-means regions than with the catchments (NMI 0.76 against 0.69). The same holds for every threshold from 500 to 1,500 commuters. So the communities are about geography, not destinations.",
    "If asked why 2011: the 2021 census was taken during a lockdown, so the ONS advises care with its travel-to-work data. Workplace data count workers, not students, so campuses appear through their staff.",
  ));
}

// 18-19. links, P-space -------------------------------------------------------------------------
if (ALL_BACKUPS) {
backup("Which links matter?", "BACKUP · CENTRALITY", "edge_betweenness.png", 2400, 1800, [
  b("Edge betweenness: "), t("the share of all shortest paths that use a link.", { breakLine: true }),
  b("By travel time: "), t("the busiest link carries 22% of shortest paths, against 2% in G(n, m) and 4–5% in the configuration models.", { breakLine: true }),
  b("By road distance (map): "), t("the link from Pryzm to Victoria Centre carries 26% of all shortest paths, the next city-centre links 16–17%, and each link from the station through the Meadows to Trent Bridge 13–14%."),
], "Map: shortest paths by road distance. Random graphs: shortest paths in minutes, with the real link times in a random order.",
"If asked which links matter: by road distance the link from Pryzm to Victoria Centre carries 26% of all shortest paths, and the next city-centre links 16 to 17%, and each link of the corridor from the station through the Meadows to Trent Bridge 13 to 14%. By travel time the busiest link carries 22%, against 2% in G(n, m) and 4 to 5% in the configuration models, which get the real link times in a random order.");
backup("P-space is a small world", "BACKUP · ONE SPACE, TWO SPACES", "small_world.png", 1440, 960, [
  b("L-space: "), t("stops joined when consecutive on a trip (2,474 links). Paths 4.3 × random, clustering 29 × random: not a small world.", { breakLine: true }),
  b("P-space: "), t("stops joined when one route serves both (101,762 links; each route is a clique). Paths 1.37 × random, clustering 16 × random: a small world. A path of k links means k − 1 changes.", { breakLine: true }),
  t("Against random route assignments that keep every route's length: paths 1.38 ×, clustering 1.23 ×."),
], "L-space and P-space: von Ferber et al. (2009). Small worlds: Watts and Strogatz (1998).",
"If the supervisor's 'one space, two space' meant L-space and P-space: this is the same comparison in P-space. Route to route it is a small world: 1.68 changes on average. Only swaps work there, because stub matching essentially never gives a simple graph (ν = 143.5, so P ≈ 10^-2,268).");

}
// 20. references
pres.addSection({ title: "References" });
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "References" });
  s.addText("REFERENCES", { placeholder: "eyebrow" });
  s.addText("References", { placeholder: "title" });
  const refs = [
    "Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, P10008.",
    "Callaway, D. S., Newman, M. E. J., Strogatz, S. H. and Watts, D. J. (2000) 'Network robustness and fragility: percolation on random graphs', *Physical Review Letters*, 85(25), pp. 5468–5471.",
    "Cohen, R., Erez, K., ben-Avraham, D. and Havlin, S. (2000) 'Resilience of the Internet to random breakdowns', *Physical Review Letters*, 85(21), pp. 4626–4628.",
    "Danon, L., Díaz-Guilera, A., Duch, J. and Arenas, A. (2005) 'Comparing community structure identification', *Journal of Statistical Mechanics*, P09008.",
    "Erdős, P. and Rényi, A. (1959) 'On random graphs I', *Publicationes Mathematicae Debrecen*, 6, pp. 290–297.",
    "Fortunato, S. and Barthélemy, M. (2007) 'Resolution limit in community detection', *PNAS*, 104(1), pp. 36–41.",
    "Fosdick, B. K., Larremore, D. B., Nishimura, J. and Ugander, J. (2018) 'Configuring random graph models with fixed degree sequences', *SIAM Review*, 60(2), pp. 315–355.",
    "Freeman, L. C. (1977) 'A set of measures of centrality based on betweenness', *Sociometry*, 40(1), pp. 35–41.",
    "Girvan, M. and Newman, M. E. J. (2002) 'Community structure in social and biological networks', *PNAS*, 99(12), pp. 7821–7826.",
    "Hubert, L. and Arabie, P. (1985) 'Comparing partitions', *Journal of Classification*, 2(1), pp. 193–218.",
    "Leicht, E. A. and Newman, M. E. J. (2008) 'Community structure in directed networks', *Physical Review Letters*, 100, 118703.",
    "Molloy, M. and Reed, B. (1995) 'A critical point for random graphs with a given degree sequence', *Random Structures & Algorithms*, 6(2–3), pp. 161–180.",
    "Newman, M. E. J. and Girvan, M. (2004) 'Finding and evaluating community structure in networks', *Physical Review E*, 69, 026113.",
    "Traag, V. A., Waltman, L. and van Eck, N. J. (2019) 'From Louvain to Leiden: guaranteeing well-connected communities', *Scientific Reports*, 9, 5233.",
    "van der Hofstad, R. (2017) *Random Graphs and Complex Networks, Volume 1*. Cambridge University Press.",
    "von Ferber, C., Holovatch, T., Holovatch, Yu. and Palchykov, V. (2009) 'Public transport networks: empirical analysis and modeling', *European Physical Journal B*, 68, pp. 261–275.",
    "Watts, D. J. and Strogatz, S. H. (1998) 'Collective dynamics of \"small-world\" networks', *Nature*, 393, pp. 440–442.",
    "Data: Nottingham City Transport GTFS timetable (downloaded 23 Nov 2026; service day Wednesday 25 Nov 2026); Office for National Statistics, 2011 Census (WP703EW; WU03EW; workplace zones; Classification of Workplace Zones), Open Government Licence v3.0, contains OS data © Crown copyright and database right; © OpenStreetMap contributors (ODbL).",
  ];
  // *...* marks a journal or book title, set in italics
  const refRuns = [];
  refs.forEach((r, i) => {
    r.split("*").forEach((part, j) => { if (part) refRuns.push({ text: part, options: j % 2 ? { italic: true } : {} }); });
    refRuns[refRuns.length - 1].options.breakLine = i < refs.length - 1;
  });
  s.addText(refRuns, {
    objectName: "reference list", isTextBox: true, x: 0.6, y: 1.55, w: 12.13, h: 5.35, fontSize: 10, color: C.text2, margin: 0, valign: "top", paraSpaceAfter: 4 });
  s.addNotes("CHECK EVERY REFERENCE before the talk. See presentation/revision/Flight notes - answers.md for which ones Claude has checked online and which still need checking against the original (authors, year, title, journal, pages).");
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
