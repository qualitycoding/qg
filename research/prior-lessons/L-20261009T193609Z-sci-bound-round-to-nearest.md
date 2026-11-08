---
id: L-20261009T193609Z-sci-bound-round-to-nearest
title: "Scientific-notation bound macro rounded to nearest and could understate an upper bound"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [domain:quantum-gravity, tech:python, phase:implementation, kind:verification-gap]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:09Z
---
## Trigger
A script formats an inequality bound (residual < X) into a manuscript macro using ordinary rounding.
## What went wrong
_sci() rounded to nearest, so a printed upper bound could be smaller than the true value.
## Correction
Added round_up for upper bounds in scripts/make_values.py.
## Prevention rule
Any number printed as a bound must be rounded in the safe direction (up for upper bounds, down for lower bounds), and a unit test must check bound >= value for a value that rounds down.
## Detection check
pytest asserts printed_bound >= true_value for a boundary example.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. scripts/make_values.py _sci(round_up=...) docstring citing REFEREE-sim.md R2.12.
