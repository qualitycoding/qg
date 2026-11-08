---
id: L-20261009T193614Z-src-change-after-production-run-d025
title: "src/ changes after the production run were not checked against D-025 until later"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [tech:python, phase:verification, kind:process]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:14Z
---
## Trigger
Any edit under src/ after results/*.json were produced (S-009), including 'schema' or 'densification' bug fixes.
## What went wrong
Three src/tvtorus changes after the S-009 run were noticed only while reading DECISIONS.md for S-014 (S-013-D1).
## Correction
Re-ran all six affected configurations from scratch, deep-compared every numeric field (identical), and left the results files unchanged with a logged rationale.
## Prevention rule
Install a check (pre-commit or Makefile target) that fails when src/ changes while results/*.json carry an older provenance.git_commit, and run it at every step after S-009.
## Detection check
make check-provenance exits 0 at each post-S-009 step.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. DEVIATIONS.md S-013-D1; plan/DECISIONS.md D-025.
