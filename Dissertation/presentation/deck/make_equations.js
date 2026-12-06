// make_equations.js - typeset the deck's formulas (equations.js) as LaTeX, into transparent PNGs.
//
// KaTeX does the typesetting (the same fonts and layout as LaTeX) and a headless Chromium (Playwright) takes a
// picture of each formula. Writes assets/eq_<key>.png and assets/equations.json (each picture's size in pixels and
// the pixels per em, so build_deck.js can place every formula at a chosen font size).
//
// Run from the Dissertation folder, before build_deck.js:
//   NODE_PATH=<node_modules with katex>:<node_modules with playwright> node presentation/deck/make_equations.js
// (npm install --prefix /tmp/node_deck katex pptxgenjs; Playwright and its Chromium come with the cloud machine.)
const fs = require("fs");
const os = require("os");
const path = require("path");
const katex = require("katex");
const { chromium } = require("playwright");
const EQ = require("./equations.js");

const OUT = "presentation/deck/assets";
const EM = 40;        // CSS pixels per em in the page
const SCALE = 4;      // device pixels per CSS pixel: 160 pixels per em in the PNG
const NAVY = "#14213D";   // the deck's text colour (theme dk1)

function pngSize(file) {   // width and height from the PNG header
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

(async () => {
  const dist = path.dirname(require.resolve("katex"));
  const body = Object.entries(EQ).map(([key, e]) =>
    `<div class="row"><div class="eq" id="${key}">${katex.renderToString(e.tex, { displayMode: true, throwOnError: true, output: "html" })}</div></div>`).join("\n");
  const html = `<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://${dist}/katex.min.css">
<style>
  body { margin: 0; background: transparent; }
  .row { padding: 10px 0; }
  .eq { display: inline-block; padding: 4px 6px; font-size: ${EM}px; color: ${NAVY}; }
  .katex-display { margin: 0; }
</style></head><body>
${body}
</body></html>`;
  const page_file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "equations-")), "equations.html");
  fs.writeFileSync(page_file, html);

  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: SCALE, viewport: { width: 2400, height: 900 } });
  await page.goto("file://" + page_file);
  await page.evaluate(() => document.fonts.ready);
  const sizes = {};
  for (const key of Object.keys(EQ)) {
    const file = `eq_${key}.png`;
    await (await page.$("#" + key)).screenshot({ path: path.join(OUT, file), omitBackground: true });
    sizes[key] = { file, ...pngSize(path.join(OUT, file)), em: EM * SCALE };
    console.log(`${file}: ${sizes[key].w} x ${sizes[key].h}`);
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, "equations.json"), JSON.stringify(sizes, null, 1) + "\n");
})();
