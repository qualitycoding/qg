| utc | step | attempt | outcome | parent_commit | note |
|---|---|---|---|---|---|
| 2026-11-25T16:07:57Z | S-000 | 1 | done | ad3f049 | pypi 200, api.github 200, zenodo/doi/codeberg/arxiv 403 (proxy); network tests deferred to CI (D-106); lessons/knowledge repos present locally; weights: 4 cores 15GB |
| 2026-11-25T16:08:14Z | S-101 | 1 | done | f5c494c | T-135 pass; make legacy idempotent, HEAD 3d5890d |
| 2026-11-25T16:08:28Z | S-102 | 1 | done | 7459e6b | workflow pushed; trigger branch is ccr-e10ac766-jko6y1 (S-000-D2); run polled below |
| 2026-11-25T16:09:03Z | S-103 | 1 | done | 2bee1c5 | sources unreachable; register rows 47-49; D-105 branch 2; m004/m008/m011 unchanged |
| 2026-11-25T16:36:54Z | S-104 | 1 | done | 1876efd | fast 160 pass, slow 8 pass; make test: 321 pass, 33 fail all in expected-red set (figures_v2, manuscript_v2, results_v2) |
| 2026-11-25T16:37:52Z | S-105 | 1 | done | a51b049 | T-131 pass; result commit a51b049 clean+locked; only k=16 row reproduced |
| 2026-11-25T16:38:14Z | S-107 | 1 | done | 388b5a8 | T-138 pass; tool run on two copies of results/ exits 0 |
| 2026-11-25T16:52:55Z | S-106 | 1 | done | 699cdb5 | T-130 pass; 20 records; cpu 871.6 s (0.242 CPU-h) |
| 2026-11-25T18:04:57Z | S-108 | 1 | done | 0fcc8b8 | compare OK (9 files, ignore ker_dim_from_H, stdout_head); all results at 32dbdb77; make test 338 pass / 16 fail all expected-red; total cpu 1.09 h |
| 2026-11-25T18:05:20Z | S-109 | 1 | done | 5a766f7 | not computed (budget): estimate 9.6e7 cpu-s; k=1 gauge residual 4.6e-16, 4 components |
| 2026-11-25T18:05:52Z | S-110 | 1 | halted at G-001 | bc96e24 | GATE-G-001.md written; waiting for human |
| 2026-11-27T14:29:25Z | S-111 | 1 | done | 0504635 | F-003, F-004, D-121 macros, table_edgeflip; T-070..72, T-160..162 pass; G-001 answered: proceed, Q3=Conjecture, Q4=keep-fallback, Q5=keep-caveat (recommended) |
| 2026-11-27T14:34:13Z | S-112 | 1 | done | cdd0fe2 | paper 15 pages; T-080..T-090, T-140..T-157, T-163, T-231 pass; Q3=Conjecture, Q4 keep-fallback, Q5 keep-caveat applied |
| 2026-11-27T14:48:18Z | S-REFEREE | 1 | done | d391e05 | opus fresh-context referee: major revision, all findings addressed in manuscript (RESPONSE-sim-v2.md); manuscript tests pass; paper 16 pages |
| 2026-11-27T14:58:09Z | S-REVIEW | 1 | done | bcc2222 | opus fresh-context review: 0 Critical/High, 2 Medium, 14 Low; Medium and cheap Lows fixed; results to be regenerated after S-ADVERSARIAL (D-125) |
| 2026-11-27T15:11:52Z | S-ADVERSARIAL | 1 | done | bcd513a | opus fresh-context adversarial review: 1 High, 2 Medium, 10 Low; High/Medium and cheap Lows fixed; test additions requested in TEST_CHALLENGE.md; results regenerated next (src changed after S-108, D-125) |
| 2026-11-27T16:20:15Z | S-105/S-106/S-108 re-run | 2 | done | b0227a7 | results regenerated after the S-REVIEW/S-ADVERSARIAL src fixes (D-125); all results and gauge at b0227a7; compare OK; make test 354 pass; src/tvtorus unchanged since |
| 2026-11-27T16:40:06Z | S-113 | 1 | test job green; network job red | 0ea8334 | run 46032746969: test success (make test 16 min, artifact main-pdf uploaded); network: T-083 failed on KKR10 DOI mismatch (S-113-D1), T-120/T-121 and the other DOIs not failing; fix pushed, CI re-run follows |
| 2026-11-27T16:59:07Z | S-113 | 2 | done | f62fe06 | run 46035544619 (commit f62fe06): test and network jobs success; artifact main-pdf; T-120/T-121 passed on the runner (zenodo.org and codeberg.org reachable there); pip-audit clean |
| 2026-11-27T16:59:55Z | S-114 | 1 | in progress | e8491b2 | T-153 caught a stale pdftitle (fixed in preamble); T-153 and T-155 pass; notice built |
| 2026-11-27T17:21:00Z | S-114 | 1 | archive self-test | 200162e | predoi archive sha256 867568783cd0…a80, 371 files; make venv, make legacy, make test in the unpacked archive: 354 passed, EXIT=0 (logs/S-114-archive-check.txt) |
| 2026-11-27T17:40:34Z | S-114 | 1 | halted at G-002 | d6432cd | GATE-G-002.md written; waiting for human; release candidate d6432cd CI green |
