"""Issue #17 / M-005 (non-frozen): exact (python-flint) checks of the local identities and of the tent projectors in
K_k = Q(2cos(pi/(k+2))), plus the committed results of scripts/verify_m005_*_exact.py and m005_lw_gauge_check.py.
Everything that needs flint is skipped when python-flint is not installed."""
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

from tvtorus.lattice import torus_lattice
from tvtorus.projectors import vertex_projectors
from tvtorus.provenance import read_result
from tvtorus.qgroup import SU2k

ROOT = Path(__file__).resolve().parent.parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def flint_mods():
    pytest.importorskip("flint")
    return _load("verify_m005_local_exact")


@pytest.mark.parametrize("k", [1, 2, 3])
def test_local_identities_exact(flint_mods, k):
    assert flint_mods.check_BE(k)["failures"] == 0
    assert flint_mods.check_O(k)["failures"] == 0
    assert flint_mods.check_FUS(k)["failures"] == 0


def test_phase_lemma(flint_mods):
    assert flint_mods.check_PH()["ok"]


def test_local_identities_negative_controls(flint_mods, monkeypatch):
    """The checkers are not vacuous: a wrong weight (d_n^2 in place of w_n^2 = (-1)^n d_n) must be rejected."""
    from tvtorus.exact_k import KField

    monkeypatch.setattr(KField, "w2", lambda self, n: self.mul(self.d[n], self.d[n]))
    assert flint_mods.check_O(3)["failures"] > 0
    assert flint_mods.check_BE(3)["failures"] > 0
    assert flint_mods.check_FUS(3)["failures"] > 0


@pytest.mark.parametrize("k,Lx,Ly", [(1, 2, 2), (2, 2, 2), (1, 3, 2)])
def test_exact_tents(k, Lx, Ly):
    pytest.importorskip("flint")
    from tvtorus.exact_tents import ExactTents

    T = torus_lattice(Lx, Ly)
    ET = ExactTents(T, k)
    for v in range(T.n_vertices):
        r = ET.check_idempotent_exact(v)
        assert r["failures"] == 0
        assert ET.check_fusion_exact(v)["failures"] == 0
    assert ET.check_commute_exact(0, 1)["failures"] == 0
    assert ET.check_loop_commute_exact(0, 1)["failures"] == 0
    if ET.N <= 600:
        P = ET.exact_rank_of_product()
        assert P.trace() == (k + 1) ** 2
        assert (P * P).equals(P)


def test_exact_gauge_matches_float_builder():
    pytest.importorskip("flint")
    from tvtorus.exact_tents import ExactTents

    k = 2
    T = torus_lattice(2, 2)
    ET = ExactTents(T, k)
    G = SU2k(k)

    def ghat(x):
        g = 1.0
        for (_p, _q, _r, e1, e2, e3) in T.triangles:
            g *= math.sqrt(G._tri_delta(x[e1], x[e2], x[e3]))
        for e in x:
            g *= math.sqrt(G.dim(e))
        return g

    gh = np.array([ghat(x) for x in ET.basis])
    P = vertex_projectors(T, k, basis=ET.basis)[0].toarray()
    Pt = (P * gh[None, :]) / gh[:, None]
    D = ET.dense_ptilde(0).to_float(2 * math.cos(math.pi / (k + 2)))
    assert abs(D - Pt).max() < 1e-12


def test_exact_tents_negative_control():
    """With the wrong weight d_t^2 in place of w_t^2 the exact block idempotence check must fail."""
    pytest.importorskip("flint")
    from tvtorus.exact_tents import ExactTents

    ET = ExactTents(torus_lattice(2, 2), 2)
    ET.F.w2 = lambda n: ET.F.mul(ET.F.d[n], ET.F.d[n])
    try:
        rejected = ET.check_idempotent_exact(0)["failures"] > 0
    except AssertionError:  # the exact trace is then not an integer: also a rejection
        rejected = True
    assert rejected


def test_committed_exact_results_pass():
    for name in ("m005_local_identities_exact.json", "m005_tents_exact.json"):
        path = ROOT / "results" / name
        if not path.exists():
            pytest.skip(f"{name} not committed")
        assert read_result(str(path))["payload"]["all_ok"] is True


def test_naive_levin_wen_identification_fails():
    """Gap G1: B_p^LW built from the Dittrich-Geiller F-symbols is the T-038 negative control, not a projector, while the
    D-004 tent is; the moduli coincide entrywise."""
    d = read_result(str(ROOT / "results/m005_lw_gauge_check.json"))["payload"]["records"]
    for r in d:
        assert r["idem_err_P_D004"] < 1e-10
        assert r["idem_err_B_LW_DG"] > 0.1
        assert r["max_abs_diff_modulus"] < 1e-12
        assert r["max_diff_B_LW_vs_negative_control"] < 1e-12
        assert r["sign_ratio_counts"]["+1"] > 0 and r["sign_ratio_counts"]["-1"] > 0


@pytest.mark.parametrize("k", [1, 2])
def test_sign_of_w_squared_does_not_matter_for_theorems_A_B(k):
    """Remark of Math/Proofs/M-005-commuting-tents.md section 4: Theorems A, B hold per label t, and FUS holds with
    d_t in place of w_t^2 (N_{tu}^r != 0 forces t+u = r mod 2), so P'_v = D^{-2} sum_t d_t Lambda_t is again a commuting family
    of projectors; the exact checks cannot distinguish w_t^2 = (-1)^t d_t from d_t.  What is essential is the phase i^{-sum j}."""
    pytest.importorskip("flint")
    from tvtorus.exact_tents import ExactTents

    ET = ExactTents(torus_lattice(2, 2), k)
    ET.F.w2 = lambda n, F=ET.F: F.d[n]
    assert all(ET.check_idempotent_exact(v)["failures"] == 0 for v in range(4))
    assert ET.check_commute_exact(0, 1)["failures"] == 0


def test_committed_k5_tents_and_staircase_rows():
    """Out-of-budget cases of the first draft that fit once chunk sizes were reduced / rows are computed selectively."""
    p = ROOT / "results/m005_tents_blocked_k5.json"
    if p.exists():
        for r in read_result(str(p))["payload"]["records"]:
            assert r["computed"]
            assert max(r["block_idem_err"], r["sparse_idem_err"], r["block_sym_err"], r["sparse_sym_err"], r["comm_err_max"]) < 1e-10
            assert abs(r["rank_trace"] - (r["case"][0] + 1) ** 2) < 1e-8
    p = ROOT / "results/m005_staircase_rows.json"
    if p.exists():
        for r in read_result(str(p))["payload"]["records"]:
            assert r["computed"] and r["support_mismatch"] == 0
            assert r["max_abs_modulus_diff"] < 1e-12 and r["sign_structure_is_diagonal_gauge_on_rows"]
    p = ROOT / "results/m005_staircase_fast_k78.json"
    if p.exists():
        for r in read_result(str(p))["payload"]["records"]:
            if r["computed"]:
                assert max(r["idem_err"], r["sym_err"]) < 1e-10 and r["rank"] == (r["case"][0] + 1) ** 2


def test_staircase_rows_equals_full_rows():
    from tvtorus.lattice import admissible_basis
    from tvtorus.staircase_fast import staircase_projector_fast, staircase_rows

    T = torus_lattice(2, 1)
    B = admissible_basis(T, 3)
    P, _ = staircase_projector_fast(T, 3, basis=B)
    R, _, _ = staircase_rows(T, 3, [0, 7, len(B) - 1], basis=B)
    assert abs(R - P[[0, 7, len(B) - 1]]).max() < 1e-13


def test_t2x1_satisfies_even_degree_but_not_distinct_vertices():
    """M-005 section 0 (review r1, G1): every degree of T_{2x1} is even (6 with multiplicity) but (H1) fails."""
    T = torus_lattice(2, 1)
    assert [sum((tail == v) + (head == v) for _, tail, head in T.edges) for v in range(T.n_vertices)] == [6, 6]
    assert all(len(set(t[:3])) < 3 for t in T.triangles) and T.n_triangles == 4
    with pytest.raises(ValueError):
        vertex_projectors(T, 1)


def _simplicial_like(n_vertices, faces):
    """Delta-complex from triangles (a, b, c) with a < b < c; repeated faces share their edges."""
    from tvtorus.lattice import Triangulation

    ids = {}
    tris = []
    for a, b, c in faces:
        es = [ids.setdefault(pair, len(ids)) for pair in ((a, b), (b, c), (a, c))]
        tris.append((a, b, c, *es))
    edges = tuple((i, *pair) for pair, i in ids.items())
    return Triangulation(name="test", n_vertices=n_vertices, edges=edges, triangles=tuple(tris))


ODD_SURFACES = {
    "tetrahedron": (4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),  # all degrees 3
    "bipyramid": (5, [(0, 1, 3), (0, 1, 4), (1, 2, 3), (1, 2, 4), (0, 2, 3), (0, 2, 4)]),  # degrees 4,4,4,3,3
}


def _single_label_tents(T, k, v, basis):
    """Lambda^v_t (t = 0..k) of M-005 section 1, dense complex matrices, built from the note's formula."""
    import itertools

    from tvtorus.projectors import _vertex_star

    G = SU2k(k)
    loc, inc = _vertex_star(T, v)
    index = {b: i for i, b in enumerate(basis)}
    L = np.zeros((k + 1, len(basis), len(basis)), dtype=complex)
    for i, x in enumerate(basis):
        for new in itertools.product(range(k + 1), repeat=len(inc)):
            y = list(x)
            for e, s in zip(inc, new):
                y[e] = s
            j = index.get(tuple(y))
            if j is None:
                continue
            for t in range(k + 1):
                term = 1 + 0j
                for e1, e2, el in loc:
                    six = (t, y[e1], x[e1], x[el], x[e2], y[e2])
                    val = G.sixj(*six)
                    if val == 0:
                        term = 0
                        break
                    term *= G.tet_phase(*six) * val
                for e in inc:
                    term *= G.edge_weight(x[e]) * G.edge_weight(y[e])
                L[t, i, j] = term
    return L


@pytest.mark.parametrize("name", sorted(ODD_SURFACES))
@pytest.mark.parametrize("k", [1, 2, 3])
def test_odd_degree_vertices_theorems_A_B(name, k):
    """M-005 section 1 (review r2, E1): no even-degree hypothesis is needed. Floating-point checks of Lemma R (real,
    symmetric), Theorem A, idempotence and Theorem B on surfaces with odd-degree vertices (exact checks:
    ``test_exact_tents_odd_degree``)."""
    from tvtorus.lattice import admissible_basis

    T = _simplicial_like(*ODD_SURFACES[name])
    degrees = [sum(v in t[:3] for t in T.triangles) for v in range(T.n_vertices)]
    assert any(d % 2 for d in degrees)
    B = admissible_basis(T, k)
    G = SU2k(k)
    Ls = [_single_label_tents(T, k, v, B) for v in range(T.n_vertices)]
    for L in Ls:
        assert np.abs(L.imag).max() < 1e-12
        assert np.abs(L - L.transpose(0, 2, 1)).max() < 1e-12
        for t in range(k + 1):
            for u in range(k + 1):
                rhs = sum(L[r] for r in range(k + 1) if G.admissible(t, u, r))
                assert np.abs(L[t] @ L[u] - rhs).max() < 1e-10
    P = [p.toarray() for p in vertex_projectors(T, k, basis=B)]
    for p in P:
        assert np.abs(p @ p - p).max() < 1e-10
    for v in range(T.n_vertices):
        for w in range(v + 1, T.n_vertices):
            assert np.abs(P[v] @ P[w] - P[w] @ P[v]).max() < 1e-10
            for t in range(k + 1):
                for u in range(k + 1):
                    assert np.abs(Ls[v][t] @ Ls[w][u] - Ls[w][u] @ Ls[v][t]).max() < 1e-10


@pytest.mark.parametrize("k,err", [(2, 0.25), (3, 0.20)])
def test_pseudo_surface_breaks_idempotence(k, err):
    """M-005 section 1 (review r2, E2): two two-triangle spheres glued at a vertex satisfy 'distinct vertices, every edge
    in two triangles' but the link of the glued vertex is two cycles, and P_v there is not idempotent."""
    T = _simplicial_like(5, [(0, 1, 2), (0, 1, 2), (0, 3, 4), (0, 3, 4)])
    P = [p.toarray() for p in vertex_projectors(T, k)]
    errs = [np.abs(p @ p - p).max() for p in P]
    assert errs[0] == pytest.approx(err, abs=0.01)
    assert max(errs[1:]) < 1e-12


def _split_triangle(T, i):
    """Replace triangle i = (a, b, c; ab, bc, ac) of T by three triangles around a new vertex n (1 -> 3 move)."""
    from tvtorus.lattice import Triangulation

    a, b, c, ab, bc, ac = T.triangles[i]
    n, m = T.n_vertices, T.n_edges
    an, bn, cn = m, m + 1, m + 2
    edges = T.edges + ((an, a, n), (bn, b, n), (cn, c, n))
    new = ((a, b, n, ab, bn, an), (b, c, n, bc, cn, bn), (a, c, n, ac, cn, an))
    return Triangulation(name="split", n_vertices=n + 1, edges=edges, triangles=T.triangles[:i] + new + T.triangles[i + 1:])


@pytest.mark.parametrize("name,k", [("tetrahedron", 1), ("tetrahedron", 2), ("split_torus", 1)])
def test_exact_tents_odd_degree(name, k):
    """M-005 (review r3, N4): exact checks on surfaces with odd-degree vertices: block idempotence, Theorem A, both forms
    of commutation for every pair, and the exact trace and idempotence of the product."""
    pytest.importorskip("flint")
    from tvtorus.exact_tents import ExactTents

    if name == "tetrahedron":
        T, trace = _simplicial_like(*ODD_SURFACES[name]), 1
    else:
        T, trace = _split_triangle(torus_lattice(2, 2), 0), (k + 1) ** 2
    assert any(sum(v in t[:3] for t in T.triangles) % 2 for v in range(T.n_vertices))
    ET = ExactTents(T, k)
    for v in range(T.n_vertices):
        assert ET.check_idempotent_exact(v)["failures"] == 0
        assert ET.check_fusion_exact(v)["failures"] == 0
    for v in range(T.n_vertices):
        for w in range(v + 1, T.n_vertices):
            assert ET.check_commute_exact(v, w)["failures"] == 0
            assert ET.check_loop_commute_exact(v, w)["failures"] == 0
    P = ET.exact_rank_of_product()
    assert P.trace() == trace
    assert (P * P).equals(P)


@pytest.mark.parametrize("name,k,err,trace", [("tetrahedron", 1, 0.156, 0.50), ("bipyramid", 1, 0.070, 0.50)])
def test_staircase_is_not_gauge_equivalent_to_tents_at_odd_degree(name, k, err, trace):
    """M-005 section 0 (review r3, N3): on these odd-degree surfaces the D-003 P_T is not idempotent while the tent
    product is, and their entrywise moduli differ, so no diagonal +-1 gauge relates them."""
    from tvtorus.projectors import cylinder_projector
    from tvtorus.lattice import admissible_basis

    T = _simplicial_like(*ODD_SURFACES[name])
    B = admissible_basis(T, k)
    P = np.asarray(cylinder_projector(T, k, basis=B))  # default: symmetrised
    Pi = np.eye(len(B))
    for p in vertex_projectors(T, k, basis=B):
        Pi = Pi @ p.toarray()
    assert np.abs(P @ P - P).max() == pytest.approx(err, abs=1e-3)
    assert np.trace(P) == pytest.approx(trace, abs=5e-3)
    assert np.abs(Pi @ Pi - Pi).max() < 1e-12 and np.trace(Pi) == pytest.approx(1, abs=1e-12)
    assert np.abs(np.abs(P) - np.abs(Pi)).max() > 0.01
