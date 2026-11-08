---
id: L-20261108T230000Z-pattern-claim-read-off-list-by-eye
title: '2(k+1) only at k = 16' was read off a list by eye; k = 14 also matches
status: active
supersedes: []
recurrence_of: L-20261009T192611Z-tracked-file-count-typed-in-a-prompt-was-wrong
occurrences: 1
severity: High
tags: [domain:quantum-gravity, tech:python, phase:research, kind:verification-gap]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-08T23:00:00Z
---
## Trigger
A computed sequence (here dim ker H_TN for k = 1..20) is compared with a formula from a document under test,
and a "matches only at …" or "never …" statement is written into a claim, a statement and a frozen test.
## What went wrong
The planner scanned the SP-03 output by eye and wrote "z(k) = 2(k+1) only at k = 16". The same output shows
z(14) = 30 = 2·15. The false exclusivity reached the claim register (C-116), the gap register, a round log,
statement M-014 and frozen-test draft T-210 before the R5 adversarial pass falsified it.
## Correction
Every occurrence was corrected to "only at k = 14 and k = 16 among k ≤ 20"; the test asserts
`(dim == 2(k+1)) == (k in (14, 16))`.
## Prevention rule
Compute every "only at / never / for all" statement about a sequence with code over the whole computed range
and paste that code's output into the claim; never derive it by reading a list.
## Detection check
Each such claim in `research/claims.json` cites a spike output line produced by a comparison expression
(e.g. `[k for k in ks if z[k] == 2*(k+1)]`).
## Evidence
`research/rounds/R5-adversarial.md` (C-116 falsified); `research/spikes/sp03_kernel_robust/run.out` row k = 14.
