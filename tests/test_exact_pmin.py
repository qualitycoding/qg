"""Issue #16: exact-arithmetic certificate that P_{T_min} is a symmetric idempotent of rank (k+1)^2 (M-007 premise).

New (non-frozen) tests. They re-run the exact certificate (tvtorus.exact_pmin) for small k, check that it is
sensitive (a perturbed matrix fails), that it agrees with the float64 projector, and that the committed
results/pmin_exact_certificate.json is internally consistent.
"""
import json
import math
import pathlib

import pytest

pytest.importorskip("flint")  # python-flint is not in the lock files; skip where absent (e.g. CI)

from tvtorus.exact_pmin import (KField, _triad_plan, certify, check_R, compare_with_float, compute_R,
                                real_cyclotomic_minpoly)
from tvtorus.provenance import read_result

ROOT = pathlib.Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("n,deg", [(8, 2), (10, 2), (12, 2), (14, 3), (16, 4)])
def test_real_cyclotomic_minpoly(n, deg):
    psi = real_cyclotomic_minpoly(n)
    assert psi.degree() == deg and int(psi.coeffs()[-1]) == 1


def test_square_roots_of_deltas_cancel_symbolically():
    plan = _triad_plan()
    # every triad type occurs an even number of times (asserted inside) and none mixes x and y
    assert sum(e for kind in plan.values() for _, e in kind) * 2 == 24


@pytest.mark.parametrize("k", [2, 3, 4, 5])
def test_exact_certificate_small_k(k):
    res = certify(k)
    assert res["symmetric"] and res["idempotent"] and res["trace_equals_(k+1)^2"]
    assert res["rank"] == (k + 1) ** 2
    assert res["N"] == math.comb(k + 3, 3)


@pytest.mark.parametrize("k", [2, 3, 4])
def test_exact_R_matches_float_projector(k):
    assert compare_with_float(certify(k), k) < 1e-12


def test_certificate_detects_perturbation():
    k = 3
    K, basis, R, W = compute_R(k)
    assert check_R(k, K, basis, R, W)["idempotent"]
    i, j = sorted(R)[0]
    bad = dict(R)
    bad[(i, j)] = R[(i, j)] + 1
    out = check_R(k, K, basis, bad, W)
    assert not out["idempotent"]
    # a symmetric perturbation is also detected
    bad2 = dict(R)
    bad2[(0, 1)] = bad2.get((0, 1), K.zero) + 1
    bad2[(1, 0)] = bad2.get((1, 0), K.zero) + 1
    out2 = check_R(k, K, basis, bad2, W)
    assert out2["symmetric"] and not out2["idempotent"]


def test_committed_certificate_file_consistent():
    path = ROOT / "results" / "pmin_exact_certificate.json"
    assert path.exists()
    data = read_result(str(path))
    recs = data["payload"]["records"]
    ks = [r["k"] for r in recs]
    assert ks == list(range(ks[0], ks[-1] + 1)) and ks[0] == 2 and ks[-1] >= 12
    for r in recs:
        k = r["k"]
        assert r["certified"] and r["symmetric"] and r["idempotent"] and r["trace_equals_(k+1)^2"]
        assert r["rank"] == (k + 1) ** 2 and r["N"] == math.comb(k + 3, 3)
        assert r["negative_control_idempotent"] is False
        assert r["field_degree"] == sum(1 for a in range(1, 2 * (k + 2)) if math.gcd(a, 2 * (k + 2)) == 1) // 2
        if "max_abs_diff_vs_float64_projector" in r:
            assert r["max_abs_diff_vs_float64_projector"] < 1e-9


@pytest.mark.slow
@pytest.mark.parametrize("k", [6, 7, 8])
def test_exact_certificate_medium_k(k):
    res = certify(k)
    assert res["symmetric"] and res["idempotent"] and res["trace_equals_(k+1)^2"]
