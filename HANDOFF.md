# Handoff: one paper correcting the v1 record and its Edge-Flip technical note

## Purpose
Implement `plan/PLAN.md`: characterise the technical note's operator and numbers (Zenodo
10.5281/zenodo.20524252), close the remaining v1 gaps (Zenodo 10.5281/zenodo.20395773), regenerate every
result in the locked environment, and extend `manuscript/main.tex` into **one** paper that corrects both
records, ready for a Zenodo deposit that only the human performs (gate G-002).

## Active profiles
`math`, `computational`, `software`, `publication`; mode flags all false (`plan/PROFILE.md`).

## Reading order
1. This file. 2. `plan/PROFILE.md`. 3. `research/GAP_REGISTER.md` (what is wrong in each document and what
closes it). 4. `plan/PLAN.md`. 5. `plan/DECISIONS.md` (interfaces D-120..D-122, decision rules D-125).
6. `plan/GATES.md`. 7. `plan/ENVIRONMENT.md`. 8. `math/NOTATION.md`, `math/STATEMENTS.md`,
`math/EVIDENCE_LOG.md`. 9. `manuscript/OUTLINE.md` (run section), `manuscript/CHECKLIST.md` (CK-20..CK-32).
10. `plan/TRACEABILITY.md`. 11. `research/PRIOR_KNOWLEDGE.md` (checklist at the top; full texts of cited store
lessons in `research/prior-lessons/`). 12. `plan/ASSUMPTIONS.md`. The protocol itself (sections, appendices,
Rules 0–15, source tiers) is copied in `plan/reference/planning-protocol-v3.15.md`; the plan's Execution
conventions are at the top of `plan/PLAN.md`.
Background: `research/rounds/round-1..4.md`, `R5-adversarial.md`, `research/claims.json`, spikes.
The earlier run's records are in `history/run-tvrem-20260921T161309Z/` (D-101); IDs there do not collide
with this run's (D-108).

## Environment setup
`plan/ENVIRONMENT.md` "Setup commands" (S-000). Production Python is `.venv` (CPython 3.11.18 +
`requirements.full.lock`); never produce results with another interpreter (D-107).

## Frozen suite and manifest
- Verify the freeze: `sha256sum -c tests/FROZEN_MANIFEST.sha256` (every line OK).
- Run: `make test` (= `pytest -q -m "not network and not release"` after S-101); network tests in CI
  (`make test-network`); release tests only in S-114 (`make test-release`).
- Red phase at planning: `tests/red_phase_report_v2.txt`.

## Steps at a glance
S-000 environment → S-101 build hygiene → S-102 CI workflow → S-103 literature locators → S-104 implement
`tvtorus.edgeflip` → S-105 CLI + legacy reproduction → S-106 Edge-Flip results → S-107 comparison tool →
S-108 regenerate all results → S-109 gauge check → S-110 **G-001** → S-111 figures/values → S-112 paper →
S-REFEREE → S-REVIEW → S-ADVERSARIAL → S-113 CI green → S-114 release + **G-002** → S-RETRO → S-KNOW
(**G-003**). Dependencies are in each step; independent steps may run concurrently unless they share an
exclusive resource (`cpu-heavy`, `results/`).

## Human gates
G-001 (headline results), G-002 (every external action: deposits, tag, merge), G-003 (store push). Definitions,
questions and allowed responses: `plan/GATES.md`. While halted at a gate you may continue any step that does
not depend on its outcome, never an external or irreversible action.

## Halt and deviation protocol
- Any substitution (pin, package, timeout, config, tool) → `DEVIATIONS.md` at the moment it is made.
- Unforeseen situation → the default rule in `plan/DECISIONS.md` (D-125).
- A frozen test or statement looks wrong → stop, write `TEST_CHALLENGE.md` (item ID, evidence, proposed fix),
  halt; the planning agent amends (2E.4). Never edit, skip, xfail or weaken a frozen test.
- Blocked → `BLOCKED.md` with exactly what is missing.

## Figures and PDF
- All figures: `.venv/bin/python scripts/make_figures.py`.
- PDF: `cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex`.

## Execution log
`EXECUTION_LOG.md`: one table row per step attempt — `| utc | step | attempt | outcome | parent_commit | note |`
(PLAN execution convention 3).

## Rules restated verbatim

**Rule 6 — Everything Is Committed** `[All]`: No finding, decision, proof, figure spec, or artifact exists unless it is committed to the generation branch.
- **Push cadence** `[All]`, on **every** platform (stable and ephemeral): after every successful chunk — a plan step turning green, a frozen-test amendment round closed, a review or gate record committed — immediately push the working branch to the remote, then verify with `ls-remote` that the remote matches local HEAD. Retry transient failures with backoff (on flaky networks prefer HTTP/1.1 with a raised `http.postBuffer`); report any remote/local mismatch instead of assuming the push landed. On ephemeral platforms this is the primary defense against losing work; on stable platforms it is cheap insurance and keeps collaborators and CI current.

**Rule 7 — Evidence Classes** `[math, publication]`: Every mathematical statement destined for a deliverable carries exactly one evidence class, and its wording must match that class:
- `proved`: a complete written proof exists in `math/proofs/` and has passed adversarial proof review (2A.4). May be stated as Theorem, Lemma, or Proposition.
- `formally-checked`: `proved`, and additionally checked in a proof assistant. May be stated as Theorem.
- `cited`: established in a Tier 1 source, recorded with the exact theorem, equation, or page number, and with its hypotheses checked. May be stated with the citation.
- `numerically-supported`: supported by verified computation only. May be stated only as Observation, Conjecture, or a numerical result with stated error bounds; **never** as a Theorem.
- `heuristic`: a plausibility argument. May appear only as Remark or motivation.

**Rule 9 — Integrity** `[All]`: No step may fabricate, cherry-pick without disclosure, or manually alter data, test results, benchmarks, or figures. In addition:
- `[computational, publication]` Every reported number is generated from committed results, not transcribed by hand.
- `[publication]` Generative-AI images are never used as data figures. AI assistance is disclosed according to the venue's policy, as recorded in `plan/ASSUMPTIONS.md`.

**Rule 11 — Lessons** `[All]`: Whenever the executing agent corrects its own execution, it records a lesson before continuing. The *executing agent* is the planning agent while it runs this protocol, and the implementing agent while it runs the plan. A *correction* is any of:
- redoing or reverting something the agent did;
- a command, assumption, or edit that failed and was fixed by taking a different approach;
- a check (test, cold read, proof review, pre-mortem, CI) that caught the agent's own mistake;
- a correction from the human.

Retrying the same action after a transient failure is not a correction, and neither is a failure the protocol plans for (such as tests failing red against stubs).
- Each lesson is one file, `lessons/L-<YYYYMMDDTHHMMSSZ>-<slug>.md`, on the working branch, using the template in Appendix A. It is committed before work continues.
- A lesson carries the *identifying information* that lets a future agent recognise the situation before repeating the mistake: the trigger (the circumstances and observable signals), the mistake, the correction, a prevention rule written as one imperative, checkable instruction, and a detection check.
- Every lesson is classified with tags from the store taxonomy (Appendix C), so lessons can be read as a group: for example, all `tech:java` lessons, or all `domain:audio` lessons.
- If the mistake repeats a lesson loaded in R0, the new lesson names it in `recurrence_of` and strengthens its prevention rule; a recurrence means the earlier rule did not work.
- If the same mistake recurs within the run, increase `occurrences` on the run's existing lesson and add the new evidence, instead of writing a second file.

**Rule 12 — Knowledge Base** `[All]`: All supporting research and derived knowledge is recorded as knowledge items, so later work can reuse it instead of researching it again. Whenever either agent discovers a new fact about the task's Subject (its technologies, formats, APIs, platforms, tools, mathematical objects, or venues), it adds an item before continuing.
- Each item is one file, `knowledge/K-<YYYYMMDDTHHMMSSZ>-<slug>.md`, on the working branch, using the template in Appendix B. It records the fact, its source and locator, the version it applies to, its confidence, and the claim it derives from (`C-###`), if any.
- Every item is classified with tags from the store taxonomy (Appendix C), including at least one `subject:` tag, so it can be found again.
- A fact that turns out wrong or outdated is never edited away: a new item `supersedes` it, so the history remains.
- The sources behind the facts are recorded too. At the end of the research rounds (R7), one **source register** item lists every external source checked during the run, with its content, licence and terms of use (Appendix B). A source that is not in the register has not been checked, as far as a later run is concerned.

**Rule 13 — Lesson & Knowledge Stores** `[All]`: Lessons and knowledge items persist across tasks in separate stores recorded at intake (`A-###`; layout in Appendix C). The default lesson store is a repository named `Lessons`; the default knowledge store is a repository named `knowledge`, both owned by the same account as the target repository. Stores are read at the start of research (R0) and written only at the end of implementation, after gate `G-003` (3.7.2); lessons go to the lesson store and knowledge items go to the knowledge store. During a run, new lessons and items accumulate on the working branch. Lessons and items must never contain credentials, tokens, secrets, or personal data; redact them (for example, `github_pat_***`).

## Where lessons and knowledge go
During the run they accumulate in `lessons/` and `knowledge/` on the implementation branch (the planner's are
already there). At S-KNOW, after G-003, lessons go to the lesson store (`qualitycoding/Lessons`) and knowledge
items to the knowledge store (`qualitycoding/knowledge`). The source register is updated in place until then.

## Start and end
The plan begins with `S-000` and ends with the closing steps `S-RETRO` and `S-KNOW` (3.7).
