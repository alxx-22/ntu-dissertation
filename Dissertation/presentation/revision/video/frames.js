// Takes the pictures for the explainer video: one PNG per chapter and step.
// make_video.py writes each chapter as an HTML page and a job file, then runs:
//
//   node frames.js job.json
//
// Each page has a show(step) function that hides what has not been said yet and outlines what is
// being said now. KaTeX typesets the maths ($...$ and $$...$$) inside the browser. At every step the
// script also reports anything that runs off the page, so a layout problem shows up before the
// video is made.
//
// Needs Playwright (with its Chromium) and KaTeX on NODE_PATH; see ../README.md.
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const katexDist = path.join(path.dirname(require.resolve("katex/package.json")), "dist");

(async () => {
  const job = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: job.width, height: job.height }, deviceScaleFactor: 1 });
  const problems = [];
  let current = "";
  page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") problems.push(`${current}: ${m.text()}`); });
  page.on("pageerror", (e) => problems.push(`${current}: ${e}`));
  for (const ch of job.chapters) {
    current = ch.name;
    await page.goto("file://" + ch.html);
    await page.addStyleTag({ url: "file://" + path.join(katexDist, "katex.min.css") });
    await page.addScriptTag({ path: path.join(katexDist, "katex.min.js") });
    await page.addScriptTag({ path: path.join(katexDist, "contrib", "auto-render.min.js") });
    await page.evaluate(() => renderMathInElement(document.body, {
      delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }],
      throwOnError: false,
      errorCallback: (msg, err) => console.error("KaTeX: " + msg + " " + err),
    }));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForFunction(() => Array.from(document.images).every((i) => i.complete && i.naturalWidth > 0),
                               null, { timeout: 15000 }).catch(() => problems.push(`${ch.name}: an image did not load`));
    const found = new Set();
    for (const s of ch.steps) {
      await page.evaluate((n) => show(n), s);
      await page.screenshot({ path: ch.out.replace("{step}", String(s).padStart(2, "0")) });
      for (const p of await page.evaluate(() => overflow())) {
        if (!found.has(p)) { found.add(p); problems.push(`${ch.name} (step ${s}): ${p}`); }
      }
    }
  }
  await browser.close();
  for (const p of problems) console.log("PROBLEM " + p);
})();
