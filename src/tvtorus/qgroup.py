"""SU(2)_k quantum-group data (NOTATION.md). Labels are ints n = 2j in {0..k}.

class SU2k(k, precision="float64"):
  precision: "float64" (returns Python floats / complex) or "mp50" (returns mpmath mpf/mpc at 50 digits).
  Raises TypeError if k is not an int (bool rejected), ValueError if k < 1, precision unknown, or k > 40 with
  precision="float64" (float64 validated only up to k=40, spike S-08; use "mp50" beyond).
  Label arguments: TypeError if not int, ValueError if outside 0..k.
"""
from __future__ import annotations

import cmath
import contextlib
import math

import mpmath


class SU2k:
    def __init__(self, k: int, precision: str = "float64"):
        if isinstance(k, bool) or not isinstance(k, int):
            raise TypeError(f"k must be an int, got {type(k).__name__}")
        if k < 1:
            raise ValueError(f"k must be >= 1, got {k}")
        if precision not in ("float64", "mp50"):
            raise ValueError(f"unknown precision: {precision!r}")
        if precision == "float64" and k > 40:
            raise ValueError(
                "float64 precision is validated only up to k=40 (spike S-08); use precision='mp50' for k>40"
            )
        self.k = k
        self.precision = precision
        self._labels = list(range(k + 1))
        self._sixj_cache: dict[tuple[int, int, int, int, int, int], object] = {}

        max_idx = 3 * k + 12
        if precision == "float64":
            self._sqrt = math.sqrt
            self._i = 1j
            theta = math.pi / (k + 2)
            self._theta = theta
            sin1 = math.sin(theta)
            self._sin1 = sin1
            qi = [math.sin(n * theta) / sin1 for n in range(max_idx + 1)]
            fact = [1.0]
            for n in range(1, max_idx + 1):
                fact.append(fact[-1] * qi[n])
        else:
            with mpmath.workdps(50):
                self._sqrt = mpmath.sqrt
                self._i = mpmath.mpc(0, 1)
                theta = mpmath.pi / (k + 2)
                sin1 = mpmath.sin(theta)
                qi = [mpmath.sin(n * theta) / sin1 for n in range(max_idx + 1)]
                fact = [mpmath.mpf(1)]
                for n in range(1, max_idx + 1):
                    fact.append(fact[-1] * qi[n])
            self._theta = theta
            self._sin1 = sin1
        self._qint_table = qi
        self._qfact_table = fact

    def _ctx(self):
        return contextlib.nullcontext() if self.precision == "float64" else mpmath.workdps(50)

    @property
    def labels(self) -> list[int]:
        """[0, 1, ..., k] (twice-spins)."""
        return list(self._labels)

    def _check_int(self, n, name="n"):
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError(f"{name} must be an int, got {type(n).__name__}")

    def _check_label(self, n, name="label"):
        self._check_int(n, name)
        if n < 0 or n > self.k:
            raise ValueError(f"{name} {n} out of range 0..{self.k}")

    def qint(self, n: int):
        """[n] = sin(n*pi/(k+2))/sin(pi/(k+2)) for any integer n >= 0."""
        self._check_int(n)
        if n < 0:
            raise ValueError(f"n must be >= 0, got {n}")
        if n < len(self._qint_table):
            return self._qint_table[n]
        with self._ctx():
            if self.precision == "float64":
                return math.sin(n * self._theta) / self._sin1
            return mpmath.sin(n * self._theta) / self._sin1

    def qfact(self, n: int):
        """[n]! ; [0]! = 1. ValueError for n < 0."""
        self._check_int(n)
        if n < 0:
            raise ValueError(f"n must be >= 0, got {n}")
        if n < len(self._qfact_table):
            return self._qfact_table[n]
        v = self._qfact_table[-1]
        with self._ctx():
            for m in range(len(self._qfact_table), n + 1):
                v = v * self.qint(m)
        return v

    def dim(self, n: int):
        """d_j = [2j+1] = [n+1] for label n = 2j."""
        self._check_label(n)
        return self.qint(n + 1)

    def total_dim_sq(self):
        """D^2 = sum_n dim(n)^2."""
        with self._ctx():
            return sum(self.dim(n) ** 2 for n in self._labels)

    def S(self, a: int, b: int):
        """Modular S-matrix entry for twice-spin labels a=2j_a, b=2j_b:
        sqrt(2/(k+2)) sin((a+1)(b+1) pi/(k+2)) (= NOTATION S with spins)."""
        self._check_label(a, "a")
        self._check_label(b, "b")
        k = self.k
        with self._ctx():
            if self.precision == "float64":
                return math.sqrt(2.0 / (k + 2)) * math.sin((a + 1) * (b + 1) * math.pi / (k + 2))
            two_over = mpmath.mpf(2) / (k + 2)
            return mpmath.sqrt(two_over) * mpmath.sin((a + 1) * (b + 1) * mpmath.pi / (k + 2))

    def admissible(self, a: int, b: int, c: int) -> bool:
        """|a-b| <= c <= a+b, a+b+c even, a+b+c <= 2k (twice-spin form of NOTATION admissibility)."""
        self._check_label(a, "a")
        self._check_label(b, "b")
        self._check_label(c, "c")
        return (abs(a - b) <= c <= a + b) and ((a + b + c) % 2 == 0) and (a + b + c <= 2 * self.k)

    def _tri_delta(self, A: int, B: int, C: int):
        """Δ(A,B,C)^2 (spin-unit indices) for an admissible twice-spin triad (A,B,C):
        [(A+B-C)/2]! [(A-B+C)/2]! [(-A+B+C)/2]! / [(A+B+C)/2 + 1]!"""
        m1 = (A + B - C) // 2
        m2 = (A - B + C) // 2
        m3 = (-A + B + C) // 2
        m4 = (A + B + C) // 2 + 1
        return self.qfact(m1) * self.qfact(m2) * self.qfact(m3) / self.qfact(m4)

    def sixj(self, j1: int, j2: int, j3: int, j4: int, j5: int, j6: int):
        """Racah-Wigner q-6j {j1 j2 j3; j4 j5 j6} (twice-spin labels); 0 if any triad inadmissible."""
        for name, x in zip("j1 j2 j3 j4 j5 j6".split(), (j1, j2, j3, j4, j5, j6)):
            self._check_label(x, name)
        key = (j1, j2, j3, j4, j5, j6)
        cached = self._sixj_cache.get(key)
        if cached is not None:
            return cached

        triads = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
        zero = 0.0 if self.precision == "float64" else mpmath.mpf(0)
        if not all(self.admissible(*t) for t in triads):
            self._sixj_cache[key] = zero
            return zero

        with self._ctx():
            deltas = [self._sqrt(self._tri_delta(*t)) for t in triads]
            pref = deltas[0] * deltas[1] * deltas[2] * deltas[3]

            a = [sum(t) // 2 for t in triads]
            b = [
                (j1 + j2 + j4 + j5) // 2,
                (j2 + j3 + j5 + j6) // 2,
                (j1 + j3 + j4 + j6) // 2,
            ]
            zmin, zmax = max(a), min(b)
            total = zero
            for z in range(zmin, zmax + 1):
                den = self.qfact(z - a[0]) * self.qfact(z - a[1]) * self.qfact(z - a[2]) * self.qfact(z - a[3])
                den = den * self.qfact(b[0] - z) * self.qfact(b[1] - z) * self.qfact(b[2] - z)
                sign = -1 if z % 2 else 1
                total = total + sign * self.qfact(z + 1) / den
            v = pref * total
        self._sixj_cache[key] = v
        return v

    def edge_weight(self, n: int):
        """TV weight w_j = sqrt((-1)^n * dim(n)) (principal branch; complex for odd n)."""
        self._check_label(n)
        d = self.dim(n)
        signed = d if n % 2 == 0 else -d
        with self._ctx():
            if self.precision == "float64":
                return cmath.sqrt(signed)
            return mpmath.sqrt(signed)

    def tet_phase(self, j1: int, j2: int, j3: int, j4: int, j5: int, j6: int):
        """TV tetrahedron phase i^{-(j1+...+j6)} for twice-spin labels (= i^{-2 sum j})."""
        for name, x in zip("j1 j2 j3 j4 j5 j6".split(), (j1, j2, j3, j4, j5, j6)):
            self._check_label(x, name)
        s = j1 + j2 + j3 + j4 + j5 + j6
        with self._ctx():
            return self._i ** (-s)
