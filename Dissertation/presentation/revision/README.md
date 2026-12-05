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
| 1 | The story of the talk | 7:53 | The whole talk in one go: the question, the seven slides and their timings, and the backups |
| 2 | The graph, the diameter and betweenness | 13:09 | Slides 2 and 3: how the timetable becomes a graph, degrees against Poisson, the weights, shortest paths, the diameter and betweenness |
| 3 | Random graphs, the maths | 12:01 | Slide 4: G(n, m), the configuration model by stub matching (loops, double links, the Poisson limit) and by edge swaps (why the chain is uniform, how many swaps) |
| 4 | Real against random | 10:40 | Slide 5 and backups 13–15: paths, clustering, the busiest link, algebraic connectivity, random failures and the percolation theory behind them, P-space as a small world |
| 5 | Communities, colour lines and commuting zones | 12:39 | Slide 6 and backups 8–10: modularity, Louvain and Leiden, why random graphs score high too, comparing splits fairly, NMI, the colour lines, the commuting zones and the workplace catchments |
| 6 | The quotient graph, the plan and the bigger picture | 8:24 | Slide 7 and backup 8: the quotient graph and why it keeps Q, the resolution limit, the plan and its maths, the caveats, why the work matters, handling questions |
| 7 | The talk, read through | 10:26 | Slides 1–7 read from the speaker notes, to hear how the talk flows |
| 8 | Question drill | 25:51 | The 43 questions of the pack's question bank. Emma asks, you get six seconds to answer in your head, then George gives a model answer |

## Using them on the flight

1. Before you leave, download the `podcast/` folder and `Revision pack.pdf` to your phone (on GitHub, open each file and use the download button). Section 1 of the pack is the checklist.
2. Follow the flight plan in section 2 of the pack: episodes 1–6, the maths with a pen, the question drill, then episode 7 just before you go through the slides.
3. The drill asks the questions in the same order as section 6 of the pack, so you can tick the ones you missed and read their answers.

## How far to trust it

- Every number comes from the deck's speaker notes and the `summary.md` files in `../../outputs/`. The worked answers in section 7 of the pack were checked by hand.
- Every line of the audio was turned back into text with a speech-recognition model (Whisper) and compared with the script: about 99% of the characters match, and nearly all the rest are spelling or formatting differences such as "7th" for "seventh". Four lines with real mistakes (a skipped phrase, a doubled word, a blurred word and Leiden said the Dutch way) were made again with new seeds and checked again.
- For the voice only, numbers are written out as words and a few names are respelled (Laplacian, Erdős–Rényi, Dijkstra, Brandes, Sneinton, Barthélemy); the written scripts keep the right spelling.
- **None of the references in section 9 of the pack has been checked.** Two of them, Brandes (2001) and Callaway et al. (2000), are in the pack but not on the slides.
- The scripts, the pack and the voices were all made with AI. They are revision material, not part of the submission, but if the presentation's AI usage form asks how you prepared, include them.

## Rebuilding

Edit a script or the pack, then rebuild from the `Dissertation` folder. The commands are for Linux (the cloud sessions); on the Windows PC use the venv's `python.exe` and backslashes.

### The podcast

Needs Python 3.10 or later with `pocket-tts` and `soundfile`, and `ffmpeg` on the PATH. `pocket-tts` brings PyTorch with it; the CPU version is enough. The first run downloads the voice model, about 340 MB, from Hugging Face into its cache folder, outside the repo. No account is needed.

On Linux, install the CPU version of PyTorch first, because the default one is several gigabytes bigger. On Windows the default one is already the CPU version, so only the second command is needed.

```bash
python3 -m venv /tmp/ptts && /tmp/ptts/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
```

```bash
/tmp/ptts/bin/pip install pocket-tts soundfile
```

```bash
/tmp/ptts/bin/python -I presentation/revision/make_podcast.py
```

- `--only 03 08` renders just those episodes; `--check` prints what the voice will read, without audio; `--workers 2` makes two lines at a time instead of up to four.
- Each line is saved in a cache folder (`revision-podcast-cache` in the system's temporary folder; `--cache` changes it), so after editing a script only the changed lines are made again. The model is random, but every line has its own fixed seed, so the same text always gives the same audio.
- A line whose length is far from what its word count predicts, or that stalls in the middle, is made again with the next seed, up to four times. The four lines fixed by hand after the speech-recognition check are not in the script, so a rebuild without the cache brings back their first versions.
- Episode 8 takes its questions from section 6 of `Revision pack.md`, so re-render it after editing the questions.
- The voice reads a copy of the text: numbers are written out as words, British style ("1,496" is "one thousand four hundred and ninety-six", "0.93" is "nought point nine three", "2011" is "twenty eleven"), and a word it gets wrong can be respelled in `SAY`, near the top of `make_podcast.py`.
- The voices are `anna` (Emma) and `stuart_bell` (George) from Kyutai's Pocket TTS, a 100-million-parameter model that runs on an ordinary CPU. All eight episodes took about 20 minutes on the cloud machine's four CPU cores. The cover picture is `outputs/talk_figures/cover_network.png`, cropped square.
- Licences (also in each MP3's comment tag): the Pocket TTS code is MIT and its model is CC BY 4.0 (Kyutai). `anna` comes from speaker p228 of the CSTR VCTK Corpus (University of Edinburgh, CC BY 4.0). `stuart_bell` comes from Voice-Zero, a set of LibriVox narrators' voices (CC0).
- Built with pocket-tts 4.0.1, torch 2.15.0 (CPU), soundfile 0.14.0, numpy 2.5.5 and ffmpeg 6.1.1, on Python 3.13.
- The first version of the podcast (5 December) used the Kokoro-82M voices `bf_emma` and `bm_george`, which sounded flat. It is still in the git history, with the Kokoro version of `make_podcast.py`, at commit `7b28f68`.

### The PDF

Needs the Python packages `markdown` and `pypdf` (3.11.4 and 6.17.0 were used), and Node.js with Playwright and its Chromium (Node 22, Playwright 1.63.0):

```bash
NODE_PATH=$(npm root -g) python3 -I presentation/revision/make_pdf.py
```

The page is 100 × 178 mm, about a phone screen's shape. Each numbered section starts a new page, the contents list links to the sections, and the PDF has bookmarks. The slide pictures come from `../deck/previews/`, so rebuild the deck first if the slides change. The fonts are DejaVu Sans and DejaVu Sans Mono, which have every maths symbol the pack uses.
