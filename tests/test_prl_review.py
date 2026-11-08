"""Regression tests added by the PRL-style review (review/PRL_REVIEW.md). Not part of the frozen suite
(tests/FROZEN_MANIFEST.sha256 is unchanged); they cover defects found during the review."""
import numpy as np
import pytest
from tvtorus.lattice import minimal_torus, torus_lattice, admissible_basis
from tvtorus.projectors import _cylinder_general, _cylinder_minimal, cylinder_projector, vertex_projectors
from tvtorus.qgroup import SU2k
from tvtorus.spectrum import check_projector


@pytest.mark.parametrize("Lx,Ly", [(2, 1), (1, 2), (3, 1)])
def test_tents_reject_repeated_vertex_triangles(Lx, Ly):
    """R-C1: on Lx==1 or Ly==1 a triangle has a repeated vertex; the tent formula used to drop it silently
    and return non-projectors (idem_err ~ 1). It must now refuse."""
    with pytest.raises(ValueError, match="more than once"):
        vertex_projectors(torus_lattice(Lx, Ly), 1)


@pytest.mark.parametrize("k", [2, 3])
def test_minimal_vectorised_matches_general_path(k):
    """R-V1: the vectorised T_min path and the independent general double-loop path agree."""
    T = minimal_torus()
    B = admissible_basis(T, k)
    G = SU2k(k)
    assert np.abs(_cylinder_minimal(k, B, G) - _cylinder_general(T, k, B, G, assume_symmetric=False)).max() < 1e-12


@pytest.mark.parametrize("k,Lx,Ly", [(1, 2, 1), (2, 2, 1)])
def test_staircase_symmetry_is_independent(k, Lx, Ly):
    """R-C2: with assume_symmetric=False every entry is evaluated, so sym_err is a genuine check."""
    T = torus_lattice(Lx, Ly)
    P = np.asarray(cylinder_projector(T, k, assume_symmetric=False))
    c = check_projector(P)
    assert c["sym_err"] < 1e-12 and c["idem_err"] < 1e-12 and c["rank"] == (k + 1) ** 2
    assert np.abs(P - np.asarray(cylinder_projector(T, k))).max() < 1e-12


def test_legacy_6j_table_values_are_wrong():
    """R-E4: two entries of v1's 6j_table_k4.json (spin labels) disagree with the q-Racah 6j at k=4:
    {0 0 0; 1 1 1} = 1/sqrt(d_1) = 1/sqrt(2) (file: 0.5) and {1 1 1; 1 1 1} = 0 exactly (file: 0.5),
    since the Racah sum is [4]!(1 - [5]) and [5] = 1 at k = 4."""
    G = SU2k(4, precision="mp50")
    assert abs(float(G.sixj(0, 0, 0, 2, 2, 2)) - 2 ** -0.5) < 1e-30
    assert abs(float(G.sixj(2, 2, 2, 2, 2, 2))) < 1e-30
