---
id: L-20261009T192617Z-solver-studies-exceeded-tool-limit-and-background-runs-died
title: "Solver studies exceeded the 4 to 5 minute tool limit; background runs were killed between calls and across container restarts"
status: active
supersedes: []
recurrence_of: L-20261009T160300Z-single-core-sandbox-builds-exceeded-tool-limit-background-jobs-died
occurrences: 3
severity: Medium
tags: [tech:python, domain:computational-fluid-dynamics, phase:implementation, kind:environment]
recorded_by: implementer
run: chat-20261009-var-simulation
recorded_at: 2026-10-09T19:26:17Z
---
## Trigger
A sparse direct solve costs minutes per sweep on one core and a study needs hours.
## What went wrong
Plain background jobs died when the tool call ended and again at container restarts, losing progress.
## Correction
Wrote resumable drivers (--slice, saved states, warm starts) and ran one slice per call, with a heartbeat test to confirm the process survived.
## Prevention rule
Make every long study resumable from saved state and run it in slices shorter than the tool limit; test survival with a heartbeat before relying on a background process.
## Detection check
The driver script accepts --slice and writes state after each slice.
## Evidence
Recorded retroactively (lessons & knowledge addendum adopted after the run, 2026-10-09; the Before-run step R0 did not happen), found at S-RETRO. Project var-simulation: src/run_highres.py, src/run_checkpointed.py.
