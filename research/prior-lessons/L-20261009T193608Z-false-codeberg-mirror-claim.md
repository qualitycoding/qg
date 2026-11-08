---
id: L-20261009T193608Z-false-codeberg-mirror-claim
title: "Release text claimed the code was mirrored to Codeberg before that was true"
status: active
supersedes: []
recurrence_of: L-20261004T162218Z-unmeasured-claims-stated-as-fact
occurrences: 1
severity: High
tags: [domain:quantum-gravity, phase:release, kind:integrity]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:08Z
---
## Trigger
Drafting README, release notes or Zenodo metadata that states where the code or data is hosted or mirrored.
## What went wrong
A statement that the repository was mirrored to Codeberg was written although no mirror existed.
## Correction
Removed the claim and replaced it with accurate wording plus explicit Codeberg instructions for the human in GATE-G-002.md.
## Prevention rule
Strengthened: every sentence in release text asserting an external state (mirror, archive, DOI registered, record published) must cite a command output or be rewritten as a future action owned by a named person.
## Detection check
grep -nEi 'mirror|archived at|published at|registered' README.md CHANGELOG.md release/*.json; each hit has a verification record.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. Reconstructed from the earlier session summary; the exact commit that removed the claim was not re-located. GATE-G-002.md carries the Codeberg instructions for the human.
