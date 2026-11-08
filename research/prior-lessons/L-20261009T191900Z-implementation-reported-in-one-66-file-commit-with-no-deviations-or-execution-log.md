---
id: L-20261009T191900Z-implementation-reported-in-one-66-file-commit-with-no-deviations-or-execution-log
title: "Steps S-001 to S-007 were committed in one 66-file commit, with no DEVIATIONS.md and no execution log"
status: active
supersedes: []
recurrence_of: L-20261009T160600Z-protocol-records-not-kept-one-implementation-commit
occurrences: 1
severity: Medium
tags: [tech:git, domain:source-separation, phase:implementation, kind:process]
recorded_by: implementer
run: chat-20260923-stem-splitter
recorded_at: 2026-10-09T19:19:00Z
---
## Trigger
An implementation of seven or more plan steps is done in a single working session without a commit, a checkpoint update and a deviation entry per step.
## What went wrong
Commit 729c249 holds 66 files (5,179 insertions) for S-001 to S-007. The repository has no DEVIATIONS.md and no execution log. .checkpoints/state.json was written once, on 2026-09-25, with `plan_version` 5. The decisions that departed from the original plan are recorded (plan/DECISIONS.md D-01 to D-14, plan/REVIEW.md), so they can be found, but nothing shows the order or the timing of the steps, and a per-step revert is impossible.
## Correction
None possible after the fact. The retrospective reconstructed the order from commit dates and the records above.
## Prevention rule
Commit once per plan step, rewrite `.checkpoints/state.json` in that commit, and open DEVIATIONS.md at the first departure from the plan with one line per changed assertion or decision.
## Detection check
`git log --oneline` has one commit per completed step ID, and `.checkpoints/state.json` `completed_steps` grows by one entry in each.
## Evidence
`git show --stat 729c249`; `ls DEVIATIONS.md EXECUTION_LOG.md` reports both missing; .checkpoints/state.json. Recorded retroactively when the lessons and knowledge addendum was adopted after the run (S-RETRO, 2026-10-09).
