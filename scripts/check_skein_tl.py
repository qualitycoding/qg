"""Independent check of Math/Proofs/skein-normalisation.md: Temperley-Lieb diagrams built from scratch.

Usage: PYTHONPATH=src python scripts/check_skein_tl.py KMAX OUT.json

No theta, tetrahedron or recoupling formula is used to build the diagram side: Jones-Wenzl idempotents
come from the Wenzl recursion, networks are evaluated by composing planar matchings and counting loops
(loop value delta = -(q + 1/q), q = exp(i pi/(k+2))).  The other side is the repository's SU2k.sixj.
A morphism m -> n is {partner tuple over m bottom points then n top points: coefficient}.
Exits 1 if a check fails or a negative control does not fail.
"""
from __future__ import annotations

import cmath
import itertools
import math
import sys
from functools import lru_cache

from tvtorus.provenance import write_result
from tvtorus.qgroup import SU2k

TOL = 1e-9


class TL:
    def __init__(self, k: int):
        self.k = k
        self.G = SU2k(k)
        self.q = cmath.exp(1j * math.pi / (k + 2))
        self.A = cmath.exp(0.5j * math.pi / (k + 2))
        self.delta = -(self.q + 1 / self.q)

    def Delta(self, n):
        return (-1) ** n * self.G.qint(n + 1)

    # ---------------------------------------------------------------- planar matchings
    def compose(self, g, f, m, n, p):
        """g o f with f: m -> n, g: n -> p."""
        out = {}
        for df, cf in f.items():
            for dg, cg in g.items():
                res = [None] * (m + p)
                seen = [False] * n
                for start in range(m + p):
                    if res[start] is not None:
                        continue
                    in_f, x = (True, start) if start < m else (False, n + start - m)
                    while True:
                        y = df[x] if in_f else dg[x]
                        if in_f and y < m:
                            end = y
                            break
                        if not in_f and y >= n:
                            end = m + y - n
                            break
                        mid = y - m if in_f else y
                        seen[mid] = True
                        in_f = not in_f
                        x = m + mid if in_f else mid
                    res[start], res[end] = end, start
                loops = 0
                for s in range(n):
                    if seen[s]:
                        continue
                    loops += 1
                    x = s
                    while not seen[x]:
                        seen[x] = True
                        y = df[m + x] - m      # through f: top to top
                        seen[y] = True
                        x = dg[y]              # through g: bottom to bottom
                key = tuple(res)
                out[key] = out.get(key, 0) + cf * cg * self.delta ** loops
        return out

    @staticmethod
    def tensor(f, m, n, g, p, r):
        """f (m -> n) tensor g (p -> r)."""
        out = {}
        for df, cf in f.items():
            for dg, cg in g.items():
                res = [None] * (m + p + n + r)

                def pf(x):
                    return x if x < m else m + p + (x - m)

                def pg(x):
                    return m + x if x < p else m + p + n + (x - p)

                for x, y in enumerate(df):
                    res[pf(x)] = pf(y)
                for x, y in enumerate(dg):
                    res[pg(x)] = pg(y)
                key = tuple(res)
                out[key] = out.get(key, 0) + cf * cg
        return out

    @staticmethod
    def identity(n):
        return {tuple(list(range(n, 2 * n)) + list(range(n))): 1.0}

    @staticmethod
    def cups(x):
        """x nested cups, 0 -> 2x."""
        return {tuple(2 * x - 1 - i for i in range(2 * x)): 1.0}

    @staticmethod
    def flip(f, m, n):
        """Reflection in a horizontal line: m -> n becomes n -> m (coefficients unchanged)."""
        def mv(x):
            return n + x if x < m else x - m
        out = {}
        for d, c in f.items():
            res = [None] * (m + n)
            for x, y in enumerate(d):
                res[mv(x)] = mv(y)
            out[tuple(res)] = c
        return out

    @lru_cache(maxsize=None)
    def jw(self, n):
        """Jones-Wenzl f_n by the Wenzl recursion, n <= k+1."""
        if n <= 1:
            return self.identity(n)
        prev = self.jw(n - 1)
        ext = self.tensor(prev, n - 1, n - 1, self.identity(1), 1, 1)
        cap_cup = self.compose(self.cups(1), self.flip(self.cups(1), 0, 2), 2, 0, 2)
        U = self.tensor(self.identity(n - 2), n - 2, n - 2, cap_cup, 2, 2)
        mid = self.compose(ext, self.compose(U, ext, n, n, n), n, n, n)
        coef = self.Delta(n - 2) / self.Delta(n - 1)
        out = dict(ext)
        for d, c in mid.items():
            out[d] = out.get(d, 0) - coef * c
        return out

    # ---------------------------------------------------------------- vertices and trees
    @lru_cache(maxsize=None)
    def Y(self, a, b, c):
        """Standard vertex c -> a + b strands."""
        x = (a + b - c) // 2
        core = self.tensor(self.identity(a - x), a - x, a - x, self.cups(x), 0, 2 * x)
        core = self.tensor(core, a - x, a + x, self.identity(b - x), b - x, b - x)
        v = self.compose(core, self.jw(c), c, c, a + b)
        fab = self.tensor(self.jw(a), a, a, self.jw(b), b, b)
        return self.compose(fab, v, c, a + b, a + b)

    def theta(self, a, b, c):
        y = self.Y(a, b, c)
        return self.trace(self.compose(self.flip(y, c, a + b), y, c, a + b, c), c)

    def L(self, a, b, c, d, i):
        outer = self.tensor(self.Y(a, b, i), i, a + b, self.jw(c), c, c)
        return self.compose(outer, self.Y(i, c, d), d, i + c, a + b + c)

    def R(self, a, b, c, d, j):
        outer = self.tensor(self.jw(a), a, a, self.Y(b, c, j), j, b + c)
        return self.compose(outer, self.Y(a, j, d), d, a + j, a + b + c)


def closed_trace(tl, f, n):
    """Trace closure of f: n -> n (join bottom i to top i, count loops)."""
    total = 0
    for d, c in f.items():
        seen = [False] * (2 * n)
        loops = 0
        for s in range(2 * n):
            if seen[s]:
                continue
            loops += 1
            x = s
            while not seen[x]:
                seen[x] = True
                y = d[x]                      # arc of the diagram
                seen[y] = True
                x = y - n if y >= n else y + n  # closure arc
        total += c * tl.delta ** loops
    return total


TL.trace = closed_trace


def all_diagrams(m, n):
    """All crossingless matchings m -> n (boundary circle order: bottom left to right, top right to left)."""
    order = list(range(m)) + list(range(m + n - 1, m - 1, -1))

    def rec(pts):
        if not pts:
            yield []
            return
        for i in range(1, len(pts), 2):
            for a in rec(pts[1:i]):
                for b in rec(pts[i + 1:]):
                    yield [(pts[0], pts[i])] + a + b

    for pairs in rec(order):
        res = [None] * (m + n)
        for x, y in pairs:
            res[x], res[y] = y, x
        yield tuple(res)


def adm(k, a, b, c):
    return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k


def hopf(tl, m, n):
    """Kauffman bracket of the Hopf link coloured (m, n): closure of the full twist of the m- and n-cables."""
    N = m + n
    cap_cup = tl.compose(tl.cups(1), tl.flip(tl.cups(1), 0, 2), 2, 0, 2)

    def crossing(i):
        u = tl.tensor(tl.tensor(tl.identity(i), i, i, cap_cup, 2, 2), i + 2, i + 2,
                      tl.identity(N - i - 2), N - i - 2, N - i - 2)
        out = {d: c / tl.A for d, c in u.items()}
        for d, c in tl.identity(N).items():
            out[d] = out.get(d, 0) + tl.A * c
        return out

    def block(w, p, r):
        # move the first p strands past the following r strands (positive crossings)
        for s in range(p - 1, -1, -1):
            for t in range(r):
                w = tl.compose(crossing(s + t), w, N, N, N)
        return w

    w = tl.tensor(tl.jw(m), m, m, tl.jw(n), n, n)
    w = block(w, m, n)
    w = block(w, n, m)
    return tl.trace(w, N)


def check_level(k):
    tl = TL(k)
    G = tl.G
    r = {"k": k}
    worst = {}
    count = {}

    def rec(name, err):
        worst[name] = max(worst.get(name, 0.0), float(abs(err)))
        count[name] = count.get(name, 0) + 1

    labels = range(k + 1)
    triples = [t for t in itertools.product(labels, repeat=3) if adm(k, *t)]

    for n in range(k + 2):
        rec("trace_jw", tl.trace(tl.jw(n), n) - tl.Delta(n))
    # theta: diagram = (-1)^s |theta|, pairing of normalised vertices = 1
    th = {}
    for a, b, c in triples:
        s = (a + b + c) // 2
        v = tl.theta(a, b, c)
        th[a, b, c] = v
        closed = (-1) ** s * G.qfact(s + 1) * G.qfact(s - a) * G.qfact(s - b) * G.qfact(s - c) / (
            G.qfact(a) * G.qfact(b) * G.qfact(c))
        rec("theta_formula", v - closed)

    def rt(t):
        s = sum(t) // 2
        return (1j) ** s * math.sqrt(abs(th[t]))

    for t in triples:
        rec("pairing_one", th[t] / rt(t) ** 2 - 1)

    # rotation: the vertex bent into Hom(0, a+b+c) rotates into the vertex of the rotated triple
    def bent(a, b, c):
        fc = tl.tensor(tl.jw(c), c, c, tl.identity(c), c, c)
        w = tl.compose(fc, tl.cups(c), 0, 2 * c, 2 * c)          # coevaluation of c
        y = tl.tensor(tl.Y(a, b, c), c, a + b, tl.identity(c), c, c)
        return tl.compose(y, w, 0, 2 * c, a + b + c)

    for a, b, c in triples:
        v1, v2 = bent(a, b, c), bent(b, c, a)
        N = a + b + c
        rot = {}
        for d, coef in v1.items():
            res = [None] * N
            for x, y in enumerate(d):
                res[(x - a) % N] = (y - a) % N
            rot[tuple(res)] = coef
        for key in set(rot) | set(v2):
            rec("rotation", rot.get(key, 0) - v2.get(key, 0))

    neg_abs = neg_conj = neg_pair = 0.0
    for a, b, c, d in itertools.product(labels, repeat=4):
        I = [i for i in labels if adm(k, a, b, i) and adm(k, i, c, d)]
        J = [j for j in labels if adm(k, b, c, j) and adm(k, a, j, d)]
        if not I and not J:
            continue
        rec("basis_sizes", len(I) - len(J))
        Ls = {i: tl.L(a, b, c, d, i) for i in I}
        Rs = {j: tl.R(a, b, c, d, j) for j in J}
        M = {}
        for j in J:
            for i in I:
                faces = [(a, b, i), (i, c, d), (b, c, j), (a, j, d)]
                norm = 1
                for t in faces:
                    norm *= rt(t)
                net = tl.trace(tl.compose(tl.flip(Ls[i], d, a + b + c), Rs[j], d, a + b + c, d), d)
                mirror = tl.trace(tl.compose(tl.flip(Rs[j], d, a + b + c), Ls[i], d, a + b + c, d), d)
                Tet = net / norm
                tau = G.tet_phase(a, b, i, c, d, j) * G.sixj(a, b, i, c, d, j)
                rec("tet_equals_tau", Tet - tau)
                rec("mirror", mirror / norm - tau)
                M[i, j] = tau
                if abs(tau) > TOL:
                    neg_abs = max(neg_abs, abs(net / math.prod(abs(th[t]) ** 0.5 for t in faces) - tau))
                    neg_conj = max(neg_conj, abs(net / math.prod(rt(t).conjugate() for t in faces) - tau))
        # recoupling in the quotient: R_j - sum_i Delta_i G L_i pairs to zero with EVERY diagram a+b+c -> d
        for j in J:
            diff = dict()
            norm_j = rt((b, c, j)) * rt((a, j, d))
            for key, v in Rs[j].items():
                diff[key] = diff.get(key, 0) + v / norm_j
            for i in I:
                norm_i = rt((a, b, i)) * rt((i, c, d))
                for key, v in Ls[i].items():
                    diff[key] = diff.get(key, 0) - tl.Delta(i) * M[i, j] * v / norm_i
            for dg in all_diagrams(a + b + c, d):
                rec("recoupling_mod_negligible",
                    tl.trace(tl.compose({dg: 1.0}, diff, d, a + b + c, d), d))
    for t in triples:
        neg_pair = max(neg_pair, abs(th[t] / abs(th[t]) - 1))

    if k <= 3:
        S = [[hopf(tl, m, n) for n in labels] for m in labels]
        for m in labels:
            for n in labels:
                rec("hopf_formula", S[m][n] - (-1) ** (m + n) * G.qint((m + 1) * (n + 1)))
                prod = sum(S[m][l] * S[l][n] for l in labels)
                D2 = sum(tl.Delta(l) ** 2 for l in labels)
                rec("S_squared_is_D2", prod - (D2 if m == n else 0))

    r["max_abs_error"] = worst
    r["instances"] = count
    r["negative_controls_max_abs_error"] = {
        "sqrt_theta_without_i_power_tet": neg_abs,
        "sqrt_theta_without_i_power_pairing": neg_pair,
        "conjugate_branch_i_to_minus_s_tet": neg_conj,
    }
    return r


def relabelled_identities(k):
    """(*) of the note = (TV-BE) under the stated labels, and (TV-BE)/(BE-R) on every label tuple."""
    G = SU2k(k)
    labels = range(k + 1)

    @lru_cache(maxsize=None)
    def six(*j):
        return G.sixj(*j)

    def g(*j):
        return G.tet_phase(*j) * six(*j)

    def D(n):
        return (-1) ** n * G.qint(n + 1)

    err_star = err_ber = 0.0
    n_tuples = 0
    for a, b, c, d, e, x, y, p, q in itertools.product(labels, repeat=9):
        six_faces = [(c, d, y), (b, y, x), (a, x, e), (a, b, p), (p, c, q), (q, d, e)]
        if not all(adm(k, *t) for t in six_faces):
            continue
        n_tuples += 1
        lhs = g(a, b, p, y, e, x) * g(p, c, q, d, e, y)
        rhs = sum(D(z) * g(b, c, z, d, x, y) * g(a, z, q, d, e, x) * g(a, b, p, c, q, z) for z in labels)
        err_star = max(err_star, abs(lhs - rhs))
    for a, b, p, c, d, e, f, qq, rr in itertools.product(labels, repeat=9):
        faces = [(a, d, p), (c, b, p), (c, f, qq), (e, d, qq), (e, a, rr), (b, f, rr)]
        if not all(adm(k, *t) for t in faces):
            continue
        S9 = a + b + p + c + d + e + f + qq + rr
        lhs = 0
        for x in labels:
            v = six(a, b, x, c, d, p) * six(c, d, x, e, f, qq) * six(e, f, x, b, a, rr)
            if v:
                lhs += (-1) ** ((S9 + x) // 2) * G.qint(x + 1) * v
        rhs = six(qq, p, rr, a, e, d) * six(qq, p, rr, b, f, c)
        err_ber = max(err_ber, abs(lhs - rhs))
    return {"k": k, "tuples": n_tuples, "max_abs_error_star": err_star, "max_abs_error_BE_R": err_ber}


def main(kmax, out):
    levels = [check_level(k) for k in range(1, kmax + 1)]
    ids = [relabelled_identities(k) for k in range(1, min(kmax, 3) + 1)]
    ok = all(v < TOL for r in levels for v in r["max_abs_error"].values())
    ok &= all(r["max_abs_error_star"] < TOL and r["max_abs_error_BE_R"] < TOL for r in ids)
    # the three wrong branches must be detected at every level
    ok &= all(v > 0.1 for r in levels for v in r["negative_controls_max_abs_error"].values())
    write_result(out, {"ok": bool(ok), "levels": levels, "identities": ids}, params={"kmax": kmax, "tol": TOL})
    print("ok" if ok else "FAILED")
    for r in levels:
        print(r["k"], {a: f"{b:.1e}" for a, b in r["max_abs_error"].items()}, r["negative_controls_max_abs_error"])
    print(ids)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
