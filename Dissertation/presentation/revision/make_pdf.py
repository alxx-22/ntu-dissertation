"""Print `Revision pack.md` as a phone-sized PDF (`Revision pack.pdf`).

The page is 100 mm by 178 mm, about a phone screen's shape, so it reads without zooming.
Each numbered section starts a new page, the contents list links to the sections, and the
PDF has bookmarks. The slide pictures come from `../deck/previews/`. The fonts are DejaVu
Sans and DejaVu Sans Mono, which have every maths symbol the pack uses.

Needs the Python packages `markdown` and `pypdf`, and Node.js with Playwright and its Chromium. Run from
the Dissertation folder:

    <python with markdown> -I presentation/revision/make_pdf.py
"""
from __future__ import annotations

import re
import subprocess
import tempfile
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject

HERE = Path(__file__).resolve().parent
SRC = HERE / "Revision pack.md"
PDF = HERE / "Revision pack.pdf"

NAVY, INK2, ORANGE, BLUE, PAPER, HAIR = "#14213D", "#4A5568", "#B4491A", "#2A78D6", "#F2EFE8", "#E2DED5"

CSS = f"""
@page {{ size: 100mm 178mm; margin: 7mm 6mm 9mm 6mm; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: "DejaVu Sans", sans-serif; font-size: 9.4pt; line-height: 1.4; color: #1D2433; margin: 0; }}
h1 {{ font-size: 15pt; line-height: 1.2; color: {NAVY}; margin: 0 0 3mm; }}
h2 {{ font-size: 12pt; color: {NAVY}; border-bottom: 1.4pt solid {ORANGE}; padding-bottom: 1mm;
      margin: 0 0 2.5mm; break-before: page; break-after: avoid; }}
h3 {{ font-size: 10pt; color: {NAVY}; margin: 4mm 0 1.5mm; break-after: avoid; }}
p {{ margin: 0 0 2mm; }}
ul, ol {{ margin: 0 0 2mm; padding-left: 4.5mm; }}
ol {{ padding-left: 6.5mm; }}
li.check {{ list-style: none; margin-left: -4.5mm; padding-left: 4.5mm; text-indent: -4.5mm; }}
li {{ margin: 0 0 0.8mm; }}
strong {{ color: {NAVY}; }}
a {{ color: {BLUE}; text-decoration: none; }}
code {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; background: {PAPER}; padding: 0 0.6mm; border-radius: 0.6mm; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8pt; line-height: 1.3; margin: 0 0 3mm; }}
th {{ text-align: left; color: {NAVY}; border-bottom: 1pt solid {NAVY}; padding: 1mm 1mm 0.8mm; }}
td {{ border-bottom: 0.5pt solid {HAIR}; padding: 0.9mm 1mm; vertical-align: top; }}
tr {{ break-inside: avoid; }}
.toc {{ background: {PAPER}; border-radius: 1.5mm; padding: 2.5mm 3mm 1mm; margin: 3mm 0; }}
.toc ul {{ list-style: none; padding-left: 0; margin: 0; }}
.toc li {{ margin: 0 0 1.4mm; }}
p.q {{ margin: 3.2mm 0 0.6mm; break-after: avoid; }}
p.q strong {{ color: {ORANGE}; }}
p.slide {{ margin: 3.5mm 0 0.8mm; break-after: avoid; }}
p:has(> img) {{ margin: 0 0 1.5mm; break-inside: avoid; break-after: avoid; }}
img {{ width: 100%; display: block; border: 0.5pt solid {HAIR}; border-radius: 1mm; }}
"""


def html_body(text: str) -> str:
    text = text.replace("- [ ] ", "- ☐ ")                     # checkboxes as boxes
    text = text.replace("\n## 1.", "\n[TOC]\n\n## 1.", 1)     # contents list before section 1
    md = markdown.Markdown(extensions=["tables", "sane_lists", "toc"],
                           extension_configs={"toc": {"toc_depth": "2-2", "title": "Contents"}})
    body = md.convert(text)
    body = re.sub(r'<p><strong>(Q\d+\.)', r'<p class="q"><strong>\1', body)              # questions
    body = re.sub(r'<p><strong>(\d+ · )', r'<p class="slide"><strong>\1', body)          # slide blocks
    body = body.replace("<li>☐ ", '<li class="check">☐ ')                              # box, no bullet
    body = re.sub(r'<td>(\d:\d\d–\d:\d\d)</td>', r'<td style="white-space: nowrap">\1</td>', body)  # flight-plan times
    return body


def fix_bookmarks(pdf: Path, text: str) -> None:
    """Chromium drops the space where a heading wraps onto a second line ("Monday'stalk").
    Put each bookmark's title back to its heading's own text."""
    squash = lambda t: re.sub(r"\s+", "", t)
    want = {squash(h): h for h in re.findall(r"^#{1,3} (.+)$", text, re.M)}
    w = PdfWriter(clone_from=PdfReader(pdf))

    def walk(node) -> None:
        while node is not None:
            node = node.get_object()
            title = want.get(squash(str(node["/Title"])))
            if title:
                node[NameObject("/Title")] = TextStringObject(title)
            if "/First" in node:
                walk(node["/First"])
            node = node.get("/Next")

    if "/Outlines" in w._root_object:
        walk(w._root_object["/Outlines"].get_object().get("/First"))
    w.write(pdf)


def main() -> None:
    title = "Revision pack for Monday's talk"
    html = (f"<!DOCTYPE html><html lang='en-GB'><head><meta charset='utf-8'><title>{title}</title>"
            f"<base href='{HERE.as_uri()}/'>"
            f"<style>{CSS}</style></head><body>{html_body(SRC.read_text(encoding='utf-8'))}</body></html>")
    footer = ("<div style=\"font-family: 'DejaVu Sans'; font-size: 6.5pt; color: #8A93A3; width: 100%; "
              "text-align: center;\"><span class='pageNumber'></span> / <span class='totalPages'></span></div>")
    js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + process.argv[2], {{ waitUntil: 'load' }});
  await page.pdf({{ path: process.argv[3], width: '100mm', height: '178mm', printBackground: true,
    preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: {footer!r}, outline: true, tagged: true }});
  await browser.close();
}})();
"""
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "pack.html"
        page.write_text(html, encoding="utf-8")
        script = Path(tmp) / "print.js"
        script.write_text(js, encoding="utf-8")
        subprocess.run(["node", str(script), str(page), str(PDF)], check=True)
    fix_bookmarks(PDF, SRC.read_text(encoding="utf-8"))
    print(f"{PDF.name}: {PDF.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
