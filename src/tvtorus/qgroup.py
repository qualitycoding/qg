"""SU(2)_k quantum-group data (NOTATION.md). Labels are ints n = 2j in {0..k}.

class SU2k(k, precision="float64"):
  precision: "float64" (returns Python floats / complex) or "mp50" (returns mpmath mpf/mpc at 50 digits).
  Raises TypeError if k is not an int (bool rejected), ValueError if k < 1, precision unknown, or k > 40 with
  precision="float64" (float64 validated only up to k=40, spike S-08; use "mp50" beyond).
  Label arguments: TypeError if not int, ValueError if outside 0..k.
"""
from __future__ import annotations

class SU2k:
    def __init__(self, k: int, precision: str = "float64"):
        raise NotImplementedError("S-003")
    @property
    def labels(self) -> list[int]:
        """[0, 1, ..., k] (twice-spins)."""
        raise NotImplementedError("S-003")
    def qint(self, n: int):
        """[n] = sin(n*pi/(k+2))/sin(pi/(k+2)) for any integer n >= 0."""
        raise NotImplementedError("S-003")
    def qfact(self, n: int):
        """[n]! ; [0]! = 1. ValueError for n < 0."""
        raise NotImplementedError("S-003")
    def dim(self, n: int):
        """d_j = [2j+1] = [n+1] for label n = 2j."""
        raise NotImplementedError("S-003")
    def total_dim_sq(self):
        """D^2 = sum_n dim(n)^2."""
        raise NotImplementedError("S-003")
    def S(self, a: int, b: int):
        """Modular S-matrix entry for twice-spin labels a=2j_a, b=2j_b: sqrt(2/(k+2)) sin((a+1)(b+1) pi/(k+2)) (= NOTATION S with spins)."""
        raise NotImplementedError("S-003")
    def admissible(self, a: int, b: int, c: int) -> bool:
        """|a-b| <= c <= a+b, a+b+c even, a+b+c <= 2k (twice-spin form of NOTATION admissibility)."""
        raise NotImplementedError("S-003")
    def sixj(self, j1: int, j2: int, j3: int, j4: int, j5: int, j6: int):
        """Racah-Wigner q-6j {j1 j2 j3; j4 j5 j6} (twice-spin labels); 0 if any triad inadmissible."""
        raise NotImplementedError("S-003")
    def edge_weight(self, n: int):
        """TV weight w_j = sqrt((-1)^n * dim(n)) (principal branch; complex for odd n)."""
        raise NotImplementedError("S-003")
    def tet_phase(self, j1: int, j2: int, j3: int, j4: int, j5: int, j6: int):
        """TV tetrahedron phase i^{-(j1+...+j6)} for twice-spin labels (= i^{-2 sum j})."""
        raise NotImplementedError("S-003")
