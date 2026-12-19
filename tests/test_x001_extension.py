"""X-001 extension (issue #21), NOT frozen: re-checks committed results against the closed-form spectrum.

Reads only committed results (results/explore_x001.json, results/lattice_tents.json,
results/explore_x001_ext.json); the prediction is scripts/x001_predict.py.
"""
import json
import math
import sys

import pytest
from conftest import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
from x001_predict import flux_count, predicted_gap, predicted_levels  # noqa: E402

from tvtorus.lattice import count_formula  # noqa: E402
from tvtorus.provenance import read_result  # noqa: E402


def _records(name):
    p = ROOT / "results" / name
    assert p.exists(), f"missing {p}"
    out = []
    for r in read_result(str(p))["payload"]["records"]:
        if r.get("computed") is False:
            continue
        case = r["case"]
        k, Lx, Ly = (case["k"], case["Lx"], case["Ly"]) if isinstance(case, dict) else case
        out.append((k, Lx, Ly, r))
    return out


ALL = (_records("explore_x001.json") + _records("lattice_tents.json") + _records("explore_x001_ext.json"))
PARTIAL = _records("explore_x001_k4.json")   # Lanczos, lowest 80 eigenvalues only (multiplicities may be undercounted)


@pytest.mark.parametrize("k,Lx,Ly,r", ALL, ids=[f"k{a}_{b}x{c}" for a, b, c, _ in ALL])
def test_committed_spectrum_matches_closed_form(k, Lx, Ly, r):
    V = Lx * Ly
    pred = predicted_levels(k, V)
    assert sum(pred) == r["N"] == count_formula(2 * V, k, exact=True)
    got = {}
    for val, mult in r["levels"]:
        assert abs(val - round(val)) < 1e-8
        got[round(val)] = mult
    assert got == {m: n for m, n in enumerate(pred) if n}
    assert r.get("valid", True) is True
    expected_gap = 2 if k == 1 else 1
    assert predicted_gap(k, V) == expected_gap
    assert abs(r["gap"] - expected_gap) < 1e-8


def test_extension_cases_are_new_and_k_ge_2_present():
    ext = _records("explore_x001_ext.json")
    old = {(a, b, c) for a, b, c, _ in _records("explore_x001.json")}
    assert ext and not ({(a, b, c) for a, b, c, _ in ext} & old)
    assert any(a >= 2 for a, *_ in ext)


@pytest.mark.parametrize("k", range(1, 41))
@pytest.mark.parametrize("V", [1, 2, 3, 4, 6, 9, 12])
def test_closed_form_structural_properties(k, V):
    pred = predicted_levels(k, V)
    assert pred[0] == (k + 1) ** 2            # ground space
    assert sum(pred) == count_formula(2 * V, k, exact=True) if (k <= 12 and V <= 6) else sum(pred) > 0
    assert all(n >= 0 for n in pred)
    if k == 1:
        assert all(n == 0 for m, n in enumerate(pred) if m % 2 == 1)
        assert predicted_gap(k, V) == (2 if V >= 2 else None)
    else:
        assert pred[1] > 0 and predicted_gap(k, V) == 1


@pytest.mark.parametrize("k", range(1, 41))
def test_single_violation_multiplicity_is_pure_flux_count(k):
    """mult(1) = V * sum_{a != 0} (sum_b N_{ab}^b)^2 : the anyon-counting mechanism, from fusion rules alone."""
    for V in (2, 5):
        assert predicted_levels(k, V)[1] == V * flux_count(k)
    assert (flux_count(k) > 0) == (k >= 2)
    assert flux_count(k) == math.comb(k + 1, 3)   # observed closed form, checked k = 1..40


@pytest.mark.parametrize("k,Lx,Ly,r", PARTIAL, ids=[f"k{a}_{b}x{c}_lanczos" for a, b, c, _ in PARTIAL])
def test_lanczos_case_ground_space_and_gap(k, Lx, Ly, r):
    """Dense diagonalisation was out of budget (N = 42065); eigsh finds the ground space and the gap.  Lanczos can
    miss copies of a degenerate level, so excited multiplicities are only required not to exceed the closed form."""
    pred = predicted_levels(k, Lx * Ly)
    assert r["partial"] is True and r["valid"] is True
    assert r["ker_dim"] == pred[0] == (k + 1) ** 2
    assert abs(r["gap"] - 1) < 1e-8
    for val, mult in r["levels"] + [r["levels_cut_off_last"]]:
        assert mult <= pred[round(val)]
