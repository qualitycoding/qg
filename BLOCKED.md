# BLOCKED: S-017 Zenodo sandbox dry run cannot be executed in this sandbox

**Step:** S-017 (Zenodo sandbox dry run), action 1: "Rehearse on sandbox exactly the S-019 sequence."
**Status:** halted per S-017's own on-failure rule ("token missing -> BLOCKED.md naming
`ZENODO_SANDBOX_TOKEN`"), and per D-022 (does not touch frozen tests/security/data integrity/public
interface/research integrity/evidence class, so this is a log-and-continue-on-everything-else
situation, not a project halt -- work continued on the parts of S-017 that do not require network
access; see below).

## What happened

Two independent blockers, either of which alone would stop the live rehearsal:

1. **`ZENODO_SANDBOX_TOKEN` is not set** in this session's environment.
2. **Network egress to `zenodo.org` and `sandbox.zenodo.org` is blocked** by this sandbox's outbound
   proxy at the organization-policy level, independent of any token:

   ```
   curl -sS -o /dev/null -w "HTTP %{http_code}\n" --max-time 15 https://sandbox.zenodo.org/api/deposit/depositions
   curl: (56) CONNECT tunnel failed, response 403
   [agent-proxy] sandbox.zenodo.org:443 — connect_rejected (the egress proxy denied the CONNECT
   (organization policy) or could not reach the destination)
   ```

   The same block was already recorded for `zenodo.org`/`sandbox.zenodo.org` in `DEVIATIONS.md`
   (S-001-D1) during S-001, and is re-confirmed here at S-017 as the plan itself anticipated
   ("this affects S-010, S-017, S-019, which are not yet reached" -- now reached). `scripts/
   zenodo_publish.py --latest-version-id 20395773` (read-only, no token needed) was run as a direct
   test and fails with the identical `connect_rejected` error, confirming this is not a
   token/auth-shaped failure -- the sandbox cannot reach either Zenodo host at all right now.

## What was still done (no network required)

- **`scripts/zenodo_publish.py`** written in full: implements every action D-020/C-019/S-017 call
  for (`--create-and-publish` for the sandbox dummy v1, `--new-version-of ... --draft-only` with
  `prereserve_doi` + inherited-file deletion, `--upload-and-publish`, `--edit-description`, plus a
  read-only `--latest-version-id` and `--check-ownership`), with D-024 token/redaction handling
  throughout (env-only token, `Authorization: Bearer` header, every exception redacted before
  printing). Argument parsing and the non-network error paths (missing token, `--production
  --create-and-publish` rejection, etc.) were exercised directly and behave correctly; the network
  code paths themselves are unexercised against either Zenodo host this session -- treat the first
  real invocation, once egress and a token are both available, as the actual first test, and inspect
  its output/the resulting sandbox record by hand rather than trusting the script blindly.
- **`release/zenodo_metadata.json`** written with the CK-17 fields (title, creators, description
  including the CK-19 AI-use statement, version "v2", `related_identifiers.isNewVersionOf` the v1
  DOI). Two fields are explicit placeholders that must be confirmed/corrected before real use, flagged
  in the file's own `_open_items`: `metadata.license` (v1's actual license was never confirmed --
  the API has been unreachable all session, and GATE-G-001.md's one successful Zenodo fetch confirmed
  only the record's existence/date, not its license) and `related_identifiers.isSupplementedBy`
  (currently the bare repo URL as a placeholder; S-019 must overwrite it with the real
  `v0.1.0` release URL once that release exists, per D-020's ordering, or drop the relation entirely
  if the GitHub release was not approved at G-002).

## What is needed to unblock

Either of these resolves it:

- **(a)** An organization admin enables outbound network access to `zenodo.org` and
  `sandbox.zenodo.org` for this session (Admin settings -> Capabilities, per this product's own
  network-access controls), and the human supplies `ZENODO_SANDBOX_TOKEN` (a Zenodo *sandbox*
  personal access token, distinct from the production `ZENODO_TOKEN` S-019 will need later) — then
  S-017 action 1 can actually run: create the sandbox dummy v1, version it, upload+publish, and
  confirm the published sandbox record's file checksums equal the local sha256s (S-017's own "Done
  when").
- **(b)** The human runs the rehearsal themselves, outside this sandbox, using
  `scripts/zenodo_publish.py` exactly as documented in its module docstring (or by hand against the
  sandbox API), and reports back the sandbox record URL and whether file checksums matched -- S-017's
  "Outputs" (`release/sandbox_record.txt`) can then be filled in from that report rather than from a
  live run here.

Until one of these happens, S-017 is not "Done" per the plan's own criterion ("sandbox record is
visible and its files' checksums equal local sha256"), and G-002/S-019 should not proceed on the
assumption that the Zenodo publish flow has been rehearsed -- it has been written and reviewed, not
exercised.

## What this does *not* block

This has no bearing on S-016 (already complete and independently verified against the pushed
remote), and no bearing on any frozen test, the manuscript's content, or the software's public
interface. Work can continue on anything not gated on this rehearsal.
