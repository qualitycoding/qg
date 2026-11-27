"""Verify a published Zenodo record against the local release files (S-114 action 8, R-180, R-202).

Usage:
  python tools/verify_zenodo_record.py --record <id> --files <path>=<zenodo file name> [--files ...]
      [--metadata release/zenodo_metadata.json] [--title release/deposit_title.txt]
      [--description release/deposit_description.html] [--concept-doi 10.5281/zenodo.20395772]
      [--only files] [--log logs/S-114-zenodo-verify.txt] [--api-json record.json]

Checks: the record's file set equals the --files set exactly, and each md5 equals the local file's; with --only files,
only that check (and --concept-doi if given). Otherwise also: title, HTML-stripped description, licence cc-by-4.0,
version v2, resource type publication/preprint, related identifiers from --metadata. Exit 0 only if every check
passes; every check is logged. --api-json reads the record from a file instead of zenodo.org (offline self-test).
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import urllib.request
from pathlib import Path


def _strip(h: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def _md5(path: str) -> str:
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", required=True)
    ap.add_argument("--files", action="append", default=[], metavar="PATH=NAME")
    ap.add_argument("--metadata")
    ap.add_argument("--title")
    ap.add_argument("--description")
    ap.add_argument("--concept-doi")
    ap.add_argument("--only", choices=["files"])
    ap.add_argument("--log", default="logs/S-114-zenodo-verify.txt")
    ap.add_argument("--api-json")
    args = ap.parse_args(argv)

    if args.api_json:
        rec = json.loads(Path(args.api_json).read_text())
    else:
        with urllib.request.urlopen(f"https://zenodo.org/api/records/{args.record}", timeout=60) as f:
            rec = json.load(f)
    out: list[str] = []
    ok = True

    def check(name: str, good: bool, detail: str = "") -> None:
        nonlocal ok
        ok = ok and good
        out.append(f"{'PASS' if good else 'FAIL'} {name} {detail}".rstrip())

    want = {}
    for item in args.files:
        path, _, name = item.partition("=")
        want[name] = path
    got = {x["key"]: x["checksum"] for x in rec.get("files", [])}
    check("file set", set(got) == set(want), f"record={sorted(got)} expected={sorted(want)}")
    for name, path in want.items():
        if name in got:
            check(f"md5 {name}", got[name] == f"md5:{_md5(path)}", f"record={got[name]} local=md5:{_md5(path)}")
    if args.concept_doi:
        check("concept DOI", rec.get("conceptdoi") == args.concept_doi, f"record={rec.get('conceptdoi')}")
    if args.only != "files":
        md = rec.get("metadata", {})
        if args.title:
            check("title", md.get("title", "").strip() == Path(args.title).read_text().strip())
        if args.description:
            check("description", _strip(md.get("description", "")) == _strip(Path(args.description).read_text()))
        check("license", (md.get("license") or {}).get("id") == "cc-by-4.0", f"record={md.get('license')}")
        check("version", md.get("version") == "v2", f"record={md.get('version')}")
        rt = md.get("resource_type") or {}
        check("resource type", rt.get("type") == "publication" and rt.get("subtype") == "preprint", f"record={rt}")
        if args.metadata:
            exp = json.loads(Path(args.metadata).read_text())["metadata"].get("related_identifiers", [])
            have = {(r.get("relation"), r.get("identifier")) for r in md.get("related_identifiers", [])}
            for r in exp:
                check(f"related {r['relation']}", (r["relation"], r["identifier"]) in have)
    text = "\n".join(out) + f"\nRESULT {'OK' if ok else 'MISMATCH'}\n"
    Path(args.log).parent.mkdir(parents=True, exist_ok=True)
    Path(args.log).write_text(text)
    print(text, end="")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
