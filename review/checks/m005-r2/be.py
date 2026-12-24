"""Full enumeration of (TV-BE) with own 6j (binary64), k given on the command line. Points a..e, nine labels."""
import sys, itertools
from own import Q
for k in map(int, sys.argv[1:]):
    G = Q(k); T = G.tau; L = range(k+1)
    tri = {}
    for a, b in itertools.product(L, L): tri[a, b] = [c for c in L if G.adm(a, b, c)]
    n = 0; worst = 0.0; bad = 0; nz = 0
    for ab, ac in itertools.product(L, L):
        for bc in L:          # face abc is NOT imposed: the RHS does not contain it, so it must vanish when abc is inadmissible
            for ad, bd in itertools.product(L, L):
                if not G.adm(ab, ad, bd): continue
                for cd in set(tri[ac, ad]) & set(tri[bc, bd]):
                    for ae in L:
                        for be in tri[ab, ae]:
                            for ce in set(tri[ac, ae]) & set(tri[bc, be]):
                                # tau[pqrs]: columns (pq,rs),(pr,qs),(ps,qr) -> six-j (pq,pr,ps; rs,qs,qr); faces are the triads
                                def tet(pq, pr, ps, qr, qs, rs): return T(pq, pr, qr, rs, qs, ps)
                                lhs = tet(ab, ac, ad, bc, bd, cd)*tet(ab, ac, ae, bc, be, ce)
                                rhs = 0
                                for r in L:
                                    rhs += G.w[r]**2 * tet(ab, ad, ae, bd, be, r)*tet(bc, bd, be, cd, ce, r)*tet(ac, ad, ae, cd, ce, r)
                                err = abs(lhs-rhs); n += 1; nz += abs(lhs) > 1e-9
                                worst = max(worst, err); bad += err > 1e-8
    print(f"k={k}: six-face tuples {n}, nonzero LHS {nz}, max|lhs-rhs| {worst:.1e}, failures {bad}", flush=True)
