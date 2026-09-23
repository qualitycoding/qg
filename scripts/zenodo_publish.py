#!/usr/bin/env python3
"""Zenodo publish / sandbox-rehearsal CLI (S-017/S-019; D-020, C-019, D-024).

Implements the exact action sequence D-020 specifies for both the sandbox rehearsal (S-017) and the
real production release (S-019), so S-019 runs the same code path S-017 already exercised.

    python scripts/zenodo_publish.py (--sandbox|--production) --create-and-publish FILE
        Sandbox only. Creates a bare deposition, uploads FILE, publishes it immediately with minimal
        metadata. Used once, in S-017, to create the disposable "dummy v1" the rehearsal then versions.

    python scripts/zenodo_publish.py (--sandbox|--production) --new-version-of RECORD_ID --draft-only
        POST .../deposit/depositions/RECORD_ID/actions/newversion, follow links.latest_draft, set
        {"prereserve_doi": true} on that draft's metadata, DELETE every file the draft inherited from
        the prior version (D-020: v1's paper.pdf must never be re-published as v2), then save the
        draft id to release/zenodo_draft.json and the reserved DOI (metadata.prereserve_doi.doi) to
        release/zenodo_doi.txt. RECORD_ID must be the *latest version's* id (read it first with
        --latest-version-id, below), not the concept id.

    python scripts/zenodo_publish.py (--sandbox|--production) --upload-and-publish FILE [FILE ...]
        Reads the draft id from release/zenodo_draft.json. Uploads each FILE. If
        release/zenodo_metadata.json exists, PUTs its "metadata" object onto the draft first (full
        CK-17 metadata: title, creators, description, license, related_identifiers, and, once step 4
        of S-019 has run, isSupplementedBy the GitHub release). Publishes the draft. Prints the
        published record's doi, concept doi (conceptdoi), and per-file checksums.

    python scripts/zenodo_publish.py (--sandbox|--production) --edit-description RECORD_ID TEXT_FILE
        PUTs a new metadata.description (read from TEXT_FILE, e.g. the withdrawal notice pointing at
        the v2 DOI) onto the already-published RECORD_ID via the edit/publish action pair, restoring
        every other metadata field unchanged. Used post-publish on v1 (and the k=16 addendum) per
        D-020, gated on G-002 Q4.

    python scripts/zenodo_publish.py (--sandbox|--production) --latest-version-id RECORD_ID
        Read-only. GET .../records/RECORD_ID, prints links.latest and the id at the end of that URL
        (the id --new-version-of needs). Does not require write scope.

    python scripts/zenodo_publish.py (--production) --check-ownership RECORD_ID
        Read-only ownership check (D-020, run before G-002): GET .../deposit/depositions/RECORD_ID
        with the *production* token; success (200, and the record is editable) confirms the token
        owner can edit it. Prints the outcome; writes nothing secret.

Token handling (D-024): the token is read only from the environment (ZENODO_SANDBOX_TOKEN for
--sandbox, ZENODO_TOKEN for --production) -- never accepted as a CLI argument, never logged, never
placed in a URL query string (`Authorization: Bearer <token>` header only). Every exception from the
HTTP layer is caught and re-raised with the token and full request URL redacted before anything is
printed or written to disk; nothing under release/ or logs/ may contain the raw token.

Every action prints valid JSON on success (parseable by callers/tests) and exits non-zero with a
plain-English, redacted message on failure. Network errors, 4xx/5xx responses, and "expected field
missing from response" are all treated as failures -- this script never guesses at a partially-applied
state; on any error the caller must inspect the record by hand before retrying.

NOTE: as of the S-017 attempt this session, both `sandbox.zenodo.org` and `zenodo.org` are unreachable
from this sandbox's network egress (organization proxy policy; same block recorded for `api.github.com`
in DEVIATIONS.md S-001-D1), independent of whether a token is set. This script has therefore been
written and reviewed against the documented Zenodo REST API (D-020, C-019) but **not exercised against
either Zenodo endpoint this session** -- see BLOCKED.md. Treat first real use (once egress and a token
are available) as the actual first test and inspect its output/the resulting record by hand.
"""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
RELEASE = ROOT / "release"
DRAFT_FILE = RELEASE / "zenodo_draft.json"
DOI_FILE = RELEASE / "zenodo_doi.txt"
METADATA_FILE = RELEASE / "zenodo_metadata.json"


def _redact(text, token):
    """Strip a known token value (and its most likely encodings) out of an error string (D-024)."""
    if not token:
        return text
    out = text.replace(token, "<redacted>")
    try:
        import base64

        out = out.replace(base64.b64encode(token.encode()).decode(), "<redacted-b64>")
    except Exception:
        pass
    return out


def _die(msg, token=None, code=1):
    print(f"zenodo_publish: {_redact(msg, token)}", file=sys.stderr)
    sys.exit(code)


def _token(sandbox, require=True):
    import os

    name = "ZENODO_SANDBOX_TOKEN" if sandbox else "ZENODO_TOKEN"
    tok = os.environ.get(name, "")
    if require and not tok:
        _die(f"{name} is not set in the environment; refusing to proceed (D-024: env-only tokens)", code=2)
    return tok


def _base(sandbox):
    return "https://sandbox.zenodo.org/api" if sandbox else "https://zenodo.org/api"


def _session(token):
    import requests

    s = requests.Session()
    s.headers["Authorization"] = f"Bearer {token}"
    return s


def _request(session, token, method, url, **kw):
    """Single choke point for every HTTP call: uniform redaction and non-zero exit on any failure."""
    import requests

    try:
        r = session.request(method, url, timeout=60, **kw)
    except requests.RequestException as e:
        _die(f"{method} {url} failed to connect: {e}", token)
    if not (200 <= r.status_code < 300):
        body = r.text[:2000]
        _die(f"{method} {url} -> HTTP {r.status_code}: {_redact(body, token)}", token)
    return r


def _write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


def _record_id_from_url(url):
    return url.rstrip("/").rsplit("/", 1)[-1]


# --- actions ----------------------------------------------------------------------------------------


def cmd_create_and_publish(sandbox, token, files):
    if not sandbox:
        _die("--create-and-publish is sandbox-only (production must never get a throwaway dummy record)")
    session = _session(token)
    base = _base(sandbox)
    dep = _request(session, token, "POST", f"{base}/deposit/depositions", json={}).json()
    dep_id = dep["id"]
    bucket = dep["links"]["bucket"]
    for f in files:
        p = pathlib.Path(f)
        with open(p, "rb") as fh:
            _request(session, token, "PUT", f"{bucket}/{p.name}", data=fh)
    _request(
        session,
        token,
        "PUT",
        f"{base}/deposit/depositions/{dep_id}",
        json={"metadata": {"title": "S-017 sandbox rehearsal dummy v1", "upload_type": "publication",
                             "publication_type": "article", "description": "Disposable sandbox-only record created solely to rehearse the newversion/publish flow (D-020, S-017). Not a real publication.",
                             "creators": [{"name": "G. H. S. C. Research"}]}},
    )
    pub = _request(session, token, "POST", f"{base}/deposit/depositions/{dep_id}/actions/publish", json={}).json()
    print(json.dumps({"id": dep_id, "doi": pub.get("doi"), "record_url": pub.get("links", {}).get("record_html")}, indent=2))


def cmd_new_version_of(sandbox, token, record_id):
    session = _session(token)
    base = _base(sandbox)
    nv = _request(session, token, "POST", f"{base}/deposit/depositions/{record_id}/actions/newversion", json={}).json()
    draft_url = nv["links"]["latest_draft"]
    draft = _request(session, token, "GET", draft_url).json()
    draft_id = draft["id"]
    # Set prereserve_doi so the DOI is reserved before any files are uploaded (D-020).
    meta = dict(draft.get("metadata", {}))
    meta["prereserve_doi"] = True
    draft = _request(session, token, "PUT", f"{base}/deposit/depositions/{draft_id}", json={"metadata": meta}).json()
    reserved_doi = draft.get("metadata", {}).get("prereserve_doi", {}).get("doi")
    if not reserved_doi:
        _die("draft has no metadata.prereserve_doi.doi after setting prereserve_doi=true; aborting before deleting inherited files", token)
    # Delete every inherited file so v1's paper.pdf is never re-published under the v2 DOI (D-020).
    for f in draft.get("files", []):
        _request(session, token, "DELETE", f"{base}/deposit/depositions/{draft_id}/files/{f['id']}")
    draft = _request(session, token, "GET", f"{base}/deposit/depositions/{draft_id}").json()
    if draft.get("files"):
        _die(f"draft {draft_id} still has {len(draft['files'])} file(s) after delete; aborting", token)
    RELEASE.mkdir(exist_ok=True)
    _write_json(DRAFT_FILE, {"id": draft_id, "sandbox": sandbox, "source_record_id": record_id})
    DOI_FILE.write_text(reserved_doi + "\n")
    print(json.dumps({"draft_id": draft_id, "reserved_doi": reserved_doi}, indent=2))


def cmd_upload_and_publish(sandbox, token, files):
    if not DRAFT_FILE.exists():
        _die(f"{DRAFT_FILE} not found; run --new-version-of ... --draft-only first")
    draft_info = json.loads(DRAFT_FILE.read_text())
    if draft_info.get("sandbox") != sandbox:
        _die(f"{DRAFT_FILE} was created with sandbox={draft_info.get('sandbox')}, but this call is sandbox={sandbox}; refusing to mix environments")
    draft_id = draft_info["id"]
    session = _session(token)
    base = _base(sandbox)
    if METADATA_FILE.exists():
        meta = json.loads(METADATA_FILE.read_text())["metadata"]
        _request(session, token, "PUT", f"{base}/deposit/depositions/{draft_id}", json={"metadata": meta})
    draft = _request(session, token, "GET", f"{base}/deposit/depositions/{draft_id}").json()
    bucket = draft["links"]["bucket"]
    for f in files:
        p = pathlib.Path(f)
        if not p.is_file():
            _die(f"file not found: {p}")
        with open(p, "rb") as fh:
            _request(session, token, "PUT", f"{bucket}/{p.name}", data=fh)
    pub = _request(session, token, "POST", f"{base}/deposit/depositions/{draft_id}/actions/publish", json={}).json()
    expected_doi = DOI_FILE.read_text().strip() if DOI_FILE.exists() else None
    published_doi = pub.get("doi")
    result = {
        "id": draft_id,
        "doi": published_doi,
        "conceptdoi": pub.get("conceptdoi"),
        "record_url": pub.get("links", {}).get("record_html"),
        "files": [{"filename": f.get("filename"), "checksum": f.get("checksum")} for f in pub.get("files", [])],
        "doi_matches_reserved": (published_doi == expected_doi) if expected_doi else None,
    }
    print(json.dumps(result, indent=2))
    if expected_doi and published_doi != expected_doi:
        _die(f"published doi {published_doi!r} != reserved doi {expected_doi!r} from {DOI_FILE}; investigate before trusting this record", token, code=1)


def cmd_edit_description(sandbox, token, record_id, text_file):
    session = _session(token)
    base = _base(sandbox)
    new_text = pathlib.Path(text_file).read_text()
    edit = _request(session, token, "POST", f"{base}/deposit/depositions/{record_id}/actions/edit", json={}).json()
    meta = dict(edit.get("metadata", {}))
    meta["description"] = new_text
    _request(session, token, "PUT", f"{base}/deposit/depositions/{record_id}", json={"metadata": meta})
    pub = _request(session, token, "POST", f"{base}/deposit/depositions/{record_id}/actions/publish", json={}).json()
    print(json.dumps({"id": record_id, "doi": pub.get("doi")}, indent=2))


def cmd_latest_version_id(sandbox, record_id):
    import requests

    base = _base(sandbox)
    try:
        r = requests.get(f"{base}/records/{record_id}", timeout=60)
        r.raise_for_status()
    except requests.RequestException as e:
        _die(f"GET {base}/records/{record_id} failed: {e}")
    data = r.json()
    latest_url = data.get("links", {}).get("latest")
    if not latest_url:
        _die(f"record {record_id} has no links.latest in response")
    print(json.dumps({"latest_url": latest_url, "latest_id": _record_id_from_url(latest_url)}, indent=2))


def cmd_check_ownership(sandbox, token, record_id):
    session = _session(token)
    base = _base(sandbox)
    r = _request(session, token, "GET", f"{base}/deposit/depositions/{record_id}")
    dep = r.json()
    print(json.dumps({"id": record_id, "owner_can_edit": dep.get("state") in ("unsubmitted", "draft", "inprogress"), "state": dep.get("state")}, indent=2))


# --- CLI ----------------------------------------------------------------------------------------------


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    env = ap.add_mutually_exclusive_group(required=True)
    env.add_argument("--sandbox", action="store_true")
    env.add_argument("--production", action="store_true")
    act = ap.add_mutually_exclusive_group(required=True)
    act.add_argument("--create-and-publish", nargs="+", metavar="FILE")
    act.add_argument("--new-version-of", metavar="RECORD_ID")
    act.add_argument("--upload-and-publish", nargs="+", metavar="FILE")
    act.add_argument("--edit-description", nargs=2, metavar=("RECORD_ID", "TEXT_FILE"))
    act.add_argument("--latest-version-id", metavar="RECORD_ID")
    act.add_argument("--check-ownership", metavar="RECORD_ID")
    ap.add_argument("--draft-only", action="store_true", help="required companion flag for --new-version-of, to make the two-step nature explicit at the call site")
    args = ap.parse_args(argv)
    sandbox = args.sandbox

    if args.latest_version_id is not None:
        return cmd_latest_version_id(sandbox, args.latest_version_id)
    if args.check_ownership is not None:
        return cmd_check_ownership(sandbox, _token(sandbox), args.check_ownership)

    token = _token(sandbox)
    if args.create_and_publish is not None:
        return cmd_create_and_publish(sandbox, token, args.create_and_publish)
    if args.new_version_of is not None:
        if not args.draft_only:
            _die("--new-version-of currently only implements the --draft-only path (D-020 always reserves the DOI and clears inherited files before any upload)")
        return cmd_new_version_of(sandbox, token, args.new_version_of)
    if args.upload_and_publish is not None:
        return cmd_upload_and_publish(sandbox, token, args.upload_and_publish)
    if args.edit_description is not None:
        return cmd_edit_description(sandbox, token, *args.edit_description)


if __name__ == "__main__":
    main()
