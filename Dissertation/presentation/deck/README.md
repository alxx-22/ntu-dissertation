# The PowerPoint deck for 7 December 2026

The deck is `../Nottingham buses against random graphs - 9 slides.pptx`. It was rebuilt on 6 December from the student's flight notes.

**Slides 1 to 9 are the talk (10 minutes):**

1. the cover;
2. from timetable to weighted graph;
3. long chains along roads (degrees against Poisson, the diameter);
4. two corridors carry the shortest paths (betweenness);
5. the central stops are not the busy stops (Spearman's rank correlation);
6. three ways to make a random Nottingham (the maths);
7. longer paths and far more triangles than chance;
8. real communities, but not NCT's colour lines;
9. the take-home and next steps.

**After the talk:** slides 10 and 11 are what's next, work that has started: first looks at walking links and commuting zones (10), and the quotient graph (11). Slide 12 has the references. The other backups (the modelling choices, Poisson against binomial, stub matching and ν, comparing splits, random failures, workplaces, edge betweenness and P-space) are switched off in `build_deck.js`; set `ALL_BACKUPS` to `true` there and rebuild to put them back as slides 10 to 20.

`../outline - 9 slides.md` has each slide's message, a short script and the likely questions; its notes on backups describe the slides that are now switched off. Every talk slide's speaker notes give the script and how long to take; the timings add up to 9:30. `previews/` has a picture of each slide, so you can check it on GitHub or a phone.

**Every formula is LaTeX.** `equations.js` holds the LaTeX source of each one. `make_equations.js` typesets them with KaTeX (the same fonts and layout as LaTeX) into transparent pictures in `assets/eq_*.png`. The deck places those pictures at a chosen font size, with alternative text for screen readers. To get an editable formula in PowerPoint, use Insert › Equation, switch the input to LaTeX and paste the source from `equations.js`. The same source goes straight into the written report inside `\[ … \]`.

**Before the talk:**

- **Slide 1:** put your name and your supervisor's name in the `[Your name]` and `[supervisor's name]` placeholders. Also set the author under File › Info.
- **Slide 12:** check every reference against the original. `../outline - 9 slides.md` says which details Claude checked online on 6 December. You must still check them yourself.
- **Every slide:** open the deck in PowerPoint and look at each one. The previews come from LibreOffice, which can wrap text slightly differently. The charts on slides 3 and 7, and the table on slide 8, are native PowerPoint objects: click one to change its colours or numbers.

| File | What |
| --- | --- |
| `build_deck.js` | Builds the deck with pptxgenjs: theme, three layouts (cover, content, dark), sections, charts, tables, formulas and speaker notes |
| `equations.js` | Every formula in the deck, in LaTeX, with its alternative text |
| `make_equations.js` | Typesets `equations.js` with KaTeX in a headless browser and writes `assets/eq_*.png` and `assets/equations.json` (each picture's size) |
| `make_assets.py` | Crops the analysis figures from `../../outputs/` into `assets/` (the slide title and text replace the figures' own titles) and tints white backgrounds to the card colour |
| `assets/` | The cropped figures and formula pictures the deck uses |
| `previews/` | One picture per slide (`slide-01.jpg` to `slide-12.jpg`), rendered by LibreOffice |

## Rebuilding it

Run every step from the `Dissertation` folder, after the analyses.

1. Crop the figures:

   ```bash
   .venv/bin/python -I presentation/deck/make_assets.py
   ```

2. Install pptxgenjs and KaTeX once, in a folder outside the repo:

   ```bash
   npm install --prefix /tmp/node_deck pptxgenjs katex
   ```

3. Typeset the formulas. This needs Playwright and its Chromium browser. The cloud machine has them; on a PC, run `npm install --prefix /tmp/node_deck playwright` and then `npx --prefix /tmp/node_deck playwright install chromium`. Then run:

   ```bash
   NODE_PATH=/tmp/node_deck/node_modules node presentation/deck/make_equations.js
   ```

   On the cloud machine Playwright is installed globally, so add its folder: `NODE_PATH=/tmp/node_deck/node_modules:/opt/node22/lib/node_modules`.

4. Build the deck:

   ```bash
   NODE_PATH=/tmp/node_deck/node_modules node presentation/deck/build_deck.js <path to apply_theme.js>
   ```

The charts read their numbers from:

- `outputs/basics/results.json`;
- `outputs/null_models/results.json`;
- `outputs/colour_lines/results.json`.

So re-running those analyses and rebuilding updates the charts. Formulas that quote a number, such as ν = 1.89, are typed into `equations.js`, so change them there if a result changes.

`apply_theme.js` comes with the PowerPoint skill that Claude Code used. It writes the theme colours (navy, paper and orange) into the file. Without it the deck still builds, but the colours fall back to Office's standard palette.

Re-running overwrites the `.pptx`, so close it in PowerPoint first.

To change a number or a sentence, edit `build_deck.js` and rebuild. Every slide is one block, marked with a comment. You can also edit the `.pptx` directly in PowerPoint, but a rebuild would overwrite those edits.
