# HANDOFF — implementing agent start here

## Purpose
Correct the Zenodo record 10.5281/zenodo.20395773 ("Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological constant") and its code (codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo @ 3d5890d). The v1 headline (gap ∝ Λ^0.895) is withdrawn. You build a verified Python package `tvtorus`, reproduce the legacy errors, compute the correct spectra (minimal-torus gap exactly 1, ground-space dimension (k+1)²), write a correction note, and — only after human approval — publish a new Zenodo version and a GitHub release.

Active profiles: software, math, computational, publication (`math.exploration = true`, `software.deploys = false`) — plan/PROFILE.md.

## Reading order
1. This file. 2. plan/PROFILE.md. 3. plan/PLAN.md (steps S-001…S-019). 4. plan/DECISIONS.md (D-001…D-026). 5. plan/GATES.md. 6. math/NOTATION.md, math/STATEMENTS.md, math/EXPLORATION.md. 7. plan/ENVIRONMENT.md. 8. plan/ASSUMPTIONS.md. 9. figures/SPEC.md, manuscript/OUTLINE.md, manuscript/CHECKLIST.md. 10. research/ (claims.json, SOURCES.md, spikes/ — reference code for D-003/D-004). 11. plan/TRACEABILITY.md. 12. premortem/RISK_REGISTER.md.

## Environment setup
Run the literal commands in plan/ENVIRONMENT.md ("Setup commands" and "Legacy inputs"). Secrets are exported only inside the commands that need them (e.g. `ZENODO_TOKEN=… python scripts/zenodo_publish.py …`), never for the whole session (R-061). Required env vars (never write them to files): `GATE_APPROVER_LOGIN` (the human's GitHub login; not secret), `GITHUB_TOKEN_QG`, `ZENODO_SANDBOX_TOKEN` (S-017), `ZENODO_TOKEN` (read-only GETs in S-010 and S-017; write actions only in S-019 after G-002). Push without putting the token on any command line (D-024; git ≥ 2.31; `printf` is a shell builtin so the token never appears in a process argv):
```bash
export GIT_AUTH_HEADER="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN_QG" | base64 -w0)"
git --config-env=http.https://github.com/.extraheader=GIT_AUTH_HEADER -c credential.helper= push -u origin impl-tv-remediation
unset GIT_AUTH_HEADER   # keep the header only for the duration of the git call (R-061)
```
Fallback if that is rejected: `GIT_ASKPASS=$PWD/tools/git_askpass.sh git -c credential.helper= push -u origin impl-tv-remediation`. Never use `set -x`; run T-061 and `python tools/scan_env_secrets.py` before every push (D-024).

## Frozen suite
- Verify the freeze: `sha256sum -c tests/FROZEN_MANIFEST.sha256` (must be all `OK`; run it at the start of every step).
- Run: `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; python -m pytest -q -m "not slow and not network"` (fast), `-m slow` (long), `-m network` (internet).
- Markers: `slow`, `network`, `figures`, `manuscript` (pyproject.toml).
- Red phase at handoff: 129 failed, 1 passed (T-061) for the fast selection — tests/red_phase_report.txt.

## Steps at a glance
S-001 setup → S-002 citation locators → S-003 qgroup → S-004 lattice → S-005 spectrum+legacy → S-006 cylinder projector → S-007 provenance+CLI → S-008 tent projectors → S-009 production runs → S-010 k=16 addendum audit → S-011 exploration X-001 → **S-012 gate G-001** → S-013 figures → S-014 manuscript → S-015 packaging → S-016 final verification + referee simulation → S-017 Zenodo sandbox dry run → **S-018 gate G-002** → S-019 external actions.

## Commit attribution
End every commit message with this line (verbatim), followed by any attribution lines your execution environment mandates (if those name a different model, keep both; decide this once at S-001 and log it in DEVIATIONS.md):
```
Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
```

## Human gates
G-001 (headline results, S-012), G-002 (any Zenodo/GitHub release action, S-018), G-003 (compute budget overrun, conditional). Definitions, bundles and allowed responses: plan/GATES.md. **Never take an external or irreversible action (Zenodo publish, GitHub release, Codeberg push, arXiv submission) without a recorded G-002 `proceed…` response.**

## Halt / deviation protocol
- Unanticipated situation → D-022 default rule: choose the most reversible option that does not expand scope, log it in `DEVIATIONS.md` with rationale, and continue — unless it touches frozen tests, security, data integrity, a public interface, research integrity, or (upward) a statement's evidence class; then halt and write `BLOCKED.md`.
- A frozen test or statement appears invalid → halt, write `TEST_CHALLENGE.md` (item ID, evidence, proposed fix). Do not edit, skip, xfail or weaken it.
- Result pivots (projector checks fail, unexpected dimension, precision mismatch) → D-016.

## One-command regeneration
- Figures: `python scripts/make_figures.py` (after S-013).
- PDF: `cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex` (after S-014); everything: `make all` (after S-015).

## Integrity rule (Rule 9, verbatim)
**Integrity** `[All]`: No step may fabricate, cherry-pick without disclosure, or manually alter data, test results, benchmarks, or figures. In addition:
* `[computational, publication]` Every reported number is generated from committed results, not transcribed by hand.
* `[publication]` Generative-AI images are never used as data figures. AI assistance is disclosed according to the venue's policy, as recorded in `plan/ASSUMPTIONS.md`.

## Evidence classes (Rule 7, verbatim)
**Evidence Classes** `[math, publication]`: Every mathematical statement destined for a deliverable carries exactly one evidence class, and its wording must match that class:
* `proved`: a complete written proof exists in `math/proofs/` and has passed adversarial proof review (2A.4). May be stated as Theorem, Lemma, or Proposition.
* `formally-checked`: `proved`, and additionally checked in a proof assistant. May be stated as Theorem.
* `cited`: established in a Tier 1 source, recorded with the exact theorem, equation, or page number, and with its hypotheses checked. May be stated with the citation.
* `numerically-supported`: supported by verified computation only. May be stated only as Observation, Conjecture, or a numerical result with stated error bounds; **never** as a Theorem.
* `heuristic`: a plausibility argument. May appear only as Remark or motivation.

Current classes live in `math/EVIDENCE_LOG.md` (D-013); targets in the frozen `math/STATEMENTS.md`.

## Checkpointing
After each step update `.checkpoints/state.json` with `python tools/checkpoint.py S S-### '{"completed":["S-###"]}'` and commit it with the step. On restart: run `python tools/checkpoint.py --verify` (lists MISMATCH/MISSING artifacts; exit 1 if any). If all match, resume at the first item in `pending`; for any mismatch re-run the step that produced that artifact before continuing.
