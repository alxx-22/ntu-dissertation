# Revision for the 7 December talk

Revision for Monday's talk, for the 9-slide deck: a podcast in eight episodes, a video that answers your 24 flight notes, the same answers in writing, and a pack to read. Made on 5 and 6 December 2026.

| File | What it is |
| --- | --- |
| `podcast/` | **The podcast:** eight MP3s, 1 hour 53 minutes in all. Two voices: Emma asks, George explains. Any music or podcast app plays them offline |
| `video/Flight notes explained.mp4` | **The video:** all 24 of your flight notes answered in full, with the maths on screen (1 hour 22 minutes, 58 MB). Each note is a chapter you can jump to, and it has English subtitles, also in `video/Flight notes explained.srt` |
| `Flight notes - answers.md` | The same 24 answers in writing, with the maths in LaTeX. GitHub shows the maths when you open the file |
| `Revision pack.pdf` | **The written pack, sized for a phone screen** (57 pages): a plan for Sunday evening and Monday morning, every slide with a picture and what to say, the numbers to know, the maths step by step, 42 likely questions with model answers, exercises with answers, the caveats and the references |
| `Revision pack.md` | The same pack in Markdown: the version to edit |
| `scripts/` | The episode scripts, one Markdown file each. Read them instead of listening if you prefer |
| `video/Flight notes explained - script.md` | The video's script: each chapter's picture and the lines read over it. `video/style.css` and `video/frames.js` draw the pictures |
| `make_podcast.py`, `make_video.py`, `make_pdf.py` | Turn the scripts into the MP3s and the video, and the pack into the PDF |

## The episodes

| # | Episode | Length | What it covers |
| --- | --- | --- | --- |
| 1 | The story of the talk | 8:36 | The whole talk in one go: the two questions, the nine slides and their timings, and the eleven backups |
| 2 | The graph, the diameter and betweenness | 16:14 | Slides 2 to 5: how the timetable becomes a graph, why stops are merged within 35 metres, degrees against Poisson, the weights, shortest paths, the diameter, betweenness and Spearman's rank correlation |
| 3 | Random graphs, the maths | 14:45 | Slide 6 and backups 11 and 12: G(n, m), the configuration model by stub matching (the loop counts, ν and the Poisson limit, why rejection gives uniform graphs) and by edge swaps (why the chain is uniform in the long run, and how many swaps) |
| 4 | Real against random | 11:34 | Slide 7 and backups 16, 18 and 19: paths, clustering and triangles, the busiest link, algebraic connectivity, random failures and the percolation theory behind them, P-space as a small world |
| 5 | Communities, colour lines and commuting zones | 13:47 | Slide 8 and backups 13, 15 and 17: modularity, Louvain and Leiden, why random graphs score high too, comparing splits fairly, NCT's colour lines, and the next steps for communities: walking, the census commuting zones, the workplace catchments and NMI |
| 6 | The quotient graph, the plan and the bigger picture | 10:26 | Backup 14 and slide 9: the quotient graph and why it keeps Q, the resolution limit, the six next steps and the maths behind them, the caveats to say out loud, why the work matters, handling questions |
| 7 | The talk, read through | 12:02 | Slides 1–9 read from the speaker notes, to hear how the talk flows |
| 8 | Question drill | 25:17 | The 42 questions of the pack's question bank. Emma asks, you get six seconds to answer in your head, then George gives a model answer |

## The video

`video/Flight notes explained.mp4` is 1 hour 22 minutes long (58 MB). It goes through all 24 of your flight notes in order, with every answer from `Flight notes - answers.md` in full: the picture shows the maths and the numbers, and Emma and George talk them through. Each note is a chapter: in VLC, QuickTime or most phone players, open the chapter list to jump to one. The subtitles show the written text; turn them on in the player, or keep `video/Flight notes explained.srt` beside the MP4.

| Starts at | Chapter |
| --- | --- |
| 0:00 | Your flight notes, explained |
| 0:53 | Note 1 · Why undirected, when 91% of links are one way? |
| 4:18 | Note 2 · Why merge same-name stops within 35 m? |
| 8:31 | Note 3 · Where is the ring road? |
| 11:52 | Note 4 · The maths behind the betweenness formula |
| 15:20 | Note 5 · Stub matching and edge swaps, in full |
| 26:23 | Note 6 · Erdős–Rényi: mean degree and degree distribution |
| 30:17 | Note 7 · ν and the maths behind it |
| 36:24 | Note 8 · Real against random: paths and triangles |
| 41:50 | Note 9 · Modularity, with real-world context |
| 48:19 | Note 10 · NMI and the Rand index, labelled as next |
| 50:14 | Note 11 · Formulas in LaTeX |
| 50:56 | Note 12 · How Louvain works, with real examples |
| 54:54 | Note 13 · Walking between stops |
| 57:08 | Note 14 · Does Louvain depend on direction? |
| 58:41 | Note 15 · Commuting and walking, labelled as next |
| 59:32 | Note 16 · What do the communities actually show? |
| 1:03:05 | Note 17 · Random failures, as a next step |
| 1:06:22 | Note 18 · The configuration model: direction and self-loops |
| 1:08:48 | Note 19 · Should the quotient graph come first? |
| 1:10:45 | Note 20 · A very short literature review |
| 1:12:12 | Note 21 · No dates on what's next |
| 1:13:04 | Note 22 · Why no waiting or transfer time? |
| 1:16:12 | Note 23 · Why Poisson and not binomial? |
| 1:19:54 | Note 24 · The question list |
| 1:20:50 | References and credits |

## Using them before the talk

1. Section 2 of the pack is the plan. Sunday evening: the answers sheet or the video (notes 1, 2, 5, 7, 16 and 23 are the ones most likely to come up), then episode 8, the question drill, then the talk once against a stopwatch. Monday morning: episode 7, then sections 3 and 8 of the pack.
2. To keep the files on your phone, open each one on GitHub and use the download button.
3. The drill asks the questions in the same order as section 6 of the pack, so you can tick the ones you missed and read their answers.

## How far to trust it

- Every number comes from the analysis outputs in `../../outputs/`: the `summary.md` files, their data tables, and a few direct counts on the saved graphs in `outputs/network_metrics/` (for example, how many stops have as many links in as out). The worked answers in section 7 of the pack were checked by hand.
- All the maths is about the undirected graph: a link joins two stops, whichever way the buses run. Every step is proved in the pack or the answers sheet, or cited to a published result. Rough approximations are labelled as estimates.
- Every spoken line of the podcast and the video was transcribed back with the Whisper speech-recognition model (small.en) and compared with the script: about 99% of the characters match. Lines with real mistakes, mostly a zero added to or dropped from a long decimal, were made again until they read correctly. What is left is spelling, number formats and words that sound alike (wait and weight), so the subtitles and the scripts are the reference for exact wording.
- For the voice only, numbers are written out as words and some names and symbols are respelled (Erdős–Rényi, Dijkstra, Brandes, Barthélemy, Havel–Hakimi, Cauchy–Schwarz, Sneinton; ν is read "new" and − "minus"). In the video, decimals with three or more zeros after the point are read in powers of ten (0.00029 is "2.9 times ten to the minus four"). The written scripts and the video's subtitles keep the right spelling and the decimals.
- **References.** Their details (authors, year, title, journal, volume and pages) were checked online on 6 December against publisher or index records. That confirms each one exists and is cited correctly; it is not a reading of the papers, so **check every reference yourself**, as NTU's rules require. Norris (1997), Theorem 1.8.3, is only partly checked: check its statement in the book. Section 9 of the pack has the list and the details still to check.
- The scripts, the pack, the answers, the video and the voices were all made with AI. They are revision material, not part of the submission, but if the presentation's AI usage form asks how you prepared, include them.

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
- A line whose length is far from what its word count predicts, or that stalls in the middle, is made again with the next seed, up to four times. Lines fixed after the speech-recognition check were retaken with other seeds, which are not in the script, so a rebuild without the cache brings back their first versions.
- Episode 8 takes its questions from section 6 of `Revision pack.md`, so re-render it after editing the questions.
- The voice reads a copy of the text: numbers are written out as words, British style ("1,964" is "one thousand nine hundred and sixty-four", "0.92" is "nought point nine two", "2011" is "twenty eleven"), and a word it gets wrong can be respelled in `SAY`, near the top of `make_podcast.py`.
- The voices are `anna` (Emma) and `stuart_bell` (George) from Kyutai's Pocket TTS, a 100-million-parameter model that runs on an ordinary CPU. All eight episodes took about 20 minutes on the cloud machine's four CPU cores. The cover picture is `outputs/talk_figures/cover_network.png`, cropped square.
- Licences (also in each MP3's comment tag): the Pocket TTS code is MIT and its model is CC BY 4.0 (Kyutai). `anna` comes from speaker p228 of the CSTR VCTK Corpus (University of Edinburgh, CC BY 4.0). `stuart_bell` comes from Voice-Zero, a set of LibriVox narrators' voices (CC0).
- Built with pocket-tts 4.0.1, torch 2.15.0 (CPU), soundfile 0.14.0, numpy 2.5.5 and ffmpeg 6.1.1, on Python 3.13.
- The first version of the podcast (5 December) used the Kokoro-82M voices `bf_emma` and `bm_george`, which sounded flat. It is still in the git history, with the Kokoro version of `make_podcast.py`, at commit `7b28f68`.

### The video

Needs the podcast's Python (above) and `ffmpeg`, plus Node.js with Playwright, its Chromium and KaTeX. KaTeX is the one installed for the deck (`npm install --prefix /tmp/node_deck katex`, see `../deck/README.md`); on the cloud machine Playwright is installed globally:

```bash
NODE_PATH=/tmp/node_deck/node_modules:/opt/node22/lib/node_modules /tmp/ptts/bin/python -I presentation/revision/make_video.py
```

- `--check` prints what the voices will read and each chapter's length, with no audio or pictures; `--frames /tmp/frames` makes only the pictures, to look at; `--cache`, `--workers` and `--out` work as for the podcast.
- The script is `video/Flight notes explained - script.md`. Each `##` heading is a chapter: an HTML picture (styled by `video/style.css`, with the maths typeset by KaTeX and drawn in Chromium by `video/frames.js`) and the lines read over it. `[2]` before a line means it is spoken while step 2 of the picture shows; the parts marked `data-step` appear in turn, outlined in orange while they are spoken about.
- The voices and the cache are the podcast's, so a line already made for the podcast is not made again. Making all the video's lines took about 20 minutes on the cloud machine's four cores, and the pictures and the encoding about 8 more.
- The video is 1920 × 1080 at 10 frames a second (the picture only changes between lines), H.264 with mono AAC sound at 64 kbit/s, one chapter per note, and English subtitles both inside the MP4 and in the `.srt` beside it. The subtitles show the written text, not the respelled copy the voice reads.
- Lines fixed after the speech-recognition check were retaken with other seeds, as for the podcast, so a rebuild without the cache brings back their first versions.
- Built with KaTeX 0.19.1, Playwright 1.63.0 on Node 22, ffmpeg 6.1.1 and the podcast's Python packages.

### The PDF

Needs the Python packages `markdown` and `pypdf` (3.11.4 and 6.17.0 were used), and Node.js with Playwright and its Chromium (Node 22, Playwright 1.63.0):

```bash
NODE_PATH=$(npm root -g) python3 -I presentation/revision/make_pdf.py
```

The page is 100 × 178 mm, about a phone screen's shape. Each numbered section starts a new page, the contents list links to the sections, and the PDF has bookmarks. The slide pictures come from `../deck/previews/`, so rebuild the deck first if the slides change. The fonts are DejaVu Sans and DejaVu Sans Mono, which have every maths symbol the pack uses.
