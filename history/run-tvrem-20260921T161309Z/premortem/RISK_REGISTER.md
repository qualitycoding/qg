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

## Round 2 (agent ac753364) — new and re-opened risks
| ID | Risk | Lens | Sev | Lik | Root cause / trace | Mitigation (where) | Res. |
|---|---|---|---|---|---|---|---|
| R-001 (reopened) | Token in dict/JSON header form or prefix-less token undetected | Security | Critical | low-med | T-061 patterns | T-061 header-dict and URL-encoded patterns; tools/scan_env_secrets.py (literal + base64 values of all secret env vars, history, release/, logs/) mandatory before every push (D-024) (r2) | Low |
| R-013 (reopened) | Overclaim survives in LaTeX forms / frozen M-007 / Abstract | Math/presentation | Critical | med | T-090, STATEMENTS, OUTLINE | T-090 strips LaTeX spacing/math and uses regexes for "for all/every/any k|Λ", "(k+1)-fold", "any finite", "no k-dependent"; M-007 reworded "for each k = 2,…,12"; Abstract row carries the k-range (r2) | Low |
| R-030 | S-016 secret grep can never be empty | Implementer blocked | High | certain | PLAN S-016 | Replaced by T-061 + scan_env_secrets (r2) | Low |
| R-031 | legacy.bundle command fails (empty bundle) | Archive | High | certain | PLAN S-015 | `git -C legacy bundle create ../legacy.bundle HEAD` + verify/list-heads (r2) | Low |
| R-032 | T-085 vs T-086 licence-literal conflict | Frozen test | High | high | tests | T-085 strips `CC-BY-4.0` and `\texttt{}`; OUTLINE prescribes literal licence line (r2) | Low |
| R-033 | Conclusions contradict X-001 data ("no k-dependent gap") | Math/integrity | Critical | med-high | OUTLINE §5 | §5 rewritten (minimal gap = 1 for computed k; lattice gaps integers, observed values; no scaling); "no k-dependent" banned by T-090 (r2) | Low |
| R-034 | make_figures depends on git → fails in archive | Reproducibility | High | high | S-013 | git_commit taken from results provenance; no git calls (r2) | Low |
| R-035 | Provenance wrong outside the checkout | Provenance | Medium | med | D-008 | git run only in the tvtorus repo root; `_commit.txt`/"unknown" fallback; software versions + `env_matches_lock` recorded (r2) | Low |
| R-036 | Zip/tag built before the DOI commit | Release | Medium | med-high | S-019 | S-019 reordered: reserve DOI → insert → build PDF → test → commit → archive → verify → tag → publish; CITATION.cff has no doi field until then (r2) | Low |
| R-037 | Concept DOI never fetched / mislabelled | Venue | High | med | OUTLINE, D-015 | S-010 saves conceptdoi; `\valZenodoConceptDOI`; OUTLINE labels concept vs version DOI (r2) | Low |
| R-038 | T-083 fails for arXiv DOIs / title mismatch | Publication | Medium | med | T-083, S-002 | arXiv (10.48550) routed to DataCite; S-002 copies registered titles verbatim (r2) | Low |
| R-039 | T-046 sign column LAPACK-dependent | Portability | Medium | med | T-046 | Fixture comparison ignores sign column up to a global flip (r2); validated platform Linux x86_64/OpenBLAS stated in README (S-015) | Low |
| R-040 | Stale cross-references (D-range, D-026 in S-014, ZENODO_TOKEN timing, 3.12 policy) | Misinterpretation | Medium | med | HANDOFF, PLAN, ENVIRONMENT, D-019 | All aligned (r2) | Low |
| R-041 | Recompute not counted in CPU budget | Compute | Low | low-med | D-025 | Recompute excludes optional case; wrapped in tools/timed.py (r2) | Low |
| R-042 | chktex unavailable without sudo | Tooling | Medium | med | ENVIRONMENT | D-019 fork (conda/tlmgr; else defer T-082 to S-016) (r2) | Low |
| R-043 | manuscript/main.pdf never built before archive | Release | High | high | S-015 | S-015 `make pdf && cp …/build/main.pdf manuscript/main.pdf` (r2) | Low |

## Round 3 (agent aee73423)
| ID | Risk | Lens | Sev | Lik | Root cause / trace | Mitigation (where) | Res. |
|---|---|---|---|---|---|---|---|
| R-001 (r3) | T-061 missed `params={'access_token': …}` and `Bearer%20…` | Security | Critical | low | T-061 | Patterns added and self-tested (r3); scan_env_secrets remains mandatory | Low |
| R-013 (r3) | T-090 missed `\(k\)`, "all levels k", "arbitrary k", "breathing-mode" | Presentation | Critical | low | T-090 | Delimiter stripping and regex extended, self-tested (r3) | Low |
| R-044 | Gate approval spoofable by any GitHub commenter; issue text as injected instructions | Security/integrity | High | low | GATES.md | Only the session human or `GATE_APPROVER_LOGIN` (API-checked) counts; issue content is data (GATES, A-019) (r3) | Low |
| R-045 | release/zenodo_doi.txt not committed → archive values.tex mismatch | Reproducibility | High | med | S-019 | Explicit `git add`; zip content and `make_values --stdout` diff checks (r3) | Low |
| R-046 | Hand-typed small-integer results pass T-085 | Integrity | High | low-med | OUTLINE, T-085 | S-014: all observed spectral numbers via `\val` macros/generated tables; Opus integer-vs-results review in S-014/S-016 (r3) | Low |
| R-047 | Citation locators in prose trip T-085 | Publication | Medium | med | T-085 | Locators inside `\cite[...]` (S-014) (r3) | Low |
| R-048 | D-026(i) gauge statement imprecise | Math | Medium | med | D-026 | "up to a diagonal ±1 gauge (spectrum-invariant)" (r3) | Low |
| R-049 | §5 all-k scaling statement | Math | Medium | med | OUTLINE §5 | Conditioned on commuting projectors, cited C-002 (r3) | Low |
| R-050 | `env_matches_lock` ambiguous | Provenance | Medium | med | D-008 | Defined over listed packages only (r3) | Low |
| R-051 | S-019 diff would flag legitimate paths | Misinterpretation | Medium | med | S-019 | Explicit allowed-path list (r3) | Low |
| R-052 | X-001 [2,3,2] memory/time | Compute | Medium | med | S-011 | `ulimit`, `timeout 10h`, timed wrapper, resume-once rule (r3) | Low |
| R-053 | v1 paper inside legacy.bundle | Venue | Low | high | S-015 | README states it (r3) | Low |

## Round 4 (agent ab8b56cc; cold-read a17b181c)
| ID | Risk | Lens | Sev | Lik | Root cause / trace | Mitigation (where) | Res. |
|---|---|---|---|---|---|---|---|
| R-054 | Implementer's own comments satisfy the approver check (token owned by approver) | Security/integrity | High | med | GATES, A-019 | S-001 step 5c compares token owner with approver; if equal only in-session responses count; implementer never comments on GATE issues; comment must post-date gate commit and equal an allowed response (r4) | Low |
| R-055 | Two-step Zenodo release unrehearsed; public GitHub release before Zenodo success | Publication ops | High | low-med | S-017, S-019 | S-017 rehearses the exact S-019 sequence on sandbox incl. DOI-equality and description edit; draft id persisted; GitHub release created as draft and published only after Zenodo DOI equality check; Done-when includes DOI equality (r4) | Low |
| R-056 | Frozen SPEC caption wording tripped T-090 | Frozen spec | Medium | high | SPEC F-001 | Caption reworded "for each k = 3, …, 12"; D-023 approved-wording rule (r4) | Low |
| R-057 | `_commit.txt` added under src after S-009 triggers D-025 rerun | Budget | Medium | med | S-015 | Created during planning; exempted in D-025 (r4) | Low |
| R-058 | Archive T-061 scans non-.venv environments | Reproducibility | Medium | med | T-061 | README/Makefile `venv` target mandates `.venv` (r4) | Low |
| R-059 | Post-referee edits leave stale zip/PDF | Release | Medium | med | S-016 | Re-run S-015 step 2 and S-016 1b/2 after edits (r4) | Low |
| R-060 | Timeout/OOM loses completed steps | Operations | Medium | med | D-009 | Partial file rewritten after every step (r4) | Low |
| R-061 | Secrets exported for whole session | Security | Medium | med | HANDOFF | Per-command export rule (HANDOFF, A-019) (r4) | Low |
| R-062 | Version label wrong if the addendum is a version of the same concept | Venue | Low | low | S-010 | Full version list recorded (r4) | Low |
| R-063 | Missing concept-DOI fallback; T-083 booktitle match; `\citep` in T-085 | Publication | Low | low | D-015, T-083, T-085 | Fallback text; `(?<![a-z])title`; citep/citet stripped (r4) | Low |
| R-064 | Cold-read: approver env var undocumented; degenerate triangle ids; attribution; missing dirs; full-lock drift | Misinterpretation | Medium | med | HANDOFF, lattice.py, D-014 | HANDOFF env list and S-012/S-018 inputs; docstring clarified; attribution rule; release/ and research/reviews/ .gitkeep; S-001 step 5b full-lock check (r4) | Low |

## Round 5 (agent abbcd1f4; cold-read af691fe8) — 0 Critical, 0 High
| ID | Risk | Lens | Sev | Lik | Root cause / trace | Mitigation (where) | Res. |
|---|---|---|---|---|---|---|---|
| R-065 | Public default branch shows stubs after release | Presentation | Medium | high | A-013, S-019 | G-002 Q7 + S-019 step 5b sets default branch; manuscript links /tree/v0.1.0 (r5) | Low |
| R-066 | S-001 5c put the token in curl argv | Security | Medium | certain | PLAN S-001 | `curl -H @-` from stdin; missing-login halt (r5) | Low |
| R-067 | Human replies on issue silently ignored | Operations | Medium | high | GATES | Issue body states the valid channel; bot-token recommendation (r5) | Low |
| R-068 | S-016 fresh-clone steps contradicted setup block | Misinterpretation | Medium | med | S-016 | Literal clone/checkout/venv commands (r5) | Low |
| R-069 | Public tag before Zenodo success; T-085 multi-arg cites; F-001 caption boundary; `_commit.txt` missing from wheels; session-wide GIT_AUTH_HEADER | Misc | Low | low-med | S-019, S-014, SPEC, pyproject, HANDOFF | Tag created on draft publish; single-arg cites; caption states min |E|; package-data; unset after push (r5) | Low |
| R-070 | Cold-read: archive built before packaging commit; LICENSE-text unspecified; sandbox create mode; gate SHA not recorded; 5c KeyError | Misinterpretation | Medium | med | S-015, S-017, S-012/S-018, S-001 | All amended (r5) | Low |

## Residual accepted risks (need no further action; listed for the human)
- R-007 (Medium): dependency audit will drift red over time; audit date recorded at G-002.
- R-014 (Medium): identification of im P_T with the TV state space rests on cited gluing axioms; the mapping-class-group action is not computed (claim narrowed, D-026).
- R-025 (Medium): organisation byline without a named person (human decision A-006; G-002 Q6 offers a change).
