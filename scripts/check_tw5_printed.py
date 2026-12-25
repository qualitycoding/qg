#!/usr/bin/env python3
"""Taylor-Woodward (arXiv:math/0305113v3) eq. (5) evaluated with eqs. (6)-(7) as printed (p. 10), using a Racah formula written here
from the paper: no repository 6j code is used.  Evidence (floating point), not a proof, on open point 5.3(c) of Math/Proofs/BE-gauge.md.

Two conventions are compared:
  printed     the symbol of (6)-(7);
  other_phase that symbol times (-1)^(sum of its six spins), which TW p. 9 gives as the difference from the convention without
              absolute values under the square root.
Labels are twice-spins.  A tuple is the nine spins of (5) other than j15; the six outer faces are admissible.  k = 3, 6: every tuple;
k = 11, 16: random admissible tuples (fixed seed).  Exit status 1 if the printed convention fails or the other phase does not fail.

Usage: check_tw5_printed.py OUT.json
"""
import itertools
import math
import random
import sys
from functools import lru_cache

import flint  # noqa: F401  (recorded in provenance only)

from tvtorus.provenance import write_result

NAMES = ("12", "13", "14", "23", "24", "25", "34", "35", "45")
OUTER = (("12", "23", "13"), ("13", "34", "14"), ("12", "24", "14"), ("23", "35", "25"), ("34", "45", "35"), ("24", "45", "25"))
# eq. (5), each symbol as (j1, j2, j3, j4, j5, j6) = top row then bottom row
LHS = (("23", "34", "24", "14", "12", "13"), ("23", "34", "24", "45", "25", "35"))
RHS = (("13", "34", "14", "45", "15", "35"), ("12", "24", "14", "45", "15", "25"), ("12", "23", "13", "35", "15", "25"))
SEED, SAMPLES, TOL = 20261224, 20000, 1e-9


def make(k):
    r = k + 2
    fact = [1.0]
    for n in range(1, k + 2):
        fact.append(fact[-1] * math.sin(n * math.pi / r) / math.sin(math.pi / r))

    def adm(a, b, c):
        return (a + b + c) % 2 == 0 and abs(a - b) <= c <= a + b and a + b + c <= 2 * k

    def delta(a, b, c):
        return math.sqrt(fact[(a + b - c) // 2] * fact[(a - b + c) // 2] * fact[(-a + b + c) // 2] / fact[(a + b + c) // 2 + 1])

    @lru_cache(maxsize=None)
    def symbol(j12, j23, j13, j34, j14, j24):
        faces = ((j12, j23, j13), (j13, j34, j14), (j23, j34, j24), (j12, j24, j14))  # Delta(123) Delta(134) Delta(234) Delta(124)
        if not all(adm(*f) for f in faces):
            return 0.0
        low = [sum(f) // 2 for f in faces]
        high = [(j12 + j23 + j34 + j14) // 2, (j12 + j13 + j34 + j24) // 2, (j23 + j13 + j14 + j24) // 2]
        total = 0.0
        for z in range(max(low), min(high) + 1):
            if z + 1 > k + 1:  # [z+1]! contains [k+2] = 0
                break
            den = math.prod(fact[z - a] for a in low) * math.prod(fact[b - z] for b in high)
            total += (-1) ** z * fact[z + 1] / den
        return math.prod(delta(*f) for f in faces) * total

    def qint(n):
        return math.sin(n * math.pi / r) / math.sin(math.pi / r)

    return adm, symbol, qint


def residuals(k, t, symbol, qint):
    """|lhs - rhs| of (5) at tuple t for the two conventions, and |rhs| for the printed one."""
    out = []
    for other in (False, True):
        def s(args):
            v = symbol(*args)
            return v * (-1) ** (sum(args) // 2) if other and v else v

        lhs = math.prod(s([t[x] for x in f]) for f in LHS)
        total = sum(t.values())
        rhs = 0.0
        for x in range(k + 1):
            if (total + x) % 2:
                continue
            u = dict(t, **{"15": x})
            p = math.prod(s([u[y] for y in f]) for f in RHS)
            if p:
                rhs += (-1) ** ((total + x) // 2) * qint(x + 1) * p
        out.append((abs(lhs - rhs), abs(rhs)))
    return out[0][0], out[1][0], out[0][1]


def all_tuples(k, adm):
    """Every tuple with the six outer faces admissible."""
    labels = range(k + 1)
    for j12, j23, j13 in itertools.product(labels, repeat=3):
        if not adm(j12, j23, j13):
            continue
        for j34, j14 in itertools.product(labels, repeat=2):
            if not adm(j13, j34, j14):
                continue
            for j24 in labels:
                if not adm(j12, j24, j14):
                    continue
                for j35, j25 in itertools.product(labels, repeat=2):
                    if not adm(j23, j35, j25):
                        continue
                    for j45 in labels:
                        if adm(j34, j45, j35) and adm(j24, j45, j25):
                            yield dict(zip(NAMES, (j12, j13, j14, j23, j24, j25, j34, j35, j45)))


def sampled_tuples(k, adm, rng, n):
    """n admissible tuples by rejection from uniform labels, face by face (not uniform on the admissible set)."""
    def pick(a, b):
        return rng.choice([c for c in range(k + 1) if adm(a, b, c)])

    found = 0
    while found < n:
        j12, j23, j34 = (rng.randrange(k + 1) for _ in range(3))
        j13 = pick(j12, j23)
        j14 = pick(j13, j34)
        j24 = pick(j12, j14)
        j25, j45 = (rng.randrange(k + 1) for _ in range(2))
        j35 = pick(j34, j45)
        if adm(j23, j35, j25) and adm(j24, j45, j25):
            found += 1
            yield dict(zip(NAMES, (j12, j13, j14, j23, j24, j25, j34, j35, j45)))


def run(cases=((3, None), (6, None), (11, SAMPLES), (16, SAMPLES))):
    checks = []
    for k, n in cases:
        adm, symbol, qint = make(k)
        source = all_tuples(k, adm) if n is None else sampled_tuples(k, adm, random.Random(SEED + k), n)
        count, worst, worst_other, max_rhs = 0, 0.0, 0.0, 0.0
        for t in source:
            a, b, c = residuals(k, t, symbol, qint)
            count, worst, worst_other, max_rhs = count + 1, max(worst, a), max(worst_other, b), max(max_rhs, c)
        stats = {"k": k, "mode": "all" if n is None else "sampled", "tuples": count, "max_abs_diff_printed": worst,
                 "max_abs_diff_other_phase": worst_other, "max_abs_rhs": max_rhs,
                 "ok": worst < TOL and worst_other > 1e-3 and max_rhs > 1e-3}
        checks.append(stats)
        print(stats, flush=True)
    return {"checks": checks, "all_ok": all(s["ok"] for s in checks)}


if __name__ == "__main__":
    doc = run()
    print("all_ok", doc["all_ok"])
    write_result(sys.argv[1], doc, {"samples": SAMPLES, "tolerance": TOL}, seeds=[SEED])
    sys.exit(0 if doc["all_ok"] else 1)
