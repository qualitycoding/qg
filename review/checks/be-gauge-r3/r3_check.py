#!/usr/bin/env python3
"""Round-3 checks of BE-gauge.md: (S), section 5.4, index form of the raw pentagon.  Own Racah code; no repository code
(except the optional cross-check `cross`, which needs PYTHONPATH=src)."""
import itertools, math, random, cmath
from functools import lru_cache
from mpmath import mp, mpf, sin, pi, sqrt
mp.dps = 40

def make(k, num=mpf, S=sin, PI=pi, R=sqrt):
    f = [num(1)]
    for n in range(1, k + 2):
        f.append(f[-1] * S(n * PI / (k + 2)) / S(PI / (k + 2)))
    def adm(a, b, c):
        return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b and a+b+c <= 2*k
    def delta(a, b, c):
        return R(f[(a+b-c)//2]*f[(a-b+c)//2]*f[(-a+b+c)//2]/f[(a+b+c)//2+1])
    @lru_cache(maxsize=None)
    def six(j1, j2, j3, j4, j5, j6):
        fc = ((j1,j2,j3), (j1,j5,j6), (j4,j2,j6), (j4,j5,j3))
        if not all(adm(*t) for t in fc):
            return num(0)
        lo = [sum(t)//2 for t in fc]
        hi = [(j1+j2+j4+j5)//2, (j2+j3+j5+j6)//2, (j1+j3+j4+j6)//2]
        tot = num(0)
        for z in range(max(lo), min(hi)+1):
            if z > k:            # [z+1]! = 0
                break
            den = num(1)
            for a in lo: den *= f[z-a]
            for b in hi: den *= f[b-z]
            tot += (-1)**z * f[z+1] / den
        p = num(1)
        for t in fc: p *= delta(*t)
        return p * tot
    return f, adm, six

# vertex-permutation action, TW layout {j12 j23 j13; j34 j14 j24}
LAYOUT = [(1,2), (2,3), (1,3), (3,4), (1,4), (2,4)]
POS = {frozenset(e): i for i, e in enumerate(LAYOUT)}
PERMS = [tuple(POS[frozenset((s[a-1], s[b-1]))] for a, b in LAYOUT) for s in itertools.permutations((1,2,3,4))]

def adm_sextuples(k, adm):
    L = range(k+1)
    for j1, j2, j3 in itertools.product(L, repeat=3):
        if not adm(j1,j2,j3): continue
        for j5, j6 in itertools.product(L, repeat=2):
            if not adm(j1,j5,j6): continue
            for j4 in L:
                if adm(j4,j2,j6) and adm(j4,j5,j3):
                    yield (j1,j2,j3,j4,j5,j6)

def check_S(kmax=9):
    assert len(set(PERMS)) == 24
    for k in range(1, kmax+1):
        f, adm, six = make(k)
        n = 0; worst = mpf(0); broken = mpf(0); edge = 0
        for t in adm_sextuples(k, adm):
            v = six(*t); n += 1
            if 0 in t or k in t or any(sum(x) == 2*k for x in ((t[0],t[1],t[2]),(t[0],t[4],t[5]))): edge += 1
            for p in PERMS:
                worst = max(worst, abs(six(*[t[i] for i in p]) - v))
            broken = max(broken, abs(six(t[3],t[1],t[2],t[0],t[4],t[5]) - v))   # one-column flip: NOT a symmetry
        print(f"S k={k}: sextuples={n} (with a 0/k/level-boundary label {edge}) max24={float(worst):.1e} control_one_column_flip={float(broken):.3f}", flush=True)
    # non-admissible: every relabelling stays non-admissible
    for k in (3, 6):
        f, adm, six = make(k); bad = 0
        for t in itertools.product(range(k+1), repeat=6):
            z = [six(*[t[i] for i in p]) == 0 for p in PERMS]
            if six(*t) == 0 and not all(z): bad += 1
        print(f"S k={k}: all {(k+1)**6} sextuples, zero/nonzero mismatches {bad}")
    rng = random.Random(7)
    for k in (19, 30, 61):
        f, adm, six = make(k); worst = mpf(0); n = 0
        special = [0, 1, k//2, k-1, k]
        while n < 300:
            t = tuple(rng.choice(special) if rng.random() < .6 else rng.randrange(k+1) for _ in range(6))
            v = six(*t)
            if v == 0: continue
            n += 1
            for p in PERMS:
                worst = max(worst, abs(six(*[t[i] for i in p]) - v))
        print(f"S k={k}: 300 boundary-biased nonzero samples, max24={float(worst):.1e}", flush=True)

# ---- section 5.4: raw pentagon
def check_54(kmax=6):
    rng = random.Random(3)
    for k in range(1, kmax+1):
        f, adm, six = make(k, float, math.sin, math.pi, math.sqrt)
        def th(a, b, c):   # TW p. 8, twice-spins
            return (-1)**((a+b+c)//2) * f[(a+b-c)//2]*f[(a-b+c)//2]*f[(-a+b+c)//2]*f[(a+b+c)//2+1] / (f[a]*f[b]*f[c])
        lam = {}
        def l(*v):    # random ordered vertex rescaling (a,b -> c), no symmetry at all
            if v not in lam: lam[v] = cmath.rect(rng.uniform(.5, 2), rng.uniform(0, 6.3))
            return lam[v]
        def M(a, b, x, c, t, y, gauge):
            s = six(a,b,x,c,t,y)
            if s == 0: return 0.0
            v = (-1)**((a+b+c+t)//2) * f[x] * 0 + 0  # placeholder
            d = math.sin((x+1)*math.pi/(k+2))/math.sin(math.pi/(k+2))
            v = (-1)**((a+b+c+t)//2) * d * math.sqrt(abs(th(b,c,y)*th(a,y,t)/(th(a,b,x)*th(x,c,t)))) * s
            if gauge:
                v *= l(b,c,y)*l(a,y,t)/(l(a,b,x)*l(x,c,t))
            return v
        L = range(k+1)
        n = 0; worst = [0.0, 0.0]; ctl_nosign = 0.0; ctl_swap = 0.0; zero_lhs = 0
        # nine labels: j12 j23 j34 j45 j15 j13 j14 j35 j25 ; six end-tree vertices admissible
        for a, b, x13 in itertools.product(L, repeat=3):
            if not adm(a,b,x13): continue
            for c, t14 in itertools.product(L, repeat=2):
                if not adm(x13,c,t14): continue
                for dd, e in itertools.product(L, repeat=2):
                    if not adm(t14,dd,e): continue
                    for y35 in L:
                        if not adm(c,dd,y35): continue
                        for y25 in L:
                            if not (adm(b,y35,y25) and adm(a,y25,e)): continue
                            n += 1
                            if not adm(x13,y35,e): zero_lhs += 1
                            for g in (False, True):
                                lhs = M(a,b,x13,y35,e,y25,g) * M(x13,c,t14,dd,e,y35,g)
                                rhs = sum(M(b,c,z,dd,y25,y35,g)*M(a,z,t14,dd,e,y25,g)*M(a,b,x13,c,t14,z,g) for z in L)
                                scale = 1.0
                                worst[g] = max(worst[g], abs(lhs-rhs)/max(scale, abs(lhs)))
                            # the displayed S-identity and two controls
                            S9 = a+b+x13+c+t14+dd+e+y35+y25
                            sl = six(a,b,x13,y35,e,y25)*six(x13,c,t14,dd,e,y35)
                            def rs(sign, sw):
                                tot = 0.0
                                for z in L:
                                    if (S9+z) % 2: continue
                                    d = math.sin((z+1)*math.pi/(k+2))/math.sin(math.pi/(k+2))
                                    s = (-1)**((S9+z)//2) if sign else 1
                                    third = six(a,b,x13,c,t14,z)
                                    mid = six(a,z,t14,dd,e,y25) if not sw else six(z,a,t14,dd,e,y25)
                                    tot += s*d*six(b,c,z,dd,y25,y35)*mid*third
                                return tot
                            worst_S = abs(sl - rs(True, False))
                            worst[0] = max(worst[0], worst_S)
                            ctl_nosign = max(ctl_nosign, abs(sl-rs(False, False)))
                            ctl_swap = max(ctl_swap, abs(sl-rs(True, True)))
        print(f"5.4 k={k}: tuples={n} (LHS face (13,35,15) inadmissible: {zero_lhs}) resid_plain={worst[0]:.1e} resid_random_ordered_gauge={worst[1]:.1e} "
              f"ctl_no_sign={ctl_nosign:.3f} ctl_swapped_slot={ctl_swap:.3f}", flush=True)

# ---- is the raw pentagon literally of the index form (3.9f)?
def index_form():
    DL = [("ijmkln"), ("pqlnir"), ("rqnkjs")]; DR = ["ijmspr", "pqlkms"]
    T = lambda s: s.split(",")
    PAIR = [T("12,23,13,35,15,25"), T("13,34,14,45,15,35")]
    SUM = [T("23,34,24,45,25,35"), T("12,24,14,45,15,25"), T("12,23,13,34,14,24")]
    sols = []
    for sig in itertools.permutations(range(6)):
        for ps in itertools.permutations(range(3)):
            for pp in itertools.permutations(range(2)):
                m = {}; ok = True
                for src, tgt in [(DL[i], SUM[ps[i]]) for i in range(3)] + [(DR[i], PAIR[pp[i]]) for i in range(2)]:
                    for slot in range(6):
                        a, b = src[slot], tgt[sig[slot]]
                        if m.setdefault(a, b) != b: ok = False; break
                    if not ok: break
                if ok and len(set(m.values())) == len(m) == 10 and m["n"] == "24":
                    sols.append((sig, ps, pp, m))
    print("raw pentagon as (3.9f) with F^{ijm}_{kln} = M(slots permuted by sigma): solutions", len(sols))
    for s in sols[:6]:
        print("  sigma (M slot sigma[i] receives F slot i):", s[0], s[3])

if __name__ == "__main__":
    index_form(); check_54(); check_S()
