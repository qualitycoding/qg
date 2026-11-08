---
id: L-20261008T223321Z-git-add-all-committed-build-directories
title: "Ran `git add -A` before adding a .gitignore and committed the CMake and JUCE build trees, producing a 130 MB bundle"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Low
tags: [tech:git, phase:release, kind:process]
recorded_by: implementer
run: chat-20261008-oil-drum-kit
recorded_at: 2026-10-08T22:33:21Z
---
## Trigger
Making a commit or a bundle from a directory that also holds build output, with no .gitignore yet.
## What went wrong
The commit after the JUCE build included `jb/` and `build/`; `git bundle create` then produced a 130 MB file for a 1 MB project. Noticed from the file size in the listing, not from `git status` before the commit.
## Correction
Applied 2026-10-08, same chat. Added a .gitignore, removed the directories from the commit, expired the reflog and ran gc; the bundle is 1.1 MB.
## Prevention rule
Create the .gitignore (build output directories) before the first `git add -A` in a directory where a build will run, and read `git status --short` before committing.
## Detection check
`git diff --cached --stat | tail -1` before each commit shows no build directory; `ls -la` of any bundle or archive is checked against the expected size.
## Evidence
Bundle size 130051640 bytes before the fix and 1119162 after (outputs folder listing).
