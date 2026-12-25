"""Independent check of Section 8 of skein-normalisation.md (review SKEIN-r3).

Own q-6j (mpmath, 50 digits), bracket half-twists, no diagrams, none of the author's Section 8 code.
The representation rho_ij is computed from F-moves and half-twists (a route the note does not use),
then: rho multiplicative for the Lemma E1 product; invertible; the preimages of the block identities,
rescaled by the note's L and the gauge of Theorem I, are fixed by the REPOSITORY's P_{T_min}.
Repository code used: tvtorus.projectors.cylinder_projector, lattice.minimal_torus, SU2k (cross-check).
"""
import itertools, json, sys
import numpy as np
from mpmath import mp, mpf, mpc, sin, sqrt, pi, exp
from tvtorus.projectors import cylinder_projector
from tvtorus.lattice import minimal_torus
from tvtorus.qgroup import SU2k
mp.dps = 50

def level(k, a_exp=1, mixed=True, plain=False, repo=True):
    r = k + 2; R = range(k + 1)
    A = exp(mpc(0, 1) * pi * a_exp / (2 * r))          # a_exp odd and coprime to r: primitive 4r-th root
    qi = lambda n: sin(n * pi / r) / sin(pi / r)
    F = [mpf(1)]
    for n in range(1, 3 * k + 6):
        F.append(F[-1] * qi(n))
    adm = lambda a, b, c: (a+b+c) % 2 == 0 and a <= b+c and b <= a+c and c <= a+b and a+b+c <= 2*k
    D_ = [(-1) ** n * qi(n+1) for n in R]; D2 = sum(d*d for d in D_)
    v = [mpc(0, 1) ** n * sqrt(qi(n+1)) for n in R]
    cache = {}
    def G(a, b, i, c, d, j):
        key = (a, b, i, c, d, j)
        if key in cache: return cache[key]
        tri = [(a, b, i), (i, c, d), (b, c, j), (a, d, j)]
        val = mpf(0)
        if all(adm(*t) for t in tri):
            al = [sum(t)//2 for t in tri]
            be = [(a+b+c+d)//2, (a+i+c+j)//2, (b+i+d+j)//2]
            s = mpf(0)
            for z in range(max(al), min(be)+1):
                den = mpf(1)
                for x in al: den *= F[z-x]
                for y in be: den *= F[y-z]
                s += (-1)**z * F[z+1] / den
            for t in tri:
                h = sum(t)//2
                s *= sqrt(F[h-t[0]] * F[h-t[1]] * F[h-t[2]] / F[h+1])
            val = s if plain else s * mpc(0, 1) ** (-(a+b+i+c+d+j))
        cache[key] = val
        return val
    # half twist: c Y_c = lam Y_c
    def lam(a, b, c):
        return (-1) ** ((a+b-c)//2) * A ** ((c*(c+2) - a*(a+2) - b*(b+2)) // 2)
    basis = [(x, u, a, b) for x, u, a, b in itertools.product(R, repeat=4) if adm(x, a, u) and adm(b, x, u)]
    ix = {t: n for n, t in enumerate(basis)}              # E^{x,u}_{b a} : a -> b
    V = {(i, j): [a for a in R if adm(i, j, a)] for i in R for j in R}

    def rho(i, j, t):
        """coefficient m in rho_ij(E) xi_a = m xi_a'."""
        x, u, a, a1 = t
        if a not in V[i, j] or a1 not in V[i, j]: return mpc(0)
        m = mpc(0)
        for p in R:
            if not (adm(j, x, p) and adm(i, p, u)): continue
            for s in R:
                if not (adm(i, x, s) and adm(s, j, u)): continue
                e = lam(j, x, p) / lam(x, i, s) if mixed else lam(j, x, p) * lam(x, i, s)
                m += D_[p] * D_[s] * G(i, j, a1, x, u, p) * e * G(i, x, s, j, u, p) * G(x, i, s, j, u, a)
        return m

    def mul(e2, e1):
        y, w, a1b, a2 = e2; x, u, a, a1 = e1
        out = {}
        if a1 != a1b: return out
        for z in R:
            if not adm(y, x, z): continue
            for rr in R:
                if adm(z, a, rr) and adm(a2, z, rr):
                    c = D_[z]*D_[rr]*G(y, x, z, a, rr, u)*G(y, a1, w, x, rr, u)*G(a2, y, w, x, rr, z)
                    if c != 0: out[(z, rr, a, a2)] = c
        return out

    rh = {ij: {t: rho(*ij, t) for t in basis} for ij in V}
    # multiplicativity
    mult = mpf(0); npairs = 0
    for e1 in basis:
        for e2 in basis:
            if e2[2] != e1[3]: continue
            prod = mul(e2, e1); npairs += 1
            for ij in V:
                lhs = rh[ij][e2] * rh[ij][e1]
                rhs = sum((c * rh[ij][t] for t, c in prod.items()), mpc(0))
                if not (e1[2] in V[ij] and e2[3] in V[ij]): lhs = 0
                mult = max(mult, abs(lhs - rhs))
    # big matrix T -> (+) End V
    units = [(ij, a, a1) for ij in V for a in V[ij] for a1 in V[ij]]
    iu = {t: n for n, t in enumerate(units)}
    Rm = np.zeros((len(units), len(basis)), complex)
    for n, t in enumerate(basis):
        x, u, a, a1 = t
        for ij in V:
            if a in V[ij] and a1 in V[ij]:
                Rm[iu[ij, a, a1], n] = complex(rh[ij][t])
    sv = np.linalg.svd(Rm, compute_uv=False)
    out = {"k": k, "a_exp": a_exp, "dim_T": len(basis), "sum_dimV2": len(units), "pairs": npairs,
           "rho_multiplicative": float(mult), "rho_sv_min": float(sv.min()), "rho_sv_max": float(sv.max()),
           "rho_rank": int((sv > 1e-8*sv.max()).sum())}
    if not repo or out["rho_rank"] < len(basis) or len(units) != len(basis):
        return out
    # preimages of block identities
    I = np.zeros((len(units), len(V)), complex)
    for c, ij in enumerate(V):
        for a in V[ij]: I[iu[ij, a, a], c] = 1
    Z = np.linalg.solve(Rm, I)
    H = [n for n, t in enumerate(basis) if t[2] == t[3]]
    out["central_idempotents_outside_H"] = float(np.abs(np.delete(Z, H, 0)).max(initial=0))
    T = minimal_torus()
    lab, P = None, None
    res = cylinder_projector(T, k, assume_symmetric=False)
    P = res[0] if isinstance(res, tuple) else res
    P = np.asarray(P.toarray() if hasattr(P, "toarray") else P)
    from tvtorus.lattice import admissible_basis  # noqa
    lab = [tuple(int(z) for z in row) for row in admissible_basis(T, k)]
    hix = {(basis[n][0], basis[n][1], basis[n][2]): m for m, n in enumerate(H)}   # (y,p,a)
    ZH = Z[H]
    # repository labelling (a, b, c) = note's (a, p, y) under results/torus_rank_check renaming x0->a, x1->p, x2->y
    perm = [hix[(c, b, a)] for (a, b, c) in lab]
    L = np.array([complex(v[c]*v[a]*v[b]/(D_[c]*D_[b])) for (a, b, c) in lab])
    W = (ZH[perm] * L[:, None])          # claimed eigenvalue-1 vectors of A
    # find the sign gauge g with P = g A g: the DG/principal branch phases
    best = None
    g_all = {"none": np.ones(len(lab)), "half": np.array([(-1.0)**((a+b+c)//2) for a, b, c in lab])}
    for name, g in g_all.items():
        d = float(np.abs(P @ (g[:, None]*W) - g[:, None]*W).max())
        if best is None or d < best[0]: best = (d, name)
    out.update(N=len(lab), P_fixes_vectors=best[0], gauge=best[1], P_fixed_rank=int(np.linalg.matrix_rank(W, 1e-8)),
               P_idem=float(np.abs(P@P-P).max()), P_sym=float(np.abs(P-P.T).max()),
               P_rank=int(np.linalg.matrix_rank(P, 1e-8)), P_trace=float(np.trace(P).real))
    return out

if __name__ == "__main__":
    for k in range(1, int(sys.argv[1]) + 1):
        print(json.dumps(level(k)), flush=True)
    for k in (1, 2, 3):
        print("A-conjugate", json.dumps(level(k, a_exp=-1)), flush=True)
        print("CONTROL same crossing", json.dumps(level(k, mixed=False, repo=False)), flush=True)
        print("CONTROL plain 6j", json.dumps(level(k, plain=True, repo=False)), flush=True)
