#!/usr/bin/env python3
"""Exact check of (TV-BE) (Math/Proofs/M-005-commuting-tents.md section 2) for k_lo <= k <= k_hi on one representative per
symmetry orbit (S3 on a,b,c x Z2 on d,e; see src/tvtorus/exact_be.py for the justification).  The number of tuples covered
by the representatives is recorded and, for k <= 12, equals the full count in results/m005_local_identities_exact.json.

Usage: verify_be_orbits.py K_LO K_HI OUT.json
"""
import sys
import time

import flint

from tvtorus.exact_be import check_BE_orbits
from tvtorus.provenance import write_result

if __name__ == "__main__":
    lo, hi, outp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rows = []
    for k in range(lo, hi + 1):
        t0 = time.time()
        r = check_BE_orbits(k)
        r["seconds"] = round(time.time() - t0, 1)
        rows.append(r)
        print(r, flush=True)
    doc = {"BE_orbits": rows, "python_flint": flint.__version__, "all_ok": all(r["failures"] == 0 for r in rows)}
    print("all_ok", doc["all_ok"])
    write_result(outp, doc, {"k_lo": lo, "k_hi": hi})
    sys.exit(0 if doc["all_ok"] else 1)
