---
id: L-20261120T120100Z-record-claims-not-matching-edits
title: Decision text described edits as append-only and tolerances as relative without checking the files
status: active
supersedes: []
recurrence_of: L-20261004T162218Z-unmeasured-claims-stated-as-fact
occurrences: 2
severity: Medium
tags: [applies:all, phase:planning, kind:verification-gap]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-20T12:01:00Z
---
## Trigger
A planning record asserts a property of other files ("only appended", "1e-10 relative", "closed by S-005", "the test
also checks …") while those files keep changing in later amendment rounds.
## What went wrong
The 4.7 audit falsified D-109 (several in-place edits of hash-locked files), A-114/A-129 (tolerances are absolute),
three gap rows naming the earlier run's steps, and a frozen test's docstring promising a check its body lacks.
## Correction
All corrected (D-109 lists the in-place edits; A-114/A-129 absolute; gap rows S-103/S-108; T-151 docstring), re-frozen.
## Prevention rule
After each amendment round, re-derive every property a record asserts about other files with a command (`git diff`,
`grep`, reading the test body) and fix the record in the same commit.
## Detection check
The final consistency check (Phase 5) runs `git diff <base> -- <frozen spec files>` and greps docstrings against
assertions for each frozen test whose docstring names a file.
## Evidence
`premortem/ASSUMPTION_AUDIT.md` §2; D-129.


Second occurrence (assumption audit pass 2, 2026-11-25): the D-109 correction itself omitted an in-place edit and A-114's correction misstated the earlier tests' 1e-9; fixed by listing every in-place edit and quoting the test files.
