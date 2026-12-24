"""Part 2: DG (3.9f)+(A8), TW (5), (BE-R) on random tuples, own sixj; cross-check vs repo sixj (mp50)."""
import sys, random
import mpmath as mp
from be_check import Q, BE_R
mp.mp.dps = 60

def gen_sample(Qk, rng, names, faces, tries=2000):
    """assign labels sequentially, enforcing admissibility of every face as soon as its labels are known"""
    k = Qk.k
    for _ in range(tries):
        asg = {}; ok = True
        for nm in names:
            cands = []
            for v in range(k + 1):
                asg[nm] = v
                good = True
                for f in faces:
                    if nm in f and all(t in asg for t in f):
                        if not Qk.adm(*[asg[t] for t in f]): good = False; break
                if good: cands.append(v)
            if not cands: ok = False; break
            asg[nm] = rng.choice(cands)
        if ok: return asg
    return None

def sixj_names(Qk, s, names6): return Qk.sixj(*[s[n] for n in names6])

def F(Qk, s, up, lo):  # F^{ijm}_{kln}
    i, j, m = up; kk, l, n = lo
    I, J, M, K, L, N = [s[t] for t in (i, j, m, kk, l, n)]
    if not (Qk.adm(I, J, M) and Qk.adm(I, L, N) and Qk.adm(K, J, N) and Qk.adm(K, L, M)): return mp.mpf(0)
    sg = (-1) ** ((I + J + K + L) // 2)
    return sg * mp.sqrt(Qk.d(M) * Qk.d(N)) * Qk.sixj(I, J, M, K, L, N)

def DG(Qk, s):
    # (3.9f): sum_n F^{ijm}_{kln} F^{pql}_{nir} F^{rqn}_{kjs} = F^{ijm}_{spr} F^{pql}_{kms}
    tot = mp.mpf(0)
    for n in range(Qk.k + 1):
        s2 = dict(s); s2['n'] = n
        tot += F(Qk, s2, 'ijm', 'kln') * F(Qk, s2, 'pql', 'nir') * F(Qk, s2, 'rqn', 'kjs')
    rhs = F(Qk, s, 'ijm', 'spr') * F(Qk, s, 'pql', 'kms')
    return tot, rhs

def TW5(Qk, s):
    # TW (5) with spins j_ab := s[ab] (twice-spin labels): 
    g = lambda *a: Qk.sixj(*[s[t] for t in a])
    tot = mp.mpf(0)
    for x in range(Qk.k + 1):
        s['j15'] = x
        z2 = sum(s[t] for t in ['j12','j13','j14','j15','j23','j24','j25','j34','j35','j45'])
        t = g('j13','j34','j14','j45','j15','j35') * g('j12','j24','j14','j45','j15','j25') * g('j12','j23','j13','j35','j15','j25')
        if t == 0: continue
        assert z2 % 2 == 0
        tot += (-1) ** (z2 // 2) * Qk.d(x) * t
    del s['j15']
    # sixj {j23 j34 j24; j14 j12 j13} {j23 j34 j24; j45 j25 j35}
    rhs = g('j23','j34','j24','j14','j12','j13') * g('j23','j34','j24','j45','j25','j35')
    return tot, rhs

if __name__ == '__main__':
    from tvtorus.qgroup import SU2k
    ks = [int(v) for v in sys.argv[1].split(',')]; N = int(sys.argv[2]); rng = random.Random(7)
    for k in ks:
        Qk = Q(k); G = SU2k(k, precision='mp50')
        # cross-check own sixj vs repo on random admissible tuples
        mx = 0
        for _ in range(60):
            s = gen_sample(Qk, rng, list('ABCDEF'), [('A','B','C'),('A','E','F'),('D','B','F'),('D','E','C')])
            if s is None: continue
            v = [s[c] for c in 'ABCDEF']
            mx = max(mx, abs(Qk.sixj(*v) - mp.mpf(str(G.sixj(*v)))) )
        res = {}
        # DG: faces from RHS only
        dgf = [('i','j','m'),('i','p','r'),('s','j','r'),('s','p','m'),('p','q','l'),('p','m','s'),('k','q','s'),('k','m','l')]
        twf = [('j23','j34','j24'),('j23','j45','j25'),('j23','j45','j25')]
        e_dg = e_tw = e_be = 0; nz = 0; ctl = 0
        for _ in range(N):
            s = gen_sample(Qk, rng, list('ijmpqlrsk'), dgf)
            if s is None: continue
            L, R = DG(Qk, s); e_dg = max(e_dg, abs(L - R)); nz += (R != 0)
            # control: DG without the (-1)^{i+j+k+l} sign in A8 -> should fail
        # TW (5): faces of RHS 6j's: {j23 j34 j24; j14 j12 j13}: (23,34,24),(23,12,13),(14,34,13),(14,12,24); {j23 j34 j24; j45 j25 j35}: (23,34,24),(23,25,35),(45,34,35),(45,25,24)
        twf = [('j23','j34','j24'),('j23','j12','j13'),('j14','j34','j13'),('j14','j12','j24'),('j23','j25','j35'),('j45','j34','j35'),('j45','j25','j24')]
        # note: faces use TW names; spin triple convention (a,b,c) all in twice-spins
        nztw = 0
        for _ in range(N):
            s = gen_sample(Qk, rng, ['j12','j13','j14','j23','j24','j25','j34','j35','j45'], twf)
            if s is None: continue
            L, R = TW5(Qk, s); e_tw = max(e_tw, abs(L - R)); nztw += (R != 0)
        # BE-R on RHS-admissible tuples: {q p r; a e d}: (q p r)(q e d)(a p d)(a e r); {q p r; b f c}: (q f c)(b p c)(b f r)
        bef = [('q','p','r'),('q','e','d'),('a','p','d'),('a','e','r'),('q','f','c'),('b','p','c'),('b','f','r')]
        nzbe = 0; ctlbe = 0
        for _ in range(N):
            s = gen_sample(Qk, rng, list('qpredabfc'), bef)
            if s is None: continue
            L, R = BE_R(Qk, *[s[c] for c in 'abcdefpqr']); e_be = max(e_be, abs(L - R)); nzbe += (R != 0)
            L2, R2 = BE_R(Qk, *[s[c] for c in 'abcdefpqr'], sign=False); ctlbe = max(ctlbe, abs(L2 - R2))
        print(f'k={k} own-vs-repo sixj maxdiff {mp.nstr(mx,3)} | DG(3.9f)+A8 max|L-R| {mp.nstr(e_dg,3)} ({nz} nonzero rhs) | TW(5) {mp.nstr(e_tw,3)} ({nztw} nz) | BE-R {mp.nstr(e_be,3)} ({nzbe} nz); control BE-R w/o sign {mp.nstr(ctlbe,3)}', flush=True)
