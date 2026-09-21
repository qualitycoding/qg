# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-001..T-009: SU(2)_k data. Enforce M-008, C-004, C-022, C-023; requirement SC-2 (correct 6j)."""
import itertools, math
import numpy as np
import pytest
from tvtorus.qgroup import SU2k

@pytest.mark.parametrize("k", [1, 2, 3, 4, 7, 12])
def test_T001_qint(k):
    """T-001 (C-004, C-005): [n]=sin(n pi/(k+2))/sin(pi/(k+2)); [k+2]=0; [1]=1; [2]=2cos(pi/(k+2)). Tol 1e-13 (few flops, eps~2e-16)."""
    G = SU2k(k)
    assert abs(G.qint(1) - 1.0) < 1e-13
    assert abs(G.qint(2) - 2 * math.cos(math.pi / (k + 2))) < 1e-13
    assert abs(G.qint(k + 2)) < 1e-13
    for n in range(0, 2 * k + 5):
        assert abs(G.qint(n) - math.sin(n * math.pi / (k + 2)) / math.sin(math.pi / (k + 2))) < 1e-13
    assert G.labels == list(range(k + 1))

@pytest.mark.parametrize("k", [3, 5, 8])
def test_T002_tetrahedral_symmetry(k):
    """T-002 (M-008): 6j invariant under the tetrahedral group generators, all label 6-tuples. Tol 1e-12."""
    G = SU2k(k); L = G.labels
    for j in itertools.product(L, repeat=6):
        j1, j2, j3, j4, j5, j6 = j
        v = G.sixj(*j)
        for p in [(j2, j1, j3, j5, j4, j6), (j1, j3, j2, j4, j6, j5), (j4, j5, j3, j1, j2, j6), (j1, j5, j6, j4, j2, j3)]:
            assert abs(v - G.sixj(*p)) < 1e-12

@pytest.mark.parametrize("k", [1, 2, 3, 4, 7, 10, 12])
def test_T003_total_dim(k):
    """T-003 (C-022): D^2 = (k+2)/(2 sin^2(pi/(k+2))); dims positive. Tol 1e-11 relative."""
    G = SU2k(k)
    assert all(G.dim(n) > 0 for n in G.labels)
    ref = (k + 2) / (2 * math.sin(math.pi / (k + 2)) ** 2)
    assert abs(G.total_dim_sq() - ref) < 1e-11 * ref

@pytest.mark.parametrize("k", [3, 5, 8])
def test_T004_closed_form(k):
    """T-004 (C-023): {a b c; 0 c b} = (-1)^{(a+b+c)/2}/sqrt(d_b d_c) (twice-spin labels). Tol 1e-12."""
    G = SU2k(k)
    for a, b, c in itertools.product(G.labels, repeat=3):
        if G.admissible(a, b, c):
            ref = (-1) ** ((a + b + c) // 2) / math.sqrt(G.dim(b) * G.dim(c))
            assert abs(G.sixj(a, b, c, 0, c, b) - ref) < 1e-12
    assert G.sixj(1, 1, 1, 1, 1, 1) == 0  # (1/2,1/2,1/2) inadmissible (half-integer sum)

@pytest.mark.parametrize("k", [3, 4, 6])
def test_T005_orthogonality(k):
    """T-005 (M-008): sum_x d_x d_f {a b x; c d f}{a b x; c d g} = delta_fg for admissible (a,d,f),(b,c,f),(a,d,g),(b,c,g). Tol 1e-12."""
    G = SU2k(k); L = G.labels
    for a, b, c, d in itertools.product(L, repeat=4):
        for f in L:
            for g in L:
                if not all(G.admissible(*t) for t in [(a, d, f), (b, c, f), (a, d, g), (b, c, g)]):
                    continue
                s = sum(G.dim(x) * G.dim(f) * G.sixj(a, b, x, c, d, f) * G.sixj(a, b, x, c, d, g) for x in L)
                assert abs(s - (1.0 if f == g else 0.0)) < 1e-12

@pytest.mark.parametrize("k", [3, 6, 12])
def test_T006_mp_crosscheck(k):
    """T-006 (computational precision cross-check): float64 6j agree with mp50 6j to 1e-12 (float roundoff ~1e-15 x cancellation <1e3)."""
    G = SU2k(k); M = SU2k(k, precision="mp50")
    rng = np.random.default_rng(20260921)
    L = G.labels
    n = 0
    while n < 300:
        j = tuple(int(x) for x in rng.integers(0, k + 1, size=6))
        v = G.sixj(*j)
        if v == 0:
            continue
        assert abs(v - float(M.sixj(*j))) < 1e-12
        n += 1

def test_T010_float_range_guard():
    """T-010 (R-008): float64 validated for k<=40 (spike S-08: max|float-mp50| 4e-15 at k=40); k>40 requires mp50."""
    rng = np.random.default_rng(40)
    G = SU2k(40); M = SU2k(40, precision="mp50"); n = 0
    while n < 100:
        j = tuple(int(x) for x in rng.integers(0, 41, size=6))
        v = G.sixj(*j)
        if v == 0:
            continue
        assert abs(v - float(M.sixj(*j))) < 1e-12
        n += 1
    with pytest.raises(ValueError):
        SU2k(41)
    SU2k(41, precision="mp50")

def test_T007_validation():
    """T-007 (software: invalid input): TypeError/ValueError per D-002."""
    with pytest.raises(ValueError): SU2k(0)
    with pytest.raises(TypeError): SU2k(2.0)
    with pytest.raises(TypeError): SU2k(True)
    with pytest.raises(ValueError): SU2k(3, precision="float32")
    G = SU2k(3)
    with pytest.raises(ValueError): G.dim(4)
    with pytest.raises(ValueError): G.dim(-1)
    with pytest.raises(TypeError): G.dim(0.5)
    with pytest.raises(ValueError): G.qfact(-1)

@pytest.mark.parametrize("k", [1, 2, 3, 5, 7])
def test_T008_S_matrix_and_verlinde(k):
    """T-008 (M-003 hypotheses H1-H4): S real symmetric orthogonal, S_0m>0, Verlinde fusion = admissibility. Tol 1e-10."""
    G = SU2k(k); L = G.labels
    S = np.array([[G.S(a, b) for b in L] for a in L])
    assert np.allclose(S, S.T, atol=1e-13) and np.allclose(S @ S.T, np.eye(k + 1), atol=1e-12)
    assert (S[0] > 0).all()
    for a, b, c in itertools.product(L, repeat=3):
        N = sum(S[a, m] * S[b, m] * S[c, m] / S[0, m] for m in L)
        assert abs(N - (1.0 if G.admissible(a, b, c) else 0.0)) < 1e-10

@pytest.mark.parametrize("k", [2, 3])
def test_T009_tv_weights(k):
    """T-009 (A-020): w_n^2 = (-1)^n d_n; tet_phase = i^{-(sum n)}."""
    G = SU2k(k)
    for n in G.labels:
        assert abs(G.edge_weight(n) ** 2 - (-1) ** n * G.dim(n)) < 1e-12
    assert abs(G.tet_phase(1, 1, 0, 1, 1, 0) - (1j) ** (-4)) < 1e-15
    assert abs(G.tet_phase(1, 1, 2, 1, 1, 0) - (1j) ** (-6)) < 1e-15
    assert abs(G.tet_phase(1, 0, 1, 0, 0, 1) - (1j) ** (-3)) < 1e-15
