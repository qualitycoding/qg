"""Exact arithmetic in K_k = Q(2 cos(pi/(k+2))) for the SU(2)_k q-6j data (issue #17 / M-005).

Requires python-flint (optional dependency; import this module only behind ``pytest.importorskip("flint")``).

Field.  c = q + q^{-1} = 2 cos(pi/(k+2)); K_k = Q[c]/(m_k), m_k the minimal polynomial of c (FLINT cos_minpoly(2(k+2))),
the maximal real subfield of Q(zeta_{2(k+2)}).  Quantum integers [n] = U_{n-1}(c/2) are integer polynomials in c, so
[n], [n]!, d_j = [j+1], Delta^2 and the Racah sum T of the repository's 6j symbol all lie in K_k.  The repository's
symbol is  sixj = P * T  with  P = prod over the four triads of sqrt(Delta^2)  (positive reals) and T in K_k
(see qgroup.SU2k.sixj).  No square root is ever evaluated here: every identity is reduced to an equivalent
statement in K_k by dividing out the common radical part (``Tet`` / ``reduce_faces`` below).

The embedding c -> 2 cos(pi/(k+2)) is the identity map of the real numbers used in NOTATION.md, so exact equality in K_k is
equality of real numbers.  The method is that of scripts/verify_m008_exact.py (issue #19 / PR #31); it is re-implemented here
so that this branch does not depend on an unmerged pull request.
"""
from __future__ import annotations

from collections import Counter

from flint import fmpq_poly, fmpz_poly


class KField:
    def __init__(self, k: int):
        self.k = k
        self.m = fmpq_poly(fmpz_poly.cos_minpoly(2 * (k + 2)).coeffs())
        self.deg = self.m.degree()
        self.zero = fmpq_poly([0])
        self.one = fmpq_poly([1])
        self.c = self.red(fmpq_poly([0, 1]))
        top = 3 * k + 12
        qi = [self.zero, self.one, self.c]
        for n in range(2, top + 1):  # [n+1] = c [n] - [n-1]
            qi.append(self.red(self.c * qi[n] - qi[n - 1]))
        self.qi = qi
        self.qf = [self.one]
        for n in range(1, top + 1):
            self.qf.append(self.red(self.qf[-1] * qi[n]))
        self.qfinv = [self.inv(f) for f in self.qf[: k + 2]]  # [n]! is invertible for n <= k+1
        self.d = [qi[n + 1] for n in range(k + 1)]
        self.D2 = self.red(sum((self.d[n] * self.d[n] for n in range(k + 1)), self.zero))
        self.D2inv = self.inv(self.D2)
        self._cD: dict = {}
        self._cT: dict = {}

    # field operations -------------------------------------------------------------------------
    def red(self, p):
        return p % self.m

    def mul(self, a, b):
        return (a * b) % self.m

    def inv(self, a):
        g, s, _t = a.xgcd(self.m)
        assert g.degree() == 0 and g != 0, "non-invertible element"
        return self.red(s / g[0])

    def is_zero(self, a) -> bool:
        return (a % self.m) == 0

    def w2(self, n: int):
        """TV weight squared w_n^2 = (-1)^n d_n."""
        return -self.d[n] if n % 2 else self.d[n]

    # 6j ingredients ---------------------------------------------------------------------------
    def adm(self, a: int, b: int, c: int) -> bool:
        return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * self.k

    def D2face(self, A: int, B: int, C: int):
        """Delta^2 of an admissible twice-spin triad (symmetric in its arguments)."""
        key = tuple(sorted((A, B, C)))
        v = self._cD.get(key)
        if v is None:
            m1, m2, m3, m4 = (A + B - C) // 2, (A - B + C) // 2, (-A + B + C) // 2, (A + B + C) // 2 + 1
            v = self.mul(self.mul(self.mul(self.qf[m1], self.qf[m2]), self.qf[m3]), self.qfinv[m4])
            self._cD[key] = v
        return v

    def T(self, j):
        """Racah sum (the 6j symbol without its square-root prefactor), or None if a triad is inadmissible."""
        v = self._cT.get(j, 0)
        if v != 0:
            return v
        j1, j2, j3, j4, j5, j6 = j
        tri = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
        if not all(self.adm(*t) for t in tri):
            self._cT[j] = None
            return None
        a = [sum(t) // 2 for t in tri]
        b = [(j1 + j2 + j4 + j5) // 2, (j2 + j3 + j5 + j6) // 2, (j1 + j3 + j4 + j6) // 2]
        tot = self.zero
        for z in range(max(a), min(b) + 1):
            t = self.qf[z + 1]
            for ai in a:
                t = self.mul(t, self.qfinv[z - ai])
            for bi in b:
                t = self.mul(t, self.qfinv[bi - z])
            tot = tot + (-t if z % 2 else t)
        tot = self.red(tot)
        self._cT[j] = tot
        return tot


def faces(j):
    """The four triads (faces) of the tetrahedron with columns (j1,j4),(j2,j5),(j3,j6)."""
    j1, j2, j3, j4, j5, j6 = j
    return [tuple(sorted(t)) for t in ((j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3))]


class Tet:
    """The TV tetrahedron amplitude tau(j) = i^{-(j1+...+j6)} * sixj(j), kept in factored form
    (phase exponent mod 4, Counter of faces whose Delta carries a square root, K_k coefficient T).
    ``None`` if any face is inadmissible."""

    __slots__ = ("phase", "faces", "T")

    def __init__(self, F: KField, j):
        T = F.T(tuple(j))
        if T is None:
            raise ValueError("inadmissible")
        self.phase = (-sum(j)) % 4
        self.faces = Counter(faces(j))
        self.T = T


def try_tet(F: KField, j):
    try:
        return Tet(F, j)
    except ValueError:
        return None


def product(F: KField, tets):
    """Product of tetrahedron amplitudes: (phase exponent mod 4, face Counter, K_k coefficient)."""
    ph = 0
    fc: Counter = Counter()
    coef = F.one
    for t in tets:
        ph = (ph + t.phase) % 4
        fc.update(t.faces)
        coef = F.mul(coef, t.T)
    return ph, fc, coef


def reduce_faces(F: KField, fc: Counter):
    """Split a multiset of faces into (K_k element prod Delta^{2 floor(m/2)}, frozenset of faces with odd multiplicity)."""
    el = F.one
    odd = []
    for f, m in fc.items():
        for _ in range(m // 2):
            el = F.mul(el, F.D2face(*f))
        if m % 2:
            odd.append(f)
    return el, frozenset(odd)


def real_sign(ph: int) -> int:
    """+1 or -1 for i^ph with ph even; raises if the phase is not real."""
    if ph % 2:
        raise ValueError("phase is not real")
    return 1 if ph % 4 == 0 else -1
