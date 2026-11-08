# FROZEN — DO NOT MODIFY without a human/reviewer ruling recorded in TEST_CHALLENGE.md. AMENDED 2026-09-22
# under an explicit human ruling at Gate G-001 (GATE-G-001.md, proceed-with-rescope response: "Test
# challenge - ok, rewrite the test..."): T-036's diagonal-gauge sub-check had a genuine algorithm bug
# (single-seed propagation on a graph that is not always connected). See TEST_CHALLENGE.md for the full
# root-cause analysis and the corrected algorithm applied below. tests/FROZEN_MANIFEST.sha256 was
# regenerated for this one file only, under the same explicit human authorization (normally a
# planning-only action per tools/freeze.sh's own comment).
"""T-030..T-038: TV projectors and Hamiltonians (M-001, M-002, M-004, M-005, M-007; C-011, C-012, C-025; SC-1)."""
import math
import numpy as np
import pytest
from tvtorus.lattice import minimal_torus, torus_lattice, admissible_basis
from tvtorus.projectors import cylinder_projector, vertex_projectors, hamiltonian_min, hamiltonian_local
from tvtorus.spectrum import levels, gap, check_projector, commutator_err
from conftest import TAU_NUM, TAU_DEG

def _assert_tv_projector(P, k):
    c = check_projector(P)
    assert c["sym_err"] < TAU_NUM and c["idem_err"] < TAU_NUM
    assert abs(c["trace"] - (k + 1) ** 2) < 1e-8
    assert c["rank"] == (k + 1) ** 2

@pytest.mark.parametrize("k", [2, 3, 4, 5, 6])
def test_T030_minimal_projector(k):
    """T-030 (M-004, M-005): P_{T_min} symmetric idempotent, trace = rank = (k+1)^2, and P != I (non-trivial)."""
    P = np.asarray(cylinder_projector(minimal_torus(), k))
    assert P.shape == (math.comb(k + 3, 3),) * 2
    _assert_tv_projector(P, k)
    assert np.abs(P - np.eye(P.shape[0])).max() > 0.1

@pytest.mark.slow
@pytest.mark.parametrize("k", [7, 8, 9, 10, 11, 12])
def test_T031_minimal_projector_slow(k):
    """T-031 (M-005, M-007 range k<=12)."""
    _assert_tv_projector(np.asarray(cylinder_projector(minimal_torus(), k)), k)

@pytest.mark.parametrize("k", [2, 3, 4, 5, 6])
def test_T032_minimal_hamiltonian_levels(k):
    """T-032 (M-001, M-007): spec(H_min) = {0 x (k+1)^2, 1 x (C(k+3,3)-(k+1)^2)}; gap exactly 1 (tol 1e-9)."""
    H = np.asarray(hamiltonian_min(k))
    lv = levels(H, tol=TAU_DEG)
    assert len(lv) == 2
    (e0, m0), (e1, m1) = lv
    assert abs(e0) < 1e-9 and abs(e1 - 1) < 1e-9
    assert m0 == (k + 1) ** 2 and m1 == math.comb(k + 3, 3) - (k + 1) ** 2
    assert abs(gap(H) - 1.0) < 1e-9

@pytest.mark.parametrize("k,Lx,Ly", [(1, 2, 1), (2, 2, 1), (1, 2, 2)])
def test_T033_staircase_lattice(k, Lx, Ly):
    """T-033 (M-005, C-011): staircase cylinder projector on refined lattices."""
    _assert_tv_projector(np.asarray(cylinder_projector(torus_lattice(Lx, Ly), k)), k)

@pytest.mark.parametrize("k,Lx,Ly", [(1, 3, 3), (2, 2, 2), (1, 2, 2)])
def test_T035_tents_commuting_idempotents(k, Lx, Ly):
    """T-035 (C-025, M-002 hypotheses): each P_v symmetric idempotent, not I, not 0; pairwise commuting. Includes an ODD vertex count at k=1 (3x3) per R5 warning."""
    Ps = vertex_projectors(torus_lattice(Lx, Ly), k)
    assert len(Ps) == Lx * Ly
    for P in Ps:
        D = P.toarray()
        assert np.abs(D - D.T).max() < TAU_NUM and np.abs(D @ D - D).max() < TAU_NUM
        r = np.trace(D)
        assert 0.5 < r < D.shape[0] - 0.5
    assert commutator_err(Ps) < TAU_NUM

@pytest.mark.parametrize("k,Lx,Ly", [(1, 3, 3), (2, 2, 2), (1, 2, 2)])
def test_T036_tents_product_and_Hloc(k, Lx, Ly):
    """T-036 (M-002, M-005): prod P_v has rank (k+1)^2; H_loc has integer spectrum with ker dim (k+1)^2; on 2x2,k=1 prod P_v = S P_stair S for a diagonal +-1 S."""
    T = torus_lattice(Lx, Ly)
    Ps = [P.toarray() for P in vertex_projectors(T, k)]
    Q = np.eye(Ps[0].shape[0])
    for P in Ps: Q = Q @ P
    _assert_tv_projector(Q, k)
    H = hamiltonian_local(T, k)
    lv = levels(H.toarray() if hasattr(H, "toarray") else H, tol=TAU_DEG)
    assert all(abs(e - round(e)) < 1e-9 for e, _ in lv)
    assert abs(lv[0][0]) < 1e-9 and lv[0][1] == (k + 1) ** 2
    if (k, Lx, Ly) == (1, 2, 2):
        Pst = np.asarray(cylinder_projector(T, k))
        # Find a diagonal +-1 gauge S with diag(S) @ Pst @ diag(S) == Q. The relation "S_i S_j =
        # sign(Q_ij / Pst_ij)" only determines S along edges where BOTH Pst_ij and Q_ij are
        # non-negligible (an edge on only one side carries no gauge information), and the resulting
        # graph on the n basis states need not be connected -- for (1,2,2) it has 4 components of 8
        # states each (root-caused and verified in TEST_CHALLENGE.md, S-008-D1). A single seed only
        # fixes the component it starts in; every other component must be seeded and propagated
        # separately (its OWN internal relative signs are still fully determined this way -- only the
        # sign of one component *relative to another* is a free, physically meaningless choice, and
        # a fresh seed of +1 per component is a valid choice, never a default that papers over an
        # unresolved state).
        n = Q.shape[0]
        S = np.zeros(n)
        for start in range(n):
            if S[start] != 0:
                continue
            S[start] = 1
            changed = True
            while changed:
                changed = False
                for i in range(n):
                    if S[i] == 0:
                        continue
                    for j in range(n):
                        if S[j] == 0 and abs(Pst[i, j]) > 1e-9 and abs(Q[i, j]) > 1e-9:
                            sg = np.sign(Q[i, j] / Pst[i, j])
                            assert sg != 0, f"gauge undefined at ({i},{j}): Q and Pst both nonzero but sign is 0"
                            S[j] = S[i] * sg
                            changed = True
        assert np.all(S != 0), "gauge search left some basis state unvisited by any component seed"
        assert np.abs(np.diag(S) @ Pst @ np.diag(S) - Q).max() < TAU_NUM

@pytest.mark.slow
def test_T037_tents_2x2_k3():
    """T-037 (C-025, SC-4): 2x2 at k=3 (N=5600): commuting idempotent tents; Tr prod = 16."""
    Ps = vertex_projectors(torus_lattice(2, 2), 3)
    assert commutator_err(Ps) < TAU_NUM
    for P in Ps:
        assert abs((P @ P - P)).max() < TAU_NUM
    Q = Ps[0]
    for P in Ps[1:]: Q = Q @ P
    assert abs(Q.diagonal().sum() - 16) < 1e-8

def test_T038_negative_control_no_tv_phase():
    """T-038 (C-012): without TV normalisation the tent operator is NOT idempotent on 3x3,k=1 even though Tr(prod) may equal (k+1)^2 -> guards against trace-only acceptance."""
    Ps = vertex_projectors(torus_lattice(3, 3), 1, tv_normalisation=False)
    D = Ps[0].toarray()
    assert np.abs(D @ D - D).max() > 0.5

def test_T039_spectrum_utils():
    """T-039 (M-001, M-002 edge cases): levels/gap/check_projector on synthetic matrices."""
    H = np.diag([0, 0, 1, 1, 1, 2.0])
    assert levels(H) == [(0.0, 2), (1.0, 3), (2.0, 1)]
    assert gap(H) == 1.0
    assert gap(3 * np.eye(4)) is None
    assert gap(np.diag([1.0, 1.0, 2.0])) == 2.0
    P = np.diag([1.0, 0, 1.0])
    c = check_projector(P)
    assert c["rank"] == 2 and c["idem_err"] == 0 and c["sym_err"] == 0 and abs(c["trace"] - 2) < 1e-15
    A = np.diag([1.0, 0]); B = np.array([[0.5, 0.5], [0.5, 0.5]])
    assert commutator_err([A, B]) > 0.1
