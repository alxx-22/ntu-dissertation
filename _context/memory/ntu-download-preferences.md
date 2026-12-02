---
name: ntu-download-preferences
description: User wants browser download chores automated with minimal clicks; accepts one Save click in the in-app browser
metadata:
  node_type: memory
  type: feedback
  originSessionId: 97147852-5fb2-40bb-b554-2e4ba029e5c1
  modified: 2026-11-23T18:53:56.265Z
---

When pulling files from websites, the user wants it automated and objected to per-file Save dialogs ("we need this step automated").
Given a choice between switching to their real Chrome (no dialogs) and one Save click on a single zip in the in-app browser, they chose the one Save click.

**Why:** they care about not babysitting many dialogs, not about which browser is used.
**How to apply:** bundle downloads into a single file and trigger one download. Don't trigger many individual downloads. Related: [[ntu-course-material]]
