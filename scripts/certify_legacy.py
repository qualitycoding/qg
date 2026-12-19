"""M-006 certificate (issue #20): interval-arithmetic certificates that the legacy operator is not a
projector, for k = 3..12.  Writes results/legacy_certificate.json (with provenance).  See
Math/Proofs/M-006-certificate.md.

Usage: PYTHONPATH=src python scripts/certify_legacy.py [--k 3 4 ...] [--prec 192] [--out PATH]
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from tvtorus.legacy_cert import certify  # noqa: E402
from tvtorus.provenance import write_result  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, nargs="+", default=list(range(3, 13)))
    ap.add_argument("--prec", type=int, default=192)
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parents[1] / "results" / "legacy_certificate.json"))
    a = ap.parse_args()
    recs = []
    for k in a.k:
        r = certify(k, a.prec)
        recs.append(r)
        f, re_ = r["float64"], r["real"]
        print(f"k={k} N={r['N']} idem(sym) >= {f['idem_sym']['abs_lower_bound']:.4f}/{re_['idem_sym']['abs_lower_bound']:.4f} "
              f"lam_min <= {f['rayleigh_witness']['lambda_min_upper_bound']:.4f}/{re_['rayleigh_witness']['lambda_min_upper_bound']:.4f} "
              f"|E|>= {f['no_zero_modes'].get('min_abs_eigenvalue_lower_bound')}/{re_['no_zero_modes'].get('min_abs_eigenvalue_lower_bound')}",
              flush=True)
    claims = {
        "idem_ge_1": all(r[o][m]["certified_ge_1"] for r in recs for o in ("float64", "real") for m in ("idem_sym", "idem_raw")),
        "negative_eigenvalue": all(r[o]["rayleigh_witness"]["certified_negative"] for r in recs for o in ("float64", "real")),
        "no_eigenvalue_in_pm_1e-8": all(r[o]["no_zero_modes"].get("certified_gt_1e-8", False) for r in recs for o in ("float64", "real")),
    }
    print("all claims certified over", a.k, ":", claims)
    write_result(a.out, {"records": recs, "all_certified": claims}, params={"task": "legacy_certificate", "k": a.k, "prec_bits": a.prec})


if __name__ == "__main__":
    main()
