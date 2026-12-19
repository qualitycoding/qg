"""Exact-arithmetic certificate for issue #16: P_{T_min} is a symmetric idempotent of rank (k+1)^2.

Usage: python scripts/certify_pmin_exact.py [--kmin 2] [--kmax 12] [--out results/pmin_exact_certificate.json]
Method and rigour: Math/Proofs/M-007-exact-certificate.md.  Set OMP_NUM_THREADS=1 etc. as for all runs.
"""
from __future__ import annotations

import argparse
import time

from tvtorus.exact_pmin import check_R, compare_with_float, compute_R, KField
from tvtorus.provenance import write_result


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kmin", type=int, default=2)
    ap.add_argument("--kmax", type=int, default=12)
    ap.add_argument("--out", default="results/pmin_exact_certificate.json")
    ap.add_argument("--float-compare-max-k", type=int, default=12,
                    help="largest k at which the exact R is compared with the float64 projector (costs the float run)")
    a = ap.parse_args(argv)

    records = []
    for k in range(a.kmin, a.kmax + 1):
        t0 = time.time()
        K, basis, R, W = compute_R(k)
        t_build = time.time() - t0
        t1 = time.time()
        res = check_R(k, K, basis, R, W)
        t_check = time.time() - t1
        # negative control: perturb one nonzero entry (and its transpose partner untouched) and require the checks to fail
        i, j = sorted(R)[0]
        Rbad = dict(R)
        Rbad[(i, j)] = R[(i, j)] + 1
        bad = check_R(k, K, basis, Rbad, W)
        rec = {key: v for key, v in res.items() if not key.startswith("_")}
        rec["seconds_build_R"] = round(t_build, 2)
        rec["seconds_exact_checks"] = round(t_check, 2)
        rec["negative_control_perturbed_entry"] = [i, j]
        rec["negative_control_symmetric"] = bad["symmetric"]
        rec["negative_control_idempotent"] = bad["idempotent"]
        rec["certified"] = bool(res["symmetric"] and res["idempotent"] and res["trace_equals_(k+1)^2"]
                                and not bad["idempotent"])
        if k <= a.float_compare_max_k:
            rec["max_abs_diff_vs_float64_projector"] = compare_with_float(res, k)
        records.append(rec)
        print(f"k={k} N={rec['N']} deg={rec['field_degree']} certified={rec['certified']} "
              f"build={t_build:.1f}s check={t_check:.1f}s", flush=True)
    payload = {"records": records}
    write_result(a.out, payload, params={"task": "pmin_exact_certificate", "kmin": a.kmin, "kmax": a.kmax})
    return 0 if all(r["certified"] for r in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())
