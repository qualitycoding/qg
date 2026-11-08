---
id: L-20261009T193607Z-debug-text-leaked-into-published-pdf
title: "Draft/debug text from a release helper file leaked into the compiled manuscript"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: High
tags: [domain:quantum-gravity, tech:latex, phase:release, kind:integrity]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:07Z
---
## Trigger
A LaTeX macro is generated from a free-text file (here release/zenodo_concept_doi.txt via scripts/make_values.py) and the file holds anything other than the final value.
## What went wrong
Explanatory/debug text in the helper file was injected into the PDF via the generated macro.
## Correction
Cleaned the value file to the bare DOI and made make_values.py escape free-text release files for LaTeX (_read_release_text); the pdftotext check in the detection field was not automated at the time.
## Prevention rule
Macros generated from data files must validate the value against a strict pattern (DOI regex, number format) and fail the build otherwise; then grep the pdftotext output for 'TODO|DEBUG|PLACEHOLDER|NOTE'.
## Detection check
pdftotext manuscript/main.pdf - | grep -Ei 'todo|debug|placeholder|pending' returns nothing.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. Reconstructed from the earlier session summary; scripts/make_values.py lines 265-274 and 416-417; git log of release/zenodo_concept_doi.txt (56f332e, f91de51). The exact leaking text was not re-located.
