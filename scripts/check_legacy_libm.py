"""Issue #41 (M-006 residual 2): is every np.sin evaluation of the legacy operator (k = 3..12) correctly rounded?

Records every argument passed to np.sin (and counts np.sqrt arguments) while ``legacy_operator`` runs, then compares
np.sin / math.sin with mpmath's sin of the *exact* binary argument at 200 bits, rounded to nearest double.
The operator also evaluates ``_q_dim(j, k) ** 2`` (pow, not required by IEEE-754 to be correctly rounded): for all 85
(k, j) the value is compared with x*x (the correctly rounded square), and the builtin ``sum`` of those squares with a
plain left-to-right loop.
Writes results/legacy_libm_check.json.  Usage: PYTHONPATH=src python scripts/check_legacy_libm.py
"""
import math
import pathlib
import platform
import sys

import mpmath
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from tvtorus import legacy  # noqa: E402
from tvtorus.provenance import write_result  # noqa: E402

mpmath.mp.prec = 200


def correctly_rounded_sin(x: float) -> float:
    return float(mpmath.sin(mpmath.mpf(x)))  # mpf(x) is exact; float() rounds to nearest-even


def ulp_error(got: float, ref_mp, ref: float) -> float:
    return float(abs(mpmath.mpf(got) - ref_mp) / mpmath.mpf(math.ulp(ref)))


def main():
    args = {}
    orig = np.sin
    sqrt_orig = np.sqrt
    sqrt_args = set()

    def rec_sin(x, *a, **kw):
        args.setdefault(float(x), set())
        return orig(x, *a, **kw)

    def rec_sqrt(x, *a, **kw):
        sqrt_args.add(float(x))
        return sqrt_orig(x, *a, **kw)

    per_k = {}
    all_args = set()
    for k in range(3, 13):
        args.clear()
        np.sin, np.sqrt = rec_sin, rec_sqrt
        try:
            legacy.legacy_operator(k, True)
            legacy.legacy_operator(k, False)
        finally:
            np.sin, np.sqrt = orig, sqrt_orig
        per_k[k] = sorted(args)
        all_args |= set(args)
    rows, bad_np, bad_math, max_ulp = [], [], [], 0.0
    for x in sorted(all_args):
        ref_mp = mpmath.sin(mpmath.mpf(x))
        ref = float(ref_mp)
        v_np, v_m = float(orig(np.float64(x))), math.sin(x)
        e = ulp_error(v_np, ref_mp, ref)
        max_ulp = max(max_ulp, e)
        if v_np != ref:
            bad_np.append(x)
        if v_m != ref:
            bad_math.append(x)
        rows.append({"arg": x, "np_sin_correctly_rounded": v_np == ref, "math_sin_correctly_rounded": v_m == ref,
                     "np_sin_error_ulp": e})
    # distance of the true sin to a rounding midpoint (how safe 'correct rounding' is): min over args of |frac-0.5|
    margins = []
    for x in sorted(all_args):
        ref_mp = mpmath.sin(mpmath.mpf(x))
        r = float(ref_mp)
        u = mpmath.mpf(math.ulp(r))
        frac = (ref_mp - mpmath.mpf(r)) / u  # in [-0.5, 0.5] for correct rounding
        margins.append(float(abs(abs(frac) - mpmath.mpf(1) / 2)))
    # arrays path of numpy (SIMD) for the same arguments
    arr = np.array(sorted(all_args))
    arr_bad = [float(x) for x, v in zip(arr, np.sin(arr)) if float(v) != float(mpmath.sin(mpmath.mpf(float(x))))]
    # end-to-end: rebuild the matrices with np.sin replaced by the correctly rounded (mpmath) sin and compare bytes
    import hashlib
    cache = {x: correctly_rounded_sin(x) for x in all_args}
    byte_identical = {}
    for k in range(3, 13):
        a = legacy.legacy_operator(k, True)
        ar = legacy.legacy_operator(k, False)
        np.sin = lambda x, *a_, **kw: np.float64(cache[float(x)])
        try:
            b = legacy.legacy_operator(k, True)
            br = legacy.legacy_operator(k, False)
        finally:
            np.sin = orig
        byte_identical[str(k)] = bool(a.tobytes() == b.tobytes() and ar.tobytes() == br.tobytes())
        byte_identical[str(k) + "_sha256_sym"] = hashlib.sha256(np.ascontiguousarray(b).tobytes()).hexdigest()
    # pow: D = sqrt(sum(_q_dim(j, k) ** 2)) in legacy_operator
    pow_bad, n_squares, sum_left_to_right = [], 0, True
    for k in range(3, 13):
        dims = [legacy._q_dim(i / 2.0, k) for i in range(k + 1)]
        for i, d in enumerate(dims):
            n_squares += 1
            if d ** 2 != d * d:
                pow_bad.append([k, i / 2.0])
        acc = 0.0
        for d in dims:
            acc = acc + d * d
        sum_left_to_right &= bool(sum(d ** 2 for d in dims) == acc)
    res = {"n_squares_checked": n_squares, "pow2_differs_from_x_times_x": pow_bad,
           "sum_of_squares_equals_left_to_right": sum_left_to_right,
           "matrices_identical_with_correctly_rounded_sin": byte_identical,
           "n_distinct_sin_arguments": len(all_args), "args_per_k": {str(k): len(v) for k, v in per_k.items()},
           "np_sin_not_correctly_rounded": bad_np, "math_sin_not_correctly_rounded": bad_math,
           "np_sin_array_path_not_correctly_rounded": arr_bad,
           "max_np_sin_error_ulp": max_ulp, "min_distance_of_true_value_to_rounding_midpoint_ulp": min(margins),
           "n_distinct_sqrt_arguments_seen": len(sqrt_args),
           "numpy": np.__version__, "python": sys.version.split()[0], "platform": platform.platform(),
           "libc": " ".join(platform.libc_ver()), "mpmath": mpmath.__version__}
    print({k: v for k, v in res.items() if k != "args_per_k"})
    write_result(str(pathlib.Path(__file__).resolve().parents[1] / "results" / "legacy_libm_check.json"),
                 {**res, "rows": rows}, params={"task": "legacy_libm_check", "k": list(range(3, 13)), "mp_prec_bits": 200})


if __name__ == "__main__":
    main()
