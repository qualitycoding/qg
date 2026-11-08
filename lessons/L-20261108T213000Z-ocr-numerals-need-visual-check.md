---
id: L-20261108T213000Z-ocr-numerals-need-visual-check
title: OCR of a browser-printed PDF misread a table numeral (10 read as 18)
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: High
tags: [domain:technical-writing, domain:quantum-gravity, phase:research, kind:verification-gap]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-08T21:30:00Z
---
## Trigger
A source PDF is a "Microsoft: Print To PDF" of a web page or a scan; its text layer omits formulae, and
values are being read with tesseract to build a comparison table or test fixture.
## What went wrong
tesseract read the technical note's Table 1 zero-mode count for k = 4 as "18"; the rendered page and the
partial text layer both show "10". Had the OCR value been used, a reproduction check would have compared
against a wrong reference.
## Correction
Every numeral taken into a fixture was compared with the rendered page image (200 dpi) and with
`pdftotext -layout` where the text layer contains it.
## Prevention rule
Never take a numeral from OCR alone: confirm every number copied into a fixture, claim or test against the
rendered page image, and record the page and how it was checked.
## Detection check
For each fixture value, the round log names the rendered page and the method (visual, text layer); a value
with only an OCR source fails the review.
## Evidence
`research/rounds/round-1.md` (Inputs); `research/original_tn_materials/note 1.pdf` p.2 Table 1.
