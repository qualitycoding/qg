#!/usr/bin/env python3
"""Exact (algebraic) verification of the M-008 q-6j identities for SU(2)_k.

Field: K_k = Q[c]/(m_k(c)), c = q + q^{-1} = 2cos(pi/(k+2)), q = exp(i pi/(k+2)), m_k the minimal polynomial of c
(flint cos_minpoly(2(k+2))).  K_k is the maximal real subfield of Q(zeta_{2(k+2)}).  Every quantum integer
[n] = U_{n-1}(c/2) (Chebyshev, integer polynomial in c) lies in K_k; all arithmetic is exact over Q.

Square roots.  The repo's 6j symbol is  sixj = P * T  with  P = prod over the four triads of sqrt(Delta^2)  (each
Delta^2 in K_k, > 0 because every factorial argument is <= k+1)  and  T = sum_z (-1)^z [z+1]!/(...)  in K_k.
No square root is ever evaluated; each identity is reduced to an equivalent statement in K_k:

 (S) tetrahedral symmetry.  The multiset of four triads is permuted by the tetrahedral group and Delta^2 is a
     symmetric function of its triad, so P is invariant.  Hence sixj(g.j) = sixj(j) for all g  <=>  T(g.j) = T(j)
     in K_k (P > 0).  Checked on generators of the group (as in tests/test_qgroup.py T-002) for all label 6-tuples.
 (O) orthogonality.  sum_x d_x d_f 6j(a b x; c d f) 6j(a b x; c d g): the two prefactors multiply to
     Delta^2(abx) Delta^2(cdx) * s_fg with s_fg = sqrt(D2(adf) D2(cbf) D2(adg) D2(cbg)) independent of x.
     For f = g, s_ff = D2(adf) D2(cbf) in K_k, so the claim is  d_f s_ff sum_x d_x D2(abx)D2(cdx) T_f(x)^2 = 1  in K_k.
     For f != g the claim is  sum_x d_x D2(abx)D2(cdx) T_f(x) T_g(x) = 0  in K_k (s_fg > 0 is a nonzero factor).
 (V) special value {a b c; 0 c b}.  Triads (a,b,c),(a,c,b),(0,b,b),(0,c,c); D2(0,b,b) = 1/d_b, so
     sixj = D2(abc)/sqrt(d_b d_c) * T.  The claim sixj = (-1)^{(A+B+C)/2}/sqrt(d_b d_c) (A,B,C twice-spin)
     is equivalent to  D2(abc) * T = (-1)^{(A+B+C)/2}  in K_k.
 (D) D^2.  sin^2(pi/(k+2)) = (4 - c^2)/4, so the claim is  (4 - c^2) * sum_n [n+1]^2 = 2(k+2)  in K_k.

Usage: verify_m008_exact.py KMAX [OUT.json]
"""
import itertools, json, sys, time, hashlib, platform, subprocess
import flint
from flint import fmpz_poly, fmpq_poly


class Field:
    def __init__(self, k):
        self.k = k
        self.m = fmpq_poly(fmpz_poly.cos_minpoly(2 * (k + 2)).coeffs())
        self.deg = self.m.degree()
        self.one = fmpq_poly([1]); self.zero = fmpq_poly([0])
        self.c = self.red(fmpq_poly([0, 1]))
        N = 3 * k + 12
        qi = [self.zero, self.one, self.c]
        for n in range(2, N + 1):          # [n+1] = c[n] - [n-1]
            qi.append(self.red(self.c * qi[n] - qi[n - 1]))
        self.qi = qi
        self.qf = [self.one]
        for n in range(1, N + 1):
            self.qf.append(self.red(self.qf[-1] * qi[n]))
        self.qfinv = [self.inv(f) for f in self.qf[: k + 2]]  # [n]! invertible for n <= k+1
        self.d = [qi[n + 1] for n in range(k + 1)]

    def red(self, p):
        return p % self.m

    def mul(self, a, b):
        return (a * b) % self.m

    def inv(self, a):
        g, s, t = a.xgcd(self.m)
        assert g.degree() == 0 and g != 0, "non-invertible element"
        return self.red(s / g[0])

    def is_zero(self, a):
        return (a % self.m) == 0


class SixJ:
    def __init__(self, F):
        self.F = F; self.k = F.k; self.cT = {}; self.cD = {}

    def adm(self, a, b, c):
        return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * self.k

    def D2(self, A, B, C):  # Delta^2 (twice-spin args)
        key = tuple(sorted((A, B, C)))
        if key in self.cD: return self.cD[key]
        F = self.F
        m1, m2, m3, m4 = (A + B - C) // 2, (A - B + C) // 2, (-A + B + C) // 2, (A + B + C) // 2 + 1
        v = F.mul(F.mul(F.mul(F.qf[m1], F.qf[m2]), F.qf[m3]), F.qfinv[m4])
        self.cD[key] = v
        return v

    def T(self, j):
        """Racah sum (without the sqrt prefactor); None if some triad inadmissible."""
        if j in self.cT: return self.cT[j]
        j1, j2, j3, j4, j5, j6 = j
        tri = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
        if not all(self.adm(*t) for t in tri):
            return None  # not cached (keeps memory bounded)
        F = self.F
        a = [sum(t) // 2 for t in tri]
        b = [(j1 + j2 + j4 + j5) // 2, (j2 + j3 + j5 + j6) // 2, (j1 + j3 + j4 + j6) // 2]
        tot = F.zero
        for z in range(max(a), min(b) + 1):
            t = F.qf[z + 1]
            for ai in a: t = F.mul(t, F.qfinv[z - ai])
            for bi in b: t = F.mul(t, F.qfinv[bi - z])
            tot = tot + (-t if z % 2 else t)
        tot = F.red(tot)
        self.cT[j] = tot
        return tot


def verify(k):
    F = Field(k); S = SixJ(F); L = range(k + 1)
    out = {"k": k, "field_degree": F.deg, "minimal_polynomial_of_c": [int(x) for x in fmpz_poly.cos_minpoly(2 * (k + 2)).coeffs()]}
    t0 = time.time()
    # (D)
    tot = F.zero
    for n in L: tot = tot + F.mul(F.d[n], F.d[n])
    lhs = F.mul(fmpq_poly([4]) - F.mul(F.c, F.c), F.red(tot))
    out["D2"] = {"ok": F.is_zero(lhs - fmpq_poly([2 * (k + 2)])), "checks": 1}
    # (S)
    nchk = nnz = 0; ok = True
    gens = [lambda j: (j[1], j[0], j[2], j[4], j[3], j[5]), lambda j: (j[0], j[2], j[1], j[3], j[5], j[4]),
            lambda j: (j[3], j[4], j[2], j[0], j[1], j[5]), lambda j: (j[0], j[4], j[5], j[3], j[1], j[2])]
    for j in itertools.product(L, repeat=6):
        v = S.T(j)
        for g in gens:
            w = S.T(g(j)); nchk += 1
            if (v is None) != (w is None) or (v is not None and not F.is_zero(v - w)): ok = False
        if v is not None: nnz += 1
    out["tetrahedral_symmetry"] = {"ok": ok, "checks": nchk, "admissible_tuples": nnz}
    # (V)
    nchk = 0; ok = True
    for A, B, C in itertools.product(L, repeat=3):
        if S.adm(A, B, C):
            T = S.T((A, B, C, 0, C, B)); nchk += 1
            prod = F.mul(S.D2(A, B, C), T)
            if not F.is_zero(prod - (-1 if ((A + B + C) // 2) % 2 else 1)): ok = False
    out["special_value"] = {"ok": ok, "checks": nchk}
    # (O)
    nchk = 0; ok = True; nd = 0
    for a, b, c, d in itertools.product(L, repeat=4):
        fs = [f for f in L if S.adm(a, d, f) and S.adm(b, c, f)]
        xs = [x for x in L if S.adm(a, b, x) and S.adm(c, d, x)]
        for f in fs:
            for g in fs:
                if g < f: continue
                s = F.zero
                for x in xs:
                    Tf, Tg = S.T((a, b, x, c, d, f)), S.T((a, b, x, c, d, g))
                    s = s + F.mul(F.mul(F.d[x], F.mul(S.D2(a, b, x), S.D2(c, d, x))), F.mul(Tf, Tg))
                s = F.red(s); nchk += 1
                if f == g:
                    val = F.mul(F.mul(F.d[f], F.mul(S.D2(a, d, f), S.D2(c, b, f))), s)
                    if not F.is_zero(val - 1): ok = False
                else:
                    if not F.is_zero(s): ok = False
    out["orthogonality"] = {"ok": ok, "checks": nchk}
    out["seconds"] = round(time.time() - t0, 2)
    return out


if __name__ == "__main__":
    kmax = int(sys.argv[1]); outp = sys.argv[2] if len(sys.argv) > 2 else None
    res = []
    for k in range(1, kmax + 1):
        r = verify(k); res.append(r)
        print(k, {n: r[n]["ok"] for n in ("D2", "tetrahedral_symmetry", "special_value", "orthogonality")}, r["seconds"], flush=True)
    doc = {"script": "scripts/verify_m008_exact.py", "python_flint": flint.__version__, "python": platform.python_version(),
           "kmax": kmax, "results": res, "all_ok": all(r[n]["ok"] for r in res for n in ("D2", "tetrahedral_symmetry", "special_value", "orthogonality")),
           "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()}
    if outp:
        json.dump(doc, open(outp, "w"), indent=1)
