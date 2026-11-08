# Mechanical cold-read check 1 (protocol 3.6 step 2)

Snapshot: branch `gen-20261108T210247Z-v1-tn-gap-correction`, HEAD `31701b7` (working tree clean). The first pass ran at `7bbd410`; HEAD moved to `31701b7` during the check (adds D-121 sources, a D-125 bullet, `premortem/RISK_REGISTER.md` now tracked, `knowledge/.../K-20261109T001000Z`). All results below are at `31701b7`.
Scripts: `/tmp/claude-0/coldcheck/` (`common.py`, `check1.py`, `check23.py`, `check5_8.py`, `docs.py`). No repository file was edited; nothing committed.

Scope of ID resolution: 1557 mentions, 332 distinct IDs, across the listed files. Earlier-run IDs were resolved in `history/run-tvrem-20260921T161309Z/` as D-108 allows.

## Check 1: ID resolution — FAIL (5 defects; 1 form defect; 1 explicit omission)

Violations:
- **D-125** is defined only as a section heading `## Decision rules (3.2) — D-125` (`plan/DECISIONS.md:184`), not as a `**D-125` entry. Cited at `plan/DECISIONS.md:186`, `plan/PLAN.md:111`, `plan/PLAN.md:341`, `HANDOFF.md:14`, `HANDOFF.md:47`.
- **T-215** is not defined by any test (`tests/*.py` has T-213 then T-220). It is the end of a cited range: `plan/TRACEABILITY.md:39`, `research/GAP_REGISTER.md:37` ("tests T-200..T-215"). Either add T-214/T-215 or fix the range.
- **L-20261015T150000Z** does not exist. `plan/PLAN.md:368` cites it. The store has `/home/user/lessons/lessons/general/L-20261015T090000Z-public-repo-artifacts-are-publication.md`, which has the matching title, so the timestamp is probably wrong.
- **K-…193510** (`plan/PLAN.md:200`, `plan/DECISIONS.md:77`) and **K-…194004** (`plan/TRACEABILITY.md:36`, `research/GAP_REGISTER.md:29`) are abbreviations, not full IDs. Each resolves to one store file (`/home/user/knowledge/knowledge/tent-vertex-operator/K-20261009T193510Z-t036-gauge-components.md`; `/home/user/knowledge/knowledge/legacy-code-audit/K-20261009T194004Z-legacy-6j-half-power-bug.md`). Write the full IDs.
- **Earlier-run S-ids** S-001, S-002, S-005, S-006, S-008, S-009, S-010, S-011, S-012, S-019 are not `### S-` headings in `plan/PLAN.md`. They exist only in the history PLAN and are cited under D-108. Locations: `math/EVIDENCE_LOG.md:7-15,17`; `math/STATEMENTS.md:10,11,13,14`; `manuscript/OUTLINE.md:12,23,24`; `plan/TRACEABILITY.md:55,62,69`; `research/GAP_REGISTER.md:58,65,72`; `plan/DECISIONS.md:52`; `figures/SPEC.md:14`. Literal rule fails; D-108 is the justification.
- **Earlier-run R-ids** R-001, R-025, R-046, R-070 are not in the current `premortem/RISK_REGISTER.md` (which has R-101..R-112). They resolve only in the history premortem and PLAN. Locations: `plan/DECISIONS.md:51`, `manuscript/OUTLINE.md:19`, `manuscript/CHECKLIST.md:25`.

Not violations:
- S-MUTATE (`plan/DECISIONS.md:166`) names the omitted step under D-123.
- X-001..X-003 are defined as `### X-00n` in `math/EXPLORATION.md` (not claims.json).
- The `premortem/RISK_REGISTER.md` file exists and is tracked, so no "pending premortem" status applies.
- Resolved: all M-, F-, G-001..003, SC-, A-, C- (current and history), X-, and every other T-, S-, and L- ID.

## Check 2: Inputs paths — FAIL (1 defect; 1 unresolvable reference)

- **S-REVIEW** (`plan/PLAN.md:301`): Inputs include `.github` (in a `git diff ... -- src scripts tools Makefile .github`). `.github` does not exist on this branch. It is created by S-102, which is not in S-REVIEW's dependency closure (closure: S-000, S-101, S-103..S-112, S-REFEREE). By the dependency-order rule it is neither present nor produced by a dependency, and the diff over a missing path would silently be empty.
- **S-109** (`plan/PLAN.md:200`): Input `K-…193510` is an abbreviated ID, not a path (see check 1).

Passing: every other path resolves, or is produced by a transitive dependency. `configs/edgeflip_k1_20.json` (S-106 via S-105) and `.github/workflows/ci.yml` (S-113 via S-102) are OK. `manuscript/build/main.pdf` (S-REFEREE, produced by S-112) exists as an ignored build artefact. The tool's `lattice_tents_optional.json` hit is a false positive: `configs/lattice_tents_optional.json` exists (S-108). Non-file inputs (`G-001 response`, `repository at HEAD`, `the package`, RETRO's list) are gate outputs or earlier-step products.

## Check 3: plan structure — PASS (one concern, not a violation)

- Starts with S-000 (`plan/PLAN.md:14`). Ends S-RETRO then S-KNOW (`plan/PLAN.md:371`, `:387`).
- `plan/GATES.md` defines `## G-003`.
- Order: S-101..S-112 and S-REFEREE, then S-REVIEW (idx 14), S-ADVERSARIAL (idx 15), then S-113, S-114, S-RETRO. S-REVIEW and S-ADVERSARIAL come after all implementation steps and before S-RETRO.
- Opt-out: `plan/DECISIONS.md:166` (D-123, "`S-MUTATE` is omitted").
- Concern (not a violation): S-113's On-failure text says "fix the cause", and S-114 writes release files. Code changes made at S-113 come after S-REVIEW and S-ADVERSARIAL and are not reviewed. D-125 re-runs the results but adds no re-review.

## Check 4: forbidden constructs — PASS

No `|| true`, `continue-on-error`, or `set +e` in any command in `plan/PLAN.md` or `plan/ENVIRONMENT.md`. Only two textual hits, both non-executing: `plan/PLAN.md:63` (prohibition prose) and `plan/PLAN.md:68` (a negative grep of the not-yet-created workflow). `.github/` is absent until S-102, so no workflow file exists to scan yet.

## Check 5: traceability — FAIL (T-160..T-163 missing)

- 5a SC: PASS. SC-1..SC-12 (`plan/ASSUMPTIONS.md`) all have rows in `plan/TRACEABILITY.md` §1 (lines 7-18).
- 5b T: FAIL. T-160, T-161, T-162, T-163 are defined in `tests/test_figures_v2.py:10, 19, 29, 41` but are absent from `plan/TRACEABILITY.md` §3. All other T-IDs in the six listed test files are present (54 rows checked, including T-200s and T-210b). Every §3 test path points to an existing function.

## Check 6: figures — FAIL (F-001 and F-002 have no producing step)

- F-003, F-004: producer S-111 (Outputs and Evidence). Tests in `tests/test_figures_v2.py` (T-160..T-163; T-163 is not in TRACEABILITY §3, see check 5).
- F-001, F-002: no step lists them in Outputs or Evidence. S-111 action 3 runs `make_figures.py`, which regenerates them as a side effect, and S-108 changes their source results (`results/minimal_k2_12.json`, `results/lattice_*.json`). Tests exist (`tests/test_figures.py` T-070..T-073; `tests/test_figures_v2.py` T-160). Fix: add F-001/F-002 (PDF and meta.json) to S-111 Outputs.

## Check 7: stale phrases — FAIL (C-0xx/A-0xx pattern in 6 places)

Interpretation: `tools/stale_phrases.txt` has no trailing `$` (`cat -A` added the display `$`). Lines with `[ ]` are regular expressions, others literal.

- Literal `only at k = 16`, `at no other k <= 20 (to be confirmed`, `k = 16 and for no other k`, `D-005`, `D-012`, `D-013`: 0 hits in the listed files. PASS.
- Regex `C-0[0-9][0-9]`:
  - `plan/DECISIONS.md:51` (D-108 namespace list: "C-001..C-026"). Not a correction.
  - `math/STATEMENTS.md:9` (M-003: C-009), `:10` (M-004: C-001, C-011), `:11` (M-005: C-011, C-025), `:12` (M-006: C-006), `:14` (M-008: C-004, C-022, C-023).
- Regex `A-0[0-9][0-9]`: `plan/DECISIONS.md:51` (A-001..A-021).

These are earlier-run IDs kept by D-108 (they resolve in the history claims and assumptions). None is marked as corrected, so the literal rule fails. A human decision is needed on whether the stale pattern applies to kept earlier-run citations.

## Check 8: D-121 macros vs NEW_MACROS — PASS

D-121 lists 25 macros (`plan/DECISIONS.md:137-146`). `NEW_MACROS` in `tests/test_manuscript_v2.py` has 25 entries. After removing the leading backslash, the sets are identical. Differences in either direction: none.

## Summary of violations

1. D-125 is not a `**D-` entry (`plan/DECISIONS.md:184`).
2. T-215 undefined; range end at `plan/TRACEABILITY.md:39`, `research/GAP_REGISTER.md:37`.
3. L-20261015T150000Z wrong; should be L-20261015T090000Z (`plan/PLAN.md:368`).
4. Abbreviated K-…193510 and K-…194004 (`plan/PLAN.md:200`, `plan/DECISIONS.md:77`, `plan/TRACEABILITY.md:36`, `research/GAP_REGISTER.md:29`).
5. Earlier-run S-ids not in current PLAN (listed under check 1).
6. Earlier-run R-ids not in current register (`plan/DECISIONS.md:51`, `manuscript/OUTLINE.md:19`, `manuscript/CHECKLIST.md:25`).
7. S-REVIEW Inputs `.github` not produced by a dependency (`plan/PLAN.md:301`).
8. T-160..T-163 missing from TRACEABILITY §3 (`tests/test_figures_v2.py:10,19,29,41`).
9. F-001/F-002 have no producing step (`figures/SPEC.md`, `plan/PLAN.md` S-111).
10. Stale-phrase regex C-0xx/A-0xx hits (`plan/DECISIONS.md:51`, `math/STATEMENTS.md:9-14`).
11. Concern: code changes at S-113 are not covered by S-REVIEW or S-ADVERSARIAL (`plan/PLAN.md:329-345`).
