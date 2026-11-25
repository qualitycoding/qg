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
