# GATE-G-001 — Headline results

Trigger: S-012. Status: **HALT — awaiting human response.**

## Valid response channel (R-067)

Per `plan/GATES.md` and `DEVIATIONS.md` S-001-D1: `api.github.com` is unreachable from this implementer's
sandbox (intercepted by the sandbox's own egress layer, independent of token validity). This was
**re-verified directly** after the human re-supplied `GITHUB_TOKEN_QG` (see the credentials note below):
`GET https://api.github.com/user` with a fresh, valid Bearer token still returns HTTP 403 / "No linked
GitHub account. Connect your GitHub account and retry." — confirming this is a sandbox-level egress block,
not a credential problem. **Opening the `GATE-G-001` GitHub issue is therefore not attempted** (it would
fail the identical way). **The only response channel this session can currently observe is a reply given
directly to the implementer in this session** (`plan/GATES.md` channel (a)). A GitHub issue comment on a
`GATE-G-001` issue, even if one exists, cannot be read by this implementer and will not be treated as a
response. Allowed responses (verbatim): `proceed` · `proceed-with-rescope: <text>` · `stop`. Anything else
is treated as `stop`.

**Credentials note:** this session's dedicated `GITHUB_TOKEN_QG` (fine-grained PAT, contents+issues
read/write on `qualitycoding/qg`) disappeared from the environment partway through this run (most likely
during an earlier environment/session reset that also wiped installed Python packages, recovered via
reinstall, around the same time), blocking pushes for several commits. The human re-supplied it directly
in this session afterward; git operations (clone/push, per D-024's header-injection method: `--config-env`
+ immediate `unset`, output grepped for `Authorization`, `tools/scan_env_secrets.py` and
`test_T061_no_secrets_committed` run clean before and after) now work again, and all commits through this
gate are pushed to `origin/impl-tv-remediation`. Only `api.github.com` (not git's own smart-HTTP protocol)
is blocked, as re-verified above. An ambient `GH_TOKEN`/`GITHUB_TOKEN` was also present in the environment
during the gap; this implementer did not use it (unverified scope/ownership for this repo; this session's
own auto-mode safety classifier flagged even a read-only probe of it as out-of-scope credential
exploration) and does not need it now that the correct token is back. This gap is disclosed here for
transparency; it is fully resolved as of this commit (branch pushed, working tree clean) and does not
affect the G-001 decision itself.

## Q1 — Headline correction

**Do you accept the corrected headline: spectrum of the minimal-torus Hamiltonian constraint is exactly
{0, 1} (ground space dimension (k+1)², first excited level at exactly 1, for every computed k = 2..12),
and that the v1 claim (gap ∝ Λ^0.895) is withdrawn?**

Evidence:
- `math/proofs/M-001.md`, `M-002.md`, `M-009.md`: proved (P is a genuine projector; hence H = I−P has
  integer spectrum {0,1}).
- `math/proofs/M-003.md`: proved (counting formula via Verlinde, cited Ver88).
- Production numerics (table below, `results/minimal_k2_12.json`): for k=2..12, every computed level is
  within 1.7e-15 of {0,1}; idem/sym error ≤ 1.67e-15.
- `results/legacy.json` reproduces the legacy code's own bug faithfully (D-005): legacy operator is not a
  projector (`idem_err_sym` up to 255), the legacy fit reproduces gamma = 0.8951 ± 0.0094 (the withdrawn
  v1 exponent) as an artifact of fitting a non-physical, non-idempotent operator's spectrum — not a real
  physical scaling.

## Q2 — X-001 (local excitation gap) wording

**State X-001 (gap(H_loc) = 2 for k=1, = 1 for k in {2,3}, on the 6 computed lattice cases) in the
manuscript as a Conjecture, as a data-only table, or omit entirely?** Default (if not answered): data-only
table (per `plan/GATES.md`'s stated default). It is stated as a Conjecture only if you answer "conjecture"
here, since the S-011 literature search (`research/NOVELTY.md`, queries 9-11) found no prior published
statement of it but was not an exhaustive search (network access to arXiv/APS full texts is blocked from
this sandbox; see below).

Evidence: table below, `results/explore_x001.json`, `math/EXPLORATION.md` Outcome section. All 6 configured
cases are valid and consistent with X-001; none contradict it.

## Q3 — k=16 addendum record

**Is "no separate k=16 Zenodo addendum record exists / was found" accepted as correct and in scope?**
Default (if not answered): yes, as identified in `research/addendum_k16.md`.

`research/addendum_k16.md` summary: the only fetchable channel this session had for Zenodo (the plain
`zenodo.org/records/<id>` human-facing page; the REST API and search endpoints are `robots.txt`-blocked
for this session's fetch tool, a stricter restriction than D-021 anticipated) confirms the v1 record
(10.5281/zenodo.20395773, v1 only, no other versions listed, published 2026-05-26). No second Zenodo
record for a k=16 extension was found by any web search or the fetchable page. The pinned legacy Codeberg
repo *does* contain its own k=16 extension script/output (`legacy/calc-for-k-16.py` et al.), which is
erratum context (E4) — not a second published record: `Basis size N: 969`, reports "Expected torus
degeneracy: 17" (= k+1, reproducing the withdrawn v1 "(k+1)-fold" phrasing) but finds 34 = 2×17 zero-modes
(inconsistent with its own claim) and a degenerate zero gap at k=16 — i.e. even the legacy method's own
k=16 extension does not support extrapolating the withdrawn scaling. Concept DOI and the v1 accompanying
files' hashes were **not obtainable** this session (same API block); deferred to whenever authenticated
`ZENODO_TOKEN` access is available (S-017/S-019).

---

## Evidence tables (`python scripts/make_values.py --gate-table`, generated, not hand-typed)

### Minimal torus (T_min), k = 2..12

| k | N | ker_dim | levels (value×mult) | max(idem_err, sym_err) | gap |
|---|---|---|---|---|---|
| 2 | 10 | 9 | 1.07e-15×9; 1×1 | 1.55e-15 | 1 |
| 3 | 20 | 16 | -2.4e-16×16; 1×4 | 1.11e-15 | 1 |
| 4 | 35 | 25 | 3.9e-16×25; 1×10 | 1.22e-15 | 1 |
| 5 | 56 | 36 | 6.73e-16×36; 1×20 | 8.88e-16 | 1 |
| 6 | 84 | 49 | 1.33e-16×49; 1×35 | 8.88e-16 | 1 |
| 7 | 120 | 64 | -7.8e-17×64; 1×56 | 6.66e-16 | 1 |
| 8 | 165 | 81 | 1.45e-16×81; 1×84 | 5.55e-16 | 1 |
| 9 | 220 | 100 | 1.41e-15×100; 1×120 | 1.67e-15 | 1 |
| 10 | 286 | 121 | 9.68e-16×121; 1×165 | 1.67e-15 | 1 |
| 11 | 364 | 144 | 1e-15×144; 1×220 | 1.05e-15 | 1 |
| 12 | 455 | 169 | 5.59e-16×169; 1×286 | 8.33e-16 | 1 |

### Refined lattices, staircase construction (cross-check)

| case (k,Lx,Ly) | construction | N | computed | ker_dim | levels | max err | gap | note |
|---|---|---|---|---|---|---|---|---|
| (1,2,1) | cylinder | 8 | True | 4 | 5.28e-16×4; 1×4 | 3.33e-16 | 1 |  |
| (2,2,1) | cylinder | 36 | True | 9 | 2.5e-15×9; 1×27 | 1.28e-15 | 1 |  |
| (1,2,2) | cylinder | 32 | True | 4 | 1.06e-15×4; 1×28 | 1.53e-16 | 1 |  |

### Refined lattices, tents construction (production)

| case (k,Lx,Ly) | construction | N | computed | ker_dim | levels | max err | gap | note |
|---|---|---|---|---|---|---|---|---|
| (1,2,2) | tents | 32 | True | 4 | 4.27e-15×4; 2×24; 4×4 | 5.13e-16 | 2 |  |
| (2,2,2) | tents | 528 | True | 9 | 7.34e-15×9; 1×4; 2×150; 3×196; 4×169 | 2.43e-16 | 1 |  |
| (3,2,2) | tents | 5600 | True | 16 | -1.26e-15×16; 1×16; 2×576; 3×1936; 4×3056 | 1.25e-16 | 1 |  |
| (1,3,3) | tents | 1024 | True | 4 | 7.77e-15×4; 2×144; 4×504; 6×336; 8×36 | 1.11e-16 | 2 |  |

Note: the T_{2×2},k=1 staircase/tents diagonal-gauge cross-check has a documented frozen-test algorithm
bug (not an implementation bug) — see `TEST_CHALLENGE.md` and `DEVIATIONS.md` S-008-D1. All non-gauge
assertions (idempotence, rank, integer H_loc spectrum) pass for this case.

### Optional large lattices, sparse-only checks (D-006) — **both cases not computed**

| case (k,Lx,Ly) | computed | note |
|---|---|---|
| (4,2,2) | False | not computed (budget) |
| (3,3,2) | False | not computed (budget) |

Neither optional case's projector spectrum was computed: the run ran out of memory constructing the
sparse tent-projector matrix for the *smaller* case (N=42065) before even reaching the larger one
(N=288000) — see `DEVIATIONS.md` S-009-D1. This contributes no numerical projector evidence; the only
independent confirmation available for these two sizes is the state-counting cross-check below, which
does not require building the projectors.

### Legacy re-implementation summary (bug-for-bug reproduction, D-005)

| k | min eigenvalue | n_near_zero | E5 | E_(k+1) | idem_err_sym |
|---|---|---|---|---|---|
| 3 | -2.44321 | 0 | 0.529511 | 0.398499 | 5.92 |
| 4 | -3.61633 | 0 | -0.473837 | -0.473837 | 12.9 |
| 5 | -6.46655 | 0 | -1.6901 | -1.42174 | 14.9 |
| 6 | -9.42556 | 0 | -3.35083 | -2.42088 | 28.4 |
| 7 | -14.328 | 0 | -4.81494 | -3.49046 | 46.1 |
| 8 | -19.5217 | 0 | -7.69326 | -5.68844 | 68.5 |
| 9 | -26.5212 | 0 | -10.3845 | -6.12842 | 90.1 |
| 10 | -34.5375 | 0 | -14.6874 | -8.77823 | 136 |
| 11 | -43.6173 | 0 | -19.7397 | -11.284 | 191 |
| 12 | -54.8678 | 0 | -25.6005 | -14.0953 | 255 |

Re-analysis of legacy Table I: beta = 0.7902 (se 0.019), gamma = 0.8951 (se 0.0094) — this is the withdrawn
v1 exponent, reproduced here as an artifact of fitting the non-idempotent legacy operator's spectrum
(idem_err_sym as large as 255 — this operator is nowhere near a projector).

### State-counting cross-check, formula vs. exhaustive enumeration

| case (k,Lx,Ly) | F | formula | enumerated | match |
|---|---|---|---|---|
| (1,1,1)..(12,1,1) | 2 | 4..455 | 4..455 | YES (all 12) |
| (1,2,2) | 8 | 32 | 32 | YES |
| (2,2,2) | 8 | 528 | 528 | YES |
| (3,2,2) | 8 | 5600 | 5600 | YES |
| (4,2,2) | 8 | 42065 | 42065 | YES |
| (3,3,2) | 12 | 288000 | 288000 | YES |

Note: the counting formula independently confirms the correct basis size for both D-006 optional cases
even though the projectors themselves could not be built — this is the only evidence available for those
two lattice sizes.

### Exploration X-001: gap(H_loc), by case

| case (k,Lx,Ly) | N | valid | ker_dim | gap | max(idem,comm err) |
|---|---|---|---|---|---|
| (1,2,2) | 32 | True | 4 | 2 | 5.13e-16 |
| (1,3,3) | 1024 | True | 4 | 2 | 1.11e-16 |
| (1,3,2) | 128 | True | 4 | 2 | 1.94e-16 |
| (2,2,2) | 528 | True | 9 | 1 | 2.43e-16 |
| (3,2,2) | 5600 | True | 16 | 1 | 1.25e-16 |
| (2,3,2) | 8256 | True | 9 | 1 | 1.46e-16 |

(Case (2,3,2) needed one sanctioned `--resume` retry after an OOM kill caused by unrelated concurrent
memory load in this session, not an inherent difficulty of the case itself — DEVIATIONS.md S-011-D1.)

## Evidence classes of every M-### (math/EVIDENCE_LOG.md, current)

| ID | Class | Since |
|---|---|---|
| M-001 | proved | S-001 |
| M-002 | proved | S-001 |
| M-003 | proved | S-001 |
| M-004 | numerically-supported (k=2..4) | S-002 |
| M-005 | numerically-supported (full computed set) | S-009 |
| M-006 | numerically-supported | S-001 |
| M-007 | numerically-supported (k=2..12, full computed set) | S-009 |
| M-008 | numerically-supported | S-002 |
| M-009 | proved | S-001 |
| X-001 (conjecture) | numerically-supported on all 6 computed cases | S-011 |

**S-002 citation-locator outcome:** of 10 sources, 1 fully pinned (TV92, Tier 1, author-page PDF), 1
partially pinned (BK10, Tier 2, arXiv preprint), 2 confirmed-but-not-extracted (LW05, KKR10), 5
UNOBTAINABLE within the session's time-box (Rob95, LLB21, KR89, CFS95, MT92 — all paywalled 1980s-90s
sources with no free copy found). Per D-010's designed fallback, M-004 and M-008 remain
`numerically-supported` rather than being upgraded to cited Theorems. Full detail: `research/SOURCES.md`,
`research/claims.json`, `DEVIATIONS.md` S-002-D1.

## DEVIATIONS.md (5 entries, none triggering a halt on their own — all carried here for disclosure)

1. **S-011-D1** — `explore_x001` case [2,3,2] OOM-killed once (concurrent-load artifact), single sanctioned
   `--resume` retry succeeded cleanly; also fixed a `cli.py`/frozen-test "case" schema mismatch (list vs.
   dict) unrelated to the OOM, by re-serializing the unmodified computed values through the real
   `write_result()`.
2. **S-009-D1** — Both D-006 optional large-lattice cases end up not computed (OOM building the sparse
   projector for the smaller case before reaching the larger); disclosed above under the optional-lattice
   table and Q1's evidence.
3. **S-002-D1** — Citation locator pass mostly UNOBTAINABLE within time-box; D-010 fallback applied (see
   Q1/evidence-classes above).
4. **S-001-D1** — `api.github.com` unreachable from this sandbox (independent of token validity); gate
   responses restricted to the in-session channel (see "Valid response channel" above). Also affects
   Zenodo API access (S-010, S-017, S-019).
5. **S-008-D1** — `T-036[1,2,2]` gauge-search sub-check fails due to a documented bug in the *frozen
   test's* single-seed gauge-search heuristic (not the implementation); independently verified to agree
   to 4.58e-16 via a corrected per-component search in `TEST_CHALLENGE.md` (proposed, not applied, since
   the test is frozen). This is the one open item this gate should rule on: **should
   `tests/test_projectors.py`'s gauge search be amended per `TEST_CHALLENGE.md`, given the frozen-test
   protocol requires a human/reviewer ruling before any frozen file is touched?** (Not one of Q1-Q3 above,
   since D-016 defers only the *ruling*, not the underlying physics claim, to G-001; flagged here for
   explicit attention.)

Full text: `DEVIATIONS.md`, `TEST_CHALLENGE.md` (repo root).

## Full test suite summary (S-012 action 1)

```
$ python -m pytest -q -m "not network and not figures and not manuscript" -p no:cacheprovider
1 failed, 126 passed, 15 deselected in 683.16s (0:11:23)
```
The single failure is the documented `T-036[1,2,2]` frozen-test bug (item 5 above); figures/manuscript
tests are correctly deselected as not-yet-applicable at this stage (S-013 onward). `sha256sum -c
tests/FROZEN_MANIFEST.sha256`: all entries `OK` (no frozen file has been modified).

---

## Response

**Response: `proceed-with-rescope`, given directly in this implementer's session (channel (a) per
`plan/GATES.md`), 2026-09-22.** Verbatim:

> For gate-g-001, proceed-with-rescope
> Q1 - accept the change
> Q2 - conjecture
> Q3 - accept
> Test challenge - ok, rewrite the test, analyse why the test was originally written incorrectly and
> record the steps you should have taken so that the test would have been correct from the outset.

**Decisions recorded:**
- **Q1 — accepted.** The corrected headline (minimal-torus spectrum exactly {0,1}, ground-space dimension
  (k+1)², v1's Λ^0.895 claim withdrawn) stands as the manuscript's headline result.
- **Q2 — X-001 stated as a Conjecture** (not data-only table, not omitted): "On the six lattice/level cases
  we computed, the vertex-Hamiltonian gap takes the value 2 for k=1 and 1 for k in {2,3}" is stated as a
  Conjecture in the manuscript, per `plan/GATES.md`'s condition for that wording (explicit "conjecture"
  answer + the S-011 literature check found no prior statement, `research/NOVELTY.md`), with the citation
  caveat ("not found in a search of the literature performed at S-011") carried alongside it, per Rule 7 —
  never as a Theorem.
- **Q3 — accepted.** "No separate k=16 Zenodo addendum record exists" (`research/addendum_k16.md`) is
  accepted as correct and in scope.
- **Test-challenge ruling — rewrite authorized.** The `T-036[1,2,2]` frozen-test gauge-search bug
  (`TEST_CHALLENGE.md`, `DEVIATIONS.md` S-008-D1) is fixed: `tests/test_projectors.py` amended to a
  per-connected-component gauge search, `tests/FROZEN_MANIFEST.sha256` regenerated for that one file. Full
  root-cause analysis and "how this should have been written correctly from the outset" writeup (as
  requested) are in `TEST_CHALLENGE.md`'s Resolution section. `pytest -q tests/test_projectors.py` passes
  in full post-fix.

**Branch taken (`plan/GATES.md`):** `proceed-with-rescope` → decision logged in `DEVIATIONS.md` as a human
decision (S-008-D1 resolution note), applied, → **S-013** (figures).

Gate commit SHA: `59cb5cdb6b31800a68c56bc329881a2d485f9cea` (bundle); response and test-rewrite recorded in
follow-up commits on `impl-tv-remediation`.
