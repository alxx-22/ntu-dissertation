"""Render the revision podcast to MP3 with an offline voice model (Kokoro).

Each episode is a Markdown script in presentation/revision/scripts/. A turn looks like
`**Emma:** text` or `**George:** text`; `*[pause 6 seconds]*` adds silence and `*[chime]*`
a short chime. Headings and other lines are skipped. The question-drill episode takes its
questions from the "Question bank" section of `Revision pack.md`, so the drill and the
written pack always match.

The written scripts keep the right spelling; a few words are respelled only for the voice
(SAY below), for example Louvain as "Loo-van" and decimals as "nought point nine three",
and the sounds of a few words are set directly (PHONEMES), for example Poisson as "pwah-son".

Run from the Dissertation folder, with a Python that has kokoro-onnx and soundfile
(see presentation/revision/README.md):

    <venv>/bin/python -I presentation/revision/make_podcast.py --models <folder>
    <venv>/bin/python -I presentation/revision/make_podcast.py --models <folder> --only 01 08
    <venv>/bin/python -I presentation/revision/make_podcast.py --check     # text only, no audio

<folder> holds kokoro-v1.0.onnx and voices-v1.0.bin. ffmpeg must be on the PATH.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE / "scripts"
OUT = HERE / "podcast"
PACK = HERE / "Revision pack.md"
COVER = HERE.parents[1] / "outputs" / "talk_figures" / "cover_network.png"
ALBUM = "Nottingham buses: talk revision"

VOICES = {"Emma": ("bf_emma", 0.88), "George": ("bm_george", 0.92)}   # Kokoro voice, speed
SR = 24000
GAP_SENTENCE, GAP_TURN, GAP_PARA = 0.16, 0.45, 0.30                   # seconds of silence
DRILL_PAUSE = 6                                                        # thinking time, seconds

DIGITS = "nought one two three four five six seven eight nine".split()

# Words the phonemiser gets wrong even when respelled: their sounds are swapped in directly.
PHONEMES = {"Poisson": "pwˈɑːsɒn", "Leiden": "lˈaɪdən", "Laplacian": "ləplˈɑːsiən"}

# Respellings for the voice only, applied in order.
SAY = [
    (r"Erdős–Rényi", "Air-dish Rain-yee"), (r"Erdős", "Air-dish"), (r"Rényi", "Rain-yee"),
    (r"\bLouvain\b", "Loo-van"), (r"\bCentrebus\b", "Centre bus"),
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
    (r"\bk-means\b", "k means"), (r"\bL-space\b", "L space"), (r"\bP-space\b", "P space"),
    (r"\bQ_c\b", "Q c"), (r"\bd_c\b", "d c"),
]


def say(text: str) -> str:
    """Text as the voice should read it."""
    text = re.sub(r"\*\*|__|`", "", text)                   # Markdown emphasis and code marks
    text = re.sub(r"(\d%?)\s*[–-]\s*(\d)", r"\1 to \2", text)  # ranges first: 0.71–0.77, 5–6%
    text = re.sub(r"(?<![\d.])0\.(\d+)", lambda m: "nought point " + " ".join(DIGITS[int(d)] for d in m.group(1)), text)
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return re.sub(r"\s+", " ", text).strip()


def chunks(text: str, max_words: int = 40) -> list[str]:
    """Whole sentences, grouped up to about max_words: the voice reads short sentences
    badly on their own (for example "I'm Emma."), and better with some context."""
    parts = [p for p in (s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9“\"‘'(])", text)) if p]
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


_default: dict[str, str] = {}


def phonemes(kokoro, text: str) -> str:
    """The phonemiser's sounds for text, with the PHONEMES words swapped in."""
    ph = kokoro.tokenizer.phonemize(text, "en-gb")
    for word, fixed in PHONEMES.items():
        if word in text:
            default = _default.setdefault(word, kokoro.tokenizer.phonemize(word, "en-gb"))
            ph = ph.replace(default, fixed)
    return ph


def render(kokoro, events: list[tuple]) -> np.ndarray:
    parts, prev = [], None
    for ev in events:
        if ev[0] == "pause":
            parts.append(silence(ev[1]))
            prev = None
        elif ev[0] == "chime":
            parts += [chime(), silence(0.25)]
            prev = None
        elif ev[0] == "say":
            _, who, text = ev
            voice, speed = VOICES[who]
            if prev is not None:
                parts.append(silence(GAP_TURN if prev != who else GAP_PARA))
            for j, piece in enumerate(chunks(say(text))):
                audio, sr = kokoro.create(phonemes(kokoro, piece), voice=voice, speed=speed, is_phonemes=True)
                assert sr == SR
                if j:
                    parts.append(silence(GAP_SENTENCE))
                parts.append(trim(np.asarray(audio, dtype=np.float32)))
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
                "-metadata", "genre=Podcast", str(mp3)]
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
    ap.add_argument("--models", type=Path, help="folder with kokoro-v1.0.onnx and voices-v1.0.bin")
    ap.add_argument("--only", nargs="*", default=None, help="episode numbers to render, e.g. 01 08")
    ap.add_argument("--check", action="store_true", help="print the text the voice will read; no audio")
    a = ap.parse_args()

    scripts = sorted(SCRIPTS.glob("[0-9][0-9] *.md"))
    total = len(scripts)
    todo = [p for p in scripts if a.only is None or p.name[:2] in a.only]
    if a.check:
        for p in todo:
            ev = drill_events(parse_script(p))
            words = sum(len(say(e[2]).split()) for e in ev if e[0] == "say")
            pauses = sum(e[1] for e in ev if e[0] == "pause")
            print(f"\n=== {p.name}: {words:,} words, about {words / 175 + pauses / 60:.0f} min")
            for e in ev:
                if e[0] == "say":
                    print(f"{e[1]}: {say(e[2])}")
        return
    if a.models is None:
        sys.exit("--models is required to make audio")
    from kokoro_onnx import Kokoro
    kokoro = Kokoro(str(a.models / "kokoro-v1.0.onnx"), str(a.models / "voices-v1.0.bin"))
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        cover = make_cover(Path(tmp))
        for p in todo:
            t0 = time.time()
            audio = render(kokoro, drill_events(parse_script(p)))
            track = int(p.name[:2])
            title = f"{track}. {p.stem[3:]}"
            mp3 = OUT / f"{p.stem}.mp3"
            encode(audio, mp3, title, track, total, cover)
            print(f"{mp3.name}: {len(audio) / SR / 60:.1f} min of audio in {(time.time() - t0) / 60:.1f} min, "
                  f"{mp3.stat().st_size / 1e6:.1f} MB", flush=True)


if __name__ == "__main__":
    main()
