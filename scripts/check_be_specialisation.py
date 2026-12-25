#!/usr/bin/env python
"""Exact checks for Math/Proofs/BE-specialisation.md (issue #38).

The mathematics is independent of tvtorus (only its provenance writer is
used): everything is built here from the Racah sum.  v is a
formal variable, [n] = (v^n - v^-n)/(v - v^-1), labels are twice-spins and
h = k + 2.  "ord" is the order of vanishing at a primitive 2h-th root of unity,
i.e. the Phi_{2h}(v)-adic valuation, computed exactly over Z[v] (python-flint).

Usage: check_be_specialisation.py OUT.json [--quick]
Exit status 1 if a check fails or a negative control does not fail.
"""
import itertools
import json
import random
import sys
from collections import Counter
from functools import lru_cache

from flint import fmpz_poly
from mpmath import mp, mpf

from tvtorus.provenance import write_result


# ---------------------------------------------------------------- arithmetic
@lru_cache(None)
def cyclo(d):
    p = fmpz_poly([-1] + [0] * (d - 1) + [1])
    for e in range(1, d):
        if d % e == 0:
            p //= cyclo(e)
    return p


@lru_cache(None)
def qint(n):
    """[n] for n >= 1 as (v-power, {d: exponent of Phi_d})."""
    return 1 - n, tuple(d for d in range(3, 2 * n + 1) if (2 * n) % d == 0)


@lru_cache(None)
def qfact(n):
    s, c = 0, Counter()
    for m in range(1, n + 1):
        a, ds = qint(m)
        s += a
        c.update(ds)
    return s, c


class Mono:
    """sign * v^s * prod Phi_d^e."""

    def __init__(self, sign=1, s=0, c=None):
        self.sign, self.s, self.c = sign, s, Counter() if c is None else c

    def times(self, other, power=1):
        c = Counter(self.c)
        for d, e in other.c.items():
            c[d] += power * e
        return Mono(self.sign * other.sign ** (power % 2), self.s + power * other.s, c)

    def fact(self, n, power=1):
        s, c = qfact(n)
        return self.times(Mono(1, s, c), power)

    def num(self, n):
        """Multiply by [n], n != 0."""
        s, ds = qint(abs(n))
        return self.times(Mono(1 if n > 0 else -1, s, Counter(ds)))


class Val:
    """common * poly, with common a Mono of sign +1 and poly in Z[v]."""

    def __init__(self, monos=()):
        monos = list(monos)
        if not monos:
            self.m, self.p = Mono(), fmpz_poly([])
            return
        keys = set().union(*(x.c for x in monos))
        low = Counter({d: min(x.c[d] for x in monos) for d in keys})
        smin = min(x.s for x in monos)
        total = fmpz_poly([])
        for x in monos:
            p = fmpz_poly([0] * (x.s - smin) + [x.sign])
            for d in keys:
                if x.c[d] > low[d]:
                    p *= cyclo(d) ** (x.c[d] - low[d])
            total += p
        self.m, self.p = Mono(1, smin, low), total

    @staticmethod
    def raw(m, p):
        out = Val()
        out.m, out.p = m, p
        return out

    def __mul__(self, other):
        if isinstance(other, Mono):
            sign = other.sign
            return Val.raw(self.m.times(Mono(1, other.s, other.c)), self.p * sign)
        return Val.raw(self.m.times(other.m), self.p * other.p)

    def __add__(self, other):
        if self.p == 0:
            return other
        if other.p == 0:
            return self
        keys = set(self.m.c) | set(other.m.c)
        low = Counter({d: min(self.m.c[d], other.m.c[d]) for d in keys})
        smin = min(self.m.s, other.m.s)
        total = fmpz_poly([])
        for x in (self, other):
            p = x.p * fmpz_poly([0] * (x.m.s - smin) + [1])
            for d in keys:
                if x.m.c[d] > low[d]:
                    p *= cyclo(d) ** (x.m.c[d] - low[d])
            total += p
        return Val.raw(Mono(1, smin, low), total)

    def __neg__(self):
        return Val.raw(self.m, -self.p)

    def __sub__(self, other):
        return self + (-other)

    def is_zero(self):
        return self.p == 0

    def ord(self, h):
        if self.p == 0:
            return 10 ** 9
        phi, p, n = cyclo(2 * h), self.p, 0
        while True:
            quo, rem = divmod(p, phi)
            if rem != 0:
                return self.m.c[2 * h] + n
            p, n = quo, n + 1


def total(values):
    out = Val()
    for x in values:
        out = out + x
    return out


# ------------------------------------------------------------------ 6j data
def tri(a, b, c):
    """Classical triangle condition with parity (twice-spins)."""
    return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0


def level(a, b, c, k):
    return tri(a, b, c) and a + b + c <= 2 * k


def faces(j):
    a, b, c, d, e, f = j
    return [(a, b, c), (a, e, f), (d, b, f), (d, e, c)]


@lru_cache(maxsize=200000)
def racah(j):
    """R{j1 j2 j3; j4 j5 j6}: the Racah sum without the four Delta factors."""
    if not all(tri(*t) for t in faces(j)):
        return Val()
    a, b, c, d, e, f = j
    T = [sum(t) // 2 for t in faces(j)]
    Q = [(a + b + d + e) // 2, (a + c + d + f) // 2, (b + c + e + f) // 2]
    terms = []
    for z in range(max(T), min(Q) + 1):
        m = Mono((-1) ** z).fact(z + 1)
        for t in T:
            m = m.fact(z - t, -1)
        for q in Q:
            m = m.fact(q - z, -1)
        terms.append(m)
    return Val(terms)


def delta2(a, b, c):
    """Delta(a,b,c)^2 for a classically admissible triple."""
    return (Mono().fact((a + b - c) // 2).fact((a - b + c) // 2)
            .fact((-a + b + c) // 2).fact((a + b + c) // 2 + 1, -1))


def six_of(L):
    a, b, p, c, d, e, f, q, r = L
    return [(a, d, p), (c, b, p), (c, f, q), (e, d, q), (e, a, r), (b, f, r)]


def xfaces(L, x):
    a, b, p, c, d, e, f, q, r = L
    return [(a, b, x), (c, d, x), (e, f, x)]


def xrange_(L):
    """All classically admissible summation labels (no level condition)."""
    top = min(t[0] + t[1] for t in xfaces(L, 0))
    return [x for x in range(0, top + 1) if all(tri(*t) for t in xfaces(L, x))]


def term(L, x, phase=True):
    """One summand of (C); phase=False drops (-1)^{(S9+x)/2} (negative control)."""
    a, b, p, c, d, e, f, q, r = L
    m = Mono((-1) ** ((sum(L) + x) // 2) if phase else 1).num(x + 1)
    for t in xfaces(L, x):
        m = m.times(delta2(*t))
    return (racah((a, b, x, c, d, p)) * racah((c, d, x, e, f, q)) * racah((e, f, x, b, a, r))) * m


def rhs(L):
    a, b, p, c, d, e, f, q, r = L
    if not tri(q, p, r):
        return Val()
    return racah((q, p, r, a, e, d)) * racah((q, p, r, b, f, c)) * delta2(q, p, r)


# ------------------------------------------------------------------ generic v
def check_generic(labels_max, fails, counts):
    """(C) as an identity of rational functions, and its sign-free control."""
    n = control = middle = 0
    rng = range(labels_max + 1)
    for L in itertools.product(rng, repeat=9):
        if not all(tri(*t) for t in six_of(L)):
            continue
        xs = xrange_(L)
        right = rhs(L)
        n += 1
        middle += not tri(L[7], L[2], L[8])
        if not (total(term(L, x) for x in xs) - right).is_zero():
            fails.append(("C", L))
        if control < 50 and not (total(term(L, x, phase=False) for x in xs) - right).is_zero():
            control += 1
    counts["C_generic"] = {"labels_max": labels_max, "tuples": n,
                           "middle_face_not_classical": middle,
                           "control_no_phase_detected": control}
    if control == 0:
        fails.append(("control", "C without phase never failed"))


def check_recursion(labels_max, fails, counts):
    """[n][b+1] R = [x+1][y+1] R+ + [s+1][w+1] R-  (note, Lemma 4)."""
    n = control = 0
    for a, b, c, d, g, e in itertools.product(range(labels_max + 1), repeat=6):
        if a < 1 or not (tri(a, b, e) and tri(e, c, d) and tri(b, c, g) and tri(a, g, d)):
            continue
        nn = (a + d - g) // 2
        if nn == 0:
            continue
        x, y, w = (b + e - a) // 2, (b + g - c) // 2, (c + g - b) // 2
        s = (a + b + e) // 2
        lhs = racah((a, b, e, c, d, g)) * Mono().num(nn).num(b + 1)
        plus = racah((a - 1, b + 1, e, c, d, g + 1)) * Mono().num(x + 1).num(y + 1)
        minus = Val() if b == 0 else racah((a - 1, b - 1, e, c, d, g + 1)) * Mono().num(s + 1).num(w + 1)
        n += 1
        if not (lhs - plus - minus).is_zero():
            fails.append(("recursion", (a, b, c, d, g, e)))
        if not (lhs - plus + minus).is_zero():
            control += 1
    counts["recursion"] = {"labels_max": labels_max, "tuples": n, "control_flipped_sign_detected": control}
    if control == 0:
        fails.append(("control", "recursion with flipped sign never failed"))


# Theorem R against coupling coefficients computed from the U_q(sl2) vectors.
def check_coupling(labels_max, fails, counts):
    mp.dps = 60
    v = mpf("1.37")

    def q(n):
        return (v ** n - v ** -n) / (v - 1 / v)

    fact = [mpf(1)]
    for m in range(1, 8 * labels_max + 4):
        fact.append(fact[-1] * q(m))

    def cg(a, b, e):
        n = (a + b - e) // 2
        return {(i, n - i): (-1) ** i * v ** (i * (a - e - 1 - i)) * fact[a - i] * fact[b - n + i]
                / (fact[i] * fact[n - i]) for i in range(n + 1)}

    def lower(vec, dims):
        out = {}
        for idx, co in vec.items():
            weight = mpf(1)
            for s, top in enumerate(dims):
                if idx[s] < top:
                    key = idx[:s] + (idx[s] + 1,) + idx[s + 1:]
                    out[key] = out.get(key, 0) + co * weight
                weight *= v ** -(top - 2 * idx[s])
        return out

    def couple(outer, inner, dims, inner_first):
        powers = [inner]
        top = max(i if inner_first else j for i, j in outer)
        for _ in range(top):
            powers.append(lower(powers[-1], dims))
        out = {}
        for (i, j), co in outer.items():
            m, other = (i, j) if inner_first else (j, i)
            for key, val in powers[m].items():
                full = key + (other,) if inner_first else (other,) + key
                out[full] = out.get(full, 0) + co * val
        return out

    def norm(i, a):
        return v ** (-i * (a - i + 1)) * fact[i] * fact[a] / fact[a - i]

    def pair(x, y, dims):
        s = mpf(0)
        for key, co in x.items():
            if key in y:
                for t, i in enumerate(key):
                    co *= norm(i, dims[t])
                s += co * y[key]
        return s

    def d2(a, b, c):
        return (fact[(a + b - c) // 2] * fact[(a - b + c) // 2] * fact[(b + c - a) // 2]
                / fact[(a + b + c) // 2 + 1])

    def vert(x, y, z):
        n = (x + y - z) // 2
        return v ** (-n * (y - n + 1)) * fact[(x - y + z) // 2] * fact[y - n]

    def rs(a, b, e, c, d, g):
        T = [(a + b + e) // 2, (a + d + g) // 2, (c + b + g) // 2, (c + d + e) // 2]
        Q = [(a + b + c + d) // 2, (a + e + c + g) // 2, (b + e + d + g) // 2]
        s = mpf(0)
        for z in range(max(T), min(Q) + 1):
            den = mpf(1)
            for t in T:
                den *= fact[z - t]
            for u in Q:
                den *= fact[u - z]
            s += (-1) ** z * fact[z + 1] / den
        return s

    n = control = 0
    worst = mpf(0)
    for a, b, c, d, g, e in itertools.product(range(labels_max + 1), repeat=6):
        if not (tri(a, b, e) and tri(e, c, d) and tri(b, c, g) and tri(a, g, d)):
            continue
        dims = (a, b, c)
        left = couple(cg(e, c, d), cg(a, b, e), (a, b), True)
        right = couple(cg(a, g, d), cg(b, c, g), (b, c), False)
        direct = pair(left, right, dims) / pair(right, right, dims)
        hat = (-1) ** ((a + b + c + d) // 2) * q(g + 1) * d2(a, g, d) * d2(b, c, g) * rs(a, b, e, c, d, g)
        formula = hat * vert(a, b, e) * vert(e, c, d) / (vert(a, g, d) * vert(b, c, g))
        worst = max(worst, abs(direct - formula) / max(1, abs(direct)))
        control += abs(direct - hat) / max(1, abs(direct)) > mpf("1e-20")
        n += 1
    counts["theorem_R"] = {"labels_max": labels_max, "tuples": n, "v": "1.37", "dps": 60,
                           "max_relative_difference": mp.nstr(worst, 3),
                           "control_no_vertex_factors_detected": control}
    if worst > mpf("1e-45") or control == 0:
        fails.append(("theorem_R", mp.nstr(worst, 3)))


# ---------------------------------------------------------------- level k
def check_level(k, fails, counts, sample=None, seed=0):
    h, N = k + 2, k + 1
    c = Counter()
    seen_rf = set()

    def bad(name, L, x=None):
        fails.append((name, k, L, x))

    def tuples():
        if sample is None:
            for L in itertools.product(range(k + 1), repeat=9):
                if all(level(*t, k) for t in six_of(L)):
                    yield L
        else:
            rnd = random.Random(seed + k)
            got = 0
            while got < sample:
                # bias towards the extremes so that all three faces can violate
                L = [rnd.choice([rnd.randint(0, k), rnd.randint(max(0, k - 2), k), rnd.randint(0, min(2, k))])
                     for _ in range(9)]
                if all(level(*t, k) for t in six_of(L)):
                    got += 1
                    yield tuple(L)

    for L in tuples():
        c["tuples"] += 1
        a, b, p, cc, d, e, f, q, r = L
        xs = xrange_(L)
        T = {x: term(L, x) for x in xs}
        V = {x: sum(t[0] + t[1] + t[2] > 2 * k for t in xfaces(L, x)) for x in xs}
        for x in xs:
            if x > 2 * k or (x > k and V[x] != 3):
                bad("range", L, x)
            for t in xfaces(L, x):
                want = -1 if sum(t) > 2 * k else 0
                if delta2(*t).c[2 * h] != want:
                    bad("ord_delta", L, x)
                c["delta_faces"] += 1
            for j, fs in (((a, b, x, cc, d, p), (0, 1)), ((cc, d, x, e, f, q), (1, 2)), ((e, f, x, b, a, r), (2, 0))):
                if any(sum(xfaces(L, x)[i]) > 2 * k for i in fs) and racah(j).ord(h) < 1:
                    bad("ord_R", L, x)
            o = T[x].ord(h)
            c["terms_V%d" % V[x]] += 1
            if V[x] in (1, 2):
                if o < 1:
                    bad("one_or_two", L, x)
            elif o < 0:
                bad("pole", L, x)
        three = [x for x in xs if V[x] == 3]
        for x in three:
            y = 2 * N - x
            if y not in three:
                bad("symmetric_range", L, x)
                continue
            if x == N:
                c["fixed_points"] += 1
                if T[x].ord(h) < 1:
                    bad("fixed_point", L, x)
                continue
            c["pair_members"] += 1
            if (T[x] + T[y]).ord(h) < 1:
                bad("pair", L, x)
            if (T[x] - T[y]).ord(h) < 1:
                c["control_wrong_pair_sign_detected"] += 1
            wrong = y + 2
            if wrong in three and (T[x] + T[wrong]).ord(h) < 1:
                c["control_wrong_partner_detected"] += 1
            # reflection identity R(2N-x) = Dbar R(x), after dividing by [h]
            for (A, B, C_, D, P) in ((a, b, cc, d, p), (cc, d, e, f, q), (e, f, b, a, r)):
                key = (A, B, x, C_, D, P)
                if key in seen_rf:
                    continue
                seen_rf.add(key)
                dbar = Mono()
                for s, t in ((A, B), (C_, D)):
                    dbar = dbar.fact((s + t - x) // 2).fact((s - t + x) // 2).fact((t - s + x) // 2)
                    dbar = dbar.fact(N, -1).fact((s + t + x) // 2 - N, -1)
                Rx, Ry = racah((A, B, x, C_, D, P)), racah((A, B, y, C_, D, P))
                c["reflections"] += 1
                if (Ry - Rx * dbar).ord(h) < 2:
                    bad("reflection", key)
                if (Ry - Rx).ord(h) < 2:
                    c["control_no_Dbar_detected"] += 1
        # level-k (BE-R) with radicals cleared, and the limit of the generic sum
        mid = level(q, p, r, k)
        c["middle_violates_level" if tri(q, p, r) and not mid else "middle_other"] += 1
        right = rhs(L)
        lev = total(T[x] for x in xs if V[x] == 0)
        if (lev - (right if mid else Val())).ord(h) < 1:
            bad("BE_level", L)
        if not mid and right.ord(h) < 1:
            bad("middle_rhs_limit", L)
        dropped = total(T[x] for x in xs if V[x] != 0)
        if dropped.ord(h) < 1:
            bad("dropped_terms", L)
    counts["level_k%d" % k] = dict(c, mode="all" if sample is None else "random sample", seed=seed)


def main(out, quick):
    fails, counts = [], {}
    check_generic(2 if quick else 3, fails, counts)
    check_recursion(5 if quick else 8, fails, counts)
    check_coupling(3 if quick else 5, fails, counts)
    for k in (1, 2, 3) if quick else (1, 2, 3, 4):
        check_level(k, fails, counts)
    if not quick:
        for k in (5, 6, 7, 8):
            check_level(k, fails, counts, sample=600)
    for name in ("control_wrong_pair_sign_detected", "control_wrong_partner_detected", "control_no_Dbar_detected"):
        if not sum(v.get(name, 0) for v in counts.values()):
            fails.append(("control", name))
    res = {"script": "scripts/check_be_specialisation.py", "quick": quick,
           "checks": counts, "n_failures": len(fails), "first_failures": [str(x) for x in fails[:10]]}
    write_result(out, res, {"quick": quick}, seeds=[] if quick else [5, 6, 7, 8])
    print(json.dumps(res, indent=1, sort_keys=True))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--quick" in sys.argv[2:]))
