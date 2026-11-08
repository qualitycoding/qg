---
id: L-20261009T192606Z-results-from-superseded-ramp-stayed-in-the-thermal-table
title: "The thermal refinement table was computed with a superseded ramp and was found only by a clean-clone check"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [domain:computational-fluid-dynamics, tech:git, phase:release, kind:integrity]
recorded_by: implementer
run: chat-20261009-var-simulation
recorded_at: 2026-10-09T19:26:06Z
---
## Trigger
A model formulation changes late (here the mushy profile), and tables in the report were produced at different times.
## What went wrong
One table was never regenerated after the change, so the report mixed formulations. It was found only when a clean clone was rerun against the manifest.
## Correction
Recomputed the table and added a provenance caveat to MANIFEST.md labelling each data file's formulation.
## Prevention rule
After any change to the model formulation, regenerate every table and figure that cites it, and list each data file's formulation in the manifest.
## Detection check
A clean-clone script reruns the cheap cases and compares them with the numbers quoted in the report.
## Evidence
Recorded retroactively (lessons & knowledge addendum adopted after the run, 2026-10-09; the Before-run step R0 did not happen), found at S-RETRO. Project var-simulation: results/MANIFEST.md provenance caveat.
