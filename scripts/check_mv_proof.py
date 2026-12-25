"""Finite exact check of the algebraic steps in Masbaum-Vogel section 3 (Pacific J. Math. 164, 1994).

Checks, in exact rational arithmetic at a few values of q = A^2, the identities that the printed proofs
of Theorems 1 and 2 state or leave to the reader. It does not check their diagram identities, and a
finite check at a few q is evidence, not a proof. Usage: check_mv_proof.py NMAX OUT.json
"""

import json
import sys
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod

QS = (Fraction(3), Fraction(5, 7))


def run(nmax, q):
    @lru_cache(None)
    def br(n):
        return (q**n - q**-n) / (q - 1 / q)

    @lru_cache(None)
    def fac(n):
        return prod((br(m) for m in range(1, n + 1)), start=Fraction(1))

    @lru_cache(None)
    def racah(a, b):
        """Right-hand symbol of Theorem 2; zero by convention on negative entries or max a > min b."""
        if min(a + b) < 0 or max(a) > min(b):
            return Fraction(0)
        return sum(
            (-1) ** z * fac(z + 1) / prod([fac(x - z) for x in b] + [fac(z - x) for x in a])
            for z in range(max(a), min(b) + 1)
        )

    def theta(i, j, k):
        """Theorem 1 in internal colours."""
        return (-1) ** (i + j + k) * fac(i + j + k + 1) * fac(i) * fac(j) * fac(k) / (
            fac(i + j) * fac(j + k) * fac(i + k))

    def ab(A, B, C, D, E, F):
        s = A + B + C + D + E + F
        a = tuple(t // 2 for t in (A + B + E, B + D + F, C + D + E, A + C + F))
        b = tuple((s - t) // 2 for t in (A + D, E + F, B + C))
        return a, b

    def admissible(a, b, c):
        return min(a, b, c) >= 0 and (a + b + c) % 2 == 0 and max(a, b, c) * 2 <= a + b + c

    def tet(A, B, C, D, E, F):
        """Theorem 2; zero if a triple is inadmissible."""
        if not all(admissible(*t) for t in ((A, B, E), (B, D, F), (E, D, C), (A, C, F))):
            return Fraction(0)
        a, b = ab(A, B, C, D, E, F)
        return prod(fac(x - y) for x in b for y in a) / prod(map(fac, (A, B, C, D, E, F))) * racah(a, b)

    def sh(t, *d):
        return tuple(x + y for x, y in zip(t, d))

    count = dict.fromkeys(("lemma3", "theorem1", "lemma4", "diagram_recursion", "ab_recursion",
                           "equal_case", "trihedron_case", "simple_recursion", "final_formula"), 0)

    def check(name, lhs, rhs):
        assert lhs == rhs, (name, q)
        count[name] += 1

    r = range(-nmax, nmax + 1)
    for n, m, s in product(r, r, r):
        check("lemma3", br(n + s) * br(m + s), br(n) * br(m) + br(n + m + s) * br(s))
    r = range(nmax + 1)
    for i, k in product(r, r):
        check("theorem1", theta(i, 0, k), (-1) ** (i + k) * br(i + k + 1))
    for i, j, k in product(r, range(1, nmax + 1), r):
        rhs = -br(j + k + 1) / br(j + k) * theta(i, j - 1, k)
        if i:
            rhs += br(i) ** 2 / (br(i + j) * br(i + j - 1)) * theta(i - 1, j - 1, k + 1)
        check("theorem1", theta(i, j, k), rhs)
    for x, y, z in product(r, range(1, nmax + 1), r):
        check("lemma4", -br(y + z + 1) / br(y + z) + br(x) * br(z + 1) / (br(x + y) * br(z + y)),
              -br(x + y + z + 1) * br(y) / (br(x + y) * br(z + y)))

    for L in product(r, repeat=6):
        A, B, C, D, E, F = L
        if not all(admissible(*t) for t in ((A, B, E), (B, D, F), (E, D, C), (A, C, F))):
            continue
        a, b = ab(*L)
        i, j = (A + B - E) // 2, (B + E - A) // 2
        al, be = (B + F - D) // 2, (B + D - F) // 2
        x, y, z = (C + D - E) // 2, (D + E - C) // 2, (C + E - D) // 2
        assert (j, be, y) == (b[0] - a[3], b[1] - a[3], b[2] - a[3])
        low = (sh(a, -1, -1, -1, 0), sh(b, -1, -1, -1))  # X
        mid = (sh(a, -1, -1, 0, 0), sh(b, -1, -1, 0))  # Z
        if j and be:
            rhs = Fraction(0)
            if y:
                rhs -= br(x + y + z + 1) * br(y) / (br(D) * br(E)) * tet(A, B - 1, C, D - 1, E - 1, F)
            if i and al:
                rhs += br(i) * br(al) / (br(B) * br(B - 1)) * tet(A, B - 2, C, D, E, F)
            check("diagram_recursion", tet(*L), rhs)
        check("ab_recursion", br(b[0] - a[3]) * br(b[1] - a[3]) * racah(a, b),
              -br(a[2] + 1) * br(a[0] + a[1] - b[2]) * racah(*low)
              + br(b[2] - a[0] + 1) * br(b[2] - a[1] + 1) * racah(*mid))
        if y == 0 and j and be:
            check("equal_case", racah(a, b),
                  br(b[2] - a[0] + 1) * br(b[2] - a[1] + 1) / (br(j) * br(be)) * racah(*mid))
        if y == 0 and min(j, be) == 0 and j == 0:
            check("trihedron_case", tet(*L), theta((C + F - A) // 2, (A + F - C) // 2, (A + C - F) // 2))
        # "simpler" recursion, printed for b3 != a1 - 1 and then extended
        other = (sh(a, -1, 0, -1, 0), sh(b, -1, -1, 0))  # Y
        check("simple_recursion", br(a[2] - a[1]) * racah(*low),
              br(b[2] - a[2] + 1) * racah(*other) - br(b[2] - a[1] + 1) * racah(*mid))
        if a[1] >= 1:
            check("final_formula", br(a[2] - a[1] + 1) * racah(sh(a, 0, -1, 0, 0), sh(b, 0, 0, -1)),
                  br(b[2] - a[2]) * racah(a, b)
                  - br(b[2] - a[1] + 1) * racah(sh(a, 0, -1, 1, 0), b))
    return count


if __name__ == "__main__":
    nmax, out = int(sys.argv[1]), sys.argv[2]
    result = {"nmax": nmax, "checks": {str(q): run(nmax, q) for q in QS}}
    with open(out, "w") as fh:
        json.dump(result, fh, indent=1)
        fh.write("\n")
    print(result)
