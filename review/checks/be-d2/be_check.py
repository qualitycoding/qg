"""Independent check of BE identities (reviewer be-d2). Own mpmath implementation of TW (6)-(7) and DG (A5)-(A8).
Only cross-check against repo: tvtorus.qgroup.SU2k.sixj."""
import sys, random, itertools
import mpmath as mp
mp.mp.dps = 60

class Q:
    def __init__(s, k):
        s.k = k; s.r = k + 2
        s.th = mp.pi / s.r
        s._f = {}
    def qi(s, n):  # quantum integer
        return mp.sin(n * s.th) / mp.sin(s.th)
    def qf(s, n):
        assert n >= 0
        if n not in s._f:
            s._f[n] = mp.mpf(1) if n == 0 else s.qf(n - 1) * s.qi(n)
        return s._f[n]
    def d(s, n): return s.qi(n + 1)          # twice-spin n
    def adm(s, a, b, c):
        return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * s.k
    def Delta(s, A, B, C):  # twice spins; TW Delta(abc)
        return mp.sqrt(s.qf((A + B - C) // 2) * s.qf((A - B + C) // 2) * s.qf((-A + B + C) // 2) / s.qf((A + B + C) // 2 + 1))
    def sixj(s, A, B, C, D, E, F):
        """TW eq (6)-(7) in TW positions: A=j12,B=j23,C=j13,D=j34,E=j14,F=j24 (twice-spins)."""
        tri = [(A, B, C), (C, D, E), (B, D, F), (A, F, E)]
        if not all(s.adm(*t) for t in tri): return mp.mpf(0)
        pref = mp.mpf(1)
        for t in tri: pref *= s.Delta(*t)
        lo = max(sum(t) // 2 for t in tri)
        hi = min((A + B + D + E) // 2, (A + C + D + F) // 2, (B + C + E + F) // 2)
        tot = mp.mpf(0)
        for z in range(lo, hi + 1):
            f = 1
            for t in tri: f *= s.qf(z - sum(t) // 2)
            f *= s.qf((A + B + D + E) // 2 - z) * s.qf((A + C + D + F) // 2 - z) * s.qf((B + C + E + F) // 2 - z)
            tot += (-1) ** z * s.qf(z + 1) / f
        return pref * tot

def BE_R(Qk, a, b, c, d, e, f, p, q, r, sign=True):
    S9 = a + b + c + d + e + f + p + q + r
    lhs = mp.mpf(0)
    for x in range(Qk.k + 1):
        t = Qk.sixj(a, b, x, c, d, p) * Qk.sixj(c, d, x, e, f, q) * Qk.sixj(e, f, x, b, a, r)
        if t == 0: continue
        assert (S9 + x) % 2 == 0
        s = (-1) ** ((S9 + x) // 2) if sign else 1
        lhs += s * Qk.d(x) * t
    rhs = Qk.sixj(q, p, r, a, e, d) * Qk.sixj(q, p, r, b, f, c)
    return lhs, rhs

def tau(Qk, *j, sgn=-1):
    return (mp.mpc(0, 1)) ** (sgn * sum(j)) * Qk.sixj(*j)

def TV_BE(Qk, x, sgn=-1, w='signed'):
    ab, ac, bc, ad, bd, cd, ae, be, ce = x
    L = tau(Qk, ab, ac, bc, cd, bd, ad, sgn=sgn) * tau(Qk, ab, ac, bc, ce, be, ae, sgn=sgn)
    R = mp.mpc(0)
    for r in range(Qk.k + 1):
        t = tau(Qk, ab, ad, bd, r, be, ae, sgn=sgn) * tau(Qk, bc, bd, cd, r, ce, be, sgn=sgn) * tau(Qk, ac, ad, cd, r, ce, ae, sgn=sgn)
        if t == 0: continue
        w2 = (-1) ** r * Qk.d(r) if w == 'signed' else Qk.d(r)
        R += w2 * t
    return L, R

def pick(Qk, rng, a, b):
    lo = abs(a - b); hi = min(a + b, 2 * Qk.k - a - b)
    if lo > hi: return None
    return rng.randrange(lo, hi + 1, 2)

def sample_x(Qk, rng):
    """9-tuple (ab,ac,bc,ad,bd,cd,ae,be,ce) with the six faces abd,acd,bcd,abe,ace,bce admissible; abc face unconstrained."""
    k = Qk.k
    while True:
        ab = rng.randrange(k + 1); ad = rng.randrange(k + 1); ac = rng.randrange(k + 1); ae = rng.randrange(k + 1)
        bd = pick(Qk, rng, ab, ad); cd = pick(Qk, rng, ac, ad); be = pick(Qk, rng, ab, ae); ce = pick(Qk, rng, ac, ae)
        if None in (bd, cd, be, ce): continue
        # bc must satisfy bcd (bc,bd,cd) and bce (bc,be,ce)
        lo = max(abs(bd - cd), abs(be - ce)); hi = min(bd + cd, be + ce, 2 * k - bd - cd, 2 * k - be - ce)
        cands = [v for v in range(lo, hi + 1) if v <= k and Qk.adm(v, bd, cd) and Qk.adm(v, be, ce)]
        if not cands: continue
        bc = rng.choice(cands)
        return (ab, ac, bc, ad, bd, cd, ae, be, ce)

if __name__ == '__main__':
    ks = [int(v) for v in sys.argv[1].split(',')]; N = int(sys.argv[2]); rng = random.Random(20261219)
    for k in ks:
        Qk = Q(k)
        # (0) cross-check own sixj vs repo
        mx6 = 0
        try:
            from tvtorus.qgroup import SU2k
            G = SU2k(k, precision='mpmath') if 'precision' in SU2k.__init__.__code__.co_varnames else SU2k(k)
            have = True
        except Exception as ex:
            have = False; print('repo import fail', ex)
        nnz = 0; maxerr = {'BE_R': 0, 'TV': 0}; ctl = {'sgn+': 0, 'w_unsigned': 0, 'no_phase': 0}
        nonorb = 0; abc_inadm = 0; nz_lhs = 0
        for _ in range(N):
            x = sample_x(Qk, rng)
            ab, ac, bc, ad, bd, cd, ae, be, ce = x
            if Qk.adm(ab, ac, bc): nz_lhs += 1
            else: abc_inadm += 1
            L, R = TV_BE(Qk, x)
            maxerr['TV'] = max(maxerr['TV'], abs(L - R))
            for name, kw in [('sgn+', dict(sgn=+1)), ('w_unsigned', dict(w='unsigned')), ('no_phase', dict(sgn=0))]:
                L2, R2 = TV_BE(Qk, x, **kw); ctl[name] = max(ctl[name], abs(L2 - R2))
            # (BE-R) via dictionary TW(5)->(BE-R): label sets: a=ab,.. use the TV dictionary: BE-R with
            # (a,b,c,d,e,f,p,q,r) <- derived below from TV: terms {ab ad bd; r be ae}{bc bd cd; r ce be}{ac ad cd; r ce ae}
            # BE-R term {a b x; c d p}{c d x; e f q}{e f x; b a r}: faces (a b x)(a d p)(c b p)(c d x) etc. Use the brute search below instead.
        print(k, 'samples', N, 'abc-inadmissible', abc_inadm, 'max|L-R| TV', mp.nstr(maxerr['TV'], 3), 'controls max|L-R|', {a: mp.nstr(b, 3) for a, b in ctl.items()}, flush=True)
