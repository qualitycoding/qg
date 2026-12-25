"""Independent tests at generic v of BE-specialisation.md sections 1, 2 and 4 (Sears).

Own code; nothing imported from the repository.  Arithmetic is exact, either at a
random point of F_p (p = 2^61-1) or at the rational point v = 7/3 (Fraction).
Usage: python generic_v.py {mod|frac} LMAX [seed]
"""
import itertools
import random
import sys
from collections import Counter
from fractions import Fraction

MODE, LMAX = sys.argv[1], int(sys.argv[2])
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
P = (1 << 61) - 1


class Fp:
    __slots__ = ("x",)

    def __init__(s, x):
        s.x = x % P

    def __add__(s, o):
        return Fp(s.x + (o.x if isinstance(o, Fp) else o))
    __radd__ = __add__

    def __neg__(s):
        return Fp(-s.x)

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return Fp(o - s.x)

    def __mul__(s, o):
        return Fp(s.x * (o.x if isinstance(o, Fp) else o))
    __rmul__ = __mul__

    def __truediv__(s, o):
        o = o if isinstance(o, Fp) else Fp(o)
        assert o.x, "division by zero"
        return Fp(s.x * pow(o.x, P - 2, P))

    def __rtruediv__(s, o):
        return Fp(o) / s

    def __pow__(s, n):
        return Fp(pow(s.x, n, P))

    def __eq__(s, o):
        return s.x == (o.x if isinstance(o, Fp) else o % P)

    def __repr__(s):
        return f"Fp({s.x})"


v = Fp(rng.randrange(2, P - 1)) if MODE == "mod" else Fraction(7, 3)
ONE = v ** 0
ZERO = ONE - ONE


def vp(n):
    return v ** n


def q(n):
    return (vp(n) - vp(-n)) / (v - ONE / v)


_f = [ONE]


def fac(n):
    assert n >= 0
    while len(_f) <= n:
        _f.append(_f[-1] * q(len(_f)))
    return _f[n]


def ifac(n):
    return ZERO if n < 0 else ONE / fac(n)


def sg(n):
    return -ONE if n % 2 else ONE


def tri(a, b, c):
    return min(a, b, c) >= 0 and abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0


fails = Counter()
count = Counter()


def check(name, ok, info=None):
    count[name] += 1
    if not ok:
        fails[name] += 1
        if fails[name] <= 3:
            print("FAIL", name, info)


def D(a, b, c):
    return fac((a + b - c) // 2) * fac((a - b + c) // 2) * fac((b + c - a) // 2) / fac((a + b + c) // 2 + 1)


def faces(j):
    j1, j2, j3, j4, j5, j6 = j
    return [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]


_R = {}


def R(*j):
    if j not in _R:
        F = faces(j)
        if not all(tri(*t) for t in F):
            _R[j] = ZERO
        else:
            j1, j2, j3, j4, j5, j6 = j
            T = [sum(t) // 2 for t in F]
            Q = [(j1 + j2 + j4 + j5) // 2, (j1 + j3 + j4 + j6) // 2, (j2 + j3 + j5 + j6) // 2]
            tot = ZERO
            for z in range(max(T), min(Q) + 1):
                t = sg(z) * fac(z + 1)
                for x in T:
                    t *= ifac(z - x)
                for x in Q:
                    t *= ifac(x - z)
                tot += t
            _R[j] = tot
    return _R[j]


# ---------------- modules: sparse vectors {index tuple: coefficient} --------
def F_tensor(vec, weights):
    """Action of F on V_{w0} x V_{w1} x ... by the iterated coproduct."""
    out = {}
    for idx, c in vec.items():
        pref = ONE  # product of K^{-1} on the factors to the left
        for p, (i, a) in enumerate(zip(idx, weights)):
            if i + 1 <= a:
                key = idx[:p] + (i + 1,) + idx[p + 1:]
                out[key] = out.get(key, ZERO) + c * pref
            pref *= vp(-(a - 2 * i))
    return out


def E_tensor(vec, weights):
    out = {}
    for idx, c in vec.items():
        for p, (i, a) in enumerate(zip(idx, weights)):
            if i >= 1:
                pref = ONE
                for r in range(p + 1, len(idx)):
                    pref *= vp(weights[r] - 2 * idx[r])
                key = idx[:p] + (i - 1,) + idx[p + 1:]
                out[key] = out.get(key, ZERO) + c * q(i) * q(a - i + 1) * pref
    return out


def C(a, b, e, i, j):
    return sg(i) * vp(i * (a - e - 1 - i)) * fac(a - i) * fac(b - j) / (fac(i) * fac(j))


_phi = {}


def phi(a, b, e):
    if (a, b, e) not in _phi:
        n = (a + b - e) // 2
        _phi[a, b, e] = {(i, n - i): C(a, b, e, i, n - i) for i in range(n + 1)}
    return _phi[a, b, e]


_im = {}


def img(a, b, e):
    """[F^m Phi^{ab}_e for m = 0..e]."""
    if (a, b, e) not in _im:
        out = [phi(a, b, e)]
        for _ in range(e):
            out.append(F_tensor(out[-1], (a, b)))
        _im[a, b, e] = out
    return _im[a, b, e]


def add(out, key, val):
    out[key] = out.get(key, ZERO) + val


def L_vec(a, b, c, d, e):
    out = {}
    I = img(a, b, e)
    for (m, k), x in phi(e, c, d).items():
        for (i, j), y in I[m].items():
            add(out, (i, j, k), x * y)
    return out


def R_vec(a, b, c, d, g):
    out = {}
    I = img(b, c, g)
    for (i, m), x in phi(a, g, d).items():
        for (j, k), y in I[m].items():
            add(out, (i, j, k), x * y)
    return out


def solve(cols, target):
    keys = sorted(set(target).union(*cols))
    M = [[col.get(k, ZERO) for col in cols] + [target.get(k, ZERO)] for k in keys]
    r = 0
    for c in range(len(cols)):
        piv = next(i for i in range(r, len(M)) if not M[i][c] == ZERO)
        M[r], M[piv] = M[piv], M[r]
        inv = ONE / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and not M[i][c] == ZERO:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    assert all(M[i][-1] == ZERO for i in range(r, len(M))), "target not in span"
    return [M[i][-1] for i in range(len(cols))]


def channel(a, b, c, d):
    es = [e for e in range(abs(a - b), a + b + 1, 2) if tri(e, c, d)]
    gs = [g for g in range(abs(b - c), b + c + 1, 2) if tri(a, g, d)]
    return es, gs


_M = {}


def M(a, b, c, d):
    """{(g, e): M_ge} computed from the coupling vectors by linear algebra."""
    if (a, b, c, d) not in _M:
        es, gs = channel(a, b, c, d)
        cols = [R_vec(a, b, c, d, g) for g in gs]
        out = {}
        for e in es:
            for g, x in zip(gs, solve(cols, L_vec(a, b, c, d, e))):
                out[g, e] = x
        _M[a, b, c, d] = out
    return _M[a, b, c, d]


def nu(x, y, z):
    n = (x + y - z) // 2
    return vp(-n * (y - n + 1)) * fac(x - n) * fac(y - n)


def Pf(a, b, c, d, e, g):
    return (sg((a + b + c + d) // 2) * q(g + 1) * D(a, g, d) * D(b, c, g)
            * nu(a, b, e) * nu(e, c, d) / (nu(a, g, d) * nu(b, c, g)))


L = range(LMAX + 1)

# section 1: highest weight, commutation, F^{e+1} Phi = 0
for a, b in itertools.product(L, L):
    for e in range(abs(a - b), a + b + 1, 2):
        check("sec1 E Phi=0", all(x == ZERO for x in E_tensor(phi(a, b, e), (a, b)).values()), (a, b, e))
        I = img(a, b, e)
        check("sec1 F^{e+1}Phi=0", all(x == ZERO for x in F_tensor(I[e], (a, b)).values()), (a, b, e))
        for m in range(1, e + 1):
            lhs = E_tensor(I[m], (a, b))
            keys = set(lhs) | set(I[m - 1])
            check("sec1 E F^m Phi", all(lhs.get(k, ZERO) == q(m) * q(e - m + 1) * I[m - 1].get(k, ZERO) for k in keys))

# Theorem R with all intermediate formulas
for a, b, c, d in itertools.product(L, repeat=4):
    es, gs = channel(a, b, c, d)
    for (g, e), val in M(a, b, c, d).items():
        t = (a, b, c, d, g, e)
        check("Theorem R", val == Pf(a, b, c, d, e, g) * R(a, b, e, c, d, g), t)
        check("control: Theorem R without nu (mismatches expected)",
              val == sg((a + b + c + d) // 2) * q(g + 1) * D(a, g, d) * D(b, c, g) * R(a, b, e, c, d, g), t)
        if a == 0:
            check("2.1", val == fac(b) / fac(d), t)
        if g == a + d:
            n1, m, I = (a + b - e) // 2, (b + c - g) // 2, (e + c - d) // 2
            x = b - n1
            coef = C(e, c, d, a - n1, m) * C(a, b, e, n1, 0) / (C(a, g, d, a, 0) * C(b, c, g, 0, m))
            E = a * b - a * n1 - 2 * n1 * b + 2 * n1 * n1 + n1 * d
            check("2.2 ratio", val == coef, t)
            check("2.2 closed", val == vp(E) * fac(x) * fac(a) / (fac(n1) * fac(g)), t)
            tau = -n1 * (b - n1 + 1) - I * (c - I + 1) + a * (d + 1) + m * (c - m + 1)
            check("2.2 tau=E, I=m+a-n1", tau == E and I == m + a - n1, t)

# E1, E2, E3
for a, b, c, d in itertools.product(range(1, LMAX + 2), L, L, range(LMAX + 3)):
    g = c  # for E1 the labels are (a, g, d)
    if tri(a, g, d) and a + d - g >= 2:
        n, l = (a + d - g) // 2, (a + g - d) // 2
        check("E1", M(a - 1, 1, g, d)[g + 1, a] == vp(l) * q(n) * fac(a - 1) / fac(g + 1), (a, g, d))
for a, b, e in itertools.product(range(1, LMAX + 2), L, range(2 * LMAX + 3)):
    if not tri(a, b, e):
        continue
    n1, s = (a + b - e) // 2, (a + b + e) // 2
    Ms = M(a - 1, 1, b, e)
    ref2p = vp(n1) * q(a - n1) * fac(a - 1) / fac(b + 1)
    if tri(a - 1, b + 1, e):
        check("E2+", Ms[b + 1, a] == ref2p, (a, b, e))
    else:
        check("E2+ absent is zero", ref2p == ZERO, (a, b, e))
    if b >= 1 and tri(a - 1, b - 1, e):
        check("E2-", Ms[b - 1, a] == vp(n1 - 1) * q(s + 1) * fac(a - 1) / (q(b + 1) * fac(b - 1)), (a, b, e))
for b, c, g in itertools.product(range(LMAX + 2), L, range(2 * LMAX + 2)):
    if not tri(b, c, g):
        continue
    m = (b + c - g) // 2
    Ms = M(1, b, c, g + 1)
    for h in (b + 1, b - 1):
        if h < 0 or not (tri(1, b, h) and tri(h, c, g + 1)):
            continue
        if h == b + 1:
            ref = fac(b) * q(b - m + 1) * q(b + c - m + 2) / (fac(g) * q(g + 2))
            check("E3+", Ms[g, h] == ref, (b, c, g))
        else:
            ref = -vp(g + 2 - 2 * b) * fac(b - 1) * q(c - m + 1) * q(m) / (fac(g) * q(g + 2))
            check("E3-", Ms[g, h] == ref, (b, c, g))

# Lemma P (pentagon), with M from linear algebra
tuples = list(itertools.product(L, repeat=4))
pent = 0
for al, be, ga, de in itertools.product(range(min(LMAX, 3) + 1), repeat=4):
    for rho in range(al + be + ga + de + 1):
        for p, qq in itertools.product(range(al + be + 1), range(al + be + ga + 1)):
            if not (tri(al, be, p) and tri(p, ga, qq) and tri(qq, de, rho)):
                continue
            for s, t in itertools.product(range(ga + de + 1), range(be + ga + de + 1)):
                if not (tri(ga, de, s) and tri(be, s, t) and tri(al, t, rho)):
                    continue
                lhs = M(p, ga, de, rho)[s, qq] * M(al, be, s, rho)[t, p] if tri(p, s, rho) else ZERO
                rhs = ZERO
                for x in range(be + ga + 1):
                    if tri(be, ga, x) and tri(al, x, qq) and tri(x, de, t):
                        rhs += M(al, be, ga, qq)[x, p] * M(al, x, de, rho)[t, qq] * M(be, ga, de, t)[s, x]
                check("Lemma P", lhs == rhs, (al, be, ga, de, p, qq, s, t, rho))

# 2.5: ratios, assembled recursion; 2.4 Lemma T and its internal identities
BIG = 2 * LMAX
for a, b, c, d in itertools.product(range(1, LMAX + 1), L, L, range(BIG + 1)):
    es, gs = channel(a, b, c, d)
    for e, g in itertools.product(es, gs):
        n = (a + d - g) // 2
        if n < 1:
            continue
        t = (a, b, c, d, e, g)
        l, n1, m = (a + g - d) // 2, (a + b - e) // 2, (b + c - g) // 2
        sgg, x, y, w, s = (b + c + g) // 2, (b + e - a) // 2, (b + g - c) // 2, (c + g - b) // 2, (a + b + e) // 2
        E1 = vp(l) * q(n) * fac(a - 1) / fac(g + 1)
        P0 = Pf(a, b, c, d, e, g)
        total = ZERO
        for h in (b + 1, b - 1):
            if h < 0 or not (tri(a - 1, h, e) and tri(h, c, g + 1)):
                continue
            Ph = Pf(a - 1, h, c, d, e, g + 1)
            if h == b + 1:
                e2 = vp(n1) * q(a - n1) * fac(a - 1) / fac(b + 1)
                e3 = fac(b) * q(b - m + 1) * q(b + c - m + 2) / (fac(g) * q(g + 2))
                check("2.5 P_{b+1}/P", Ph / P0 == q(g + 2) * vp(l - n1) * q(x + 1) / (q(g + 1) * q(a - n1) * q(sgg + 2)), t)
                check("2.5 E2+E3+P/E1", e2 * e3 * Ph / E1 == P0 * q(x + 1) * q(y + 1) / (q(n) * q(b + 1)), t)
            else:
                e2 = vp(n1 - 1) * q(s + 1) * fac(a - 1) / (q(b + 1) * fac(b - 1))
                e3 = -vp(g + 2 - 2 * b) * fac(b - 1) * q(c - m + 1) * q(m) / (fac(g) * q(g + 2))
                if m >= 1:
                    check("2.5 P_{b-1}/P", Ph / P0 == -q(g + 2) * vp(x + l + 2 * m - c - 1) / (q(g + 1) * q(m)), t)
                    check("2.5 E2-E3-P/E1", e2 * e3 * Ph / E1 == P0 * q(s + 1) * q(w + 1) / (q(n) * q(b + 1)), t)
                else:
                    check("2.5 m=0 minus term vanishes", e3 == ZERO and R(a - 1, h, e, c, d, g + 1) == ZERO, t)
        lhsT = q(n) * q(b + 1) * R(a, b, e, c, d, g)
        rp = R(a - 1, b + 1, e, c, d, g + 1)
        rm = R(a - 1, b - 1, e, c, d, g + 1) if b >= 1 else ZERO
        check("Lemma T", lhsT == q(x + 1) * q(y + 1) * rp + q(s + 1) * q(w + 1) * rm, t)
        check("control: Lemma T flipped sign (mismatches expected)",
              lhsT == q(x + 1) * q(y + 1) * rp - q(s + 1) * q(w + 1) * rm, t)
        # termwise identities used in the proof
        sc, sig = (c + d + e) // 2, (a + g + d) // 2
        q1, q2, q3 = (a + b + c + d) // 2, (a + c + e + g) // 2, (b + d + e + g) // 2

        def T(z):
            if z < 0:
                return ZERO
            return (sg(z) * fac(z + 1) * ifac(z - s + 1) * ifac(z - sig) * ifac(z - sgg) * ifac(z - sc)
                    * ifac(q1 - z) * ifac(q2 - z) * ifac(q3 + 1 - z))

        def G(z):
            if z < 0:
                return ZERO
            return (sg(z) * fac(z + 1) * ifac(z - s) * ifac(z - sig - 1) * ifac(z - sgg - 1) * ifac(z - sc - 1)
                    * ifac(q1 - z) * ifac(q2 - z) * ifac(q3 + 1 - z))

        def br(z):
            return (q(n) * q(b + 1) * q(z - s + 1) * q(q3 + 1 - z) - q(x + 1) * q(y + 1) * q(z - s + 1) * q(z - sgg)
                    - q(s + 1) * q(w + 1) * q(q1 - z) * q(q3 + 1 - z))

        def h_(z):
            return (q(z + 2) * q(q1 - z) * q(q2 - z) * q(q3 + 1 - z)
                    + q(z - s + 1) * q(z - sig) * q(z - sgg) * q(z - sc))

        check("T br+h=0 at z in -3..q3+6", all(br(z) + h_(z) == ZERO for z in range(-3, q3 + 7)), t)
        check("T T*h = G_z - G_{z+1}", all(T(z) * h_(z) == G(z) - G(z + 1) for z in range(0, q3 + 4)), t)

# Theorem A, (C), sampled with labels up to 2*LMAX
def Tx(a, b, p, c, d, e, f, qq, r, x):
    S9 = a + b + p + c + d + e + f + qq + r
    return (sg((S9 + x) // 2) * q(x + 1) * D(a, b, x) * D(c, d, x) * D(e, f, x)
            * R(a, b, x, c, d, p) * R(c, d, x, e, f, qq) * R(e, f, x, b, a, r))


done = 0
while done < 1500:
    a, b, c, d, e, f, p, qq, r = [rng.randrange(2 * LMAX + 1) for _ in range(9)]
    if not all(tri(*t) for t in [(a, d, p), (c, b, p), (c, f, qq), (e, d, qq), (e, a, r), (b, f, r)]):
        continue
    xs = [x for x in range(4 * LMAX + 1) if tri(a, b, x) and tri(c, d, x) and tri(e, f, x)]
    lhs = sum((Tx(a, b, p, c, d, e, f, qq, r, x) for x in xs), ZERO)
    rhs = D(qq, p, r) * R(qq, p, r, a, e, d) * R(qq, p, r, b, f, c) if tri(qq, p, r) else ZERO
    check("(C)" if tri(qq, p, r) else "(C) middle face inadmissible", lhs == rhs, (a, b, p, c, d, e, f, qq, r))
    done += 1


# Sears, in the v-form F(...) used in section 4, with random degenerate parameters
def poch(al, n):
    out = ONE
    for j in range(n):
        out *= q(al + j)
    return out


def Fser(nums, dens, nmax):
    tot = ZERO
    for n in range(nmax + 1):
        t = ONE / fac(n)
        for al in nums:
            t *= poch(al, n)
        if t == ZERO:
            continue
        for be in dens:
            t /= poch(be, n)
        tot += t
    return tot


for A, B2, B3, M_, m2, m3 in itertools.product(range(4), repeat=6):
    t1 = A + m2 + m3 + B2 + B3 + M_
    args = ([-B2, -B3, -M_, t1 + 2], [A + 1, m2 + 1, m3 + 1])
    lhs = Fser(*args, B2)
    kap = poch(m2 + 1 + B3, B2) * poch(m3 + 1 + B3, B2) / (poch(m2 + 1, B2) * poch(m3 + 1, B2))
    Ft = Fser([-B2, -B3, A + 1 + M_, A - t1 - 1], [A + 1, -B2 - B3 - m2, -B2 - B3 - m3], B2)
    check("Sears as used", lhs == kap * Ft, (A, B2, B3, M_, m2, m3))
    check("control: Sears without kappa (mismatches expected)", lhs == Ft, None)

print("checks:")
for k in sorted(count):
    print(f"  {k}: {count[k]} tested, {fails[k]} mismatches")
