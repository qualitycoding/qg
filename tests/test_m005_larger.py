"""Issue #17 / M-005 (non-frozen): block-local tent builder, vectorised staircase builder and the committed
results of scripts/verify_m005_blocked.py / verify_m005_staircase.py."""
from pathlib import Path

import numpy as np
import pytest

from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.projectors import cylinder_projector, vertex_projectors
from tvtorus.provenance import read_result
from tvtorus.staircase_fast import staircase_projector_fast
from tvtorus.tent_blocks import pair_commutator_err, product_trace, vertex_projectors_blocked

ROOT = Path(__file__).resolve().parent.parent
TOL = 1e-10


@pytest.mark.parametrize("k,Lx,Ly", [(1, 2, 2), (2, 2, 2), (1, 3, 3)])
def test_blocked_equals_reference_builder(k, Lx, Ly):
    T = torus_lattice(Lx, Ly)
    ref = vertex_projectors(T, k)
    new, chk = vertex_projectors_blocked(T, k)
    for a, b, c in zip(ref, new, chk):
        assert abs(a - b).max() < 1e-13
        assert c["idem_err"] < TOL and c["sym_err"] < TOL


@pytest.mark.parametrize("k,Lx,Ly", [(1, 2, 2), (2, 1, 2), (1, 2, 1)])
def test_staircase_fast_equals_reference(k, Lx, Ly):
    T = torus_lattice(Lx, Ly)
    P, _ = staircase_projector_fast(T, k)
    assert abs(P - cylinder_projector(T, k)).max() < 1e-13


def test_recompute_small_cases_match_committed_results():
    recs = {tuple(r["case"]): r for r in read_result(str(ROOT / "results/m005_tents_blocked.json"))["payload"]["records"]}
    for case in [(2, 2, 2), (1, 3, 3), (3, 2, 2)]:
        k, Lx, Ly = case
        Ps, chk = vertex_projectors_blocked(torus_lattice(Lx, Ly), k)
        assert abs(product_trace(Ps) - recs[case]["rank_trace"]) < 1e-9
        assert abs(product_trace(Ps) - (k + 1) ** 2) < 1e-8
        assert pair_commutator_err(Ps[0], Ps[1]) < TOL
    srecs = {tuple(r["case"]): r for r in read_result(str(ROOT / "results/m005_staircase_fast.json"))["payload"]["records"]}
    P, _ = staircase_projector_fast(torus_lattice(2, 1), 3)
    assert abs(np.trace(P) - srecs[(3, 2, 1)]["trace"]) < 1e-9


def test_committed_results_pass_invariants():
    for r in read_result(str(ROOT / "results/m005_tents_blocked.json"))["payload"]["records"]:
        if not r["computed"]:
            assert "not computed" in r["note"]
            continue
        k = r["case"][0]
        assert max(r["block_idem_err"], r["sparse_idem_err"], r["block_sym_err"], r["sparse_sym_err"]) < TOL
        assert r["comm_err_max"] < TOL
        assert abs(r["rank_trace"] - (k + 1) ** 2) < 1e-8
    for r in read_result(str(ROOT / "results/m005_staircase_fast.json"))["payload"]["records"]:
        if not r["computed"]:
            continue
        k = r["case"][0]
        assert r["idem_err"] < TOL and r["sym_err"] < TOL and r["rank"] == (k + 1) ** 2
        assert abs(r["trace"] - (k + 1) ** 2) < 1e-8
        if "gauge_err" in r:
            assert r["gauge_err"] < TOL
