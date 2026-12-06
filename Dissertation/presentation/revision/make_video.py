"""Make the explainer video `video/Flight notes explained.mp4` from its script.

The script is `video/Flight notes explained - script.md`. Each `##` heading is a chapter, with:

- an `eyebrow:` line (the small orange label above the title);
- an `html` block: the picture on screen, styled by `video/style.css`. A part marked
  `data-step="n"` appears at step n and stays; `data-step="a-b"` shows only from step a to step b.
  The part whose step is being spoken about is outlined in orange. Maths between dollar signs is
  typeset with KaTeX, as in the deck;
- turns such as `**George:** [2] text`: the text is spoken while step 2 of the picture is shown.

`{{contents}}` in an html block becomes the list of chapters. The voices, the respellings and the
cache of spoken pieces are the podcast's (`make_podcast.py`), so a line already made for the podcast
is not made again. The video gets chapters (one per note) and subtitles, which show the written text.

Run from the Dissertation folder, with the podcast's Python (pocket-tts, soundfile):

    <venv>/bin/python -I presentation/revision/make_video.py --check          # text and timings only
    <venv>/bin/python -I presentation/revision/make_video.py --frames /tmp/f   # pictures only, to look at
    <venv>/bin/python -I presentation/revision/make_video.py                   # the whole video

ffmpeg must be on the PATH, and node must find Playwright (with its Chromium) and KaTeX: set
NODE_PATH, or pass --node-path, to the node_modules folders that hold them.
"""
from __future__ import annotations

import argparse
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_podcast as pod  # noqa: E402  (the voices, respellings and cache)

VIDEO = HERE / "video"
SCRIPT = VIDEO / "Flight notes explained - script.md"
OUT = VIDEO / "Flight notes explained.mp4"      # with its subtitles beside it, as .srt
W, H, FPS = 1920, 1080, 10
LEAD = 0.9          # seconds on a chapter's first picture before anyone speaks
STEP_GAP = 0.7      # pause when the picture changes, so the eye can move before the voice does
CHAPTER_END = 1.4   # seconds of quiet at the end of a chapter
FOOT = "Nottingham's buses against random graphs · Your flight notes, explained"
CREDIT = ("Timetable: Nottingham City Transport's open GTFS feed. Maps and walking paths: "
          "© OpenStreetMap contributors (ODbL). Census: ONS, Open Government Licence v3.0; contains OS "
          "data © Crown copyright and database right. " + pod.CREDIT)

def small_decimal(m: re.Match) -> str:
    """0.00029 -> "2.9 times ten to the minus four": the voice adds or drops a zero in long runs of zeros."""
    zeros, digits = m.group(1), m.group(2).rstrip("0") or "0"
    mantissa = digits[0] + ("." + digits[1:] if len(digits) > 1 else "")
    return f"{mantissa} times ten to the minus {pod.words(len(zeros) + 1)}"


# Extra respellings for the video, applied before the podcast's own (make_podcast.say): stop and road
# codes such as W1, A52 or 53B are spaced out, so their numbers are read as numbers; decimals with three
# or more zeros after the point are read in powers of ten; a theorem number such as 1.8.3 is read in full.
PRE = [
    (r"\b([A-Z])(\d{1,2})\b", r"\1 \2"), (r"\b(\d{1,3})([A-Z])\b", r"\1 \2"),
    (r"\bB&Q\b", "B and Q"), (r"\bP\+R\b", "park and ride"), (r"\bigraph\b", "i graph"),
    (r"(?<![\d.])0\.(0{3,})(\d+)", small_decimal), (r"\b(\d+)\.(\d+)\.(\d+)\b", r"\1 point \2 point \3"),
]


def spoken(text: str) -> str:
    """Text as the voice should read it."""
    for pat, rep in PRE:
        text = re.sub(pat, rep, text)
    return pod.say(text)


CHAPTER = re.compile(r"^## (.+)$")
TURN = re.compile(r"^\*\*(Emma|George):\*\*\s*\[(\d+)\]\s*(.*)$")
SENT = re.compile(r"(?<=[.!?])\s+")


# ---------------------------------------------------------------------------- the script

def parse(path: Path) -> list[dict]:
    """Chapters: {title, eyebrow, html, turns: [(who, step, text)]}."""
    chapters: list[dict] = []
    cur, turn, in_html, buf = None, None, False, []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines() + ["## END"], 1):
        s = line.strip()
        if in_html:
            if s == "```":
                cur["html"], in_html = "\n".join(buf), False
            else:
                buf.append(line)
            continue
        m, t = CHAPTER.match(s), TURN.match(s)
        if (m or t or not s) and turn:
            cur["turns"].append(turn)
            turn = None
        if m:
            if cur:
                chapters.append(cur)
            if m.group(1) == "END":
                break
            cur = {"title": m.group(1).strip(), "eyebrow": "", "html": "", "turns": []}
        elif t:
            turn = (t.group(1), int(t.group(2)), t.group(3).strip())
        elif cur is None or not s or s.startswith(("*", "#", ">")):
            continue
        elif s.startswith("eyebrow:"):
            cur["eyebrow"] = s[len("eyebrow:"):].strip()
        elif s == "```html":
            in_html, buf = True, []
        elif turn:
            turn = (turn[0], turn[1], turn[2] + " " + s)
        else:
            raise ValueError(f"line {n}: text outside a turn: {s[:70]}")
    for ch in chapters:
        if not ch["turns"]:
            raise ValueError(f"chapter '{ch['title']}' has no turns")
    return chapters


def short_title(title: str) -> tuple[str, str]:
    """'Note 7 · ν and the maths' -> ('7', 'ν and the maths')."""
    m = re.match(r"Note (\d+) · (.+)", title)
    return (m.group(1), m.group(2)) if m else ("", title)


def contents(chapters: list[dict]) -> str:
    items = [short_title(c["title"]) for c in chapters]
    cells = "".join(f'<div><span>{n}</span>{htmlmod.escape(t)}</div>' for n, t in items if n).replace("ν", r"$\nu$")
    return f'<div class="toc">{cells}</div>'


PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><base href="{base}">
<link rel="stylesheet" href="style.css"></head>
<body>
<div class="eyebrow">{eyebrow}</div>
<div class="title">{title}</div>
<div class="body">
{body}
</div>
<div class="foot">{foot}</div>
<div class="count">{count}</div>
<script>
function range(s) {{ const p = s.split("-").map(Number); return [p[0], p.length > 1 ? p[1] : Infinity]; }}
function show(n) {{
  document.querySelectorAll("[data-step]").forEach((el) => {{
    const [a, b] = range(el.dataset.step);
    el.classList.toggle("hidden", !(n >= a && n <= b));
    el.classList.toggle("active", n === a && n > 0 && n < 999);
  }});
}}
function overflow() {{
  const out = [], lim = document.querySelector(".body").getBoundingClientRect();
  const seen = (el) => !el.closest(".hidden");
  document.querySelectorAll(".body *").forEach((el) => {{
    if (!seen(el) || el.closest(".katex")) return;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    const tag = el.tagName.toLowerCase() + (el.className && typeof el.className === "string" ? "." + el.className.split(" ")[0] : "");
    const txt = (el.textContent || "").trim().slice(0, 40);
    if (r.bottom > lim.bottom + 2) out.push(`${{tag}} runs ${{Math.round(r.bottom - lim.bottom)}} px below the page: "${{txt}}"`);
    if (r.right > lim.right + 2) out.push(`${{tag}} runs ${{Math.round(r.right - lim.right)}} px off the right: "${{txt}}"`);
  }});
  document.querySelectorAll(".card, .figure").forEach((c) => {{
    if (!seen(c)) return;
    const cr = c.getBoundingClientRect();
    c.querySelectorAll("*").forEach((el) => {{
      if (el.closest(".katex") && !el.classList.contains("katex") && !el.classList.contains("katex-html")) return;
      const r = el.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) return;
      const txt = (el.textContent || "").trim().slice(0, 40);
      if (r.right > cr.right + 1) out.push(`something runs ${{Math.round(r.right - cr.right)}} px out of its card: "${{txt}}"`);
      if (r.bottom > cr.bottom + 1) out.push(`something runs ${{Math.round(r.bottom - cr.bottom)}} px below its card: "${{txt}}"`);
    }});
  }});
  const t = document.querySelector(".title").getBoundingClientRect();
  if (t.bottom > lim.top) out.push(`the title runs into the page (${{Math.round(t.bottom - lim.top)}} px)`);
  return [...new Set(out)];
}}
</script>
</body></html>
"""


def page(ch: dict, i: int, total: int, toc: str) -> str:
    body = ch["html"].replace("{{contents}}", toc)
    n, _ = short_title(ch["title"])
    title = short_title(ch["title"])[1]                     # the eyebrow already says "Note n"
    # A sans-serif ν looks like a v, so KaTeX sets it (no math in this script uses the Unicode ν)
    body, title = body.replace("ν", r"$\nu$"), htmlmod.escape(title).replace("ν", r"$\nu$")
    return PAGE.format(base=VIDEO.as_uri() + "/", eyebrow=htmlmod.escape(ch["eyebrow"]),
                       title=title, body=body, foot=htmlmod.escape(FOOT),
                       count=f"Note {n} of 24" if n else "")


def make_frames(chapters: list[dict], folder: Path, node_path: str) -> dict[tuple[int, int], Path]:
    """One PNG per chapter and step. Returns {(chapter, step): png}."""
    folder.mkdir(parents=True, exist_ok=True)
    toc = contents(chapters)
    job = {"width": W, "height": H, "chapters": []}
    frames = {}
    for i, ch in enumerate(chapters):
        steps = sorted({s for _, s, _ in ch["turns"]})
        html_path = folder / f"ch{i:02d}.html"
        html_path.write_text(page(ch, i, len(chapters), toc), encoding="utf-8")
        job["chapters"].append({"name": ch["title"], "html": str(html_path), "steps": steps,
                                "out": str(folder / f"ch{i:02d}_s{{step}}.png")})
        for s in steps:
            frames[i, s] = folder / f"ch{i:02d}_s{s:02d}.png"
    (folder / "job.json").write_text(json.dumps(job), encoding="utf-8")
    env = dict(os.environ)
    if node_path:
        env["NODE_PATH"] = node_path
    r = subprocess.run(["node", str(VIDEO / "frames.js"), str(folder / "job.json")], env=env,
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr or r.stdout)
    issues = [ln[8:] for ln in r.stdout.splitlines() if ln.startswith("PROBLEM ")]
    for p in issues:
        print("  layout: " + p)
    missing = [p for p in frames.values() if not p.exists()]
    if missing:
        raise RuntimeError(f"{len(missing)} frame(s) not made, e.g. {missing[0]}")
    print(f"{len(frames)} pictures for {len(chapters)} chapters"
          + (f", {len(issues)} layout problem(s)" if issues else ", no layout problems"), flush=True)
    return frames


# ---------------------------------------------------------------------------- subtitles

def cue_parts(text: str, limit: int = 110) -> list[str]:
    """A long sentence split at commas, colons or semicolons into parts of about `limit` characters."""
    if len(text) <= limit:
        return [text]
    bits = re.split(r"(?<=[,;:])\s+", text)
    out, cur = [], ""
    for b in bits:
        if cur and len(cur) + 1 + len(b) > limit:
            out.append(cur)
            cur = b
        else:
            cur = f"{cur} {b}".strip()
    return out + [cur] if cur else out


def two_lines(text: str, width: int = 58) -> str:
    if len(text) <= width:
        return text
    mid, best = len(text) // 2, None
    for m in re.finditer(" ", text):
        if best is None or abs(m.start() - mid) < abs(best - mid):
            best = m.start()
    return text if best is None else text[:best] + "\n" + text[best + 1:]


def stamp(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def turn_cues(text: str, pieces: list[str], spans: list[tuple[float, float]]) -> list[tuple[float, float, str]]:
    """Subtitles for one turn: the written sentences, timed by the spoken pieces they fall in."""
    written = [s for s in SENT.split(re.sub(r"\*\*|`", "", text)) if s.strip()]
    spoken = [SENT.split(p) for p in pieces]
    cues = []
    if sum(len(s) for s in spoken) != len(written):         # cannot line up: show the spoken text
        written = [s for p in pieces for s in SENT.split(p)]
    k = 0
    for sents, (a, b) in zip(spoken, spans):
        mine = written[k:k + len(sents)]
        k += len(sents)
        weights = np.array([len(s) for s in sents], dtype=float)
        edges = a + (b - a) * np.concatenate([[0], np.cumsum(weights) / weights.sum()])
        for (s0, s1), w in zip(zip(edges[:-1], edges[1:]), mine):
            parts = cue_parts(w)
            pw = np.array([len(p) for p in parts], dtype=float)
            pe = s0 + (s1 - s0) * np.concatenate([[0], np.cumsum(pw) / pw.sum()])
            cues += [(x0, x1, two_lines(p)) for x0, x1, p in zip(pe[:-1], pe[1:], parts)]
    return cues


# ---------------------------------------------------------------------------- audio and timeline

def all_pieces(chapters: list[dict]) -> list[tuple[str, str]]:
    return [(who, p) for ch in chapters for who, _, text in ch["turns"] for p in pod.chunks(spoken(text))]


def timeline(chapters, frames, paths, gain):
    """The soundtrack, the picture changes, the chapter starts and the subtitles."""
    import soundfile as sf
    audio, t = [], 0.0
    shots, marks, cues = [], [], []

    def add(x):
        nonlocal t
        audio.append(x)
        t += len(x) / pod.SR

    for i, ch in enumerate(chapters):
        marks.append((t, ch["title"]))
        prev_who, prev_step = None, None
        for j, (who, step, text) in enumerate(ch["turns"]):
            if step != prev_step:
                shots.append((t, frames[i, step]))
            if j == 0:
                gap = LEAD
            elif step != prev_step:
                gap = STEP_GAP
            else:
                gap = pod.GAP_TURN if who != prev_who else pod.GAP_PARA
            add(pod.silence(gap))
            pieces, spans = pod.chunks(spoken(text)), []
            for k, p in enumerate(pieces):
                if k:
                    add(pod.silence(pod.GAP_SENTENCE))
                x, sr = sf.read(paths[who, p], dtype="float32")
                assert sr == pod.SR
                spans.append((t, t + len(x) / pod.SR))
                add(gain[who] * x)
            cues += turn_cues(text, pieces, spans)
            prev_who, prev_step = who, step
        add(pod.silence(CHAPTER_END))
    return np.concatenate(audio), shots, marks, cues, t


def encode(audio, shots, marks, cues, total, out: Path, tmp: Path) -> None:
    import soundfile as sf
    wav = tmp / "audio.wav"
    sf.write(wav, np.clip(audio, -1, 1), pod.SR, subtype="PCM_16")
    lines = []
    for (t0, png), nxt in zip(shots, [s[0] for s in shots[1:]] + [total]):
        lines += [f"file '{png}'", f"duration {nxt - t0:.3f}"]
    lines.append(f"file '{shots[-1][1]}'")
    (tmp / "frames.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    esc = lambda s: re.sub(r"([=;#\\\n])", r"\\\1", s)
    meta = [";FFMETADATA1", "title=Your flight notes, explained", "artist=Revision video",
            "album=" + esc(pod.ALBUM), "comment=" + esc(CREDIT)]
    for (t0, title), t1 in zip(marks, [m[0] for m in marks[1:]] + [total]):
        meta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(t0 * 1000)}", f"END={int(t1 * 1000)}",
                 "title=" + esc(title)]
    (tmp / "meta.txt").write_text("\n".join(meta) + "\n", encoding="utf-8")
    srt = "\n".join(f"{k}\n{stamp(a)} --> {stamp(b)}\n{txt}\n" for k, (a, b, txt) in enumerate(cues, 1))
    (tmp / "subs.srt").write_text(srt, encoding="utf-8")
    out.with_suffix(".srt").write_text(srt, encoding="utf-8")
    cmd = ["ffmpeg", "-loglevel", "error", "-y",
           "-f", "concat", "-safe", "0", "-i", str(tmp / "frames.txt"),
           "-i", str(wav), "-i", str(tmp / "meta.txt"), "-i", str(tmp / "subs.srt"),
           "-map", "0:v", "-map", "1:a", "-map", "3:s", "-map_metadata", "2", "-map_chapters", "2",
           "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage",
           "-crf", "26", "-g", str(FPS * 60),
           "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", "-c:a", "aac", "-b:a", "64k",
           "-c:s", "mov_text", "-metadata:s:s:0", "language=eng", "-metadata:s:a:0", "language=eng",
           "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)


# ---------------------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="print the spoken text and lengths; nothing else")
    ap.add_argument("--frames", type=Path, help="only make the pictures, into this folder")
    ap.add_argument("--cache", type=Path, default=pod.CACHE, help="folder of spoken pieces (shared with the podcast)")
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--node-path", default=os.environ.get("NODE_PATH", ""),
                    help="node_modules folder(s) holding playwright and katex, separated by ':'")
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()

    chapters = parse(SCRIPT)
    if a.check:
        total = 0.0
        for ch in chapters:
            words = sum(len(p.split()) for who, p in all_pieces([ch]))
            sec = words / pod.WORDS_PER_SEC + LEAD + CHAPTER_END + 0.5 * len(ch["turns"])
            total += sec
            print(f"\n=== {ch['title']}: {words:,} spoken words, about {sec / 60:.1f} min")
            for who, step, text in ch["turns"]:
                print(f"{who} [{step}]: {spoken(text)}")
        print(f"\nAbout {total / 60:.0f} minutes in all")
        return
    if a.frames:
        make_frames(chapters, a.frames, a.node_path)
        return

    t0 = time.time()
    a.cache.mkdir(parents=True, exist_ok=True)
    paths = {(who, p): a.cache / f"{pod.key(who, p)}.wav" for who, p in all_pieces(chapters)}
    jobs = [(who, p, str(path)) for (who, p), path in paths.items() if not path.exists()]
    if jobs:
        report = pod.make_all(jobs, max(1, a.workers))
        if report:
            print(f"{len(report)} piece(s) needed another take; the ones still flagged are worth a listen:")
            print("\n".join("  " + r for r in report))
    gain = pod.levels(paths)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        frames = make_frames(chapters, tmp / "frames", a.node_path)
        audio, shots, marks, cues, total = timeline(chapters, frames, paths, gain)
        encode(audio, shots, marks, cues, total, a.out, tmp)
    print(f"{a.out.name}: {total / 60:.1f} min, {len(marks)} chapters, {len(cues)} subtitles, "
          f"{a.out.stat().st_size / 1e6:.1f} MB, made in {(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()
