#!/usr/bin/env python3
"""Round-2 review checks for Math/Proofs/BE-gauge.md (commit ea1e9a4).  Self-contained: own Racah formula (float64), no
repository code.  Labels are twice-spins.  Usage: python r2_check.py"""
import cmath, itertools, math, random
from collections import Counter
from functools import lru_cache


def make(k):
    r = k + 2
    q = lambda n: math.sin(n * math.pi / r) / math.sin(math.pi / r)
    fac = [1.0]
    for n in range(1, k + 2):
        fac.append(fac[-1] * q(n))
    L = range(k + 1)

    def adm(a, b, c):
        return (a + b + c) % 2 == 0 and a + b + c <= 2 * k and abs(a - b) <= c <= a + b

    def tri(a, b, c):
        return math.sqrt(fac[(a + b - c) // 2] * fac[(a - b + c) // 2] * fac[(-a + b + c) // 2] / fac[(a + b + c) // 2 + 1])

    @lru_cache(maxsize=None)
    def six(a, b, c, d, e, f):
        fs = [(a, b, c), (a, e, f), (d, b, f), (d, e, c)]
        if not all(adm(*t) for t in fs):
            return 0.0
        low = [sum(t) // 2 for t in fs]
        up = [(a + b + d + e) // 2, (b + c + e + f) // 2, (a + c + d + f) // 2]
        s = 0.0
        for z in range(max(low), min(up) + 1):
            if z + 1 > k + 1:  # [z+1]! contains [k+2] = 0
                continue
            den = 1.0
            for x in low:
                den *= fac[z - x]
            for x in up:
                den *= fac[x - z]
            s += (-1) ** z * fac[z + 1] / den
        return tri(*fs[0]) * tri(*fs[1]) * tri(*fs[2]) * tri(*fs[3]) * s

    d = [q(n + 1) for n in L]

    def th(a, b, c):  # |theta(abc)| of Taylor-Woodward p.8, arguments twice-spins
        return abs(fac[(a + b - c) // 2] * fac[(a - b + c) // 2] * fac[(-a + b + c) // 2] * fac[(a + b + c) // 2 + 1]
                   / (fac[a] * fac[b] * fac[c]))

    return L, adm, six, d, th


def sg(n2):  # (-1)^(n2/2), n2 must be even
    assert n2 % 2 == 0
    return -1 if (n2 // 2) % 2 else 1


def dg_instance(K, t, F):
    L, adm, six, d, th = K
    i, j, m, k, l, p, q, r, s = t
    lhs = sum(F(i, j, m, k, l, n) * F(p, q, l, n, i, r) * F(r, q, n, k, j, s) for n in L)
    rhs = F(i, j, m, s, p, r) * F(p, q, l, k, m, s)
    return lhs, rhs


def tuples(K):
    L, adm, *_ = K
    for i, j, m, k, l, p, q, r, s in itertools.product(L, repeat=9):
        if adm(i, j, m) and adm(k, l, m) and adm(p, q, l) and adm(p, i, r) and adm(r, j, s) and adm(k, q, s):
            yield i, j, m, k, l, p, q, r, s


def rand_tuple(K, rng):
    L, adm, *_ = K
    k_ = len(L) - 1
    pick = lambda a, b: rng.choice([c for c in L if adm(a, b, c)])
    while True:
        i, j = rng.randint(0, k_), rng.randint(0, k_)
        m = pick(i, j)
        l = rng.randint(0, k_)
        ks = [k for k in L if adm(k, l, m)]
        ps = [(p, q) for p in L for q in L if adm(p, q, l)]
        if not ks:
            continue
        k = rng.choice(ks)
        p, q = rng.choice(ps)
        r = pick(p, i)
        ss = [s for s in L if adm(r, j, s) and adm(k, q, s)]
        if ss:
            return i, j, m, k, l, p, q, r, rng.choice(ss)


def forms(K, t, out):
    L, adm, six, d, th = K
    i, j, m, k, l, p, q, r, s = t

    def F(I, J, M, Kk, Q, N):
        v = six(I, J, M, Kk, Q, N)
        return 0.0 if v == 0 else sg(I + J + Kk + Q) * math.sqrt(d[M] * d[N]) * v

    lhs, rhs = dg_instance(K, t, F)
    out["DG"] = max(out["DG"], abs(lhs - rhs))
    # BE-R under the stated map i->a j->d k->c l->b m->p p->r q->f r->e s->q
    a, dd, c, b, pp, rr, f, e, qq = t
    S9 = a + b + c + dd + e + f + pp + qq + rr
    terms = {x: d[x] * six(a, b, x, c, dd, pp) * six(c, dd, x, e, f, qq) * six(e, f, x, b, a, rr) for x in L}
    Lam = six(qq, pp, rr, a, e, dd) * six(qq, pp, rr, b, f, c)
    ber = sum(sg(S9 + x) * v for x, v in terms.items() if v != 0)
    out["BER"] = max(out["BER"], abs(ber - Lam))
    out["ctl_BER_nosign"] = max(out["ctl_BER_nosign"], abs(sum(terms.values()) - Lam))
    # TV-BE: (ab ac bc ad bd cd ae be ce) through TV = TW points (d,a,b,c,e)=(1..5) and TW->BER map of section 2
    tw = {"j12": a, "j13": dd, "j14": e, "j23": pp, "j24": rr, "j25": b, "j34": qq, "j35": c, "j45": f}
    ab, ac, bc, ad, bd, cd, ae, be, ce = (tw[n] for n in ("j23", "j24", "j34", "j12", "j13", "j14", "j25", "j35", "j45"))

    def tv(phase, wsign):
        tau = lambda *z: (1j) ** (phase * sum(z) % 4) * six(*z)
        left = tau(ab, ac, bc, cd, bd, ad) * tau(ab, ac, bc, ce, be, ae)
        right = sum((-1) ** (x * wsign) * d[x] * tau(ab, ad, bd, x, be, ae) * tau(bc, bd, cd, x, ce, be) * tau(ac, ad, cd, x, ce, ae)
                    for x in L)
        return abs(left - right)

    out["TV"] = max(out["TV"], tv(-1, 1))
    out["ctl_TV_nophase"] = max(out["ctl_TV_nophase"], tv(0, 1))
    out["ctl_TV_nosign_r"] = max(out["ctl_TV_nosign_r"], tv(-1, 0))
    out["ctl_TV_conjugate"] = max(out["ctl_TV_conjugate"], tv(1, 1))
    # section 2, RHS = 0 case: c independent of n and integer on every nonzero left term
    if abs(rhs) < 1e-12:
        c2 = i + j + k + q - m - s  # 2c
        nz = 0
        for n in L:
            if six(i, j, m, k, l, n) * six(p, q, l, n, i, r) * six(r, q, n, k, j, s) != 0:
                nz += 1
                S10 = sum(t) + n
                eL2 = (i + j + k + l) + (p + q + n + i) + (r + q + k + j)  # 2 e_L
                assert c2 % 2 == 0 and S10 % 2 == 0 and eL2 // 2 - S10 // 2 == c2 // 2, (t, n)
        if nz:
            out["rhs0_with_nonzero_left"] += 1
            if not adm(s, p, m):
                out["rhs0_spm_inadmissible"] += 1
    assert (m + p + s) % 2 == 0  # parity follows from (ijm), (pir), (rjs)


KEYS = ["DG", "BER", "TV", "ctl_BER_nosign", "ctl_TV_nophase", "ctl_TV_nosign_r", "ctl_TV_conjugate"]


def fresh():
    o = {x: 0.0 for x in KEYS}
    o.update(rhs0_with_nonzero_left=0, rhs0_spm_inadmissible=0)
    return o


def sym_check(K, rng, N):
    L, adm, six, *_ = K
    worst = 0.0
    n = 0
    while n < N:
        t = tuple(rng.randrange(len(L)) for _ in range(6))
        v = six(*t)
        if v == 0:
            continue
        n += 1
        cols = [(t[0], t[3]), (t[1], t[4]), (t[2], t[5])]
        for perm in itertools.permutations(range(3)):
            for flip in ((0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)):
                c = [cols[x][::-1] if flip[y] else cols[x] for y, x in enumerate(perm)]
                worst = max(worst, abs(six(*[z[0] for z in c], *[z[1] for z in c]) - v))
    return worst


def lemma_G(K, rng):
    """Apply random complex vertex rescalings to F=(A8) and measure the pentagon residual relative to the term size."""
    L, adm, six, d, th = K
    ts = list(tuples(K))
    rand = lambda: cmath.exp(complex(rng.uniform(-.5, .5), rng.uniform(0, 6.3)))
    tab = {key: {} for key in ("symmetric", "cyclic_only", "swap12_only", "ordered")}
    canon = {"symmetric": lambda a, b, c: tuple(sorted((a, b, c))),
             "cyclic_only": lambda a, b, c: min((a, b, c), (b, c, a), (c, a, b)),
             "swap12_only": lambda a, b, c: (min(a, b), max(a, b), c),
             "ordered": lambda a, b, c: (a, b, c)}
    res = {}
    for name, cn in canon.items():
        g = lambda a, b, c: tab[name].setdefault(cn(a, b, c), rand())

        def F(I, J, M, Kk, Q, N):
            v = six(I, J, M, Kk, Q, N)
            if v == 0:
                return 0.0
            return (sg(I + J + Kk + Q) * math.sqrt(d[M] * d[N]) * v) * g(I, J, M) * g(Kk, Q, M) / (g(I, Q, N) * g(Kk, J, N))

        worst = 0.0
        for t in ts:
            lhs, rhs = dg_instance(K, t, F)
            worst = max(worst, abs(lhs - rhs) / max(1.0, abs(lhs), abs(rhs)))
        res[name] = worst
    return res


def raw_pentagon(K, t10):
    """TW p.8: sym = (-1)^(a+b+c+tot)/[x] sqrt|th(abx)th(x c tot)/th(bcy)th(a y tot)| raw.  Invert it, with sym := repository-form
    Racah symbol, and test the pentagon of the raw coefficients as read off Figure 4 (no other input)."""
    L, adm, six, d, th = K

    def M(a, b, x, c, tot, y):
        v = six(a, b, x, c, tot, y)
        if v == 0:
            return 0.0
        return sg(a + b + c + tot) * d[x] * math.sqrt(th(b, c, y) * th(a, y, tot) / (th(a, b, x) * th(x, c, tot))) * v

    j12, j23, j34, j45, j13, j14, j15, j25, j35 = t10
    lhs = M(j12, j23, j13, j35, j15, j25) * M(j13, j34, j14, j45, j15, j35)
    rhs = sum(M(j23, j34, x, j45, j25, j35) * M(j12, x, j14, j45, j15, j25) * M(j12, j23, j13, j34, j14, x) for x in L)
    return abs(lhs - rhs) / max(1.0, abs(lhs))


def raw_tuples(K):
    L, adm, *_ = K
    for t in itertools.product(L, repeat=9):
        j12, j23, j34, j45, j13, j14, j15, j25, j35 = t
        if (adm(j12, j23, j13) and adm(j13, j34, j14) and adm(j14, j45, j15) and adm(j34, j45, j35) and adm(j13, j35, j15)
                and adm(j23, j35, j25) and adm(j12, j25, j15)):
            yield t


if __name__ == "__main__":
    rng = random.Random(39)
    for k in range(1, 6):
        K = make(k)
        o = fresh()
        n = 0
        for t in tuples(K):
            forms(K, t, o)
            n += 1
        w = max(raw_pentagon(K, t) for t in raw_tuples(K))
        print("exhaustive k=%d tuples=%d raw_pentagon=%.1e" % (k, n, w), {a: float("%.3g" % b) for a, b in o.items()}, flush=True)
    for k in (12, 18, 19, 25, 30, 40):
        K = make(k)
        o = fresh()
        for _ in range(400):
            forms(K, rand_tuple(K, rng), o)
        print("random400 k=%d" % k, {a: float("%.3g" % b) for a, b in o.items()}, "S4sym=%.1e" % sym_check(K, rng, 200), flush=True)
    for k in (2, 3, 4):
        print("lemmaG k=%d" % k, {a: float("%.3g" % b) for a, b in lemma_G(make(k), rng).items()}, flush=True)
