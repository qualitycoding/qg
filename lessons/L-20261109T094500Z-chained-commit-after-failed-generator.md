---
id: L-20261109T094500Z-chained-commit-after-failed-generator
title: A failed generator in an '&&' chain was followed by ';' commands that still committed and pushed stale files
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [tech:bash, tech:git, applies:all, phase:planning, kind:process]
recorded_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-09T09:45:00Z
---
## Trigger
One shell line mixes `&&` and `;`: `generate && freeze && check; edit && checkpoint && git commit && git push`.
## What went wrong
`tools/build_traceability.py` exited non-zero (no success criterion for a new test ID), so the re-freeze and
manifest check were skipped, but the commands after `;` ran and committed and pushed a stale manifest and
traceability table.
## Correction
Fixed the generator, regenerated, re-froze, verified `sha256sum -c`, committed and pushed a fix.
## Prevention rule
Never put a commit or push after a `;` in a line whose earlier commands produce committed artefacts: chain the
whole sequence with `&&` (or `set -e`), and run generators and their checks in a separate call before committing.
## Detection check
Before each commit of generated files: `sha256sum -c tests/FROZEN_MANIFEST.sha256` and each generator's exit
status are printed in the same call that commits; any non-zero status stops the call.
## Evidence
Commit 5ae3607 (stale manifest) followed by fe04cbe (fix).
