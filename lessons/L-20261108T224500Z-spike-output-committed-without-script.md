---
id: L-20261108T224500Z-spike-output-committed-without-script
title: A spike output cited by a claim was committed without the script that produced it
status: active
supersedes: []
recurrence_of: L-20261009T232004Z-deviation-evidence-cited-lost-tmp-spikes
occurrences: 1
severity: Medium
tags: [tech:python, domain:quantum-gravity, phase:research, kind:verification-gap]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-08T22:45:00Z
---
## Trigger
A spike is extended with an ad hoc inline script (a shell here-document) whose output is redirected into the
spike directory, and a claim cites that output file.
## What went wrong
`research/spikes/sp04_statistics/continuum.out` (cited by C-135 and M-017) was produced by an inline
here-document; the script was never saved, and `run.py` pointed to a `continuum.py` that did not exist. The
M-017 proof reviewer found it. The earlier lesson's rule (commit every spike with its output) was followed
for files, not for inline code.
## Correction
Saved the code as `continuum.py`, re-ran it and confirmed the output regenerates byte-for-byte (`diff` empty).
## Prevention rule
Never redirect inline code into a cited spike output: write the code to a file in the spike directory first,
run that file, and check that every `*.out` in `research/spikes/` has a sibling script that regenerates it.
## Detection check
`for f in research/spikes/*/*.out; do ls "$(dirname $f)"/*.py >/dev/null || echo "orphan: $f"; done` prints
nothing, and the R7/Phase 5 checks run each spike's documented command and diff its output.
## Evidence
Review `math/reviews/M-017-r1.md` finding 8; commit adding `research/spikes/sp04_statistics/continuum.py`.
