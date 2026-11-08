---
id: L-20261108T214500Z-closed-form-root-assumed-to-exist
title: A root-finder was called on a model that has no root in the assumed range
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [tech:python, tech:scipy, phase:research, kind:wrong-assumption]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-08T21:45:00Z
---
## Trigger
Reproducing a published fit or interpolation ("we solve the exact three-parameter model") by solving for its
parameters with a bracketing root-finder over a guessed interval.
## What went wrong
`scipy.optimize.brentq` on v1's continuum model Δ(V) = Δ∞ + c V^−α over α ∈ [0.01, 10] failed with
"f(a) and f(b) must have different signs": the model has no solution with α > 0 when V is the vertex
count. The spike had assumed the published result was obtainable as described.
## Correction
Scanned the residual function over a wide grid of both signs of α and over every plausible reading of V
(vertices, edges, printed and correct basis dimensions); recorded which readings admit a solution.
## Prevention rule
Before solving for a published model's parameters, tabulate the residual over the full admissible range
and over every plausible reading of each variable, and report "no solution" as a finding rather than
narrowing the bracket.
## Detection check
The spike output lists each reading tried and the sign pattern of the residual (`continuum.out`).
## Evidence
`research/spikes/sp04_statistics/continuum.out`; `run.py` history in commit after e1ace84.
