# NTU Mathematics: final year 2026/27 course material

Downloaded from NOW (now.ntu.ac.uk) on 2026-11-23: 343 files, 193 MB. Linear Systems lecture slides 1–20 were added the same day from the lecturer's GitHub site. Only modules labelled 2026/27 are included. Old 23/24, 24/25 and 25/26 rooms, and non-academic rooms (Sustainability, Plagiarism, etc.), are left out.

| Module | Files | Lecture | Seminar / examples | Past papers | Assessment | Index |
|---|---|---|---|---|---|---|
| MATH30461 Partial Differential Equations | 42 | 17 | 17 | 0 | 3 | [index](<MATH30461 Partial Differential Equations/_index.md>) |
| MATH30451 Linear Systems | 114 | 67 | 37 | 2 | 1 | [index](<MATH30451 Linear Systems/_index.md>) |
| MATH30421 Stochastic Processes | 43 | 29 | 6 | 0 | 1 | [index](<MATH30421 Stochastic Processes/_index.md>) |
| MATH30411 Numerical Analysis & Dynamical Systems | 71 | 36 | 16 | 0 | 9 | [index](<MATH30411 Numerical Analysis and Dynamical Systems/_index.md>) |
| MATH30324 Project & Professional Skills | 36 | 12 | 0 | 0 | 14 | [index](<MATH30324 Project and Professional Skills/_index.md>) |
| Course info (handbook, assessment schedules, module specs) | 56 | - | - | - | 5 | [index](<_Course Info - Mathematics 2026-27/_index.md>) |

## Seminar question maps: from a question to the right lecture page
Each module has a `_question-map.md`. For every seminar, example or problem sheet question it says what's being asked, which method to use, **where it's taught** (lecture and slide/page, linked so the PDF opens at that page) and **which worked example to copy**. It ends with a page-by-page guide to every lecture.

| Module | Question map | Covers |
|---|---|---|
| PDE | [question map](<MATH30461 Partial Differential Equations/_question-map.md>) | Example Sheets 1–9 → Lectures 1–10 (Sheet 9 Q4–5 need Lecture 11, not posted yet) |
| Linear Systems | [question map](<MATH30451 Linear Systems/_question-map.md>) | Problem Sheets 1–9 + Laplace/z sheet → Lectures 1–20, course notes, webbook sections |
| Stochastic Processes | [question map](<MATH30421 Stochastic Processes/_question-map.md>) | Probability, random walks & Markov chains, and renewal sheets → typed lecture notes + lecture decks |
| Numerical Analysis | [question map](<MATH30411 Numerical Analysis and Dynamical Systems/_question-map.md>) | Exercises 2.4, 2.8, 3.2, 3.5, 3.7 → typed notes ("Pg nT") + handwritten Lectures 1–9 |

## Layout

- Each module folder follows the module's structure on NOW. Sections are numbered in NOW's order, e.g. `06 Week 9`, `05 Example Sheets`.
- `_index.md` in each module groups everything into **Lecture material**, **Seminar & example sheets**, **Practice & past papers**, **Assessment & coursework**, and **Module info**. Each item links to the file, its extracted text, and the original page on NOW.
- `_text\` holds a plain-text copy of every document, laid out like the module folders, so the material can be searched.
- `_manifest.json` lists every item collected with its NOW source, including web links that weren't downloaded.

## Known gaps

- **Linear Systems past papers:** the *Past Papers* page names the 2024, 2025 and 2026 summer exams and their solutions, but nothing is uploaded yet, so there were no files to download.
- **Linear Systems lecture slides** are hosted on the lecturer's public GitHub site, not on NOW. They're saved in `MATH30451 Linear Systems\29 Lecture Slides (GitHub)\`: `Lecture 01.pdf` to `Lecture 20.pdf`, printed one slide per page with the maths rendered. `site\` holds the original slide pages, which open offline, though the maths needs internet to render. The online **webbook** isn't saved; the condensed course-notes PDF is included.
- **Scanned or handwritten files** are marked *scan/images* in the indexes: most Numerical Analysis lectures and notes, Stochastic Processes seminar sheets and solutions, and some solution sheets. The Stochastic Processes slides also put most of their maths in images. These need reading visually, because text search won't find their content.
- Old `.doc` files, zips and images have no extracted text.
- No lecture recordings were downloaded.

## Refreshing (new weeks get added through the year)

The scripts are in `D:\Claude\University\_tools\`. Ask Claude to "refresh my NTU material". It will:
1. open NOW in the in-app browser (you log in if asked);
2. run `collect-now.js` in the page, which builds one zip. You click **Save** once;
3. run `unpack.ps1` and then `build-index.ps1`.

After a refresh, `page-text.ps1` adds per-page text (with OCR for scans) for any new files, and `build-qmap.ps1` rebuilds the question maps from `_tools\qmaps\*.md`. **New sheets and lectures still have to be added to those map sources**, which needs a read of the new material, so ask Claude to "update the question maps".

Linear Systems slides: `save-ls-slides.ps1` re-saves them from GitHub. It needs no login and no clicks; it uses Edge in the background. Run `build-index.ps1` afterwards.
