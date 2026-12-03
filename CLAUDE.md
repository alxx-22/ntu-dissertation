# NTU final-year maths: dissertation workspace

This repo holds a final-year maths student's university work, done with Claude Code on their Windows PC between 23 and 30 November 2026. It moved here on 2 December 2026 so the work can carry on in cloud sessions. **Read `HANDOVER.md` before any substantial task**: it has the history, results, deadlines, open questions and next steps.

## The student

- Final-year BSc Mathematics at Nottingham Trent University (NTU), 2026–27. The dissertation module is MATH30324 Project and Professional Skills.
- The topic is Nottingham's public transport as a complex network: Nottingham City Transport (NCT) buses from their open GTFS timetable, with the NET tram as the likely second layer.
- The project is probably JC4 "Complex brain networks" with Dr Jonathan Crofts, the module leader, applied to transport. This is inferred, not confirmed.
- They also work part-time at Hewlett Packard Enterprise (CRM and AI tooling) and run a small tech business. Where it fits naturally, linking results to analytics or consulting value is welcome.

## How they like to work

- Use plain, short explanations. When asked to explain, teach the idea and the maths step by step. Avoid walls of jargon or caveats.
- Be proactive: suggest better options and test them, rather than doing only the literal ask.
- Work inline. Do not start subagents or multi-agent workflows without asking first, because they use up the plan's usage.
- Keep the work maths-heavy and Nottingham-focused. Mathematical content is 60% of the module mark; presentation and report quality make up most of the rest.

## Rules

- NTU School of Science and Technology rules require an AI usage form with every submission, and the student must check every reference themselves, because AI tools invent citations. Flag any reference you have not verified.
- Never create accounts for the student (for example the Bus Open Data Service) and never handle their passwords.
- The claude.ai links in `HANDOVER.md` only open in the Claude account that made them. Use the copies in `Dissertation/docs/`; the `.md` versions there are the ones to read and edit.

## Map

| Path | What |
| --- | --- |
| `HANDOVER.md` | The full handover. Its **Status** section says where things stand |
| `START_PROMPT.md` | The prompt that opened the first cloud session |
| `Dissertation/` | The project: plan, code, data, outputs, docs and presentation. `Dissertation/README.md` lists every script |
| `Dissertation/docs/*.md` | Text versions of the research guide and the teaching doc, with the Word and PDF originals alongside |
| `2026-27/` | All the 2026–27 module material from NTU's NOW site. Each module has `_index.md` and `_question-map.md` (seminar question to lecture-note pages); `_text/` holds extracted text |
| `_tools/` | The Windows scripts that downloaded and indexed `2026-27/`. Kept for reference; they do not run here |
| `_context/` | Memory notes, the readable conversation log from the PC sessions, and the complete raw transcript (`session_transcript_97147852.zip`; unzip it to `/tmp`, never into the repo). They are background reading; `HANDOVER.md` wins if they disagree |

## Running the code (Linux)

```bash
cd Dissertation
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-linux.txt
python -I code/data_audit.py --gtfs data/raw/nct_gtfs_2026-11-23/gtfs --out /tmp/check/data_audit
```

- `Dissertation/README.md` gives the full run order. Its commands use Windows paths, so switch to forward slashes and the venv's `python`.
- `requirements.txt` is the full Windows list and includes `pywinpty`, which does not install on Linux. If an exact pin in `requirements-linux.txt` fails, install that package unpinned and note it in the Status section.
- Run with `python -I` from `Dissertation/`; the scripts add `code/` to the import path themselves.
- All the data the scripts need is in the repo, so nothing has to be downloaded. A new download (a newer timetable, live bus data) needs the cloud environment's network access to allow that site.
- Re-running a script overwrites its folder in `outputs/`. Send trial runs to `/tmp` unless the student asked for new results.

## Working in the cloud

- The cloud machine is temporary. Commit and push after each meaningful piece of work.
- Before you finish, add a dated line to the **Status** section of `HANDOVER.md`: what changed, which files, what is next. Commit it, so the next session (cloud or PC) can pick up from it.
- The student reads results on GitHub or downloads them. Give the path of every file they should look at.
- Keep Markdown as the working format. Only produce Word or PDF when asked.
