"""Quick checks for Section 8 of Math/Proofs/skein-normalisation.md (torus count through the tube algebra)."""
import importlib.util
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rank = _load("check_torus_rank")
tv92 = _load("check_tv92_data")


@pytest.mark.parametrize("k", [1, 2, 3])
def test_minimal_torus_cylinder_is_the_casimir_projector(k):
    cx, found = rank.match_staircase()
    assert found
    r = rank.level(k, cx, found[0])
    for key in ("associativity", "dual_basis", "casimir_equals_six_symbol_sum", "A_equals_diag_casimir_diag",
                "A_idempotent", "trace_A_minus_expected"):
        assert r[key] < rank.TOL, key
    assert r["rank_A"] == r["rank_casimir"] == (k + 1) ** 2
    c = rank.controls(k, cx, found[0])
    assert c["plain_6j_dual_basis_defect"] > 1e-3 and c["naive_dual_casimir_rank"] != (k + 1) ** 2


@pytest.mark.parametrize("k", [1, 2])
def test_diagram_pairing_and_action(k):
    r = rank.diagram_checks(k)
    assert r["pairing_lemma_E2"] < rank.TOL and r["action_multiplicative"] < rank.TOL
    assert r["negative_control_wrong_crossing"] > 1e-3


def test_turaev_viro_1992_initial_data():
    for k in (1, 2, 3):
        r = tv92.level(k)
        assert max(r["symbol_error"], r["weight_error"], r["total_dim_error"]) < 1e-9
        assert r["control_without_phase"] > 0.1
