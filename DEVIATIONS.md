# Deviations

## S-000-D1: lock upgrade (R-182, SP-08)
What: replaced requirements.full.lock by the SP-08 proposed lock.
Why: pip-audit flagged four packages on 2026-11-20.
Old: pre-upgrade lock (c80431ba…dfbb)
New: sha256 5f03d3e1b3f80a8394cf978b74239eca03c1d9adcc2ff105b687b08845a7177c; pip-audit clean.
Rule: plan S-000 action 1b.

## S-000-D2: working branch name
What: work is committed on `ccr-e10ac766-jko6y1` (the session's mandated development branch), not `impl-v1tn-20261108T210247Z`; the gen branch and this branch were at the same commit (ad3f049).
Why: the session environment only permits pushes to its own branch.
Old: impl-v1tn-20261108T210247Z (plan conventions 2, S-102 CI trigger, S-REVIEW diff base)
New: ccr-e10ac766-jko6y1; the CI `on.push.branches` entry and ls-remote checks use this name.
Rule: D-125 default (session instruction takes precedence).

## S-000-D3: hosts unreachable from this sandbox
What: zenodo.org, doi.org, codeberg.org, arxiv.org return proxy 403 (CONNECT tunnel failed); api.github.com and pypi.org return 200.
Why: sandbox egress policy.
Old: expected 200 for network tests T-120/T-121 and S-103 literature probes.
New: network tests deferred to CI (D-106); S-103 takes D-105 branch 2 (no locators pinned); S-114 Zenodo verification relies on human confirmation.
Rule: D-105, D-106.

## S-000-D4: TeX toolchain
What: ran `apt-get update` first (package lists were empty); then the plan's apt line succeeded as root.
Why: stale lists.
Old/New: n/a
Rule: ENVIRONMENT setup commands.

## S-103-D1: literature locators not pinned
What: arxiv.org/abs/1006.3501, arxiv.org/abs/1010.1222 and the Müger DOI page were unreachable (proxy HTTP 403), so TV–RT, Z(C)≅C⊠C̄ and KR89/CFS95 locators were not read.
Why: sandbox egress policy.
Old: M-004 → cited if pinned.
New: D-105 branch 2 / D-111 fallback: M-004, M-008, M-011 stay `numerically-supported`; G-001 Q4 prepared. P9: the KR89 `doi` field was removed from refs.bib (title not verifiable); P5 per D-113 (text change in S-112 action 5).
Rule: D-105, D-111, D-113.

## S-108-D1: lattice_staircase config
What: added `"assume_symmetric": false` to configs/lattice_staircase.json.
Why: referee P10 — the staircase symmetry error must be measured, not enforced by mirroring.
Old: {... "max_dense_dim": 20000}
New: {... "max_dense_dim": 20000, "assume_symmetric": false}
Rule: plan S-108 action 1 (the only config change).

## S-113-D1: wrong DOI in refs.bib entry KKR10
What: removed the `doi` field of KKR10 (Koenig, Kuperberg, Reichardt, "Quantum computation with Turaev-Viro codes", Ann. Phys. 325 (2010) 2707).
Why: CI network job, frozen T-083: DOI 10.1016/j.aop.2010.07.002 is registered to "Nonconcentration of energy for a semilinear Skyrme model", not to the cited paper. The correct DOI could not be verified from the sandbox (crossref and datacite unreachable), and no DOI is entered unverified (Rule 9).
Old: doi = {10.1016/j.aop.2010.07.002}
New: no doi field (the entry keeps journal, volume, pages, year); to be restored if a verified DOI is supplied.
Rule: D-125 default rule; same treatment as P9 (KR89, S-103-D1).
