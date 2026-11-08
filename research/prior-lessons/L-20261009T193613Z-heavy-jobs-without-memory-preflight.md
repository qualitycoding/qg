---
id: L-20261009T193613Z-heavy-jobs-without-memory-preflight
title: "Memory-heavy computations launched concurrently and without a memory pre-flight"
status: active
supersedes: []
recurrence_of: null
occurrences: 2
severity: Medium
tags: [tech:python, tech:scipy, phase:implementation, kind:environment]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:13Z
---
## Trigger
Sparse eigen-solves or projector constructions with N above about 8e3 states, or two heavy jobs running at once, in a cgroup-limited container.
## What went wrong
explore_x001 case [2,3,2] (N=8256) was OOM-killed because the D-006 optional job ran concurrently (S-011-D1). The optional [4,2,2] case (N=42065) then spent 1297 CPU-s before MemoryError on a 3.29 GiB allocation, and neither optional case was computed (S-009-D1).
## Correction
Waited for the other job, resumed once; for the optional cases used --mark-not-computed per D-006 and disclosed the shortfall at G-001.
## Prevention rule
Before any job above N=5e3, estimate peak memory from nnz and compare with 'free -m' and the cgroup limit, abort if the estimate exceeds 60 percent, and never run two heavy jobs concurrently.
## Detection check
logs show a pre-flight memory estimate line before each heavy run; dmesg has no OOM kills for the run.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. DEVIATIONS.md S-011-D1, S-009-D1; logs/optional_run.log; logs/cpu_hours.tsv.
