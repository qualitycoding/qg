---
id: L-20261125T120000Z-split-on-section-word-dropped-records
title: A digest was split on a bare word that also occurred inside a record, silently dropping 33 of 142 lessons
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [tech:python, applies:all, phase:planning, kind:verification-gap]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-25T12:00:00Z
---
## Trigger
A generated file is parsed with `text.split("SECTIONWORD")[0]` where the section word can also appear inside a record.
## What went wrong
`research/PRIOR_KNOWLEDGE.md` was built from the R0 digest split on "KNOWLEDGE"; a lesson text contained that word, so
33 lessons never got a row. The pre-mortem lens "every lesson loaded in R0 is applied or justified" could not see them;
the Phase 5 check (row count vs 142) caught it.
## Correction
Split on the header line (`line.startswith("KNOWLEDGE ")`), added the 33 rows with their application, and counted full
lesson IDs (two store lessons share a timestamp).
## Prevention rule
Parse generated files by line-anchored headers or a structured format, and assert the parsed record count equals the
count the generator printed.
## Detection check
`tools/final_check.py` compares the PRIOR_KNOWLEDGE row count with the R0 count.
## Evidence
`plan/FINAL_CHECK.md` (first run: 109 rows); commit adding the 33 rows.
