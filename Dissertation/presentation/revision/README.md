# Revision for the 7 December talk

Offline revision for the flight home on 6 December: a podcast in eight episodes and a written pack to go with it. Made on 5 December 2026.

| File | What it is |
| --- | --- |
| `podcast/` | **The podcast:** eight MP3s, 1 hour 41 minutes in all. Two voices: Emma asks, George explains. Any music or podcast app plays them offline |
| `Revision pack.pdf` | **The written pack, sized for a phone screen** (43 pages): the flight plan, every slide with a picture and what to say, the numbers to know, the maths step by step, 43 likely questions with model answers, exercises with answers, the caveats and the references |
| `Revision pack.md` | The same pack in Markdown: the version to edit |
| `scripts/` | The episode scripts, one Markdown file each. Read them instead of listening if you prefer |
| `make_podcast.py` | Turns the scripts into the MP3s with an offline voice model |
| `make_pdf.py` | Prints the pack as the phone-sized PDF |

## The episodes

| # | Episode | Length | What it covers |
| --- | --- | --- | --- |
| 1 | The story of the talk | 7:43 | The whole talk in one go: the question, the seven slides and their timings, and the backups |
| 2 | The graph, the diameter and betweenness | 13:06 | Slides 2 and 3: how the timetable becomes a graph, degrees against Poisson, the weights, shortest paths, the diameter and betweenness |
| 3 | Random graphs, the maths | 11:59 | Slide 4: G(n, m), the configuration model by stub matching (loops, double links, the Poisson limit) and by edge swaps (why the chain is uniform, how many swaps) |
| 4 | Real against random | 10:40 | Slide 5 and backups 13–15: paths, clustering, the busiest link, algebraic connectivity, random failures and the percolation theory behind them, P-space as a small world |
| 5 | Communities, colour lines and commuting zones | 12:44 | Slide 6 and backups 8–10: modularity, Louvain and Leiden, why random graphs score high too, comparing splits fairly, NMI, the colour lines, the commuting zones and the workplace catchments |
| 6 | The quotient graph, the plan and the bigger picture | 8:20 | Slide 7 and backup 8: the quotient graph and why it keeps Q, the resolution limit, the plan and its maths, the caveats, why the work matters, handling questions |
| 7 | The talk, read through | 10:09 | Slides 1–7 read from the speaker notes, to hear how the talk flows |
| 8 | Question drill | 25:50 | The 43 questions of the pack's question bank. Emma asks, you get six seconds to answer in your head, then George gives a model answer |

## Using them on the flight

1. Before you leave, download the `podcast/` folder and `Revision pack.pdf` to your phone (on GitHub, open each file and use the download button). Section 1 of the pack is the checklist.
2. Follow the flight plan in section 2 of the pack: episodes 1–6, the maths with a pen, the question drill, then episode 7 just before you go through the slides.
3. The drill asks the questions in the same order as section 6 of the pack, so you can tick the ones you missed and read their answers.

## How far to trust it

- Every number comes from the deck's speaker notes and the `summary.md` files in `../../outputs/`. The worked answers in section 7 of the pack were checked by hand.
- The audio was checked by turning slices of it back into text with a speech-recognition model (Whisper) and comparing that with the scripts.
- For the voice only, a few names are respelled or given their sounds directly (Poisson, Louvain, Leiden, Laplacian, Erdős–Rényi, Dijkstra, Brandes); the written scripts keep the right spelling.
- **None of the references in section 9 of the pack has been checked.** Two of them, Brandes (2001) and Callaway et al. (2000), are in the pack but not on the slides.
- The scripts, the pack and the voices were all made with AI. They are revision material, not part of the submission, but if the presentation's AI usage form asks how you prepared, include them.

## Rebuilding

Edit a script or the pack, then rebuild from the `Dissertation` folder. The commands are for Linux (the cloud sessions); on the Windows PC use the venv's `python.exe` and backslashes.

### The podcast

Needs Python with `kokoro-onnx` and `soundfile`, and `ffmpeg` on the PATH. It also needs two model files, about 340 MB, which are not in the repo: `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the `model-files-v1.0` release of `thewh1teagle/kokoro-onnx` on GitHub. Put both in one folder outside the repo.

```bash
python3 -m venv /tmp/tts && /tmp/tts/bin/pip install kokoro-onnx soundfile
```

```bash
/tmp/tts/bin/python -I presentation/revision/make_podcast.py --models /path/to/model/folder
```

- `--only 03 08` renders just those episodes; `--check` prints what the voice will read, without audio.
- Episode 8 takes its questions from section 6 of `Revision pack.md`, so re-render it after editing the questions.
- A word the voice gets wrong can be respelled in `SAY` or given its sounds in `PHONEMES`, both near the top of `make_podcast.py`.
- The voices are `bf_emma` and `bm_george` from Kokoro-82M (Apache 2.0 licence), British English. All eight episodes took 34 minutes on the cloud machine's CPU. The cover picture is `outputs/talk_figures/cover_network.png`, cropped square.
- Built with kokoro-onnx 0.6.1, onnxruntime 1.32.0, soundfile 0.14.0, numpy 2.5.5 and ffmpeg 6.1.1.

### The PDF

Needs the Python packages `markdown` and `pypdf` (3.11.4 and 6.17.0 were used), and Node.js with Playwright and its Chromium (Node 22, Playwright 1.63.0):

```bash
NODE_PATH=$(npm root -g) python3 -I presentation/revision/make_pdf.py
```

The page is 100 × 178 mm, about a phone screen's shape. Each numbered section starts a new page, the contents list links to the sections, and the PDF has bookmarks. The slide pictures come from `../deck/previews/`, so rebuild the deck first if the slides change. The fonts are DejaVu Sans and DejaVu Sans Mono, which have every maths symbol the pack uses.
