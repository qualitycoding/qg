---
id: L-20261102T085622Z-git-transport-blocked-use-git-database-api
title: When git transport to github.com is blocked, commit and push through the Git database API
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: High
tags: [applies:all, tech:github, tech:git, phase:implementation, kind:tooling]
recorded_by: implementer
run: impl-v39-addendum-20261102
recorded_at: 2026-11-02T08:56:22Z
---
## Trigger
Running a multi-repository rollout from a sandbox where `github.com:443` git smart-HTTP is unreachable, while `api.github.com` and `codeload.github.com` still respond.
## What went wrong
`git clone`/`git push` failed with connection timeouts; the first rollout attempt stalled assuming git transport was mandatory. Two further failures happened inside the API fallback: `PATCH /git/ref/heads/{branch}` (singular) returns 404 — the ref-update endpoint requires the plural `/git/refs/heads/{branch}` — and a freshly created branch 404s on immediate update (replica lag), which looked like a persistent failure before retries were added.
## Correction
Read trees via `codeload` tarballs (no rate limit); create blobs, trees and commits with `POST /git/blobs|trees|commits`; move the branch with `PATCH /git/refs/heads/{branch}` (plural, `force: false`); verify with `GET /git/ref/heads/{branch}` after every push; retry 404s on young refs with bounded backoff; run the mechanical verifier against a fresh tarball of the pushed branch.
## Prevention rule
Probe `api.github.com` and `codeload.github.com` separately from `github.com` before concluding a rollout is impossible, and never let a write path use the singular `/git/ref` route.
## Detection check
`git ls-remote https://github.com/<owner>/<repo>` times out while `curl https://api.github.com/rate_limit` returns 200.
## Evidence
Planning-protocol v3.9 addendum rollout, 33 repositories, 2026-11-02: all commits and pushes completed via the Git database API with verified remote SHAs.
