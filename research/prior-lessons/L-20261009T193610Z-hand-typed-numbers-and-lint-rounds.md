---
id: L-20261009T193610Z-hand-typed-numbers-and-lint-rounds
title: "Hand-typed numbers in the manuscript and repeated lint/test rounds (chktex, T-085, T-090)"
status: active
supersedes: []
recurrence_of: L-20261009T123012Z-status-counts-typed-and-commit-count-misreported
occurrences: 3
severity: Medium
tags: [domain:quantum-gravity, tech:latex, tech:pytest, phase:implementation, kind:process]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:10Z
---
## Trigger
Writing manuscript prose with numeric results while tests T-085/T-090 and chktex enforce macro-sourced numbers and lint cleanliness.
## What went wrong
Numbers were typed by hand instead of using generated macros, and each lint/test failure was fixed one at a time over several rounds.
## Correction
Moved the numbers to make_values.py macros and ran the manuscript tests and chktex after each section.
## Prevention rule
Never type a numeric result into manuscript text or a report (same class as the typed-counts lessons); add it to make_values.py and reference the macro, and run chktex plus the manuscript tests after every section, not at the end.
## Detection check
pytest -m manuscript -q and chktex pass after each section commit; grep for digit-bearing prose outside macros is empty.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. S-014 commits 3a7e70b, 00ca7e3.
