---
id: L-20261009T193601Z-plan-assumed-hosts-reachable
title: "Plan relied on external hosts that the sandbox egress proxy blocks"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: High
tags: [tech:github, tech:zenodo, domain:quantum-gravity, phase:planning, kind:environment]
recorded_by: planner
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:01Z
---
## Trigger
A plan contains steps that call api.github.com, zenodo.org, sandbox.zenodo.org, api.crossref.org or api.datacite.org from the agent sandbox. Observable signal: 'CONNECT tunnel failed, response 403' from curl/urllib.
## What went wrong
The plan (S-010, S-012, S-016, S-017, S-019, gates G-001/G-002 via GitHub issues) assumed those hosts were reachable. The block was only found at S-001 (S-001-D1), and the consequences surfaced one step at a time: T-083 failed in the S-016 fresh-clone run, S-017 could not run, and S-017 was finally declared not applicable.
## Correction
Each hit was logged as a deviation and handled under D-022. S-017 was marked N/A and D-020, S-019 and G-002 were rewritten so the human performs web-UI publishing. T-083 was documented as an environment failure rather than retried.
## Prevention rule
At planning time (and again at S-001), run a one-line connectivity probe against every external host that any step, test or gate names, record the result in plan/ENVIRONMENT.md, and re-plan every dependent step before freezing the plan.
## Detection check
grep -c 'reachable' plan/ENVIRONMENT.md lists every host named in plan/PLAN.md; each host has a recorded probe result dated before the plan freeze.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. DEVIATIONS.md S-001-D1, S-016-D1, S-017-D1; logs/S-018_full_suite.log (T-083 URLError 403).
