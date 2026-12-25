"""Independent exact tests of BE-specialisation.md sections 3-5.

Valuation at v0 (a primitive 2h-th root of unity, h = k+2) is computed in F_p,
p = 1 mod 2h, with v = v0 + eps and truncated eps-series: ord in eps equals the
Phi_{2h}-adic valuation.  Own code; only the last end-to-end comparison uses the
repository's SU2k.sixj (float64).
Usage: PYTHONPATH=src python root_of_unity.py SEED SAMPLES_PER_K k1,k2,... [exhaustive_kmax]
"""
import itertools
import random
import sys
from collections import Counter

from tvtorus.qgroup import SU2k

PREC = 6
rng = random.Random(int(sys.argv[1]))
NS = int(sys.argv[2])
KS = [int(x) for x in sys.argv[3].split(",")]
EXH = int(sys.argv[4]) if len(sys.argv) > 4 else 0

fails, count, pat = Counter(), Counter(), Counter()


def check(name, ok, info=None):
    count[name] += 1
    if not ok:
        fails[name] += 1
        if fails[name] <= 3 and not name.startswith("control"):
            print("FAIL", name, info, flush=True)


def is_prime(n):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


class Field:
    def __init__(self, k):
        h = self.h = k + 2
        self.k, self.N = k, k + 1
        t = (1 << 61) // (2 * h)
        while not is_prime(2 * h * t + 1):
            t += 1
        p = self.p = 2 * h * t + 1
        g = 2
        while True:
            w = pow(g, (p - 1) // (2 * h), p)
            if all(pow(w, d, p) != 1 for d in range(1, 2 * h)):
                break
            g += 1
        self.v0 = w
        self.qc, self.fc = {}, {0: self.const(1)}
        self.ZERO = (10 ** 6, [0] * PREC)
        self.ONE = self.const(1)

    # elements: (ord, [c0..]) with c0 != 0, or ZERO
    def const(self, c):
        return (0, [c % self.p] + [0] * (PREC - 1))

    def norm(self, o, s):
        i = 0
        while i < len(s) and s[i] == 0:
            i += 1
        if i == len(s):
            return self.ZERO
        return (o + i, s[i:] + [0] * i)

    def mul(self, x, y):
        if x is self.ZERO or y is self.ZERO:
            return self.ZERO
        p, a, b = self.p, x[1], y[1]
        return (x[0] + y[0], [sum(a[i] * b[n - i] for i in range(n + 1)) % p for n in range(PREC)])

    def inv(self, x):
        assert x is not self.ZERO
        p, a = self.p, x[1]
        i0 = pow(a[0], p - 2, p)
        out = [i0]
        for n in range(1, PREC):
            out.append(-i0 * sum(a[j] * out[n - j] for j in range(1, n + 1)) % p)
        return (-x[0], out)

    def prod(self, *xs):
        out = self.ONE
        for x in xs:
            out = self.mul(out, x)
        return out

    def add(self, *xs):
        xs = [x for x in xs if x is not self.ZERO]
        if not xs:
            return self.ZERO
        m = min(x[0] for x in xs)
        s = [0] * PREC
        for o, c in xs:
            for i in range(o - m, PREC):
                s[i] = (s[i] + c[i - (o - m)]) % self.p
        return self.norm(m, s)

    def neg(self, x):
        return x if x is self.ZERO else (x[0], [-c % self.p for c in x[1]])

    def sgn(self, n, x):
        return self.neg(x) if n % 2 else x

    def vpow(self, n):
        """(v0+eps)^n as a plain coefficient list."""
        p, v0 = self.p, self.v0
        out, b = [], 1
        for i in range(PREC + 1):
            out.append(b * pow(v0, (n - i) % (p - 1), p) % p)
            b = b * (n - i) % p * pow(i + 1, p - 2, p) % p
        return out

    def qint(self, n):
        if n not in self.qc:
            if n == 0:
                self.qc[n] = self.ZERO
            else:
                def diff(m):
                    s = [(x - y) % self.p for x, y in zip(self.vpow(m), self.vpow(-m))]
                    i = next(i for i, c in enumerate(s) if c)
                    return (i, (s[i:] + [0] * PREC)[:PREC])
                # diff(m) has at most a simple zero, so PREC+1 input terms suffice for PREC-1 digits
                self.qc[n] = self.mul(diff(n), self.inv(diff(1)))
        return self.qc[n]

    def fac(self, n):
        assert n >= 0
        if n not in self.fc:
            self.fc[n] = self.mul(self.fac(n - 1), self.qint(n))
        return self.fc[n]

    def lead(self, x, order=0):
        """coefficient of eps^order; requires ord >= order"""
        if x is self.ZERO or x[0] > order:
            return 0
        assert x[0] == order, ("pole or lower order", x[0], order)
        return x[1][0]


def tri(a, b, c):
    return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0


def run(k, tuples, so):
    f = Field(k)
    N, h, p = f.N, f.h, f.p
    delta = f.qint(h)
    assert delta[0] == 1
    lvl = lambda a, b, c: tri(a, b, c) and a + b + c <= 2 * k
    Dc, Rc = {}, {}

    def D(a, b, c):
        key = (a, b, c)
        if key not in Dc:
            Dc[key] = f.prod(f.fac((a + b - c) // 2), f.fac((a - b + c) // 2), f.fac((b + c - a) // 2),
                             f.inv(f.fac((a + b + c) // 2 + 1)))
        return Dc[key]

    def R(j1, j2, j3, j4, j5, j6):
        key = (j1, j2, j3, j4, j5, j6)
        if key not in Rc:
            F = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
            if not all(tri(*t) for t in F):
                Rc[key] = f.ZERO
            else:
                T = [sum(t) // 2 for t in F]
                Q = [(j1 + j2 + j4 + j5) // 2, (j1 + j3 + j4 + j6) // 2, (j2 + j3 + j5 + j6) // 2]
                terms = []
                for z in range(max(T), min(Q) + 1):
                    den = f.prod(*[f.fac(z - x) for x in T], *[f.fac(x - z) for x in Q])
                    term = f.sgn(z, f.mul(f.fac(z + 1), f.inv(den)))
                    check("O2 term order = [z>=N]", term[0] == (1 if z >= N else 0) and den[0] == 0, (k, key, z))
                    terms.append(term)
                Rc[key] = f.add(*terms)
        return Rc[key]

    for tup in tuples:
        a, b, pp, c, d, e, ff, qq, r = tup
        if not all(lvl(*t) for t in [(a, d, pp), (c, b, pp), (c, ff, qq), (e, d, qq), (e, a, r), (b, ff, r)]):
            continue
        pat["tuples"] += 1
        S9 = sum(tup)
        xfaces = [(a, b), (c, d), (e, ff)]
        sums = lambda x: [(R(a, b, x, c, d, pp), (0, 1)), (R(c, d, x, e, ff, qq), (1, 2)), (R(e, ff, x, b, a, r), (2, 0))]
        xs = [x for x in range(2 * k + 1) if all(tri(u, w, x) for u, w in xfaces)]
        viol = {x: tuple(int(u + w + x > 2 * k) for u, w in xfaces) for x in xs}
        T, lead, X3 = {}, {}, []
        for x in xs:
            Ds = [D(u, w, x) for u, w in xfaces]
            Rs = sums(x)
            for (u, w), Dv, vi in zip(xfaces, Ds, viol[x]):
                check("O1 ord D", Dv[0] == -vi, (k, tup, x))
            for Rv, fs in Rs:
                if viol[x][fs[0]] or viol[x][fs[1]]:
                    check("O3 ord R>=1", Rv[0] >= 1, (k, tup, x))
                else:
                    check("O3 ord R>=0", Rv[0] >= 0, (k, tup, x))
            t = f.sgn((S9 + x) // 2, f.prod(f.qint(x + 1), *Ds, *[Rv for Rv, _ in Rs]))
            V = sum(viol[x])
            pat[f"pattern{viol[x]}"] += 1
            check("O4 orders", t[0] >= (1 if V in (1, 2) else 0), (k, tup, x))
            T[x] = t
            lead[x] = f.lead(t)
            if V == 3:
                X3.append(x)
        # level-k terms
        level = [x for x in xs if x <= k and all(lvl(u, w, x) for u, w in xfaces)]
        check("O5 V=0 iff level admissible", level == [x for x in xs if sum(viol[x]) == 0], (k, tup))
        # pairing
        for x in X3:
            x2 = 2 * N - x
            check("Lemma I", x2 in X3, (k, tup, x))
            if x == N:
                pat["fixed point x=N"] += 1
                check("fixed point T=0", lead[x] == 0, (k, tup, x))
            if lead[x]:
                pat["nonzero X3 term"] += 1
            check("Lemma Pair", (lead[x] + lead[x2]) % p == 0, (k, tup, x))
            if x != N and lead[x]:
                check("control: T(x')=+T(x)", lead[x] == lead[x2], None)
        check("X3 sum zero", sum(lead[x] for x in X3) % p == 0, (k, tup))
        if X3:
            pat["tuples with X3"] += 1
            if len(X3) > 1 and any(lead[x] for x in X3):
                pat["tuples with nonzero X3 pairs"] += 1
        # RF and Lemma D, whenever the two x-faces of a sum are violated (third face arbitrary)
        for x in xs:
            x2 = 2 * N - x
            Rs = None
            for idx in range(3):
                fs = [(0, 1), (1, 2), (2, 0)][idx]
                if not (viol[x][fs[0]] and viol[x][fs[1]]):
                    continue
                Ds_x, Ds_x2 = [], []
                for i in fs:
                    u, w = xfaces[i]
                    check("Lemma I face", tri(u, w, x2) and u + w + x2 > 2 * k, (k, tup, x))
                    s = (u + w + x) // 2
                    sig = s - N
                    Dst = f.lead(f.mul(delta, D(u, w, x)))
                    formula = f.mul(f.prod(f.fac((u + w - x) // 2), f.fac((u - w + x) // 2), f.fac((w - u + x) // 2)),
                                    f.inv(f.mul(f.fac(N), f.fac(sig))))
                    check("D* formula", Dst == (-1) ** sig * f.lead(formula) % p, (k, tup, x))
                    Dst2 = f.lead(f.mul(delta, D(u, w, x2)))
                    check("Lemma D", Dst2 * Dst % p == (-1) ** ((u + w - N) % 2) % p, (k, tup, x))
                    Ds_x.append(((-1) ** sig, Dst))
                Dbar = 1
                for sgn_, Dst in Ds_x:
                    Dbar = Dbar * sgn_ * Dst % p
                R1 = f.lead(f.mul(sums(x)[idx][0], f.inv(delta)))
                R2 = f.lead(f.mul(sums(x2)[idx][0], f.inv(delta)))
                check(f"Lemma RF sum{idx+1}", R2 == Dbar * R1 % p, (k, tup, x))
                if R1:
                    check("control: RF without Dbar", R2 == R1, None)
                if x > x2 or x > k:
                    pat["RF with x>N"] += 1
        # right side and (BE-R)
        lhs_level = sum(lead[x] for x in level) % p
        lhs_all = f.add(*T.values())
        if tri(qq, pp, r):
            rhsv = f.prod(D(qq, pp, r), R(qq, pp, r, a, e, d), R(qq, pp, r, b, ff, c))
            if qq + pp + r > 2 * k:
                pat["middle violated"] += 1
                check("middle violated: ord D=-1, R>=1", D(qq, pp, r)[0] == -1
                      and R(qq, pp, r, a, e, d)[0] >= 1 and R(qq, pp, r, b, ff, c)[0] >= 1, (k, tup))
                rhs = 0
                check("middle violated: rhs->0", f.lead(rhsv) == 0, (k, tup))
                if level:
                    pat["middle violated with level terms"] += 1
            else:
                rhs = f.lead(rhsv)
        else:
            rhsv, rhs = f.ZERO, 0
            pat["middle inadmissible"] += 1
        check("(C) at v0 (limit of totals)", f.lead(lhs_all) == f.lead(rhsv), (k, tup))
        check("(BE-R) radicals cleared", lhs_level == rhs, (k, tup))
        if rhs:
            pat["nonzero rhs"] += 1
            check("control: drop sign (S9+x)/2",
                  sum(lead[x] * (-1) ** (((S9 + x) // 2) % 2) for x in level) % p == rhs, None)
        if any(lead[x] for x in X3):
            check("control: include only half of X3",
                  (lhs_level + sum(lead[x] for x in X3 if x < N)) % p == rhs, None)
        # end to end with the repository's symbol (positive square roots, level zero conventions)
        if so is not None and rng.random() < so[1]:
            s = so[0]
            L_ = sum((-1) ** (((S9 + x) // 2) % 2) * s.qint(x + 1) * s.sixj(a, b, x, c, d, pp)
                     * s.sixj(c, d, x, e, ff, qq) * s.sixj(e, ff, x, b, a, r)
                     for x in range(k + 1) if (S9 + x) % 2 == 0)
            R_ = s.sixj(qq, pp, r, a, e, d) * s.sixj(qq, pp, r, b, ff, c)
            check("(BE-R) repo sixj float", abs(L_ - R_) < 1e-7 * max(1, abs(R_)), (k, tup, L_, R_))


def sample(k):
    """labels concentrated on boundary and middle values"""
    pool = [0, 1, 2, k - 2, k - 1, k, k, k - 1, k // 2, k // 2 + 1, (k + 1) // 2]
    mode = rng.choice(["edge", "mix", "high", "uni"])

    def lab():
        if mode == "edge":
            return rng.choice(pool)
        if mode == "mix":
            return rng.choice(pool) if rng.random() < 0.6 else rng.randrange(k + 1)
        if mode == "high":
            return rng.randrange(k // 2, k + 1)
        return rng.randrange(k + 1)

    def third(u, w):
        opts = [z for z in range(abs(u - w), min(u + w, 2 * k - u - w) + 1, 2)]
        if not opts:
            return None
        return rng.choice([opts[0], opts[-1], opts[-1], rng.choice(opts)])

    while True:
        a, b, c, d, e, ff = [lab() for _ in range(6)]
        pp = [z for z in range(k + 1) if tri(a, d, z) and tri(c, b, z) and a + d + z <= 2 * k and c + b + z <= 2 * k]
        qq = [z for z in range(k + 1) if tri(c, ff, z) and tri(e, d, z) and c + ff + z <= 2 * k and e + d + z <= 2 * k]
        rr = [z for z in range(k + 1) if tri(e, a, z) and tri(b, ff, z) and e + a + z <= 2 * k and b + ff + z <= 2 * k]
        if pp and qq and rr:
            ch = lambda o: rng.choice([o[0], o[-1], rng.choice(o)])
            return (a, b, ch(pp), c, d, e, ff, ch(qq), ch(rr))


for k in range(0, EXH + 1):
    run(k, itertools.product(range(k + 1), repeat=9) if k <= 2 else
        (sample(k) for _ in range(20000)), (SU2k(k), 0.02) if k >= 1 else None)
    print("done exhaustive-range k", k, flush=True)
for k in KS:
    run(k, [sample(k) for _ in range(NS)], (SU2k(k), 0.15))
    print("done k", k, flush=True)

print("checks:")
for n in sorted(count):
    print(f"  {n}: {count[n]} tested, {fails[n]} mismatches")
print("coverage:", dict(sorted(pat.items())))
