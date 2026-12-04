# The PowerPoint deck for 7 December 2026

The deck is `../Nottingham buses against random graphs - 7 slides.pptx`. Slides 1 to 7 are the talk (10 minutes). Slides 8 to 11 are backups for questions: edge betweenness, P-space as a small world, random failures against theory, and the references. Every slide's speaker notes say what to say and how long to take. `previews/` has a picture of each slide, so you can check it on GitHub or a phone.

**Before the talk:**

- Put your name and your supervisor's name on slide 1. Both are `[Your name]` and `[supervisor's name]` placeholders. Also set the author under File › Info.
- Check every reference on slide 11 against the original. None has been verified.
- Open the deck in PowerPoint and look at every slide. The previews come from LibreOffice, which can wrap text slightly differently.

| File | What |
| --- | --- |
| `build_deck.js` | Builds the deck with pptxgenjs: theme, three layouts (cover, content, dark), sections, speaker notes |
| `make_assets.py` | Crops the analysis figures from `../../outputs/` into `assets/` (the slide title and text replace the figures' own titles) and tints white backgrounds to the card colour |
| `assets/` | The cropped figures the deck uses |
| `previews/` | One picture per slide (`slide-01.jpg` to `slide-11.jpg`), rendered by LibreOffice |

## Rebuilding it

Run from the `Dissertation` folder, after the analyses. First crop the figures:

```bash
.venv/bin/python -I presentation/deck/make_assets.py
```

Install pptxgenjs once, in a folder outside the repo:

```bash
npm install --prefix /tmp/node_deck pptxgenjs
```

Then build the deck:

```bash
NODE_PATH=/tmp/node_deck/node_modules node presentation/deck/build_deck.js <path to apply_theme.js>
```

`apply_theme.js` comes with the PowerPoint skill that Claude Code used. It writes the theme colours (navy, paper, orange) into the file. Without it the deck still builds, but the colours fall back to Office's standard palette. Re-running overwrites the `.pptx`, so close it in PowerPoint first.

To change a number or a sentence, edit `build_deck.js` and rebuild. Every slide is one block, marked with a comment. You can also edit the `.pptx` directly in PowerPoint, but a rebuild would overwrite those edits.
