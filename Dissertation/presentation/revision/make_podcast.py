"""Render the revision podcast to MP3 with an offline voice model (Kyutai's Pocket TTS).

Each episode is a Markdown script in presentation/revision/scripts/. A turn looks like
`**Emma:** text` or `**George:** text`; `*[pause 6 seconds]*` adds silence and `*[chime]*`
a short chime. Headings and other lines are skipped. The question-drill episode takes its
questions from the "Question bank" section of `Revision pack.md`, so the drill and the
written pack always match.

The written scripts keep the right spelling. The voice reads a copy made by `say` below:
numbers become words ("1,964" is read "one thousand nine hundred and sixty-four", "0.93" is
"nought point nine three", "2011" is "twenty eleven", but "0.001" is "zero point zero zero one",
because the voice tends to add an extra "nought" to "nought nought"), and a few names are
respelled (SAY), for example Laplacian as "Laplace-ian".

The voices are Pocket TTS's `anna` (Emma) and `stuart_bell` (George). The model is random, so
every line has its own fixed seed: the same text always gives the same audio. A line whose
length is far from what its word count predicts, or that stalls in the middle, is made again
with the next seed (up to TRIES times). Each line is kept in a cache folder, so after editing
a script only the changed lines are made again.

Run from the Dissertation folder, with a Python that has pocket-tts and soundfile
(see presentation/revision/README.md):

    <venv>/bin/python -I presentation/revision/make_podcast.py
    <venv>/bin/python -I presentation/revision/make_podcast.py --only 01 08
    <venv>/bin/python -I presentation/revision/make_podcast.py --check     # text only, no audio

ffmpeg must be on the PATH. The first run downloads the model, about 340 MB, from Hugging Face.
"""
from __future__ import annotations

import argparse
import hashlib
import multiprocessing as mp
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE / "scripts"
OUT = HERE / "podcast"
PACK = HERE / "Revision pack.md"
COVER = HERE.parents[1] / "outputs" / "talk_figures" / "cover_network.png"
CACHE = Path(tempfile.gettempdir()) / "revision-podcast-cache"
ALBUM = "Nottingham buses: talk revision"
CREDIT = ("Voices made with Kyutai's Pocket TTS (CC BY 4.0): 'anna' from the VCTK corpus "
          "(University of Edinburgh, CC BY 4.0) and 'stuart_bell' from Voice-Zero (CC0).")

VOICES = {"Emma": "anna", "George": "stuart_bell"}          # Pocket TTS catalogue voices
SR = 24000
GAP_SENTENCE, GAP_TURN, GAP_PARA = 0.35, 0.50, 0.45           # seconds of silence
DRILL_PAUSE = 6                                               # thinking time, seconds
MAX_WORDS = 30          # words per generated piece: the model is trained on single sentences
TRIES = 4               # takes per piece before keeping the best one
WORDS_PER_SEC = 3.0     # typical pace (Emma about 3.2 words a second, George 2.9), for the length check
LEVEL = 0.08            # speech level (RMS) both voices are matched to before loudness normalising
VERSION = "pocket-1"    # part of each piece's cache key: change it to make every piece again

# ---------------------------------------------------------------------------- spoken text

SMALL = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
         "fifteen sixteen seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
DIGITS = ["nought"] + SMALL[1:10]


def words(n: int) -> str:
    """British English words for a whole number: 1964 -> one thousand nine hundred and sixty-four."""
    if n < 20:
        return SMALL[n]
    if n < 100:
        t, o = divmod(n, 10)
        return TENS[t] + (f"-{SMALL[o]}" if o else "")
    if n < 1000:
        h, r = divmod(n, 100)
        return f"{SMALL[h]} hundred" + (f" and {words(r)}" if r else "")
    for size, name in ((10**9, "billion"), (10**6, "million"), (10**3, "thousand")):
        if n >= size:
            big, r = divmod(n, size)
            return f"{words(big)} {name}" + ("" if not r else (" and " if r < 100 else " ") + words(r))
    raise AssertionError(n)


def year(n: int) -> str:
    """2011 -> twenty eleven, 2021 -> twenty twenty-one, 2005 -> two thousand and five."""
    hi, lo = divmod(n, 100)
    if 2000 <= n <= 2009:
        return words(n)
    if lo == 0:
        return f"{words(hi)} hundred"
    return f"{words(hi)} " + (f"oh {SMALL[lo]}" if lo < 10 else words(lo))


NUMBER = re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?(\s*%)?(?![\w])")


def spoken_number(m: re.Match) -> str:
    whole, frac, pct = m.group(1), m.group(2), m.group(3)
    n = int(whole.replace(",", ""))
    if frac is None and not pct and len(whole) == 4 and 1100 <= n <= 2099:
        return year(n)
    frac = frac and (frac.rstrip("0") or "0")      # 0.70 is read "nought point seven"
    zero = "zero" if frac and "00" in frac else "nought"   # the voice adds an extra "nought" to "nought nought"
    s = zero if n == 0 and frac else words(n)
    if frac:
        s += " point " + " ".join(zero if d == "0" else DIGITS[int(d)] for d in frac)
    return s + (" per cent" if pct else "")


# Respellings for the voice only, applied in order after the numbers.
SAY = [
    (r"Erdős–Rényi", "Air-dish Rain-yee"), (r"Erdős", "Air-dish"), (r"Rényi", "Rain-yee"),
    (r"\bCentrebus\b", "Centre bus"), (r"\bLaplacian\b", "Laplace-ian"),
    (r"\bDijkstra's\b", "Dike-stra's"), (r"\bDijkstra\b", "Dike-stra"),
    (r"\bBrandes'", "Bran-dess's"), (r"\bBrandes\b", "Bran-dess"),
    (r"\bSneinton\b", "Snenton"), (r"\bBarthélemy\b", "Bart-ell-emmy"),
    (r"\bG\(n, m\)", "G n m"), (r"\bG\(n, p\)", "G n p"),
    (r"\bnu\b", "new"), (r"ν", "new"), (r"σ", "sigma"), (r"κ", "kappa"), (r"γ", "gamma"),
    (r"λ", "lambda"), (r"φ", "phi"), (r"Σ", "the sum of "),
    (r"\s*×\s*", " times "), (r"\s*≈\s*", " about "), (r"\s*→\s*", " to "), (r"\s*=\s*", " equals "),
    (r"\bNET\b", "net"), (r"\bkm\b", "kilometres"), (r"\bvs\b", "versus"),
    (r"\bMSOAs\b", "M S O A's"), (r"\bMSOA\b", "M S O A"), (r"\bLSOAs\b", "L S O A's"),
    (r"\bONS\b", "O N S"), (r"\bQMC\b", "Q M C"), (r"\bNCT's\b", "N C T's"), (r"\bNCT\b", "N C T"),
    (r"\bNMI\b", "N M I"), (r"\bGTFS\b", "G T F S"), (r"\bIT\b", "I T"),
    (r"\bk-means\b", "k means"), (r"\bL-space\b", "L space"), (r"\bP-space\b", "P space"),
    (r"\bQ_c\b", "Q c"), (r"\bd_c\b", "d c"), (r"\bQ_d\b", "Q d"),
    (r"\bA6514\b", "A sixty-five fourteen"), (r"\btrentbarton\b", "Trent Barton"), (r"\bARI\b", "A R I"),
    (r"Havel–Hakimi", "Hah-vel Ha-kee-mee"), (r"Cauchy–Schwarz", "Koh-shee Shvarts"),
    (r"\b[Nn]etworkx\b", "network X"), (r"\bPryzm\b", "Prism"),
    (r"\s*−\s*", " minus "), (r"(?<=\w)/(?=\w)", " over "),
]

QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})


def say(text: str) -> str:
    """Text as the voice should read it."""
    text = re.sub(r"\*\*|__|`", "", text).translate(QUOTES)    # Markdown marks, curly quotes
    text = re.sub(r"(\d%?)\s*[–-]\s*(\d)", r"\1 to \2", text)  # ranges first: 0.71–0.77, 5–6%
    text = NUMBER.sub(spoken_number, text)
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    text = re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), text)  # "… 0.77. 2011, …"
    return re.sub(r"\s+", " ", text).strip()


def chunks(text: str, max_words: int = MAX_WORDS) -> list[str]:
    """Whole sentences, grouped up to about max_words. The model reads one piece at a time."""
    parts = [p for p in (s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", text)) if p]
    out, cur, n = [], [], 0
    for p in parts:
        w = len(p.split())
        if cur and n + w > max_words:
            out.append(" ".join(cur))
            cur, n = [], 0
        cur.append(p)
        n += w
    return out + ([" ".join(cur)] if cur else [])


# ---------------------------------------------------------------------------- reading scripts

TURN = re.compile(r"^\*\*(Emma|George):\*\*\s*(.*)$")
PAUSE = re.compile(r"^\*\[pause (\d+(?:\.\d+)?) seconds?\]\*$")


def parse_script(path: Path) -> list[tuple]:
    """List of ("say", speaker, text), ("pause", seconds) and ("chime",) events."""
    events, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines() + [""]:
        s = line.strip()
        m, p = TURN.match(s), PAUSE.match(s)
        if m or p or s == "*[chime]*" or s == "*[questions]*" or not s or s.startswith(("#", "*", ">")):
            if cur:
                events.append(("say", cur[0], " ".join(cur[1])))
                cur = None
        if m:
            cur = (m.group(1), [m.group(2)])
        elif p:
            events.append(("pause", float(p.group(1))))
        elif s == "*[chime]*":
            events.append(("chime",))
        elif s == "*[questions]*":
            events.append(("questions",))
        elif s and cur is None and not s.startswith(("#", "*", ">")):
            raise ValueError(f"{path.name}: text outside a turn: {s[:60]}")
        elif s and cur is not None:
            cur[1].append(s)
    return events


def question_bank() -> list[tuple[str, str, str]]:
    """(group, question, answer) from the pack's question bank."""
    text = PACK.read_text(encoding="utf-8")
    m = re.search(r"^## [^\n]*Question bank[^\n]*\n(.*?)(?=^## )", text, flags=re.M | re.S)
    if not m:
        raise ValueError("No '## ... Question bank' section in the revision pack")
    group, out, q, ans = "", [], None, []
    for line in m.group(1).splitlines() + ["### end"]:
        s = line.strip()
        hq = re.match(r"^\*\*Q\d+\.\s*(.+?)\*\*$", s)
        if s.startswith("### ") or hq:
            if q:
                out.append((group, q, " ".join(ans)))
            q, ans = (hq.group(1), []) if hq else (None, [])
            if s.startswith("### "):
                group = s[4:].strip()
        elif s and q:
            ans.append(s)
    return out


def drill_events(events: list[tuple]) -> list[tuple]:
    """Insert the question bank where the drill script says *[questions]*."""
    out, last_group = [], None
    for ev in events:
        if ev[0] != "questions":
            out.append(ev)
            continue
        for i, (group, q, a) in enumerate(question_bank(), 1):
            if group != last_group:
                out += [("pause", 0.6), ("say", "Emma", f"{group}."), ("pause", 0.4)]
                last_group = group
            out += [("chime",), ("say", "Emma", f"Question {i}. {q}"), ("pause", DRILL_PAUSE),
                    ("say", "George", a), ("pause", 1.2)]
    return out


def pieces(events: list[tuple]) -> list[tuple[str, str]]:
    """Every (speaker, piece of spoken text) the events need, in order."""
    return [(ev[1], c) for ev in events if ev[0] == "say" for c in chunks(say(ev[2]))]


# ---------------------------------------------------------------------------- audio

def trim(x: np.ndarray, pad: float = 0.05) -> np.ndarray:
    idx = np.flatnonzero(np.abs(x) > 0.005 * (np.abs(x).max() + 1e-9))
    if not len(idx):
        return x[:0]
    a, b = max(idx[0] - int(pad * SR), 0), min(idx[-1] + int(pad * SR), len(x))
    return x[a:b]


def silence(sec: float) -> np.ndarray:
    return np.zeros(int(sec * SR), dtype=np.float32)


def chime() -> np.ndarray:
    t = np.arange(int(0.55 * SR)) / SR
    tone = lambda f, t0: np.where(t >= t0, np.sin(2 * np.pi * f * (t - t0)) * np.exp(-6 * np.clip(t - t0, 0, None)), 0)
    return (0.12 * (tone(784, 0) + 0.8 * tone(1175, 0.12))).astype(np.float32)


def key(who: str, text: str) -> str:
    return hashlib.sha1(f"{VERSION}|{VOICES[who]}|{text}".encode()).hexdigest()[:16]


def seed(who: str, text: str, attempt: int) -> int:
    return int(hashlib.sha1(f"{key(who, text)}|{attempt}".encode()).hexdigest()[:8], 16)


def longest_gap(x: np.ndarray) -> float:
    """Longest stretch of near-silence inside a take, in seconds (20 ms frames)."""
    n = len(x) // 480
    if n == 0:
        return 0.0
    rms = np.sqrt((x[: n * 480].reshape(n, 480) ** 2).mean(axis=1))
    quiet = rms < 0.02 * (rms.max() + 1e-9)
    best = run = 0
    for q in quiet:
        run = run + 1 if q else 0
        best = max(best, run)
    return best * 0.02


def problems(x: np.ndarray, text: str) -> list[str]:
    """What looks wrong with a take: far too long or short for its words, or a long stall."""
    expect = len(text.split()) / WORDS_PER_SEC
    dur, out = len(x) / SR, []
    if dur > 1.6 * expect + 1.5:
        out.append(f"too long ({dur:.1f} s for about {expect:.1f} s)")
    if dur < 0.5 * expect - 0.2:
        out.append(f"too short ({dur:.1f} s for about {expect:.1f} s)")
    if longest_gap(x) > 1.6:
        out.append(f"a {longest_gap(x):.1f} s stall")
    return out


_model = _states = None


def load_voices() -> None:
    """Load the model and both voices into this process (each worker has its own copy)."""
    global _model, _states
    import logging
    logging.getLogger("pocket_tts").setLevel(logging.WARNING)
    import torch
    torch.set_num_threads(1)
    from pocket_tts import TTSModel
    _model = TTSModel.load_model()
    assert _model.sample_rate == SR, _model.sample_rate
    _states = {who: _model.get_state_for_audio_prompt(v) for who, v in VOICES.items()}


def take(who: str, text: str, attempt: int) -> np.ndarray:
    import torch
    torch.manual_seed(seed(who, text, attempt))
    return trim(_model.generate_audio(_states[who], text).numpy().reshape(-1).astype(np.float32))


def make_piece(job: tuple[str, str, str]) -> tuple[str, str, int, list[str]]:
    """Make one piece and save it to the cache. Returns (who, text, attempt used, problems left)."""
    import soundfile as sf
    who, text, path = job
    best = None
    for attempt in range(TRIES):
        x = take(who, text, attempt)
        issues = problems(x, text)
        score = len(issues) + abs(np.log((len(x) / SR + 0.1) / (len(text.split()) / WORDS_PER_SEC + 0.1)))
        if best is None or score < best[0]:
            best = (score, attempt, x, issues)
        if not issues:
            break
    _, attempt, x, issues = best
    tmp = path + ".part.wav"
    sf.write(tmp, x, SR, subtype="FLOAT")
    os.replace(tmp, path)
    return who, text, attempt, issues


def make_all(jobs: list[tuple[str, str, str]], workers: int) -> list[str]:
    """Make the missing pieces in parallel, longest first. Returns a report line per problem."""
    jobs = sorted(jobs, key=lambda j: -len(j[1]))
    words_total = sum(len(j[1].split()) for j in jobs)
    print(f"Making {len(jobs)} pieces ({words_total:,} words) with {workers} worker(s)", flush=True)
    report, done, t0, last = [], 0, time.time(), 0.0
    ctx = mp.get_context("spawn")
    with ctx.Pool(workers, initializer=load_voices) as pool:
        for who, text, attempt, issues in pool.imap_unordered(make_piece, jobs):
            done += len(text.split())
            if attempt or issues:
                report.append(f"{who} (take {attempt + 1}{': ' + ', '.join(issues) if issues else ''}): {text}")
            if done / words_total - last >= 0.05 or done == words_total:
                last = done / words_total
                el = time.time() - t0
                print(f"  {last:4.0%} after {el / 60:.1f} min, about {el / last * (1 - last) / 60:.0f} min to go",
                      flush=True)
    return report


def levels(paths: dict[tuple[str, str], Path]) -> dict[str, float]:
    """Gain for each voice so their speech sits at the same level."""
    import soundfile as sf
    rms: dict[str, list[float]] = {}
    for (who, _), p in paths.items():
        x, _ = sf.read(p, dtype="float32")
        loud = x[np.abs(x) > 0.02 * (np.abs(x).max() + 1e-9)]
        if len(loud):
            rms.setdefault(who, []).append(float(np.sqrt((loud ** 2).mean())))
    return {who: LEVEL / float(np.median(v)) for who, v in rms.items()}


def render(events: list[tuple], paths: dict[tuple[str, str], Path], gain: dict[str, float]) -> np.ndarray:
    import soundfile as sf
    parts, prev = [], None
    for ev in events:
        if ev[0] == "pause":
            parts.append(silence(ev[1]))
            prev = None
        elif ev[0] == "chime":
            parts += [chime(), silence(0.25)]
            prev = None
        elif ev[0] == "say":
            who = ev[1]
            if prev is not None:
                parts.append(silence(GAP_TURN if prev != who else GAP_PARA))
            for j, piece in enumerate(chunks(say(ev[2]))):
                x, sr = sf.read(paths[who, piece], dtype="float32")
                assert sr == SR
                if j:
                    parts.append(silence(GAP_SENTENCE))
                parts.append(gain[who] * x)
            prev = who
    return np.concatenate(parts) if parts else silence(0.1)


def encode(audio: np.ndarray, mp3: Path, title: str, track: int, total: int, cover: Path | None) -> None:
    import soundfile as sf
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "a.wav"
        sf.write(wav, np.clip(audio, -1, 1), SR, subtype="PCM_16")
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav)]
        if cover:
            cmd += ["-i", str(cover), "-map", "0:a", "-map", "1:v", "-c:v", "mjpeg",
                    "-metadata:s:v", "title=Album cover", "-metadata:s:v", "comment=Cover (front)",
                    "-disposition:v", "attached_pic"]
        cmd += ["-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "1",
                "-c:a", "libmp3lame", "-b:a", "64k", "-id3v2_version", "3",
                "-metadata", f"title={title}", "-metadata", "artist=Revision podcast",
                "-metadata", f"album={ALBUM}", "-metadata", f"track={track}/{total}",
                "-metadata", "genre=Podcast", "-metadata", f"comment={CREDIT}", str(mp3)]
        subprocess.run(cmd, check=True)


def make_cover(tmp: Path) -> Path | None:
    if not COVER.exists():
        return None
    out = tmp / "cover.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(COVER), "-vf",
                    "crop=min(iw\\,ih):min(iw\\,ih),scale=600:600", "-q:v", "3", str(out)], check=True)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--only", nargs="*", default=None, help="episode numbers to render, e.g. 01 08")
    ap.add_argument("--check", action="store_true", help="print the text the voice will read; no audio")
    ap.add_argument("--cache", type=Path, default=CACHE, help=f"folder for the made pieces (default {CACHE})")
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1),
                    help="pieces made at once (default: up to 4, one per CPU core)")
    ap.add_argument("--out", type=Path, default=OUT, help="folder for the MP3s (default podcast/)")
    a = ap.parse_args()

    scripts = sorted(SCRIPTS.glob("[0-9][0-9] *.md"))
    total = len(scripts)
    todo = [p for p in scripts if a.only is None or p.name[:2] in a.only]
    episodes = {p: drill_events(parse_script(p)) for p in todo}
    if a.check:
        for p, ev in episodes.items():
            n = sum(len(t.split()) for _, t in pieces(ev))
            pauses = sum(e[1] for e in ev if e[0] == "pause")
            print(f"\n=== {p.name}: {n:,} spoken words, about {n / WORDS_PER_SEC / 60 + pauses / 60:.0f} min")
            for e in ev:
                if e[0] == "say":
                    print(f"{e[1]}: {say(e[2])}")
        return

    a.cache.mkdir(parents=True, exist_ok=True)
    paths = {(who, t): a.cache / f"{key(who, t)}.wav" for ev in episodes.values() for who, t in pieces(ev)}
    jobs = [(who, t, str(p)) for (who, t), p in paths.items() if not p.exists()]
    t0 = time.time()
    if jobs:
        report = make_all(jobs, max(1, a.workers))
        if report:
            print(f"{len(report)} piece(s) needed another take; the ones still flagged are worth a listen:")
            print("\n".join("  " + r for r in report))
    gain = levels(paths)
    a.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        cover = make_cover(Path(tmp))
        for p, ev in episodes.items():
            audio = render(ev, paths, gain)
            track = int(p.name[:2])
            mp3 = a.out / f"{p.stem}.mp3"
            encode(audio, mp3, f"{track}. {p.stem[3:]}", track, total, cover)
            print(f"{mp3.name}: {len(audio) / SR / 60:.1f} min, {mp3.stat().st_size / 1e6:.1f} MB", flush=True)
    print(f"Done in {(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()
