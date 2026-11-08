---
id: L-20261009T193615Z-nondeterministic-pdf-hash
title: "Rebuilt PDF differs byte-for-byte, so hash comparison of PDFs gives false alarms"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Low
tags: [tech:latex, phase:verification, kind:tooling]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:15Z
---
## Trigger
Comparing sha256 of a pdflatex output before and after a rebuild of identical sources.
## What went wrong
A hash mismatch was initially treated as a content change.
## Correction
Compared pdftotext output (identical); the trailer /ID differs per build.
## Prevention rule
Compare rebuilt PDFs by pdftotext output (or set SOURCE_DATE_EPOCH and FORCE_SOURCE_DATE=1) and record the hash only of the artefact actually released.
## Detection check
diff <(pdftotext a.pdf -) <(pdftotext b.pdf -) prints nothing.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. S-018 rebuild; GATE-G-002.md records main_pdf_sha256_at_gate.
