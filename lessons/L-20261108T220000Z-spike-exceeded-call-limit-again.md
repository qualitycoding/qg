---
id: L-20261108T220000Z-spike-exceeded-call-limit-again
title: A planning spike exceeded the tool-call limit and was moved to the background, its output not yet written
status: active
supersedes: []
recurrence_of: L-20261104T010000Z-spike-workload-exceeded-call-lifetime
occurrences: 1
severity: Medium
tags: [tech:python, domain:quantum-gravity, phase:research, kind:process]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-08T22:00:00Z
---
## Trigger
A spike loops over levels k = 1..20 and, per level, builds dense operators whose cost grows like N² or N³
(N = C(k+3,3) reaches 1771), including an expensive reference projector, and writes its JSON output only at
the end.
## What went wrong
SP-02 ran past the 600 s foreground limit at k = 13 and was moved to the background; because it writes
`out.json` only after the last level, any kill loses every result except the streamed log. The earlier
lesson's rule (keep each foreground run within a measured workload; checkpoint independent stages) was not
applied. Recurrence means that rule was too specific to audio loops.
## Correction
The robustness question was split into a cheaper spike (SP-03: no reference projector) that streams one line
per level; SP-02's per-level log is kept as its evidence for k ≤ 13.
## Prevention rule
For any spike that iterates over a size parameter, time the two smallest sizes first, extrapolate the total,
write each level's result to disk as it completes, and split the run if the estimate exceeds half the call
limit — whatever the domain.
## Detection check
Every spike in `research/spikes/` writes per-level output files (or appends JSON lines) and its round-log
entry states the measured and extrapolated run time.
## Evidence
`research/spikes/sp02_flip_structure/run.out` (stops being written at k = 13 when the call limit hit);
SP-03 `run.out`.
