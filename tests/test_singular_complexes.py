"""Quick checks for Math/Proofs/singular-complexes.md (open point (C2)); the full run is
scripts/verify_singular_complexes.py."""
import importlib.util
import itertools
from pathlib import Path

import numpy as np
import pytest

from tvtorus.delta_moves import (CellDecomposition, Complex, Surface, admissible, barycentric, phi_columns, staircase,
                                 state_sum, tau_array)
from tvtorus.lattice import minimal_torus, torus_lattice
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


# ------------------------------------------------------------------------------------------ Surface.barycentric is sd N
FOLDED_SPHERE = [(0, 2, 2, 1, 0, 1), (1, 2, 2, 2, 0, 2)]  # two folded cones: each triangle has two sides on one edge
TETRA = [(0, 1, 2, 0, 3, 1), (0, 1, 3, 0, 4, 2), (0, 2, 3, 1, 5, 2), (1, 2, 3, 3, 5, 4)]
SIDES = ((0, 1), (1, 2), (0, 2))


def sd_reference(triangles):
    """sd N from its definition (flags), as a list of {vertex: opposite edge}."""
    out = []
    for t, tri in enumerate(triangles):
        for s, (i, j) in enumerate(SIDES):
            e = ("e", tri[3 + s])
            for end, c in enumerate((i, j)):
                out.append({("v", tri[c]): ("mid", t, s), e: ("cone", t, c), ("t", t): ("half", tri[3 + s], end)})
    return out


def as_dicts(S):
    return [{v[2]: e[0], v[0]: e[1], v[1]: e[2]} for v, e in S.tri]


def isomorphic(A, B):
    """Isomorphism of connected closed Delta surfaces without loop edges (triangle: {vertex: opposite edge})."""
    if len(A) != len(B):
        return False

    def nbrs(T):
        occ = {}
        for i, tri in enumerate(T):
            for v, e in tri.items():
                occ.setdefault(e, []).append((i, v))
        assert all(len(x) == 2 for x in occ.values())
        return occ

    oa, ob = nbrs(A), nbrs(B)
    for j0, perm in itertools.product(range(len(B)), itertools.permutations(range(3))):
        vmap, emap, tmap, ok = {}, {}, {}, True
        todo = [(0, j0, dict(zip(A[0], [list(B[j0])[p] for p in perm])))]
        while todo and ok:
            i, j, m = todo.pop()
            if i in tmap:
                ok = tmap[i] == j
                continue
            tmap[i] = j
            for v, w in m.items():
                e, f = A[i][v], B[j][w]
                ok = ok and vmap.setdefault(v, w) == w and emap.setdefault(e, f) == f
                if not ok:
                    break
                (i2, v2), = [x for x in oa[e] if x != (i, v)]
                (j2, w2), = [x for x in ob[f] if x != (j, w)]
                m2 = {u: m[u] for u in A[i] if u != v}  # the ends of e go where they went
                m2[v2] = w2
                if set(m2) != set(A[i2]) or set(m2.values()) != set(B[j2]):
                    ok = False
                    break
                todo.append((i2, j2, m2))
        if ok and len(set(vmap.values())) == len(vmap) and len(set(emap.values())) == len(emap) \
                and len(set(tmap.values())) == len(A):
            return True
    return False


@pytest.mark.parametrize("tri", [TRI, list(torus_lattice(1, 2).triangles), list(torus_lattice(3, 3).triangles),
                                 TETRA, FOLDED_SPHERE], ids=["T_min", "T_1x2", "T_3x3", "tetrahedron", "folded"])
def test_surface_barycentric_is_sd_N(tri):
    V = len({v for t in tri for v in t[:3]})
    E = len({e for t in tri for e in t[3:]})
    F = len(tri)
    X, b, t = staircase(tri)
    S = Surface(tri, [b, t])
    S.barycentric(X)
    X.check_manifold()
    S.edge_cells(X, 0), S.edge_cells(X, 1)  # the record and the complex agree
    got = (len({v for vs, _ in S.tri for v in vs}), len({e for _, es in S.tri for e in es}), len(S.tri))
    assert got == (V + E + F, 2 * E + 6 * F, 6 * F)
    assert isomorphic(as_dicts(S), sd_reference(tri))


def test_control_13_then_flip_is_not_sd_N():
    """The sequence of the first draft (review SINGULAR-r1, E1) has V + F vertices."""
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    for i in range(len(TRI)):
        S.move13(X, i)
    for e in sorted({e for t_ in TRI for e in t_[3:]}):
        S.move22(X, e)
    assert len({v for vs, _ in S.tri for v in vs}) == 1 + len(TRI)
    assert not isomorphic(as_dicts(S), sd_reference(TRI))


@pytest.mark.parametrize("dim", [2, 1])
def test_one_star_move_on_an_interior_simplex_with_boundary_vertices(dim):
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    S.mark(X)
    cl, bd = X.cells(), X.boundary_cells()
    Y = X.copy()
    Y.markers["E"] = next((tt, frozenset(s)) for tt in X.glue for s in itertools.combinations(range(4), dim + 1)
                          if cl[(tt, frozenset(s))] not in bd)
    (Y.subdivide_face if dim == 2 else Y.subdivide_edge)("E", Complex.check_manifold)
    G = SU2k(2)
    x = admissible(TRI, 2)[1]
    for plain in (False, True):
        TAU = tau_array(G, plain=plain)

        def value(Z):
            eb, et = S.marked_edge_cells(Z, 0), S.marked_edge_cells(Z, 1)
            return complex(state_sum(Z, G, TAU, {**{eb[e]: x[e] for e in eb}, **{et[e]: x[e] for e in et}},
                                     sparse=True))

        diff = abs(value(X) - value(Y))
        assert diff > 1e-3 if plain else diff < 1e-10


def test_edge_move_with_n_equal_2():
    """Review SINGULAR-r2, G1: the edge sequence with no 2-3 move, with its negative control (inside the function)."""
    path = Path(__file__).resolve().parents[1] / "scripts" / "verify_singular_complexes.py"
    spec = importlib.util.spec_from_file_location("verify_singular_complexes", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.degree2_edge_checks({"levels": [1, 2]})
    assert out["edge_degree"] == 2 and out["tetrahedra"][2] - out["tetrahedra"][1] == 2
