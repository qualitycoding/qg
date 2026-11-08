---
id: L-20261009T151301Z-workflow-files-were-pushed-straight-to-main-which-diverged-h
title: "Workflow files were pushed straight to main, which diverged history from the PR branch and conflicted the pull request"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [tech:git, tech:github, phase:release, kind:process]
recorded_by: implementer
run: chat-20260926-audio-to-midi
recorded_at: 2026-10-09T15:13:01Z
---
## Trigger
Putting files on the default branch outside the PR that carries the rest of the work. Signal: main has a commit that the feature branch does not.
## What went wrong
Commit 216ea2e on main added the workflows to enable the dispatch button. The PR branch had its own, fuller versions of the same files, so PR #1 conflicted. The conflict was resolved by merging main into the branch with `-X ours` (keeping the branch's more complete workflows) and re-running verification, which is a blunt strategy that would have hidden any change on main.
## Correction
Merged with -X ours, re-verified, then un-drafted (GraphQL) and merged the PR (e6edaf3, e5e93df).
## Prevention rule
When a file must exist on main early, commit the same final content in both places, or bootstrap a minimal workflow that the branch does not override; diff before choosing a merge strategy.
## Detection check
After any merge with -X ours or -X theirs, diff the discarded side against the result and record the diff in the commit message.
## Evidence
Recorded retroactively (lessons & knowledge addendum adopted after the run, 2026-10-09; the Before-run step R0 did not happen), found at S-RETRO. qualitycoding/audio-to-midi commits 216ea2e, e6edaf3; PR #1.
