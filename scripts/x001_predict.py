"""Closed-form prediction of the full H_loc spectrum on a torus with V vertices (issue #21, X-001).

Z_k,V(t) = sum_m mult(m) t^m = (K^2-K) (1-t)^V + sum_{x in L_k} (1 - t + t / S_{0x}^2)^V,   K = k+1,

i.e. Vidal's Levin-Wen degeneracy formula (arXiv:2108.13425, Eq. (10)/(12) as read; chi = 0) specialised to
SU(2)_k.  mult(m) is the number of states with exactly m violated vertices (H_loc eigenvalue m).
All arithmetic is at 200 digits and every coefficient is asserted to be an integer to 1e-40.
Run as a script to print the table for the cases in results/.
"""
from __future__ import annotations

from math import comb

import mpmath


def predicted_levels(k: int, V: int) -> list[int]:
    with mpmath.workdps(200):
        K = k + 1
        theta = mpmath.pi / (k + 2)
        c = [1 / (mpmath.mpf(2) / (k + 2) * mpmath.sin((j + 1) * theta) ** 2) for j in range(K)]  # S_{0x}^{-2}
        out = []
        for m in range(V + 1):
            s = (K * K - K) * comb(V, m) * (-1) ** m + sum(comb(V, m) * (cx - 1) ** m for cx in c)
            n = int(mpmath.nint(s))
            assert abs(s - n) < mpmath.mpf("1e-40"), (k, V, m, s)
            out.append(n)
    return out


def predicted_g(k: int, V: int) -> list[int]:
    """Predicted g(n) = tr prod_{v in S} P_v for |S| = n (Lemma T of Math/Proofs/X-001.md):
    g(n) = sum_x S_{0x}^{-2(V-n)} for n < V and g(V) = (k+1)^2."""
    with mpmath.workdps(200):
        K = k + 1
        theta = mpmath.pi / (k + 2)
        c = [1 / (mpmath.mpf(2) / (k + 2) * mpmath.sin((j + 1) * theta) ** 2) for j in range(K)]
        out = []
        for n in range(V + 1):
            s = K * K if n == V else sum(cx ** (V - n) for cx in c)
            m = int(mpmath.nint(s))
            assert abs(s - m) < mpmath.mpf("1e-40"), (k, V, n, s)
            out.append(m)
    return out


def predicted_gap(k: int, V: int):
    """Smallest m >= 1 with predicted multiplicity > 0 (None if no excited level)."""
    for m, mult in enumerate(predicted_levels(k, V)):
        if m >= 1 and mult > 0:
            return m
    return None


def flux_count(k: int) -> int:
    """sum over a != 0 of (sum_b N_{ab}^b)^2, with N_{ab}^b from the SU(2)_k admissibility rule alone
    (twice-spin labels na, nb in 0..k: triad (a, b, b) admissible iff na even, na <= 2 nb, na + 2 nb <= 2k).
    Equals mult(1)/V = sum_x S_{0x}^{-2} - (k+1)^2 (Verlinde/orthogonality identity; checked in the tests)."""
    tot = 0
    for na in range(1, k + 1):
        v = sum(1 for nb in range(k + 1) if na % 2 == 0 and na <= 2 * nb and na + 2 * nb <= 2 * k)
        tot += v * v
    return tot


if __name__ == "__main__":
    for k, V in [(1, 4), (1, 6), (2, 4), (2, 6), (3, 4)]:
        print(k, V, predicted_levels(k, V), "gap", predicted_gap(k, V))
