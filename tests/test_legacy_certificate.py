"""Non-frozen re-check of the M-006 interval-arithmetic certificate (issue #20).

Needs python-flint (optional; not in the lock files): the module is skipped when it is absent.
"""
import json

import pytest

pytest.importorskip("flint")
from conftest import ROOT  # noqa: E402
from tvtorus.legacy_cert import certify  # noqa: E402


@pytest.mark.parametrize("k", [3, 4, 5])
def test_certificate_small_k(k):
    r = certify(k, prec=128)
    legacy = json.loads((ROOT / "results" / "legacy.json").read_text())["payload"]["records"]
    rec = next(x for x in legacy if x["k"] == k)
    for obj in ("float64", "real"):
        o = r[obj]
        assert o["idem_sym"]["certified_ge_1"] and o["idem_raw"]["certified_ge_1"]
        assert o["rayleigh_witness"]["certified_negative"]
        assert o["no_zero_modes"]["nonsingular_certified"] and o["no_zero_modes"]["certified_gt_1e-8"]
        # the certified bounds are consistent with the committed float64 production numbers
        assert o["idem_sym"]["abs_lower_bound"] == pytest.approx(rec["idem_err_sym"], rel=1e-9)
        assert o["idem_raw"]["abs_lower_bound"] == pytest.approx(rec["idem_err_raw"], rel=1e-9)
        assert o["rayleigh_witness"]["lambda_min_upper_bound"] >= rec["min_eig"] - 1e-9
        assert o["no_zero_modes"]["min_abs_eigenvalue_lower_bound"] <= min(abs(e) for e in rec["eigenvalues_sym"]) * (1 + 1e-9)
    assert r["real"]["max_abs_diff_float_vs_real_midpoint"] < 1e-12
    assert r["real"]["raw_asymmetry_lower_bound"] > 0.1


def test_committed_certificate_complete():
    d = json.loads((ROOT / "results" / "legacy_certificate.json").read_text())
    assert d["payload"]["all_certified"] == {"idem_ge_1": True, "negative_eigenvalue": True,
                                              "no_eigenvalue_in_pm_1e-8": True}
    assert [r["k"] for r in d["payload"]["records"]] == list(range(3, 13))
