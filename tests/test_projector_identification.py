"""Issue #37: the repository's projectors versus the Turaev-Viro cylinder operator (Math/Proofs/projector-identification.md).

New, non-frozen.  Part 1 reads the committed results of scripts/verify_projector_identification.py; part 2 recomputes small cases with the
independent evaluator tvtorus.tv_state_sum (no import of the D-003 / D-004 builders in the evaluator itself).
"""
import importlib.util
import json
import pathlib

import numpy as np
import pytest

from tvtorus import tv_state_sum as ts
from tvtorus.lattice import admissible_basis, minimal_torus, torus_lattice
from tvtorus.projectors import cylinder_projector
from tvtorus.qgroup import SU2k

ROOT = pathlib.Path(__file__).resolve().parents[1]
RES = json.loads((ROOT / "results" / "projector_identification.json").read_text())["payload"]


def _script():
    spec = importlib.util.spec_from_file_location("vpi", ROOT / "scripts" / "verify_projector_identification.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------------------- committed results
def test_dg_symbol_equals_repository_tetrahedron_amplitude():
    recs = RES["algebra"]["records"]
    assert [r["k"] for r in recs] == list(range(1, 7))
    for r in recs:
        assert r["v_sq_ok"]
        assert r["max_G_minus_tau"] < 1e-12  # G = F/(v_m v_n) (DG branch) == i^{-sum 2j} {6j}
        assert r["max_sym_dg"] < 1e-12  # fully tetrahedrally symmetric
        assert r["max_39b_dg"] < 1e-12
        assert r["max_39e_dg"] < 1e-12
    # the principal branch used by the repository for the *boundary* weights is NOT the DG branch: negative control
    assert all(r["n_sym_fail_principal"] > 0 and r["n_39b_fail_principal"] > 0 for r in recs if r["k"] >= 2)


def test_staircase_is_tv_cylinder_up_to_diagonal_sign_gauge():
    for r in RES["staircase"]:
        assert r["max_imag_A_DG"] < 1e-12
        assert r["max_modulus_diff"] < 1e-12
        assert r["support_mismatch"] == 0
        assert r["gauge_balanced"] and r["phi_symmetric"] and r["phi_diag_all_plus"]
        assert r["phi_values"] == [-1, 1]
        assert r["max_A_minus_GPG"] < 1e-12
        assert r["max_A_unsigned_minus_A_DG"] < 1e-12  # the sign (-1)^n of the interior weights is constant on each (x, y): invisible on the cylinder
        assert r["idem_A_DG"] < 1e-10 and r["idem_P_T"] < 1e-10
        assert abs(r["trace_A_DG"] - r["expected_rank"]) < 1e-8
    assert {(r["case"], r["k"]) for r in RES["staircase"]} >= {("T_min", k) for k in range(2, 7)} | {("T_2x2", 1), ("T_2x2", 2), ("T_3x2", 1)}
    for r in RES["staircase_rows"]:
        assert r["max_modulus_diff"] < 1e-12 and not r["support_mismatch"] and r["sign_ratios_rank_one_on_rows"]


def test_tents_are_ball_amplitudes_and_stack_to_the_cylinder():
    for r in RES["tents"]:
        for v in r["vertices"]:
            assert v["max_abs_diff_Pv_vs_eps_DG_ball"] < 1e-12
            assert v["max_order_dependence"] < 1e-12
        assert r["max_Zproduct_minus_A_DG_staircase"] < 1e-12  # exact, no gauge
        assert r["max_idem_Z_v"] < 1e-12 and r["max_commutator_Z_v"] < 1e-12
        assert abs(r["trace_Z_product"] - r["expected_rank"]) < 1e-8
        assert abs(r["trace_Pi_repository_tents"] - r["expected_rank"]) < 1e-8
        assert r["Pi_vs_A_DG_sign_graph_balanced"] and r["Pi_vs_A_DG_support_mismatch"] == 0


def test_one_global_gauge_relates_repository_tents_to_the_cylinder():
    for r in RES["tents"]:
        assert r["max_Pv_minus_E_Zv_E"] < 1e-12
        assert r["max_Pi_minus_E_Zproduct_E"] < 1e-12
        assert r["max_Pi_minus_E_A_E"] < 1e-12


def test_s3_value_discriminates_the_tetrahedron_phase_only():
    assert [r["k"] for r in RES["s3"]] == [1, 2, 3]
    for r in RES["s3"]:
        assert abs(r["value_DG"] - r["target"]) < 1e-12 and abs(r["imag_DG"]) < 1e-12
        assert abs(r["value_plain_6j"] - r["target"]) > 0.1  # negative control
        for name, (re, im) in r["variants"].items():  # the interior sign and the branch of v are NOT tested by S^3
            assert (abs(re - r["target"]) < 1e-12 and abs(im) < 1e-12) == (not name.startswith("plain"))


def test_staircase_and_tent_stack_are_simplicial_exactly_when_both_sides_are_at_least_3():
    for r in RES["simplicial"]:
        want = min(r["Lx"], r["Ly"]) >= 3
        assert r["staircase_simplicial"] == want and r["tent_stack_simplicial"] == want


def test_recompute_s3_k2():
    r = _script().s3_case(2)
    assert abs(r["value_DG"] - r["target"]) < 1e-12 and abs(r["value_plain_6j"] - r["target"]) > 0.1


def test_combinatorial_lemma_data():
    for r in RES["combinatorics"]:
        assert r["faces_multiplicity_ok"] and r["phi_equals_c_plus_0_interior_or_c_minus_1_boundary"]
        assert r["psi_interior_all_even"] and r["sum_psi_vertical_and_diagonal_mod4"] == 0
        assert r["dim_relative_cocycles_z_zero_on_boundary"] == 1 and r["relative_cocycle_psi_sums_mod4"] == [0]
        assert r["vertex_degrees_even"] and r["edge_roles_consistent"]
    assert RES["residues_Tmin"]["n_violations"] == 0


def test_h_equals_g_proof_steps_and_other_genus():
    r = RES["gauge_proof"]
    assert r["n_failures"] == 0 and r["n_named"] == 37 and r["n_glued"] > 0 and any("chi=-2" in key for key in r["glued_counts"])
    assert {s["case"].split("_")[1] for s in RES["other_genus"]} == {"chi2", "chi-2"}
    for s in RES["other_genus"]:
        assert s["max_A_minus_GPG"] < 1e-12 and s["support_mismatch"] == 0 and s["idem_P_T"] < 1e-10


def test_projective_plane_is_a_counterexample_without_orientability():
    r = RES["rp2"]
    assert not r["steps"]["orientable"] and r["steps"]["degrees_even"] and r["steps"]["condition_b"]
    assert -1 in r["steps"]["S0_xx_exhaustive"]
    assert all(c["max_modulus_diff"] > 0.05 for c in r["cases"])


# ---------------------------------------------------------------------------------------- recomputation (fast)
def test_recompute_G_equals_tau_k3():
    G = SU2k(3)
    for a in np.ndindex(*(4,) * 6):
        if G.sixj(*a) != 0:
            assert abs(ts.dg_G(G, *a) - G.tet_phase(*a) * G.sixj(*a)) < 1e-12


def test_recompute_h_equals_g_steps():
    vpi = _script()
    for T in [minimal_torus(), torus_lattice(2, 3)] + vpi.surfaces_b(2):
        r = vpi.gauge_proof_case(T)
        assert r["psi_per_edge"] == [10] and r["S0_xx_on_generators"] == [1]


def test_recompute_staircase_T_min_k3():
    vpi = _script()
    T = minimal_torus()
    rec, A = vpi.staircase_case(T, 3)
    assert rec["gauge_balanced"] and rec["max_modulus_diff"] < 1e-12 and rec["max_A_minus_GPG"] < 1e-12
    P = np.asarray(cylinder_projector(T, 3))
    assert np.allclose(np.abs(A.real), np.abs(P), atol=1e-12)


def test_recompute_tents_T_2x2_k1():
    vpi = _script()
    T = torus_lattice(2, 2)
    rec_s, A = vpi.staircase_case(T, 1)
    rec = vpi.tent_case(T, 1, A)
    assert rec["max_Zproduct_minus_A_DG_staircase"] < 1e-12
    assert all(v["max_abs_diff_Pv_vs_eps_DG_ball"] < 1e-12 for v in rec["vertices"])


def test_negative_control_without_frobenius_schur_phase_the_ball_is_not_a_projector():
    """Negative control (cf. T-038): the ball amplitude with the plain Racah-Wigner symbol (no i^{-sum 2j}) is not idempotent
    (k = 2, T_{2x2}, vertex 0), whereas with G = tau it is."""
    import itertools

    from tvtorus.projectors import _vertex_star

    T = torus_lattice(2, 2)
    k = 2
    G = SU2k(k)
    n = k + 1
    TAU_plain = np.zeros((n,) * 6, dtype=complex)
    for a in np.ndindex(*(n,) * 6):
        TAU_plain[a] = G.sixj(*a)
    TAU_dg = ts.tau_table(G)
    loc, inc = _vertex_star(T, 0)
    free = [("y", e) for e in inc]
    Y = np.array(list(itertools.product(range(n), repeat=len(inc))), dtype=int)
    cx = ts.tent_complex(T, 0)
    basis = admissible_basis(T, k)
    idx = {b: i for i, b in enumerate(basis)}
    D2 = float(G.total_dim_sq())
    errs = {}
    for name, TAU in (("plain", TAU_plain), ("dg", TAU_dg)):
        M = np.zeros((len(basis), len(basis)), dtype=complex)
        for i, x in enumerate(basis):
            fixed = {("x", e): x[e] for e in inc}
            fixed.update({("l", el): x[el] for (_, _, el) in loc})
            vec, _ = ts.row_amplitude(cx, G, TAU, fixed, free, Y)
            vx = ts.boundary_weight(G, [x[e] for e in inc])
            for j_, ylab in enumerate(Y):
                y = list(x)
                for e, sv in zip(inc, ylab):
                    y[e] = int(sv)
                jj = idx.get(tuple(y))
                if jj is not None:
                    M[i, jj] = vec[j_] * vx * ts.boundary_weight(G, [int(sv) for sv in ylab]) / D2
        errs[name] = float(np.abs(M @ M - M).max())
    assert errs["dg"] < 1e-10
    assert errs["plain"] > 1e-2
