"""Own exact-modular tents of M-005 section 1 (reviewer code, round 3).
Arithmetic in F_{p^2}=F_p[s]/(s^2-g), p = 1 mod 4(k+2), q = primitive 2(k+2)-th root of unity; square
roots are chosen once per triangle / label, so this is a ring-homomorphic image of the algebraic
computation (a failure here is a genuine failure; a pass holds mod p, not a proof).
Only repo function used: tvtorus.lattice.torus_lattice (combinatorics)."""
import itertools, random
import numpy as np
from tvtorus.lattice import torus_lattice


def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))


class F:
    def __init__(self, k, start=2**30):
        self.k = k
        m = 4 * (k + 2)
        p = start - start % m + 1
        while not isprime(p):
            p += m
        self.p = p
        g = 2
        while pow(g, (p - 1) // 2, p) != p - 1:
            g += 1
        self.g = g
        o = 2 * (k + 2)
        self.q = next(z for z in (pow(h, (p - 1) // o, p) for h in range(2, 1000))
                      if all(pow(z, o // r, p) != 1 for r in range(2, o + 1) if o % r == 0 and isprime(r)))
        self.i = pow(g, (p - 1) // 4, p)
        assert self.i**2 % p == p - 1
        self.cache = {}

    def inv(self, a):
        return pow(a, self.p - 2, self.p)

    def qint(self, n):
        q, qi = self.q, self.inv(self.q)
        return (pow(q, n, self.p) - pow(qi, n, self.p)) * self.inv((q - qi) % self.p) % self.p

    def fact(self, n):
        v = 1
        for m in range(1, n + 1):
            v = v * self.qint(m) % self.p
        return v

    def d(self, n):
        return self.qint(n + 1)

    def sqrt(self, a):
        """(c, e): sqrt(a) = c * s^e"""
        p = self.p
        e = 0
        if pow(a, (p - 1) // 2, p) != 1:
            a = a * self.inv(self.g) % p
            e = 1
        # Tonelli-Shanks
        Q, S = p - 1, 0
        while Q % 2 == 0:
            Q //= 2; S += 1
        M, c, t, R = S, pow(self.g, Q, p), pow(a, Q, p), pow(a, (Q + 1) // 2, p)
        while t != 1:
            i, u = 0, t
            while u != 1:
                u = u * u % p; i += 1
            b = pow(c, 1 << (M - i - 1), p)
            M, c, t, R = i, b * b % p, t * b * b % p, R * b % p
        assert R * R % p == a
        return R, e

    def mul(self, x, y):
        c = x[0] * y[0] % self.p
        e = x[1] + y[1]
        if e >= 2:
            c = c * self.g % self.p; e -= 2
        return c, e

    def adm(self, a, b, c):
        return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * self.k

    def delta(self, t):
        t = tuple(sorted(t))
        if t not in self.cache:
            a, b, c = t
            v = self.fact((a + b - c) // 2) * self.fact((a - b + c) // 2) * self.fact((-a + b + c) // 2)
            v = v * self.inv(self.fact((a + b + c) // 2 + 1)) % self.p
            self.cache[t] = self.sqrt(v)
        return self.cache[t]

    def sixj(self, j):
        if j in self.cache:
            return self.cache[j]
        j1, j2, j3, j4, j5, j6 = j
        tr = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
        r = None
        if all(self.adm(*t) for t in tr):
            pref = (1, 0)
            for t in tr:
                pref = self.mul(pref, self.delta(t))
            a = [sum(t) // 2 for t in tr]
            b = [(j1 + j2 + j4 + j5) // 2, (j2 + j3 + j5 + j6) // 2, (j1 + j3 + j4 + j6) // 2]
            tot = 0
            for z in range(max(a), min(b) + 1):
                den = 1
                for x in a:
                    den = den * self.fact(z - x) % self.p
                for x in b:
                    den = den * self.fact(x - z) % self.p
                tot = (tot + (-1) ** z * self.fact(z + 1) * self.inv(den)) % self.p
            r = (pref[0] * tot % self.p, pref[1])
        self.cache[j] = r
        return r


def tri_of(T):
    return [tuple(t) for t in T.triangles]  # (p,q,r, e_pq, e_qr, e_pr)


def split(tris, V, E, f):
    """1->3 subdivision of triangle f; new vertex ordered last."""
    p, q, r, pq, qr, pr = tris[f]
    s, ps, qs, rs = V, E, E + 1, E + 2
    new = [(p, q, s, pq, qs, ps), (q, r, s, qr, rs, qs), (p, r, s, pr, rs, ps)]
    return tris[:f] + new + tris[f + 1:], V + 1, E + 3


def lattice(Lx, Ly, splits=()):
    T = torus_lattice(Lx, Ly)
    tris, V, E = tri_of(T), T.n_vertices, T.n_edges
    for f in splits:
        tris, V, E = split(tris, V, E, f)
    return tris, V, E


def from_faces(faces):
    ids, tris = {}, []
    for a, b, c in faces:
        es = [ids.setdefault(x, len(ids)) for x in ((a, b), (b, c), (a, c))]
        tris.append((a, b, c, *es))
    return tris, 1 + max(max(f) for f in faces), len(ids)


def check_surface(tris, V, E):
    assert all(len({t[0], t[1], t[2]}) == 3 for t in tris)
    for e in range(E):
        assert sum(t[3:].count(e) for t in tris) == 2
    # vertex links are single circles
    for v in range(V):
        star = []
        for t in tris:
            if v in t[:3]:
                pr = [((t[0], t[1]), t[3]), ((t[1], t[2]), t[4]), ((t[0], t[2]), t[5])]
                star.append([e for vs, e in pr if v in vs])
        seen, st = {0}, [0]
        while st:
            i = st.pop()
            for j in range(len(star)):
                if j not in seen and set(star[i]) & set(star[j]):
                    seen.add(j); st.append(j)
        assert len(seen) == len(star), "link not connected"
    return [sum(v in t[:3] for t in tris) for v in range(V)]


def extend(F_, tris, E, fixed, free):
    """all labellings agreeing with fixed off `free`, admissible on every triangle"""
    order = list(free)
    pos = {e: i for i, e in enumerate(order)}
    when = [[] for _ in order]
    for t in tris:
        es = t[3:]
        idx = [pos[e] for e in es if e in pos]
        if idx:
            when[max(idx)].append(es)
    x = list(fixed)

    def rec(i):
        if i == len(order):
            yield tuple(x)
            return
        for lab in range(F_.k + 1):
            x[order[i]] = lab
            if all(F_.adm(x[a], x[b], x[c]) for a, b, c in when[i]):
                yield from rec(i + 1)
    yield from rec(0)


class Tents:
    def __init__(self, k, tris, V, E, variant="note"):
        self.F = F(k); self.tris = tris; self.V = V; self.E = E; self.variant = variant
        self.B = list(extend(self.F, tris, E, [0] * E, range(E)))
        self.idx = {b: i for i, b in enumerate(self.B)}
        self.sq = [self.F.sqrt(self.F.d(n)) for n in range(k + 1)]
        self.mats = {}

    def w(self, n):
        c, e = self.sq[n]
        if n % 2 and self.variant != "posw":
            c = c * self.F.i % self.F.p
        return c, e

    def star(self, v):
        loc, inc = [], set()
        for p, q, r, pq, qr, pr in self.tris:
            if v in (p, q, r):
                pairs = [((p, q), pq), ((q, r), qr), ((p, r), pr)]
                ev = [e for vs, e in pairs if v in vs]
                el = [e for vs, e in pairs if v not in vs][0]
                loc.append((ev[0], ev[1], el)); inc.update(ev)
        return loc, sorted(inc)

    def tents(self, v):
        """list over t of (rows, cols, a, b)"""
        if v in self.mats:
            return self.mats[v]
        Fd, p, k = self.F, self.F.p, self.F.k
        loc, inc = self.star(v)
        out = [([], [], [], []) for _ in range(k + 1)]
        for i, x in enumerate(self.B):
            for y in extend(Fd, self.tris, self.E, x, inc):
                j = self.idx[y]
                pref = (1, 0)
                for e in inc:
                    pref = Fd.mul(pref, Fd.mul(self.w(x[e]), self.w(y[e])))
                for t in range(k + 1):
                    term = pref
                    for e1, e2, el in loc:
                        six = (t, y[e1], x[e1], x[el], x[e2], y[e2])
                        val = Fd.sixj(six)
                        if val is None:
                            break
                        term = Fd.mul(term, val)
                        if self.variant != "nophase":
                            term = (term[0] * pow(Fd.i, (-sum(six)) % 4, p) % p, term[1])
                    else:
                        R, C, A, Bv = out[t]
                        R.append(i); C.append(j)
                        A.append(term[0] if term[1] == 0 else 0); Bv.append(term[0] if term[1] else 0)
        self.mats[v] = [tuple(np.array(z, dtype=np.int64) for z in m) for m in out]
        return self.mats[v]

    def apply(self, m, vec):
        R, C, A, B = m
        p, g = self.F.p, self.F.g
        a, b = vec
        oa = np.zeros(len(self.B), np.int64); ob = np.zeros(len(self.B), np.int64)
        np.add.at(oa, R, (A * a[C] % p + (B * b[C] % p) * g) % p)
        np.add.at(ob, R, (A * b[C] % p + B * a[C] % p) % p)
        return oa % p, ob % p

    def rand(self, seed):
        r = np.random.default_rng(seed)
        return tuple(r.integers(0, self.F.p, len(self.B)) for _ in range(2))

    def lin(self, items):
        p, g = self.F.p, self.F.g
        a = np.zeros(len(self.B), np.int64); b = a.copy()
        for c, (x, y) in items:
            a = (a + c * x) % p; b = (b + c * y) % p
        return a, b

    def run(self, seed=1, verts=None, pairs=None, asym=True):
        """returns dict of failure counts: thmA, idem, thmB, comm, sym"""
        k, p, Fd = self.F.k, self.F.p, self.F
        verts = range(self.V) if verts is None else verts
        eq = lambda u, v: all((s == t).all() for s, t in zip(u, v))
        vec, vec2 = self.rand(seed), self.rand(seed + 1)
        D2i = Fd.inv(sum(Fd.d(n) ** 2 for n in range(k + 1)) % p)
        wt = [(-1) ** t * Fd.d(t) % p for t in range(k + 1)]
        res = dict(thmA=0, idem=0, thmB=0, comm=0, sym=0)

        def P(v, x):
            M = self.tents(v)
            return self.lin([(wt[t] * D2i % p, self.apply(M[t], x)) for t in range(k + 1)])
        for v in verts:
            M = self.tents(v)
            Lv = [self.apply(M[r], vec) for r in range(k + 1)]
            for t in range(k + 1):
                for u in range(k + 1):
                    rhs = self.lin([(1, Lv[r]) for r in range(k + 1) if Fd.adm(t, u, r)])
                    res["thmA"] += not eq(self.apply(M[t], Lv[u]), rhs)
                if asym:  # <v2, L v> == <L v2, v>
                    l2 = self.apply(M[t], vec2)
                    f = lambda x, y: tuple(int(z) for z in (
                        (sum(int(i) * int(j) for i, j in zip(x[0], y[0])) + Fd.g * sum(int(i) * int(j) for i, j in zip(x[1], y[1]))) % p,
                        sum(int(i) * int(j) + int(m) * int(n) for i, j, m, n in zip(x[0], y[1], x[1], y[0])) % p))
                    res["sym"] += f(vec2, Lv[t]) != f(l2, vec)
            res["idem"] += not eq(P(v, P(v, vec)), P(v, vec))
        pairs = list(itertools.combinations(verts, 2)) if pairs is None else pairs
        for v, w in pairs:
            A, B = self.tents(v), self.tents(w)
            for t in range(k + 1):
                for u in range(k + 1):
                    res["thmB"] += not eq(self.apply(A[t], self.apply(B[u], vec)), self.apply(B[u], self.apply(A[t], vec)))
            res["comm"] += not eq(P(v, P(w, vec)), P(w, P(v, vec)))
        return res

    def trace_prod(self):
        """tr(prod_v P_v) exactly, column by column"""
        k, p, Fd = self.F.k, self.F.p, self.F
        D2i = Fd.inv(sum(Fd.d(n) ** 2 for n in range(k + 1)) % p)
        wt = [(-1) ** t * Fd.d(t) % p for t in range(k + 1)]
        ms = []
        for v in range(self.V):
            M = self.tents(v)
            ms.append([self.lin([(wt[t] * D2i % p, self.apply(M[t], self.unit(c))) for t in range(k + 1)]) for c in []])
        tot = [0, 0]
        for c in range(len(self.B)):
            x = self.unit(c)
            for v in range(self.V):
                M = self.tents(v)
                x = self.lin([(wt[t] * D2i % p, self.apply(M[t], x)) for t in range(k + 1)])
            tot[0] = (tot[0] + int(x[0][c])) % p; tot[1] = (tot[1] + int(x[1][c])) % p
        return tot

    def unit(self, c):
        a = np.zeros(len(self.B), np.int64); a[c] = 1
        return a, np.zeros(len(self.B), np.int64)
