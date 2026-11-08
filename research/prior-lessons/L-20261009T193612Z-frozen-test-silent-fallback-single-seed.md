---
id: L-20261009T193612Z-frozen-test-silent-fallback-single-seed
title: "Frozen test T-036 had a single-seed gauge search with a silent default and an unstated connectedness assumption"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [tech:pytest, domain:quantum-gravity, phase:specification, kind:wrong-assumption]
recorded_by: planner
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:12Z
---
## Trigger
A test contains its own search or propagation algorithm (gauge fixing, graph traversal) with a fallback such as S[S==0]=1.
## What went wrong
The test assumed the support graph was connected and silently defaulted 24 of 32 states; for (k=1,Lx=2,Ly=2) there are 4 components, so a correct implementation failed the frozen test (S-008-D1).
## Correction
Human ruling at G-001 allowed rewriting the test with a per-component search; FROZEN_MANIFEST regenerated for that file only; root cause written up in TEST_CHALLENGE.md.
## Prevention rule
Test helpers that contain an algorithm must state their precondition, avoid silent defaults (assert the fallback path is never taken), and be tested on a hand-checkable synthetic case before the test is frozen.
## Detection check
grep -n 'S\[S==0\]' tests/ returns nothing; each helper function in tests/ has a self-test.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. TEST_CHALLENGE.md; DEVIATIONS.md S-008-D1; commit d0b72fc.
