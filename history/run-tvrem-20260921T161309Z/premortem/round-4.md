# Pre-mortem round 4 — fresh Opus analyst (agent ab8b56cc), 2026-09-21 (+ cold-read re-run, agent a17b181c)
Verified r3 mitigations: most effective; R-044 ineffective when the PAT belongs to the approver (→ R-054); R-013 still misses rare phrasings (covered by Opus review, D-023); R-046 S-016 review missing (added).
New High: R-054 (self-approval via implementer's own comments), R-055 (two-step Zenodo release never rehearsed; GitHub release could carry a wrong DOI). Critical: 0.
Mediums R-056..R-061, Lows R-062 and three small items; cold-read: GATE_APPROVER_LOGIN missing from HANDOFF/inputs, Triangulation docstring "p<q<r" vs degenerate ids, attribution rule, release/ and research/reviews/ missing dirs, full-lock install check.
All addressed in commit "checkpoint: 4-r4".
