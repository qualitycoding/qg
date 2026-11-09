# Mechanical cold-read check 2 (protocol 3.6 step 2, pass 2)

Snapshot: HEAD `0cbb93e`, working tree clean. Scripts: `/tmp/claude-0/coldcheck/` (`common.py`, `check1.py`, `check23.py`, `check5_8.py`, `check7_8.py`; raw outputs `out*_pass2.txt`). No repository file other than this report was written; nothing committed.

**Result: all nine checks PASS. No violations.** INFO items are listed at the end.

## Check 1: ID resolution — PASS
1672 mentions, 336 distinct IDs across `plan/*.md`, `HANDOFF.md`, `research/GAP_REGISTER.md`, `math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `manuscript/OUTLINE.md`, `manuscript/CHECKLIST.md`, `figures/SPEC.md`. Every S, T, M, F, G, D, C, A, R, SC, X, L and K ID resolves (current files or the history run, as allowed). No abbreviated IDs (`K-…`) remain. The pass-1 defects are fixed: D-125 is now a `**D-125` entry (`plan/DECISIONS.md:223`); T-215 no longer unresolved; L-20261015T090000Z is cited correctly; K-IDs are written in full.

## Check 2: Inputs paths — PASS
Every path on an `Inputs:` line exists or is an Output of a step in the dependency closure. Tool hits that are not violations:
- S-108 (`plan/PLAN.md:212`) `lattice_tents_optional.json` is shorthand inside "`configs/*.json` (earlier six plus …)"; `configs/lattice_tents_optional.json` exists.
- S-REVIEW (`plan/PLAN.md:336`) `git diff origin/…..HEAD -- src scripts tools Makefile .github` is a command, not a path. `.github/` is produced by S-102, which is now in S-REVIEW's closure.
- `configs/edgeflip_k1_20.json` (S-106) and `.github/workflows/ci.yml` (S-113) are Outputs of dependencies.
- Non-file inputs (`G-001 response`, `repository at HEAD`, `the package`, S-RETRO's list and commits) are gate responses or earlier-step products.

## Check 3: plan structure — PASS
- First step S-000 (`plan/PLAN.md:48`). Last two: S-RETRO (`:406`), S-KNOW (`:422`).
- `plan/GATES.md` defines G-001, G-002, G-003.
- Order: S-101..S-112, S-REFEREE, S-REVIEW (`:332`), S-ADVERSARIAL (`:348`), S-113 (`:364`), S-114 (`:382`), S-RETRO. S-113 checks CI and S-114 packages the release; neither is an implementation step. The pass-1 concern is addressed: `plan/DECISIONS.md:239-242` requires a fresh re-review before G-002 of any `src/` change made after S-108, including changes at S-113 and S-114.
- S-MUTATE opt-out: D-123 (`plan/DECISIONS.md:200`).

## Check 4: forbidden constructs — PASS
No `|| true`, `continue-on-error` or `set +e` in any executable command in `plan/PLAN.md` or `plan/ENVIRONMENT.md`. The only matches are prose that forbids them (`plan/PLAN.md:97`) and a negative grep check (`plan/PLAN.md:102`). There is no `.github/workflows/` yet.

## Check 5: traceability — PASS
- 5a: SC-1..SC-12 (`plan/ASSUMPTIONS.md`) each have a row in `plan/TRACEABILITY.md` §1.
- 5b: all 58 T-IDs defined in `tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,manuscript_v2,release}.py` have §3 rows, T-160..T-163 included. Every §3 test path points to an existing function.

## Check 6: figures — PASS
F-001, F-002, F-003 and F-004 are each produced by S-111 (Outputs/Evidence). Each is tested in `tests/test_figures_v2.py`, and F-001/F-002 also in `tests/test_figures.py`.

## Check 7: stale phrases — PASS
`tools/stale_phrases.txt` now lists `only at k = 16`, `at no other k <= 20 (to be confirmed`, `k = 16 and for no other k`, `D-005`, `D-012` and `D-013`. None of them occurs in the listed files (`plan/*.md`, `HANDOFF.md`, `research/GAP_REGISTER.md`, `research/claims.json`, `math/STATEMENTS.md`, `tests/test_edgeflip.py`, `tests/test_v1_gaps.py`). D-IDs were matched on whole-ID boundaries.

## Check 8: D-121 macros vs NEW_MACROS — PASS
D-121 (`plan/DECISIONS.md:171-180`) lists 25 macros. `NEW_MACROS` (`tests/test_manuscript_v2.py:10-14`) has 25, with no duplicates. The sets are identical.

## Check 9: frozen manifest and tools — PASS
`sha256sum -c tests/FROZEN_MANIFEST.sha256`: 31/31 OK, rc 0. `tools/check_statements_dag.py` (acyclic, M-001..M-018), `tools/gap_counts.py` (47 rows, no missing resolution or verdict), `tools/check_source_register.py` (no differences) and `tools/check_knowledge_schema.py` (all entries valid) each return rc 0.

## INFO (earlier-run IDs resolved in `history/run-tvrem-20260921T161309Z/`, kept under D-108)
- S-001: `math/EVIDENCE_LOG.md:7,8,9,12,15`; `plan/DECISIONS.md:54`
- S-002: `math/STATEMENTS.md:10,14`; `math/EVIDENCE_LOG.md:10,14`; `manuscript/OUTLINE.md:12`
- S-005: `plan/TRACEABILITY.md:61`; `research/GAP_REGISTER.md:58`
- S-006: `math/STATEMENTS.md:11`
- S-008: `plan/TRACEABILITY.md:68`; `research/GAP_REGISTER.md:65`; `math/STATEMENTS.md:11`; `math/EVIDENCE_LOG.md:11`
- S-009: `plan/TRACEABILITY.md:75`; `research/GAP_REGISTER.md:72`; `math/STATEMENTS.md:11,13`; `math/EVIDENCE_LOG.md:11,13`; `figures/SPEC.md:14`
- S-010: `manuscript/OUTLINE.md:23`
- S-011: `math/EVIDENCE_LOG.md:17`; `manuscript/OUTLINE.md:24`
- S-012: `math/EVIDENCE_LOG.md:11`
- S-015: `plan/PLAN.md:391`
- S-019: `plan/DECISIONS.md:54`
- R-001, R-070: `plan/DECISIONS.md:53`. R-025: `manuscript/CHECKLIST.md:25`. R-046: `manuscript/OUTLINE.md:19`. All four are in the history `premortem/RISK_REGISTER.md`.
- Earlier-run C-, A- and D-IDs (C-001..C-026, A-001..A-021, D-001..D-026) resolve in the history claims, assumptions and decisions.
- S-MUTATE (`plan/DECISIONS.md:200`) names the step that D-123 omits. It is not meant to have a heading.
