"""Checks for Section 8 of Math/Proofs/skein-normalisation.md (torus count through the tube algebra).

Usage: PYTHONPATH=src python scripts/check_torus_rank.py KMAX KMAX_DIAGRAMS OUT.json

Three independent things are tested:
 (a) exact, combinatorial: the six tetrahedra of the Casimir map are the six tetrahedra of the repository's
     staircase complex over T_min, up to a renaming of edge labels;
 (b) numerical, from the repository's 6j symbols: the structure constants give an associative algebra, the
     Casimir map has the stated six-symbol matrix, and the (E1) matrix A of T_min (evaluated on the
     repository's staircase complex) is D^-2 diag Casimir diag, idempotent, of rank and trace (k+1)^2;
 (c) numerical, from Temperley-Lieb diagrams with crossings: the pairing of Lemma E2 and the action of the
     tube algebra on V_ij.
Negative controls must fail at every level. Exits 1 otherwise.
"""
from __future__ import annotations

import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from check_skein_tl import TL, adm  # noqa: E402
from tvtorus.lattice import minimal_torus  # noqa: E402
from tvtorus.provenance import write_result  # noqa: E402
from tvtorus.qgroup import SU2k  # noqa: E402
from tvtorus.tv_state_sum import dg_v, staircase_complex  # noqa: E402

TOL = 1e-8

# The six tetrahedra of Section 8.3, each as the six arguments of G{a b i; c d j}.
# Bottom labels y a p, top labels Y A P (= y' a' p'), summed labels x u z r.
CASIMIR = {
    "M1": ("u", "y", "x", "a", "z", "p"),
    "M2": ("u", "A", "x", "r", "z", "p"),
    "H3": ("a", "y", "p", "x", "r", "z"),
    "K1": ("x", "z", "Y", "A", "P", "r"),
    "K2": ("x", "a", "u", "z", "P", "r"),
    "K3": ("A", "x", "u", "z", "P", "Y"),
}


def faces(t):
    a, b, i, c, d, j = t
    return frozenset(frozenset(f) for f in ((a, b, i), (i, c, d), (b, c, j), (a, d, j)))


def tet_from_faces(fs):
    """Recover G-arguments (a b i; c d j) from four face triples over distinct names."""
    for p in itertools.permutations(sorted(set().union(*fs)), 6):
        if faces(p) == fs:
            return p
    raise ValueError("not a tetrahedron")


def m1_m2():
    """M1, M2 are specified by their faces (the output of Biedenharn-Elliott); fix their argument order."""
    m1 = frozenset(map(frozenset, ("uzp", "xau", "yxz", "yap")))
    m2 = frozenset(map(frozenset, ("uzp", "Axu", "zAr", "pxr")))
    return tet_from_faces(m1), tet_from_faces(m2)


CASIMIR["M1"], CASIMIR["M2"] = m1_m2()


def match_staircase():
    """Return the renaming staircase edge key -> label name under which the two sets of tetrahedra agree."""
    cx = staircase_complex(minimal_torus())
    T = minimal_torus()
    ne = T.n_edges
    # slot order of the repository: j1=e01 j2=e12 j3=e02 j4=e23 j5=e03 j6=e13, i.e. {j1 j2 j3; j4 j5 j6}
    keys = sorted({e for t in cx.tets for e in t["edges"]})
    want = sorted(tuple(sorted(tuple(sorted(f)) for f in faces(t))) for t in CASIMIR.values())
    deltas = [k for k in keys if k[0] == "d"]
    found = []
    for perm in itertools.permutations(range(ne)):
        for dperm in itertools.permutations("uzr"):
            ren = {("x", e): "yap"[perm[e]] for e in range(ne)}
            ren.update({("y", e): "YAP"[perm[e]] for e in range(ne)})
            ren.update({d: n for d, n in zip(deltas, dperm)})
            ren.update({k: "x" for k in keys if k[0] == "t"})
            got = sorted(tuple(sorted(tuple(sorted(f)) for f in faces([ren[e] for e in t["edges"]]))) for t in cx.tets)
            if got == want:
                found.append(ren)
    return cx, found


def level(k, cx, ren, plain=False, naive_dual=False):
    S = SU2k(k)
    n = k + 1
    R = range(n)
    D = [(-1) ** a * S.qint(a + 1) for a in R]
    D2 = sum(d * d for d in D)
    v = [dg_v(S, a) for a in R]
    G = np.zeros((n,) * 6, dtype=complex)
    for j in np.ndindex(*(n,) * 6):
        if S.sixj(*j) != 0:
            G[j] = (1 if plain else S.tet_phase(*j)) * S.sixj(*j)

    def ad(a, b, c):
        return adm(k, a, b, c)

    basis = [(x, u, a, b) for x, u, a, b in itertools.product(R, repeat=4) if ad(x, a, u) and ad(b, x, u)]
    ix = {t: i for i, t in enumerate(basis)}

    def mul(e2, e1):
        """E^{y,w}_{a2 a1} E^{x,u}_{a1 a0}, basis elements written (x, u, source, target)."""
        y, w, a1b, a2 = e2
        x, u, a, a1 = e1
        if a1 != a1b:
            return {}
        out = {}
        for z in R:
            if not ad(y, x, z):
                continue
            for r in R:
                if ad(z, a, r) and ad(a2, z, r):
                    c = D[z] * D[r] * G[y, x, z, a, r, u] * G[y, a1, w, x, r, u] * G[a2, y, w, x, r, z]
                    if c:
                        out[(z, r, a, a2)] = c
        return out

    def dual(e):
        """Dual of E^{x,u}_{a1 a} for tau: Delta_x Delta_u sum_w Delta_w G{x a1 w; x a u} E^{x,w}_{a a1}."""
        x, u, a, a1 = e
        if naive_dual:   # control: same labels, no change of basis
            return {(x, u, a1, a): D[x] * D[u]} if ad(a, x, u) else {}
        return {(x, w, a1, a): D[x] * D[u] * D[w] * G[x, a1, w, x, a, u]
                for w in R if ad(x, a1, w) and ad(a, x, w)}

    def lin(p, q):
        out = {}
        for e2, c2 in p.items():
            for e1, c1 in q.items():
                for e, c in mul(e2, e1).items():
                    out[e] = out.get(e, 0) + c2 * c1 * c
        return out

    def tau(p):
        return sum(c for (x, r, a, b), c in p.items() if x == 0 and a == b)

    r = {"k": k}
    # associativity (all composable triples of basis elements for k <= 2, a seeded sample above)
    rng = np.random.default_rng(0)
    triples = [(e3, e2, e1) for e1 in basis for e2 in basis if e2[2] == e1[3] for e3 in basis if e3[2] == e2[3]]
    if k > 2:
        triples = [triples[i] for i in rng.choice(len(triples), min(2000, len(triples)), replace=False)]
    err = 0.0
    for e3, e2, e1 in triples:
        left, right = lin(lin({e3: 1}, {e2: 1}), {e1: 1}), lin({e3: 1}, lin({e2: 1}, {e1: 1}))
        for key in set(left) | set(right):
            err = max(err, abs(left.get(key, 0) - right.get(key, 0)))
    r["associativity"] = err
    # tau: dual basis
    err = 0.0
    for e in basis:
        x, u, a, a1 = e
        for f in basis:
            if f[2] == a and f[3] == a1:          # f : a -> a1
                err = max(err, abs(tau(lin(dual(e), {f: 1})) - (e == f)))
    r["dual_basis"] = err

    # Casimir map on the diagonal part H, and the six-symbol formula
    H = [(y, a, p) for y, a, p in itertools.product(R, repeat=3) if ad(y, a, p)]
    hx = {h: i for i, h in enumerate(H)}
    Pi = np.zeros((len(H), len(H)), dtype=complex)
    for y, a, p in H:
        f = {(y, p, a, a): 1}
        for x, u, a0, a1 in basis:
            if a0 != a:
                continue
            res = lin({(x, u, a, a1): 1}, lin(f, dual((x, u, a, a1))))
            for (yy, pp, s, t), c in res.items():
                assert s == a1 and t == a1
                Pi[hx[yy, a1, pp], hx[y, a, p]] += c
    weights = np.diag([D[a] for y, a, p in H])
    M = Pi @ weights / D2                       # similar to A (Section 8.4)
    r["rank_casimir"] = int((np.linalg.svd(M, compute_uv=False) > 1e-7).sum())
    r["casimir_idempotent"] = float(np.abs(M @ M - M).max())
    if naive_dual:
        return r
    six = np.zeros_like(Pi)
    for (Y, A, P), (y, a, p) in itertools.product(H, H):
        val = 0
        for x, u, z, rr in itertools.product(R, repeat=4):
            lab = dict(y=y, a=a, p=p, Y=Y, A=A, P=P, x=x, u=u, z=z, r=rr)
            prod = D[x] * D[u] * D[z] * D[rr]
            for t in CASIMIR.values():
                prod *= G[tuple(lab[s] for s in t)]
                if not prod:
                    break
            val += prod
        six[hx[Y, A, P], hx[y, a, p]] = D[Y] * D[P] * val
    r["casimir_equals_six_symbol_sum"] = float(np.abs(Pi - six).max())

    # (E1) on the repository's staircase over T_min, boundary labels named by `ren`
    A = np.zeros_like(Pi)
    kinds = {name: key for key, name in ren.items()}
    for (Y, Aa, P), (y, a, p) in itertools.product(H, H):
        val = 0
        for x, u, z, rr in itertools.product(R, repeat=4):
            lab = dict(y=y, a=a, p=p, Y=Y, A=Aa, P=P, x=x, u=u, z=z, r=rr)
            prod = v[x] ** 2 * v[u] ** 2 * v[z] ** 2 * v[rr] ** 2
            for t in cx.tets:
                prod *= G[tuple(lab[ren[e]] for e in t["edges"])]
                if not prod:
                    break
            val += prod
        A[hx[Y, Aa, P], hx[y, a, p]] = val * math.prod(v[s] for s in (y, a, p, Y, Aa, P)) / D2
    assert len(kinds) == 10
    left = np.diag([v[y] * v[a] * v[p] / (D[y] * D[p]) for y, a, p in H])
    right = np.diag([v[y] * v[a] * v[p] for y, a, p in H])
    r["A_equals_diag_casimir_diag"] = float(np.abs(A - left @ Pi @ right / D2).max())
    r["A_idempotent"] = float(np.abs(A @ A - A).max())
    sv = np.linalg.svd(A, compute_uv=False)
    r["rank_A"] = int((sv > 1e-7).sum())
    r["trace_A_minus_expected"] = float(abs(np.trace(A) - n * n))
    r["dim_H"] = len(H)
    r["expected_rank"] = n * n
    r["dim_tube_algebra"] = len(basis)
    r["sum_dim_V_squared"] = sum(sum(ad(i, j, a) for a in R) ** 2 for i in R for j in R)
    return r


def controls(k, cx, ren):
    plain = level(k, cx, ren, plain=True)
    naive = level(k, cx, ren, naive_dual=True)
    return {"k": k, "plain_6j_dual_basis_defect": plain["dual_basis"],
            "naive_dual_casimir_idempotency_defect": naive["casimir_idempotent"],
            "naive_dual_casimir_rank": naive["rank_casimir"], "expected_rank": (k + 1) ** 2}


# ---------------------------------------------------------------- diagrams with crossings


class Braided(TL):
    def cap_cup(self):
        return self.compose(self.cups(1), self.flip(self.cups(1), 0, 2), 2, 0, 2)

    def generator(self, N, i, sign):
        u = self.tensor(self.tensor(self.identity(i), i, i, self.cap_cup(), 2, 2), i + 2, i + 2,
                        self.identity(N - i - 2), N - i - 2, N - i - 2)
        a = self.A ** sign
        out = {d: c / a for d, c in u.items()}
        for d, c in self.identity(N).items():
            out[d] = out.get(d, 0) + a * c
        return out

    def cross(self, m, n, sign):
        """Braiding of an m-cable (left) with an n-cable, m + n -> n + m."""
        N = m + n
        w = self.identity(N)
        for s in range(m - 1, -1, -1):
            for t in range(n):
                w = self.compose(self.generator(N, s + t, sign), w, N, N, N)
        return w

    def vertex(self, i, j, a):
        """v_{ij}^a : a -> i + j and its mirror image, both divided by sqrt(theta)."""
        y = self.Y(i, j, a)
        norm = (1j) ** ((i + j + a) // 2) * math.sqrt(abs(self.theta(i, j, a)))
        eta = {d: c / norm for d, c in y.items()}
        return eta, self.flip(eta, a, i + j)


def diagram_checks(k):
    tl = Braided(k)
    R = range(k + 1)
    D = [tl.Delta(a) for a in R]
    D2 = sum(d * d for d in D)

    def ad(a, b, c):
        return adm(k, a, b, c)

    def ten(f, m, n, g, p, r):
        return tl.tensor(f, m, n, g, p, r)

    def one(n):
        return tl.jw(n)

    def K(i, j, x, a, a1):
        """(1_x xi_a) beta_x^{-1} (eta_{a1} 1_x) : a1 x -> x a."""
        eta1, _ = tl.vertex(i, j, a1)
        _, xi = tl.vertex(i, j, a)
        N = i + j + x
        w = ten(eta1, a1, i + j, one(x), x, x)                                        # i j x
        w = tl.compose(ten(one(i), i, i, tl.cross(j, x, 1), j + x, x + j), w, a1 + x, N, N)   # i x j
        w = tl.compose(ten(tl.cross(i, x, -1), i + x, x + i, one(j), j, j), w, a1 + x, N, N)  # x i j
        return tl.compose(ten(one(x), x, x, xi, i + j, a), w, a1 + x, N, x + a)

    def g(kk, ll, x, a, a1, sign=1):
        """(xi_{a1} 1_x) beta'_x (1_x eta_a) : x a -> a1 x."""
        eta, _ = tl.vertex(kk, ll, a)
        _, xi1 = tl.vertex(kk, ll, a1)
        N = kk + ll + x
        w = ten(one(x), x, x, eta, a, kk + ll)                                        # x k l
        w = tl.compose(ten(tl.cross(x, kk, sign), x + kk, kk + x, one(ll), ll, ll), w, x + a, N, N)  # k x l
        w = tl.compose(ten(one(kk), kk, kk, tl.cross(x, ll, -1), x + ll, ll + x), w, x + a, N, N)    # k l x
        return tl.compose(ten(xi1, kk + ll, a1, one(x), x, x), w, x + a, N, a1 + x)

    pairs = [(i, j) for i in R for j in R]
    err_orth = neg = err_mult = 0.0
    Ks = {}
    for a, a1 in itertools.product(R, repeat=2):
        both = [(i, j) for i, j in pairs if ad(i, j, a) and ad(i, j, a1)]
        for ij, kl in itertools.product(both, both):
            tot = bad = 0
            for x in R:
                if not any(ad(x, a, u) and ad(a1, x, u) for u in R):
                    continue
                key = (ij, x, a, a1)
                if key not in Ks:
                    Ks[key] = K(*ij, x, a, a1)
                tot += D[x] * tl.trace(tl.compose(g(*kl, x, a, a1), Ks[key], a1 + x, x + a, a1 + x), a1 + x)
                bad += D[x] * tl.trace(tl.compose(g(*kl, x, a, a1, -1), Ks[key], a1 + x, x + a, a1 + x), a1 + x)
            want = D2 / (D[ij[0]] * D[ij[1]]) if ij == kl else 0
            err_orth = max(err_orth, abs(tot - want))
            neg = max(neg, abs(bad - want))

    # action on V_ij: the diagrammatic scalars multiply by the 6j structure constants of the note
    G = tl.G

    def six(*j):
        return G.tet_phase(*j) * G.sixj(*j)

    def scalar(ij, x, u, a, a1):
        eta, _ = tl.vertex(a1, x, u)
        _, xi = tl.vertex(x, a, u)
        E = tl.compose(eta, xi, x + a, u, a1 + x)
        key = (ij, x, a, a1)
        if key not in Ks:
            Ks[key] = K(*ij, x, a, a1)
        return tl.trace(tl.compose(E, Ks[key], a1 + x, x + a, a1 + x), a1 + x)

    for ij in pairs:
        labs = [a for a in R if ad(*ij, a)]
        for a, a1, a2 in itertools.product(labs, repeat=3):
            for x, u, y, w in itertools.product(R, repeat=4):
                if not (ad(x, a, u) and ad(a1, x, u) and ad(y, a1, w) and ad(a2, y, w)):
                    continue
                lhs = scalar(ij, y, w, a1, a2) * scalar(ij, x, u, a, a1)
                rhs = 0
                for z, r in itertools.product(R, repeat=2):
                    if ad(y, x, z) and ad(z, a, r) and ad(a2, z, r):
                        c = D[z] * D[r] * six(y, x, z, a, r, u) * six(y, a1, w, x, r, u) * six(a2, y, w, x, r, z)
                        rhs += c * scalar(ij, z, r, a, a2)
                err_mult = max(err_mult, abs(lhs - rhs))
    return {"k": k, "pairing_lemma_E2": err_orth, "action_multiplicative": err_mult,
            "negative_control_wrong_crossing": neg}


def main(kmax, kmax_diag, out):
    cx, found = match_staircase()
    assert found, "the Casimir tetrahedra are not the staircase of T_min"
    ren = found[0]
    levels = [level(k, cx, ren) for k in range(1, kmax + 1)]
    ctl = [controls(k, cx, ren) for k in range(1, min(kmax, 3) + 1)]
    diag = [diagram_checks(k) for k in range(1, kmax_diag + 1)]
    ok = True
    for r in levels:
        ok &= max(r[key] for key in ("associativity", "dual_basis", "casimir_equals_six_symbol_sum",
                                     "A_equals_diag_casimir_diag", "A_idempotent", "casimir_idempotent",
                                     "trace_A_minus_expected")) < TOL
        ok &= r["rank_casimir"] == r["expected_rank"]
        ok &= r["rank_A"] == r["expected_rank"] and r["dim_tube_algebra"] == r["sum_dim_V_squared"]
    ok &= all(c["plain_6j_dual_basis_defect"] > 1e-3 and c["naive_dual_casimir_rank"] != c["expected_rank"] for c in ctl)
    for r in diag:
        ok &= r["pairing_lemma_E2"] < TOL and r["action_multiplicative"] < TOL
        ok &= r["negative_control_wrong_crossing"] > 1e-3
    renaming = {f"{a}{b}": n for (a, b), n in sorted(ren.items())}
    write_result(out, {"ok": bool(ok), "staircase_renaming": renaming, "staircase_matchings": len(found),
                       "levels": levels, "negative_controls": ctl, "diagrams": diag},
                 params={"kmax": kmax, "kmax_diagrams": kmax_diag, "tol": TOL})
    print("ok" if ok else "FAILED")
    for r in levels + ctl + diag:
        print(r)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]))
