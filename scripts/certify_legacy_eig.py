"""Issue #41 (M-006 residual 1): rigorous eigenvalue enclosures of the float64 legacy H_leg for k = 3..12 (E5, E_{k+1},
min|E|, no eigenvalue in [-1e-8,1e-8]) and the Table III quantities at k = 4.  Writes
results/legacy_eig_certificate.json.  See Math/Proofs/M-006-certificate.md ("Eigenvalue enclosures").

Usage: PYTHONPATH=src python scripts/certify_legacy_eig.py [--k 3 4 ...] [--prec 192] [--out PATH]
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from tvtorus.legacy_eig import certified_spectrum_record, certified_table_iii  # noqa: E402
from tvtorus.provenance import write_result  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, nargs="+", default=list(range(3, 13)))
    ap.add_argument("--prec", type=int, default=192)
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parents[1] / "results" / "legacy_eig_certificate.json"))
    a = ap.parse_args()
    recs = []
    for k in a.k:
        r = certified_spectrum_record(k, a.prec)
        recs.append(r)
        print(f"k={k} N={r['N']} width<={r['max_interval_width']:.2e} min|E| in [{r['min_abs_E_lower']:.12g},{r['min_abs_E_upper']:.12g}] "
              f"E5 in {r['E5']} E_k+1 in {r['E_kplus1']}", flush=True)
    t3 = certified_table_iii(4, a.prec) if 4 in a.k else None
    if t3:
        print("Table III k=4: max width", t3["max_enclosure_width"], "signs certified", t3["signs_certified"], "/", t3["N"], flush=True)
    claims = {"float_eigenvalues_inside_enclosures": all(r["contains_float_eigenvalues"] for r in recs),
              "no_eigenvalue_in_pm_1e-8": all(r["no_eigenvalue_in_pm_1e-8"] for r in recs),
              "negative_min_eig": all(r["min_eig"][1] < 0 for r in recs),
              "table_iii_float_inside_enclosures": None if t3 is None else t3["all_float_inside_enclosure"]}
    print(claims)
    write_result(a.out, {"records": recs, "table_iii_k4": t3, "claims": claims},
                 params={"task": "legacy_eig_certificate", "k": a.k, "prec_bits": a.prec})


if __name__ == "__main__":
    main()
