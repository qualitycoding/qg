---
id: K-20261108T230242Z-legacy-get-6j-calc-for-k-16-py-does-not-check-th
statement: "Legacy get_6j (calc-for-k-16.py) does not check that each triad sums to an integer and returns nonzero values on such tuples (e.g. {0 1/2 1/2; 1/2 1/2 1/2} at k = 2 gives -0.7071 instead of 0); the flip loops never evaluate those tuples, and on the tuples they use it agrees with SU2k to <= 1.1e-15 (k <= 10), so H_TN is unaffected."
status: current
supersedes: []
tags: [domain:quantum-gravity, subject:legacy-code-audit, tech:python, phase:research]
applies_to_version: "this run"
source: { url: "math/reviews/M-011-r1.md", doi: "", title: "Review math/reviews/M-011-r1.md finding 6", locator: "finding 6", accessed: 2026-11-08, tier: 1 }
confidence: verified
derived_from: [C-162]
discovered_by: planner
run: gen-20261108T210247Z-v1-tn-gap-correction
recorded_at: 2026-11-08T23:02:42Z
---
Generated from research/claims.json C-162 (kind software, evidence class n/a). All sources: Review math/reviews/M-011-r1.md finding 6 (finding 6); Legacy repository hamil-3-qg-pos-cosmo (calc-for-k-16.py delta() line 23).
