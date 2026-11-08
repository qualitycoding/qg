---
id: L-20261009T193611Z-manuscript-overstated-verified-scope
title: "Manuscript prose claimed more than the evidence class supports; found only by referee simulation"
status: active
supersedes: []
recurrence_of: L-20261004T162218Z-unmeasured-claims-stated-as-fact
occurrences: 2
severity: High
tags: [domain:quantum-gravity, phase:verification, kind:integrity]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:11Z
---
## Trigger
Writing abstract, conclusions or captions for results graded numerically-supported or conjectural (M-004..M-008, X-001) or for cases not computed (D-006 optional lattices).
## What went wrong
Phrases such as 'refined lattices' implied computed cases or theorems where only numerical support or a conjecture existed.
## Correction
Referee simulation (manuscript/RESPONSE-sim.md) flagged the wording; prose was rewritten to the D-026 wording limits.
## Prevention rule
Strengthened: for each claim sentence cite the measurement, test or evidence class (or write UNVERIFIED); record its evidence class from math/EVIDENCE_LOG.md in a comment and use only the verb allowed for that class; run a referee-simulation pass before the manuscript freeze.
## Detection check
Every \claim-bearing sentence has an evidence-class tag; referee-sim findings of severity High are 0 at freeze.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. manuscript/RESPONSE-sim.md; plan/DECISIONS.md D-026; math/EVIDENCE_LOG.md.
