# Risk register

Severity per Global Rule 4. "Res." = residual severity after the mitigation applied in the plan (round in which it was mitigated).

| ID | Risk | Lens | Sev | Lik | Root cause / trace | Mitigation (where) | Res. |
|---|---|---|---|---|---|---|---|
| R-001 | Zenodo/GitHub token leaks via `?access_token=` URLs or error logs committed | Security | Critical | med | T-061 narrow; HTTP idiom | D-024 (Bearer header only, redacted errors); T-061 extended with `access_token=` pattern and full-history scan; run before every push (r1) | Low |
| R-002 | Published numbers never recomputed from released code | Reproducibility | Critical | med | `make results` skips; S-016 reused files | D-025 (any src change → rerun S-009); S-016 step 1 recompute + tools/compare_results.py (r1) | Low |
| R-003 | Results stamped `-dirty` by untracked results/logs | Provenance | Medium | high | D-008 dirty check too broad | D-008 dirty check limited to src/configs/pyproject/locks (r1) | Low |
| R-004 | Unzipped archive cannot run (git-dependent provenance/tests) | Reproducibility | High | high | T-061, D-008 assumed git | `_commit.txt` export-subst fallback (D-008); T-061 archive mode; S-016 step 1b runs suite in unpacked archive (r1) | Low |
| R-005 | Legacy inputs only reachable via Codeberg | Archive | High | med | A-018 network clone | legacy.bundle committed and shipped (S-015); ENVIRONMENT offline alternative (r1) | Low |
| R-006 | Exact runtime pins / `<3.12` block installation | Dependency drift | High | high | pyproject | Ranged runtime deps, `requires-python >=3.11`; exact locks only for reproduction; S-016 step 1c checks 3.12/3.13 when available (r1) | Low |
| R-007 | T-062 turns red as advisories appear; locks lack hashes | Supply chain | Medium | high | network audit in test-all | Accepted: audit dated in G-002 bundle; D-011 upgrade rule | Medium (accepted) |
| R-008 | Silent 6j inaccuracy for large k | Numerical | Critical | low | API accepted any k | Spike S-08 (float OK to 4e-15 at k=40); float64 limited to k ≤ 40 else ValueError; new frozen test T-010 (r1) | Low |
| R-009 | S-019 test rerun regenerates figures → published files differ from approved | Misinterpretation | High | high | `-m "not slow"` includes figures | S-019 uses `-m "not slow and not figures and not network"`; deterministic PDF metadata; meta records results commit (r1) | Low |
| R-010 | Sandbox dry run does not exercise newversion/inherited-file path; ownership unverified | Publication ops | High | med | D-020 | Sandbox dummy-v1 → newversion → delete inherited files → publish; production ownership GET before G-002 (D-020, S-017) (r1) | Low |
| R-011 | v1 and k=16 addendum left unflagged; addendum search misses byline spelling | Venue | High | med | D-020/D-021 | D-021 both spellings + owner deposition listing; G-002 Q4 + S-019 step 2b description notices (r1) | Low |
| R-012 | X-001 already known / over-broad | Novelty/math | High | med | EXPLORATION, G-001 default | X-001 restricted to computed cases; S-011 literature check; G-001 default = data-only table; Conjecture only on explicit human choice and no prior art (r1) | Low |
| R-013 | Overclaim "exactly 1 for all k" | Math/presentation | Critical | med | OUTLINE wording | D-026 wording limits; OUTLINE main-result row rewritten; T-090 bans "for all k", "for every k", "any finite" (r1) | Low |
| R-014 | Projector not shown to be the TV projector (rank/trace only) | Math rigour | High | med | D-003, M-005 | Narrowed claim (D-026 (i)): P_T is the TV cylinder amplitude by construction; identification rests on cited gluing axioms; tents vs staircase cross-check (T-036); MCG action explicitly not claimed (r1) | Medium (accepted: referee may still ask for MCG check) |
| R-015 | Locators unobtainable yet drafted as cited; LW05 half-integer hypotheses | Evidence class | High | high | S-002 | D-010: arXiv versions with journal-ref count; LLB21/KKR10 cited for Frobenius–Schur; fallback wording pre-specified (r1) | Low |
| R-016 | M-003 "proved" depends on unpinned Verlinde locator | Evidence class | Medium | high | D-010 | D-010: Verlinde stated as cited input + numerical check T-008 (r1) | Low |
| R-017 | No citation that one-vertex / Δ-complex staircase triangulations are valid TV triangulations | Math | Medium | high | S-002 list | Added to D-010 locator list; fallback: stated hypothesis validated numerically (r1) | Low |
| R-018 | "Hamiltonian constraint" semantics; SU(2)_k vs SO(3)_k | Math/referee | Medium | high | A-016, title | D-026 (ii)(iii) and new title (r1) | Low |
| R-019 | Hand-typed numbers outside results blocks | Integrity | Critical | med | T-085 scope | T-085 now lints all of main.tex (allowlist integers 0–20) (r1) | Low |
| R-020 | E4 prints the legacy entry-4 sign reversed | Integrity | Critical | low | C-015 wording | C-015 reworded unambiguously; E4 values generated from `json_table_check` (OUTLINE) (r1) | Low |
| R-021 | F-001 cannot show what its caption claims | Presentation | High | med | SPEC F-001 | F-001 redesigned (deviation panel + legacy min eigenvalue panel); caption quotes measured values (r1) | Low |
| R-022 | T-036 gauge search may loop on sign 0 | Frozen test | Medium | low | test code | T-036 asserts nonzero sign (r1) | Low |
| R-023 | T-086 "mit" matches "submit"; T-083 treats 403 as pass | Publication | Medium | med | test code | T-086 requires "MIT License"; T-083 checks registered title via Crossref/DataCite (r1) | Low |
| R-024 | Version/relation drift; duplicate concept DOI | Software/venue | Medium | med | version string, order | Version 0.1.0; GitHub release before Zenodo; webhook-off confirmation G-002 Q5 (r1) | Low |
| R-025 | Accountability: organisation byline, AI disclosure only in PDF, simulated referee reports shipped | Integrity/venue | High | med | A-006, A-007 | G-002 Q6 offers named contact; CK-19 AI statement in Zenodo + release notes; REFEREE-sim/RESPONSE-sim export-ignored and described as AI-simulated in the AI-use section (r1) | Medium (accepted: byline is the human's decision, A-006) |
| R-026 | Budget enforced after the fact; optional sparse trace infeasible | Compute | Low | high | timed.py, D-006 | `timeout 8h` + `ulimit -v` in D-006; mark-not-computed path | Low |
| R-027 | Λ(k) relation single-source | Research | Low | med | C-016 | Remark-only wording (OUTLINE §1) | Low |
| R-028 | Shallow novelty search | Novelty | Medium | med | NOVELTY.md | S-011 step 3 targeted search; D-017 halt rule | Low |
| R-029 | Push credential visible in argv / `set -x` | Security | Critical | low | HANDOFF idiom | GIT_ASKPASS helper (tools/git_askpass.sh), clone fallback via askpass; D-024 (r1) | Low |
