"""Reviewer r3's own q-6j (Racah formula), staircase state sums and gluing enumeration. From the repository: lattice only."""
import itertools, math, functools
import numpy as np

class Q:
    def __init__(s, k):
        s.k = k; r = k + 2
        br = lambda n: math.sin(math.pi*n/r)/math.sin(math.pi/r)
        s.f = [1.0]
        for n in range(1, k+2): s.f.append(s.f[-1]*br(n))
        s.d = [br(n+1) for n in range(k+1)]
        s.D2 = sum(x*x for x in s.d)
        n = k+1
        s.six = np.zeros((n,)*6)
        for a in itertools.product(range(n), repeat=6):
            s.six[a] = s._sixj(*a)
        g = np.indices((n,)*6).sum(0)
        s.tau = s.six * (1j)**(-(g % 4))
    def adm(s, a, b, c):
        return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b and a+b+c <= 2*s.k
    def _sixj(s, j1, j2, j3, j4, j5, j6):
        tri = [(j1,j2,j3), (j1,j5,j6), (j4,j2,j6), (j4,j5,j3)]
        if not all(s.adm(*t) for t in tri): return 0.0
        f = s.f
        def delta(a,b,c): return math.sqrt(f[(a+b-c)//2]*f[(a-b+c)//2]*f[(-a+b+c)//2]/f[(a+b+c)//2+1])
        A = [sum(t)//2 for t in tri]
        B = [(j1+j2+j4+j5)//2, (j1+j3+j4+j6)//2, (j2+j3+j5+j6)//2]
        tot = 0.0
        for z in range(max(A), min(B)+1):
            if z+1 > s.k+1: continue
            den = 1.0
            for a in A: den *= f[z-a]
            for b in B: den *= f[b-z]
            tot += (-1)**z * f[z+1]/den
        for t in tri: tot *= delta(*t)
        return tot

def tets(tri, x='x', y='y'):
    v0,v1,v2,a,b,c = tri   # a=e01, b=e12, c=e02 ; order {e01 e12 e02; e23 e03 e13}
    X = lambda e: ('x',e); Y = lambda e: ('y',e); d = lambda e: ('d',e); t = lambda v: ('t',v)
    return [(X(a),X(b),X(c),t(v2),d(c),d(b)),
            (X(a),t(v1),d(a),Y(b),d(c),d(b)),
            (t(v0),Y(a),d(a),Y(b),d(c),Y(c))]

class Cyl:
    """A (TV, DG branch) or P (D-003) entry by einsum over t, delta."""
    def __init__(s, q, V, E, tris):
        s.q, s.V, s.E, s.tris = q, V, E, tris
        s.T = [t for tri in tris for t in tets(tri)]
    def entry(s, x, y, tv):
        q = s.q; n = q.k+1
        tensor = q.tau if tv else q.six
        ops, letters = [], {}
        def L(v):
            if v not in letters: letters[v] = len(letters)
            return letters[v]
        for t in s.T:
            arr = tensor; idx = []; sl = []
            for lab in t:
                if lab[0] == 'x': sl.append(x[lab[1]])
                elif lab[0] == 'y': sl.append(y[lab[1]])
                else: sl.append(slice(None)); idx.append(L(lab))
            ops += [arr[tuple(sl)], idx]
        for lab, i in list(letters.items()):
            w = np.array([((-1)**m if tv else 1)*q.d[m] for m in range(n)])
            ops += [w, [i]]
        val = np.einsum(*ops, [], optimize='greedy')
        phase = (lambda m: (1j)**m) if tv else (lambda m: 1)
        bw = 1
        for e in range(s.E):
            bw *= phase(x[e])*phase(y[e])*math.sqrt(q.d[x[e]]*q.d[y[e]])
        return complex(val)*bw/q.D2**s.V

def basis(q, E, tris):
    out = []
    def rec(x):
        e = len(x)
        for t in tris:
            if max(t[3:]) == e-1 and not q.adm(*(x[i] for i in t[3:])): return
        if e == E: out.append(tuple(x)); return
        for m in range(q.k+1): rec(x+[m])
    rec([])
    return out

SL = ((0,1),(1,2),(0,2))
def glue(pairs, F):
    """pairs: list of ((f,slot),(g,slot)) order preserving. -> V, E, tris"""
    par = {(f,i):(f,i) for f in range(F) for i in range(3)}
    def find(u):
        while par[u] != u: u = par[u]
        return u
    eid = {}
    for e,(a,b) in enumerate(pairs):
        eid[a] = eid[b] = e
        for i,j in zip(SL[a[1]], SL[b[1]]): par[find((a[0],i))] = find((b[0],j))
    vid = {}
    tris = []
    for f in range(F):
        vs = [vid.setdefault(find((f,i)), len(vid)) for i in range(3)]
        tris.append(tuple(vs) + tuple(eid[(f,s)] for s in range(3)))
    return len(vid), len(pairs), tris

def matchings(items):
    if not items: yield []; return
    for i in range(1, len(items)):
        for r in matchings(items[1:i]+items[i+1:]):
            yield [(items[0], items[i])] + r

def topology(pairs, F):
    """(connected, orientable) via the orientation double cover: nodes (f,+-1)."""
    sg = lambda s: -1 if s == 2 else 1
    par = {(f,o):(f,o) for f in range(F) for o in (1,-1)}
    def find(u):
        while par[u] != u: u = par[u]
        return u
    for (f,s),(g,t) in pairs:
        for o in (1,-1):
            o2 = -o*sg(s)*sg(t)     # induced directions opposite
            par[find((f,o))] = find((g,o2))
    roots = {find(u) for u in par}
    orientable = all(find((f,1)) != find((f,-1)) for f in range(F))
    fp = list(range(F))
    def ff(u):
        while fp[u] != u: u = fp[u]
        return u
    for (f,s),(g,t) in pairs: fp[ff(f)] = ff(g)
    return len({ff(f) for f in range(F)}) == 1, orientable
