"""Quick checks for Math/Proofs/singular-complexes.md (open point (C2)); the full run is
scripts/verify_singular_complexes.py."""
import numpy as np
import pytest

from tvtorus.delta_moves import (CellDecomposition, Complex, Surface, admissible, barycentric, phi_columns, staircase,
                                 state_sum, tau_array)
from tvtorus.lattice import minimal_torus
from tvtorus.qgroup import SU2k

TRI = list(minimal_torus().triangles)


def test_singular_staircase_is_reached_from_its_second_subdivision():
    X, *_ = staircase(TRI)
    Y, _ = barycentric(X)
    Y2, _ = barycentric(Y)
    assert Y2.is_simplicial() and not Y.is_simplicial()
    for D in (X, Y):
        CellDecomposition(D).reduce()  # every M1-M3 hypothesis is asserted move by move


def test_control_repeated_edge_is_refused():
    S = Complex()
    n = S.add()
    S.join(n, 0, n, {0: 1, 1: 0, 2: 2, 3: 3})
    S.join(n, 2, n, {0: 0, 1: 1, 2: 3, 3: 2})
    S.check_manifold()
    with pytest.raises(AssertionError, match="leaves are not distinct"):
        CellDecomposition(S).reduce()


@pytest.mark.parametrize("plain", [False, True])
def test_interior_subdivision_of_singular_cylinder(plain):
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    S.mark(X)
    Y = X.copy()
    Y.interior_barycentric(check=Complex.check_manifold)
    G = SU2k(1)
    TAU = tau_array(G, plain=plain)
    x = admissible(TRI, 1)[1]

    def value(Z):
        eb, et = S.marked_edge_cells(Z, 0), S.marked_edge_cells(Z, 1)
        return complex(state_sum(Z, G, TAU, {**{eb[e]: x[e] for e in eb}, **{et[e]: x[e] for e in et}}, sparse=True))

    diff = abs(value(X) - value(Y))
    assert diff > 1e-3 if plain else diff < 1e-10


def test_layer_operator_is_an_isometry_only_with_the_vertex_weight():
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    S.barycentric(X)
    X.check_manifold()
    G = SU2k(1)
    TAU = tau_array(G)
    for weight, ok in ((True, True), (False, False)):
        cols = phi_columns(G, TAU, TRI, S.history, vertex_weight=weight)
        keys = sorted({k for _, c in cols for k in c})
        Phi = np.array([[c.get(k, 0) for _, c in cols] for k in keys])
        assert (np.abs(Phi.T @ Phi - np.eye(len(cols))).max() < 1e-10) == ok
