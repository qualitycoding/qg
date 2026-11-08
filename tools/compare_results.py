"""S-016 action 0: compare recomputed results against committed results/*.json (D-025).

Usage: python tools/compare_results.py <committed_dir> <recomputed_dir>

For each of the six configs recomputed into <recomputed_dir> by S-016 step 1 (counts, legacy,
minimal_k2_12, lattice_staircase, lattice_tents, explore_x001), compares every numeric field of
payload.records (and any other payload sub-objects, e.g. legacy's payload.fits/table_III_k4/
json_table_check/published) between the two directories, ignoring the top-level `provenance` key
entirely (different machine/timestamp/env each run, by design). Floats are compared with the D-007
eigenvalue-equality tolerance (1e-9), which is the tightest of D-007's listed tolerances that
actually applies to these payload fields (eigenvalues, and the idem/sym/comm error norms that live
on the same scale) and is looser than the 1e-10 1-vs-2-thread bound only where that bound itself
allows slack for BLAS thread-count differences across machines -- so 1e-9 is used uniformly rather
than picking a different bound per field name, which the payload schemas (D-009) do not tag by
tolerance class. Ints, strings, bools, and null must match exactly; lists are compared
element-by-element (order matters -- payload.records is written in config order, D-009); dict keys
must match on both sides.

results/lattice_tents_optional.json is a case apart (S-009-D1: some cases could not be computed
under the sandbox memory budget): it is not recomputed in S-016 step 1, so there is nothing in
<recomputed_dir> to diff it against. Instead this script only checks that <committed_dir>/
lattice_tents_optional.json exists and that every record's `computed` field is a bool (True or
False, matching the D-009 lattice payload schema), regardless of which value it holds.

Exits 1 and prints every difference found (does not stop at the first one, so a single run reports
the full picture) if any file is missing, any structural mismatch is found, or any numeric field
differs by more than the tolerance. Exits 0 and prints "OK" otherwise.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

TOL = 1e-9
SIX = ["counts", "legacy", "minimal_k2_12", "lattice_staircase", "lattice_tents", "explore_x001"]
OPTIONAL = "lattice_tents_optional"


def _load(path: Path) -> dict:
    return json.loads(path.read_text())


def _diff(a, b, path: str, out: list[str]) -> None:
    if isinstance(a, bool) or isinstance(b, bool):
        if a is not b:
            out.append(f"{path}: bool mismatch {a!r} != {b!r}")
        return
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if abs(float(a) - float(b)) > TOL:
            out.append(f"{path}: {a!r} != {b!r} (|diff|={abs(float(a) - float(b)):.3e} > {TOL:.0e})")
        return
    if isinstance(a, dict) and isinstance(b, dict):
        keys_a, keys_b = set(a), set(b)
        if keys_a != keys_b:
            out.append(f"{path}: key sets differ; only in a: {sorted(keys_a - keys_b)}; "
                       f"only in b: {sorted(keys_b - keys_a)}")
        for k in sorted(keys_a & keys_b):
            _diff(a[k], b[k], f"{path}.{k}", out)
        return
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append(f"{path}: length differs {len(a)} != {len(b)}")
            return
        for i, (x, y) in enumerate(zip(a, b)):
            _diff(x, y, f"{path}[{i}]", out)
        return
    if a != b:
        out.append(f"{path}: {a!r} != {b!r}")


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: python tools/compare_results.py <committed_dir> <recomputed_dir>", file=sys.stderr)
        return 2
    committed_dir, recomputed_dir = Path(sys.argv[1]), Path(sys.argv[2])
    problems: list[str] = []

    for name in SIX:
        pa, pb = committed_dir / f"{name}.json", recomputed_dir / f"{name}.json"
        if not pa.exists():
            problems.append(f"{name}: missing in committed dir ({pa})")
            continue
        if not pb.exists():
            problems.append(f"{name}: missing in recomputed dir ({pb})")
            continue
        a, b = _load(pa), _load(pb)
        a_payload = {k: v for k, v in a.items() if k != "provenance"}
        b_payload = {k: v for k, v in b.items() if k != "provenance"}
        _diff(a_payload, b_payload, name, problems)

    opt_path = committed_dir / f"{OPTIONAL}.json"
    if not opt_path.exists():
        problems.append(f"{OPTIONAL}: missing in committed dir ({opt_path})")
    else:
        opt = _load(opt_path)
        records = opt.get("payload", {}).get("records", [])
        if not records:
            problems.append(f"{OPTIONAL}: payload.records is empty")
        for i, rec in enumerate(records):
            if "computed" not in rec:
                problems.append(f"{OPTIONAL}.payload.records[{i}]: missing 'computed' field")
            elif not isinstance(rec["computed"], bool):
                problems.append(f"{OPTIONAL}.payload.records[{i}].computed: not a bool "
                                 f"({rec['computed']!r})")

    if problems:
        print(f"compare_results: {len(problems)} problem(s) found:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"compare_results: OK ({len(SIX)} files numerically identical within {TOL:.0e}; "
          f"{OPTIONAL} present with boolean 'computed' flags)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
