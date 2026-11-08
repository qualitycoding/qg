---
id: L-20261009T191800Z-local-clone-fell-behind-origin-and-was-later-lost-in-a-sandbox-reset
title: "Work continued on a local clone that was behind origin, so a merged pull request was found only on pulling, and the clone was later lost in a sandbox reset"
status: active
supersedes: []
recurrence_of: L-20261004T102007Z-sandbox-reset-lost-working-tree
occurrences: 1
severity: Medium
tags: [tech:git, tech:github, phase:implementation, kind:process]
recorded_by: implementer
run: chat-20260923-stem-splitter
recorded_at: 2026-10-09T19:18:00Z
---
## Trigger
A run continues over several turns while the owner also commits to the same repository, or the sandbox is reset between turns.
## What went wrong
The owner's PR #1 (b9173b7) added `research/spikes/SP-3.md`, golden-parity fixes and the frozen manifest. It was found only when the local clone was pulled before committing the extended-stems research, which had already used the spike number SP-3; the new spike was renamed SP-4. In a later turn `/home/claude/work/repo` no longer existed. Nothing was lost, because the remote held everything except 5578db9, which was also in the delivered bundle.
## Correction
Fast-forwarded the clone to b9173b7, renumbered the spike to SP-4, and delivered a bundle of the unpushed commit.
## Prevention rule
At the start of each turn that continues a run, run `git -C <dir> rev-parse HEAD` and `git fetch origin && git log --oneline HEAD..origin/main`; before numbering any spike, decision or test, list the existing IDs on origin.
## Detection check
`git log --oneline HEAD..origin/main` prints nothing before a new commit, and the next free ID is chosen from `git ls-tree -r origin/main`.
## Evidence
Commits b9173b7 and 77d716d; research/spikes/SP-3.md (owner's); the SP-4 rename in commit 5578db9 (local only, bundle in outputs); the missing /home/claude/work/repo at the start of the retrospective. Recorded retroactively when the lessons and knowledge addendum was adopted after the run (S-RETRO, 2026-10-09).
