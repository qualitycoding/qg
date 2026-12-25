"""Non-frozen checks for issue #41 (M-006 residuals): rigorous eigenvalue / Table III enclosures and the libm check."""
import json
import math

import pytest

from conftest import ROOT

flint = pytest.importorskip("flint")
from tvtorus.legacy_eig import certified_spectrum_record, certified_table_iii  # noqa: E402


@pytest.mark.parametrize("k", [3, 4])
def test_eigenvalue_enclosures_small_k(k):
    r = certified_spectrum_record(k, prec=128)
    assert r["contains_float_eigenvalues"] and r["no_eigenvalue_in_pm_1e-8"]
    assert r["max_interval_width"] < 1e-10
    assert r["min_abs_E_upper"] - r["min_abs_E_lower"] < 1e-10
    lo, hi = r["E5"]
    assert lo <= r["E5_float"] <= hi
    lo, hi = r["E_kplus1"]
    assert lo <= r["E_kplus1_float"] <= hi


def test_table_iii_k4():
    t = certified_table_iii(4, prec=128)
    assert t["all_float_inside_enclosure"] and t["signs_agree_with_float"]
    assert t["diag_ordering_certified"]
    l4, l5, l6 = t["lambda_4_5_6"]
    assert l4[1] < l5[0] and l5[1] < l6[0]
    assert t["max_enclosure_width"] < 1e-9 and t["signs_certified"] >= 30
    # the probabilities are those of the committed legacy values (4 d.p. as printed)
    assert sum(r["p_exc"][0] for r in t["rows"]) == pytest.approx(1.0, abs=1e-9)
    assert sum(r["p_vac"][0] for r in t["rows"]) == pytest.approx(1.0, abs=1e-9)


def test_committed_eig_certificate_matches_legacy_json():
    d = json.loads((ROOT / "results" / "legacy_eig_certificate.json").read_text())["payload"]
    legacy = {x["k"]: x for x in json.loads((ROOT / "results" / "legacy.json").read_text())["payload"]["records"]}
    assert [r["k"] for r in d["records"]] == list(range(3, 13))
    assert all(d["claims"].values())
    for r in d["records"]:
        L = legacy[r["k"]]
        for key, lk in (("E5", "E5"), ("E_kplus1", "E_kplus1")):
            lo, hi = r[key]
            assert lo <= L[lk] <= hi
        assert r["min_abs_E_lower"] <= min(abs(e) for e in L["eigenvalues_sym"]) <= r["min_abs_E_upper"]


def test_libm_check_committed_and_recomputed():
    d = json.loads((ROOT / "results" / "legacy_libm_check.json").read_text())["payload"]
    assert d["np_sin_not_correctly_rounded"] == [] and d["math_sin_not_correctly_rounded"] == []
    assert d["np_sin_array_path_not_correctly_rounded"] == []
    cert = {r["k"]: r for r in json.loads((ROOT / "results" / "legacy_certificate.json").read_text())["payload"]["records"]}
    for k in range(3, 13):
        assert d["matrices_identical_with_correctly_rounded_sin"][str(k)]
        assert d["matrices_identical_with_correctly_rounded_sin"][f"{k}_sha256_sym"] == cert[k]["float_sym_sha256"]
    # pow(x, 2) on the quantum dimensions (recorded and recomputed)
    assert d["n_squares_checked"] == 85 and d["pow2_differs_from_x_times_x"] == []
    assert d["sum_of_squares_equals_left_to_right"]
    from tvtorus import legacy as _leg
    squares = [_leg._q_dim(i / 2.0, k) for k in range(3, 13) for i in range(k + 1)]
    assert len(squares) == 85 and all(x ** 2 == x * x for x in squares)
    # recompute on this platform for the arguments of small k
    import mpmath
    import numpy as np
    from tvtorus import legacy
    mpmath.mp.prec = 200
    seen = []
    orig = np.sin
    np.sin = lambda x, *a, **kw: (seen.append(float(x)), orig(x, *a, **kw))[1]
    try:
        legacy.legacy_operator(4, True)
    finally:
        np.sin = orig
    assert seen
    for x in set(seen):
        assert math.sin(x) == float(mpmath.sin(mpmath.mpf(x)))


def test_table_iii_published_rows_certified():
    """Review M-006-r2, gap 1: for all six published Table III rows both endpoints of both enclosures (committed and
    recomputed) round to the printed 4 d.p. value, and the certified relative signs match the printed ones up to one global
    sign.  The row (2,2,0) has printed p_exc = 0.0000 and no certifiable sign."""
    pub = json.loads((ROOT / "tests" / "fixtures" / "legacy_published.json").read_text())["table_III_k4"]
    committed = json.loads((ROOT / "results" / "legacy_eig_certificate.json").read_text())["payload"]["table_iii_k4"]
    assert len(pub) == 6
    for table in (committed, certified_table_iii(4, prec=128)):
        rows = {tuple(r["state"]): r for r in table["rows"]}
        rel, unsigned = set(), []
        for p in pub:
            r = rows[tuple(p["state"])]
            for key in ("p_vac", "p_exc"):
                lo, hi = r[key]
                assert round(lo, 4) == p[key] == round(hi, 4)
            if r["rel_sign_vs_ref"] is None:
                unsigned.append((tuple(p["state"]), p["p_exc"]))
            else:
                rel.add(r["rel_sign_vs_ref"] * {"+": 1, "-": -1}[p["sign"]])
        assert len(rel) == 1
        assert unsigned == [((2.0, 2.0, 0.0), 0.0)]


@pytest.mark.parametrize("seed", range(5))
def test_riesz_bound_for_non_symmetric_perturbation(seed):
    """The argument of M-006-certificate.md section 1 applies to T = X^{-1} H X = D + E, which is not symmetric. Numerical
    sanity check (not part of the proof) of the eigenvalue count in the discs and of 2|S| ||E|| / (delta - 2||E||)."""
    import numpy as np

    rng = np.random.default_rng(seed)
    n = 9
    H = np.diag(np.arange(n, dtype=float))
    X = np.eye(n) + 0.004 * rng.standard_normal((n, n))
    T = np.linalg.solve(X, H @ X)
    D = np.diag(np.diag(T))
    E = T - D
    assert np.abs(E - E.T).max() > 1e-3
    eps = np.linalg.norm(E, 2)
    d = np.diag(T)
    lam, Y = np.linalg.eig(T)
    checked = 0
    for S in ([0], [3], [0, 1, 2, 3, 4]):
        order = np.argsort(d)
        idx = order[S]
        delta = min(abs(d[i] - d[j]) for i in idx for j in range(n) if j not in idx)
        if delta <= 2 * eps:
            continue
        inside = np.array([min(abs(z - d[i]) for i in idx) < delta / 2 for z in lam])
        assert inside.sum() == len(S)
        P = Y @ np.diag(inside.astype(float)) @ np.linalg.inv(Y)
        J = np.diag([1.0 if i in idx else 0.0 for i in range(n)])
        assert np.linalg.norm(P - J, 2) <= 2 * len(S) * eps / (delta - 2 * eps)
        checked += 1
    assert checked
