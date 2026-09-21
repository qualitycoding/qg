# Pre-mortem round 1 — fresh Opus analyst (agent abd71adf), 2026-09-21

## Incident A (software, +6 months after release) — summary
Archive not self-reproducible (git-only provenance, network-only legacy clone); package uninstallable on Python ≥ 3.12 (exact runtime pins); T-062 drifts red; silent 6j errors possible for large k; every result stamped `-dirty`; S-016 never recomputed results; Zenodo token leak via `?access_token=` in a committed error log; version string `0.1.0.dev0`; possible duplicate concept DOI via webhook.

## Incident B (publication, +12 months) — summary
v2 needed an erratum: Abstract "exactly 1 for all k" (false at k = 1; unpinned beyond computed k), reversed sign of legacy 6j entry 4, X-001 stated as Conjecture though such results are known; v1 and the k=16 addendum left unflagged; archive not reproducible.
- Referee 1 (math, major revision): Lemma 1 makes the headline tautological; rank/trace do not identify the TV space; singular-triangulation invariance and Frobenius–Schur hypotheses need citations; M-004 only "consistent with".
- Referee 2 (physics/computation, major revision): constraint "gap" is normalisation-dependent; title overclaims; X-001 not new; F-001 design/caption; `-dirty` provenance; no named responsible person.
- Editor: major revision — drop or cite X-001, restrict claims to computed k and evidence class, name a human contact, flag v1/addendum, make the archive reproducible offline.

Full report text retained in the agent transcript; the register (29 risks) is in premortem/RISK_REGISTER.md with the mitigations applied in commit "checkpoint: 4-r1".
