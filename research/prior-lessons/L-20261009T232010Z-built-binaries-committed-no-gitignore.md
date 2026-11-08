---
id: L-20261009T232010Z-built-binaries-committed-no-gitignore
title: "tools/trigsim/trigsim.elf and trigsim.hex were committed because a blanket git add -A ran with no .gitignore entry for that directory"
status: active
supersedes: []
recurrence_of: L-20261009T140008Z-a-blanket-git-add-a-committed-emulator-log-files-again
occurrences: 1
severity: Low
tags: [tech:git, tech:avr, phase:implementation, kind:process]
recorded_by: implementer
run: gen-20260930T084855Z-ariel-electronic-ignition
recorded_at: 2026-10-09T23:20:10Z
---
## Trigger
A new tool directory is built in place and the step ends with git add -A.
## What went wrong
.gitignore covers build/, firmware/build/ and spike ELF files, but not tools/trigsim/. The ELF and HEX built there were committed in 452ecea next to the source. They are reproducible build output and the .elf is not needed in the repository.
## Correction
Not changed in the project (read-only). Proposed edit: git rm --cached the two files and ignore tools/**/*.elf and *.hex.
## Prevention rule
Before a commit that adds a new directory, run git status --short and add files by name, or ignore the directory's build output first.
## Detection check
git ls-files | grep -E '[.](elf|hex|o)$' prints nothing.
## Evidence
Recorded retroactively (lessons & knowledge addendum adopted after the run, 2026-10-10; the Before-run step R0 did not happen), found at S-RETRO. qualitycoding/ariel-ignition, branch gen-20260930T084855Z-ariel-electronic-ignition (tip 452ecea): git ls-files shows tools/trigsim/trigsim.elf and tools/trigsim/trigsim.hex; .gitignore.
