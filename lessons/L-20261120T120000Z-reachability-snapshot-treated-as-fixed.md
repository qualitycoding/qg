---
id: L-20261120T120000Z-reachability-snapshot-treated-as-fixed
title: Host reachability observed once was written into decisions as a fixed fact; it changed within two weeks
status: active
supersedes: []
recurrence_of: L-20261009T193601Z-plan-assumed-hosts-reachable
occurrences: 1
severity: Medium
tags: [applies:all, domain:quantum-gravity, phase:planning, kind:wrong-assumption]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-20T12:00:00Z
---
## Trigger
A planning decision names hosts as "blocked" or "reachable" from one probe day and later steps or claims are written
as if that state were permanent (here D-106: arxiv.org and doi.org blocked on 2026-11-08, reachable on 2026-11-20).
## What went wrong
The assumption audit found D-106 falsified; D-105/D-111/D-113 and the C-143 note were framed around a block that no
longer held.
## Correction
D-129 records the new state with its date; S-103 re-probes before relying on either state; claims C-164/C-165 record
what the newly reachable sources say, at their tier.
## Prevention rule
Write every reachability fact with its probe date, and make every step that depends on a host re-probe it and branch
on the result, instead of encoding the planning-day state.
## Detection check
`grep -n 'blocked\|unreachable' plan/DECISIONS.md` — every hit carries a date and a re-probe instruction.
## Evidence
`premortem/ASSUMPTION_AUDIT.md` (D-106 falsified); D-129.
