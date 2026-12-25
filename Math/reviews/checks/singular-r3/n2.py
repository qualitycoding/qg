"""Review SINGULAR r3: the n = 2 edge move, own contraction; TV92 conditions (*), (**), (***) for the data of 3.1.
From the repository only SU2k.sixj, dim, admissible. Labels are twice-spins."""
import itertools, sys
import numpy as np
from tvtorus.qgroup import SU2k

def run(k):
    q = SU2k(k); L = range(k + 1); n = k + 1
    d = np.array([q.dim(a) for a in L], float)
    D2 = float((d**2).sum())
    w2 = np.array([(-1)**a * d[a] for a in L])
    v = np.array([1j**a * np.sqrt(d[a]) for a in L])
    def tensor(phase):
        T = np.zeros((n,)*6, complex)
        for x in itertools.product(L, repeat=6):
            a, b, c, dd, e, f = x
            if all(q.admissible(*t) for t in ((a,b,c),(a,e,f),(dd,b,f),(dd,e,c))):
                T[x] = q.sixj(*x) * ((1j)**(-sum(x)) if phase else 1)
        return T
    T, P = tensor(True), tensor(False)

    def tet(t, edges):
        """t: tensor, edges: dict frozenset(pair) -> index letter, verts: tuple of 4 vertex names."""
        v0, v1, v2, v3 = t
        return "".join(edges[frozenset(p)] for p in ((v0,v1),(v0,v2),(v1,v2),(v2,v3),(v1,v3),(v0,v3)))
    def E(f):   # edge letters; p0p1 is 'e' on side 0 and 'f' on side 1
        m = {("u","w"):"r",("u","x"):"a",("u","y"):"b",("w","x"):"c",("w","y"):"d",("x","y"):f,
             ("m","u"):"g",("m","w"):"h",("m","x"):"i",("m","y"):"j"}
        return {frozenset(kk): val for kk, val in m.items()}
    s0 = [tet("uwxy", E("e")), tet("uwxy", E("f"))]                       # two tets around uw
    s1 = [tet("mwxy", E("e")), tet("muxy", E("e")), tet("uwmy", E("e")),  # after 1-4 on the first
          tet("uwxm", E("e")), tet("uwxy", E("f"))]
    s2 = [tet("muxy", E("e")), tet("mwxy", E("e")), tet("muxy", E("f")), tet("mwxy", E("f"))]
    def Z(tets, interior, tens, nvint=0, weights=None):
        subs = list(tets) + list(interior)
        ops = [tens]*len(tets) + [(weights or {}).get(c, w2) for c in interior]
        out = np.einsum(",".join(subs) + "->abcdef", *ops, optimize="greedy")
        for ax in range(6):
            sh = [1]*6; sh[ax] = n
            out = out * v.reshape(sh)
        return out * D2**(-nvint) * D2**(-2)      # 4 boundary vertices D^-1 each
    res = {}
    for name, tens in (("tau", T), ("plain6j", P)):
        A = Z(s0, "r", tens); B = Z(s1, "rghij", tens, 1); C = Z(s2, "ghij", tens, 1)
        res[name] = (abs(A).max(), abs(A-B).max(), abs(A-C).max())
    A = Z(s0, "r", T)
    res["ctl_no_new_vertex_weight"] = abs(A - Z(s2, "ghij", T, 0)).max()
    res["ctl_v_instead_of_v2_on_mu"] = abs(A - Z(s2, "ghij", T, 1, {"g": v})).max()
    s2bad = s2[:2] + [tet("muxy", E("e")), tet("mwxy", E("e"))]
    res["ctl_wrong_second_side"] = abs(A - np.einsum(",".join(s2bad+list("ghijf")) + "->abcdef",
        *([T]*4), w2,w2,w2,w2, np.ones(n), optimize="greedy") * D2**-3 *
        np.einsum("a,b,c,d,e,f->abcdef", v,v,v,v,v,v)).max()
    # symmetry of tau under S4 on the vertices
    pairs = [(0,1),(0,2),(1,2),(2,3),(1,3),(0,3)]
    sym = 0
    for s in itertools.permutations(range(4)):
        perm = [pairs.index(tuple(sorted((s[i], s[j])))) for i, j in pairs]
        sym = max(sym, abs(T - T.transpose(perm)).max())
    res["tau_S4_defect"] = sym
    # TV92 (*), (**), (***) with TV's index placement |i j k; l m n|
    adm = q.admissible
    def six(*x): return T[x]
    star = 0
    for j1,j2,j3,j4,j5,j6 in itertools.product(L, repeat=6):
        if adm(j1,j3,j4) and adm(j2,j4,j5) and adm(j1,j3,j6) and adm(j2,j5,j6):
            s = sum(w2[j]*w2[j4]*six(j2,j1,j,j3,j5,j4)*six(j3,j1,j6,j2,j5,j) for j in L)
            star = max(star, abs(s - (j4 == j6)))
    ss = 0
    lhs = np.einsum("j,pajqcb,rjesfc,rptaej->abcefqsrpt", w2, T, T, T, optimize=True) if False else None
    for a,b,c,e,f,j1,j2,j3,j23 in itertools.product(L, repeat=9):
        t1, t2 = (j23,a,e,j1,f,b), (j3,j2,j23,b,f,c)
        ok = lambda t: adm(t[0],t[1],t[2]) and adm(t[0],t[4],t[5]) and adm(t[3],t[1],t[5]) and adm(t[3],t[4],t[2])
        if ok(t1) and ok(t2):
            s = sum(w2[j]*six(j2,a,j,j1,c,b)*six(j3,j,e,j1,f,c)*six(j3,j2,j23,a,e,j) for j in L)
            ss = max(ss, abs(s - six(*t1)*six(*t2)))
    sss = max(abs(sum(w2[a]*w2[b] for a in L for b in L if adm(j,a,b))/w2[j] - D2) for j in L)
    res["TV_star"], res["TV_starstar"], res["TV_starstarstar"] = star, ss, sss
    print("k =", k)
    for kk, val in res.items():
        print("  ", kk, val)

for k in (1, 2, 3):
    run(k)
