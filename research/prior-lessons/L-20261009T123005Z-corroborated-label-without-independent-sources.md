---
id: L-20261009T123005Z-corroborated-label-without-independent-sources
title: "Three claims were labelled corroborated although they rested on one publisher"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: High
tags: [applies:all, domain:automotive, phase:research, kind:integrity]
recorded_by: implementer
run: chat-20261009-tracer-9-gt-obd
recorded_at: 2026-10-09T12:30:05Z
---
## Trigger
A claim register has a confidence label that depends on how many independent sources agree.
## What went wrong
C-009 (EU Regulation 2019/129 and OBD monitoring) cites one source, europa.eu. C-011 and C-012 (OBDLink protocol support and Windows pairing) cite only obdlink.com and scantool.net, which are the same vendor. All three were labelled corroborated. A distinct-host count over claims.json showed 1, 1 and 1 independent publishers. The ranking of hardware leans on C-011 and C-012.
## Correction
Not fixed: the project artefacts are read-only in this retrospective. Recorded as an open item for the project owner. The same facts are filed in the knowledge store as single-source.
## Prevention rule
Count distinct publishers (not URLs) when assigning corroborated. Vendor pages for one vendor count as one source. Add the count to the claim record and have the consistency check compare it with the label.
## Detection check
Run: python3 -c over research/claims.json that groups source hosts by registrable domain and prints any claim labelled corroborated with fewer than two.
## Evidence
qualitycoding/tracer-diagnosticiser, branch impl/tracer-diag (tip 23cd4a0): research/claims.json C-009, C-011, C-012; distinct-publisher check run during the retrospective. Recorded retroactively when the addendum was adopted after the run.
