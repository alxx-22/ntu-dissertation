---
name: feedback-no-subagents
description: User does not want subagents or multi-agent workflows used because they eat too much usage; do work inline
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5956f328-be03-40f3-9c5f-d6f9347ed8a7
  modified: 2026-11-28T18:24:35.133Z
---

Do not spawn subagents or run multi-agent workflows; do the work inline with my own tools (WebSearch, built-in browser reads, scripts).

**Why:** On 2026-11-28, during the video game sales assessment task, the user stopped two running research workflows and said subagents "eat up too much usage" and they needed the work done by midnight. Usage budget and deadline matter more to them than parallel fan-out, even when ultracode/workflow guidance would suggest orchestration.

**How to apply:** Default to inline research and scripting. If a task seems to need parallel agents, ask first and give a rough cost. For web reading, prefer WebSearch plus the built-in browser's Wikipedia API / page-text reads over the web-fetch agent. Related: [[user-profile]], [[video-game-sales-assessment]]
