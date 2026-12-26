"""Quick checks for Math/Proofs/skein-normalisation.md (Temperley-Lieb diagrams against SU2k.sixj)."""
import importlib.util
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_skein_tl", ROOT / "scripts" / "check_skein_tl.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


@pytest.mark.parametrize("k", [1, 2, 3])
def test_diagrams_match_sixj_and_wrong_branches_fail(k):
    r = mod.check_level(k)
    assert set(r["max_abs_error"]) >= {"tet_equals_tau", "pairing_one", "rotation", "mirror", "recoupling_mod_negligible"}
    assert max(r["max_abs_error"].values()) < mod.TOL
    # negative controls: |theta|^{1/2}, and the branch i^{-s}, must NOT reproduce tau
    assert min(r["negative_controls_max_abs_error"].values()) > 0.1


def test_relabelled_identities():
    for k in (1, 2):
        r = mod.relabelled_identities(k)
        assert r["max_abs_error_star"] < mod.TOL and r["max_abs_error_BE_R"] < mod.TOL
