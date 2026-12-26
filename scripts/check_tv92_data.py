"""Turaev-Viro 1992, section 7.1 (journal p. 888), against the repository's data (Section 8.6 of the skein note).

Usage: PYTHONPATH=src python scripts/check_tv92_data.py KMAX OUT.json

The symbol (15), w_i and w are typed from the rendered page (spins as Fractions); compared with
tet_phase * sixj, edge_weight^2 and the total dimension.  w_i itself may differ by a sign from the principal
root `edge_weight`, and equals dg_v.  Exits 1 on failure; the control (symbol without its phase) must fail.
"""
from __future__ import annotations

import cmath
import itertools
import math
import sys
from fractions import Fraction

from tvtorus.provenance import write_result
from tvtorus.qgroup import SU2k
from tvtorus.tv_state_sum import dg_v


def level(k):
    r = k + 2
    q0 = cmath.exp(1j * math.pi / r)
    labels = [Fraction(n, 2) for n in range(r - 1)]

    def q(n):
        return ((q0 ** n - q0 ** -n) / (q0 - 1 / q0)).real

    def fact(n):
        p = 1.0
        for m in range(1, int(n) + 1):
            p *= q(m)
        return p

    def adm(i, j, l):
        return (i + j + l).denominator == 1 and i <= j + l and j <= i + l and l <= i + j and i + j + l <= r - 2

    def tri(i, j, l):
        return math.sqrt(fact(i + j - l) * fact(i + l - j) * fact(j + l - i) / fact(i + j + l + 1))

    G = SU2k(k)
    worst = control = 0.0
    count = 0
    for s in itertools.product(labels, repeat=6):
        i, j, c, l, m, e = s
        if not (adm(i, j, c) and adm(c, l, m) and adm(m, e, i) and adm(j, l, e)):
            continue
        lo = max(i + j + c, i + m + e, j + l + e, c + l + m)
        hi = min(i + j + l + m, i + c + l + e, j + c + m + e)
        total = 0.0
        for z in range(int(lo), int(hi) + 1):
            total += (-1) ** z * fact(z + 1) / (
                fact(z - i - j - c) * fact(z - i - m - e) * fact(z - j - l - e) * fact(z - c - l - m)
                * fact(i + j + l + m - z) * fact(i + c + l + e - z) * fact(j + c + m + e - z))
        rw = total * tri(i, j, c) * tri(i, m, e) * tri(j, l, e) * tri(c, l, m)
        n = [int(2 * x) for x in s]
        repo = G.tet_phase(*n) * G.sixj(*n)
        worst = max(worst, abs((1j) ** (-sum(n)) * rw - repo))
        control = max(control, abs(rw - repo))
        count += 1
    w_err = 0.0
    for i in labels:
        n = int(2 * i)
        w = (1j) ** n * math.sqrt(q(n + 1))
        w_err = max(w_err, abs(w - dg_v(G, n)), abs(w * w - G.edge_weight(n) ** 2))
    w2 = 2 * r / abs(q0 - 1 / q0) ** 2
    d2 = abs(w2 - sum(G.dim(n) ** 2 for n in range(k + 1)))
    return {"k": k, "tetrahedra": count, "symbol_error": float(worst), "weight_error": float(w_err),
            "total_dim_error": float(d2), "control_without_phase": float(control)}


def main(kmax, out):
    levels = [level(k) for k in range(1, kmax + 1)]
    ok = all(max(r["symbol_error"], r["weight_error"], r["total_dim_error"]) < 1e-9
             and r["control_without_phase"] > 0.1 for r in levels)
    write_result(out, {"ok": ok, "levels": levels}, params={"kmax": kmax})
    print("ok" if ok else "FAILED", levels)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
