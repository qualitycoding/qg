# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-020..T-024: triangulations, bases, counting (M-003; C-009, C-010; requirement SC-3)."""
import itertools, math
from collections import Counter
import pytest
from tvtorus.lattice import minimal_torus, torus_lattice, admissible_basis, count_formula

def brute(T, k):
    L = range(k + 1)
    def adm(a, b, c): return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k
    return sum(1 for lab in itertools.product(L, repeat=T.n_edges)
               if all(adm(lab[t[3]], lab[t[4]], lab[t[5]]) for t in T.triangles))

@pytest.mark.parametrize("k,Lx,Ly", [(1, 1, 1), (2, 1, 1), (3, 1, 1), (1, 2, 1), (2, 2, 1), (3, 2, 1), (1, 2, 2), (1, 3, 1), (2, 3, 1)])
def test_T020_basis_vs_bruteforce_vs_formula(k, Lx, Ly):
    """T-020 (M-003): enumerated basis = brute force = formula; basis sorted, unique, all admissible."""
    T = minimal_torus() if (Lx, Ly) == (1, 1) else torus_lattice(Lx, Ly)
    B = admissible_basis(T, k)
    assert B == sorted(set(B))
    assert len(B) == brute(T, k) == count_formula(T.n_triangles, k)

@pytest.mark.parametrize("k", range(1, 13))
def test_T021_minimal_count(k):
    """T-021 (M-003): N(T_min) = C(k+3,3) = formula(F=2)."""
    assert len(admissible_basis(minimal_torus(), k)) == math.comb(k + 3, 3) == count_formula(2, k)

def test_T022_refined_counts_exact():
    """T-022 (C-010): exact values 5600 (2x2,k=3) and 288000 (3x2,k=3); legacy 1152 and 39304 are impossible."""
    assert count_formula(8, 3, exact=True) == 5600
    assert count_formula(12, 3, exact=True) == 288000
    assert count_formula(8, 3) != 1152 and count_formula(12, 3) != 39304
    assert len(admissible_basis(torus_lattice(2, 2), 3)) == 5600

@pytest.mark.parametrize("Lx,Ly", [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3)])
def test_T023_structure(Lx, Ly):
    """T-023: F=2LxLy, E=3LxLy, V=LxLy (T_min: 2,3,1); every edge in exactly two triangle sides; chi=0; ids contiguous."""
    T = minimal_torus() if (Lx, Ly) == (1, 1) else torus_lattice(Lx, Ly)
    n = Lx * Ly
    assert (T.n_vertices, T.n_edges, T.n_triangles) == (n, 3 * n, 2 * n)
    assert [e[0] for e in T.edges] == list(range(T.n_edges))
    sides = Counter(e for t in T.triangles for e in t[3:])
    assert all(sides[e] == 2 for e in range(T.n_edges))
    assert T.n_vertices - T.n_edges + T.n_triangles == 0
    if (Lx, Ly) == (1, 1):
        assert [t[3:] for t in T.triangles] == [(0, 1, 2), (1, 0, 2)]

def test_T024_invalid_args():
    """T-024 (software: invalid input)."""
    with pytest.raises(ValueError): torus_lattice(0, 2)
    with pytest.raises(TypeError): torus_lattice(2.0, 2)
    with pytest.raises(ValueError): count_formula(0, 3)
    with pytest.raises(ValueError): count_formula(3, 3)   # trivalent graphs have even F
