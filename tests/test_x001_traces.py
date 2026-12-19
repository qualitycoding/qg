"""X-001 (issue #21), NOT frozen: joint-trace spectra of the tent projectors vs the closed form.

Reads committed results (results/x001_traces_*.json, produced by scripts/x001_traces.py) and re-runs the
smallest cases live.  No eigensolver is involved: the full spectrum follows from g(S) = tr prod_{v in S} P_v.
"""
import json
import sys

import pytest
from conftest import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
from x001_predict import predicted_g, predicted_levels  # noqa: E402
from x001_traces import run_case  # noqa: E402

from tvtorus.provenance import read_result  # noqa: E402


def _recs(name):
    p = ROOT / "results" / name
    assert p.exists(), f"missing {p}"
    return [r for r in read_result(str(p))["payload"]["records"] if r.get("computed") is not False]


ALL = [(n, r) for n in ("x001_traces_small.json", "x001_traces_large.json", "x001_traces_symcheck.json")
       for r in _recs(n)]


@pytest.mark.parametrize("name,r", ALL, ids=[f"{n[5:-5]}-k{r['case'][0]}_{r['case'][1]}x{r['case'][2]}" for n, r in ALL])
def test_traces_match_closed_form(name, r):
    k, Lx, Ly = r["case"]
    V = Lx * Ly
    assert r["g_max_abs_dev_from_prediction"] < 1e-6 * max(1, r["N"])
    assert r["block_idem_err"] < 1e-12
    if "mult_rounded" in r:
        assert r["mult_rounded"] == predicted_levels(k, V)
        assert r["mult_round_err"] < 1e-6
        assert r["sum_mult_equals_N"]
        assert r["ground_space"] == (k + 1) ** 2
    else:  # partial run (sizes V-2, V-1, V only)
        assert r["low_mult_rounded"] == predicted_levels(k, V)[:3]
    assert r["gap"] == (2 if k == 1 else 1)
    if "sym_check_max_abs_dev_all_subsets" in r:
        assert r["sym_check_max_abs_dev_all_subsets"] < 1e-6 * max(1, r["N"])


def test_new_cases_cover_the_previously_out_of_budget_ones():
    got = {tuple(r["case"]) for n, r in ALL}
    for case in [(4, 2, 2), (2, 4, 2), (2, 3, 3), (3, 3, 2), (1, 4, 4)]:
        assert case in got


def test_k4_full_multiplicity_resolves_lanczos_shortfall():
    r = next(r for n, r in ALL if r["case"] == [4, 2, 2])
    assert r["mult_rounded"][1] == 40          # Lanczos in results/explore_x001_k4.json found only 32


def test_live_small_case():
    pytest.importorskip("scipy")
    r = run_case(2, 2, 2, None, True)
    assert r["mult_rounded"] == predicted_levels(2, 4) == [9, 4, 150, 196, 169]
    assert r["sym_check_max_abs_dev_all_subsets"] < 1e-9


def test_predicted_g_endpoints():
    for k in (1, 2, 3, 5):
        for V in (4, 6):
            g = predicted_g(k, V)
            assert g[V] == (k + 1) ** 2
            assert g[0] == sum(predicted_levels(k, V))
