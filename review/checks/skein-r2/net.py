"""Own Temperley-Lieb network evaluator (reviewer, round 2). No repository code.
Loop = -A^2-A^-2. A state = {perfect matching on open ports: coefficient}. No signs, no crossings;
planarity is the caller's responsibility (cyclic orders taken from a plane drawing)."""
import cmath, math
from functools import lru_cache

class TL:
    def __init__(s, k, Aexp=1):
        s.k = k
        s.A = cmath.exp(1j*math.pi*Aexp/(2*(k+2)))   # A^2 = q for Aexp in {1, 1+2(k+2)}
        s.d = -(s.A**2 + s.A**-2)
        s.cache = {}
    def qi(s, n):
        return ((s.A**(2*n) - s.A**(-2*n))/(s.A**2 - s.A**-2)).real
    def Delta(s, n): return (-1)**n*s.qi(n+1)
    def qf(s, n):
        r = 1.0
        for m in range(1, n+1): r *= s.qi(m)
        return r
    # ---- states
    def prod(s, x, y):
        return {m1 | m2: c1*c2 for m1, c1 in x.items() for m2, c2 in y.items()}
    def glue(s, x, pairs):
        out = {}
        for m, c in x.items():
            p = {}
            for a, b in m: p[a] = b; p[b] = a
            for a, b in pairs:
                u = p.pop(a)
                if u == b:
                    p.pop(b); c *= s.d; continue
                v = p.pop(b); p[u] = v; p[v] = u
            key = frozenset((a, b) for a, b in p.items() if repr(a) < repr(b))
            out[key] = out.get(key, 0) + c
        return out
    @staticmethod
    def M(pairs):
        return frozenset((a, b) if repr(a) < repr(b) else (b, a) for a, b in pairs)
    def rename(s, x, f):
        return {s.M((f(a), f(b)) for a, b in m): c for m, c in x.items()}
    # ---- Jones-Wenzl: ports ('b',i) bottom, ('t',i) top
    def jw(s, n):
        if n in s.cache: return s.cache[n]
        if n == 0: r = {frozenset(): 1.0}
        elif n == 1: r = {s.M([(('b',0),('t',0))]): 1.0}
        else:
            g = s.prod(s.jw(n-1), {s.M([(('b',n-1),('t',n-1))]): 1.0})     # f_{n-1} x 1
            U = {s.M([(('b',i),('t',i)) for i in range(n-2)] + [(('b',n-2),('b',n-1)), (('t',n-2),('t',n-1))]): 1.0}
            def stack(lo, hi):
                L = s.rename(lo, lambda p: ('L',p) if p[0]=='t' else p)
                H = s.rename(hi, lambda p: ('H',p) if p[0]=='b' else p)
                return s.glue(s.prod(L, H), [(('L',('t',i)), ('H',('b',i))) for i in range(n)])
            e = stack(stack(g, U), g)
            coef = -s.Delta(n-2)/s.Delta(n-1)
            r = dict(g)
            for m, c in e.items(): r[m] = r.get(m, 0) + coef*c
        s.cache[n] = r
        return r
    def box(s, tag, n):
        return s.rename(s.jw(n), lambda p: (tag, p[0], p[1]))

def internal(a, b, c):
    return (a+b-c)//2, (b+c-a)//2, (c+a-b)//2   # ab, bc, ca

def evaluate(T, rot, lab):
    """rot[v] = list of neighbour vertices anticlockwise; lab[frozenset(u,v)] = colour."""
    st = {frozenset(): 1.0}
    done = set()
    for v, nb in rot.items():
        cols = [lab[frozenset((v,u))] for u in nb]
        for u, n in zip(nb, cols):
            st = T.prod(st, T.box((v,u), n))
        pairs = []
        a, b, c = cols
        kab, kbc, kca = internal(a,b,c)
        for (x, y, kk) in ((0,1,kab), (1,2,kbc), (2,0,kca)):
            for t in range(kk):
                pairs.append((((v,nb[x]),'b',cols[x]-1-t), ((v,nb[y]),'b',t)))
        st = T.glue(st, pairs)
        done.add(v)
        for u, n in zip(nb, cols):
            if u in done:
                st = T.glue(st, [(((v,u),'t',t), ((u,v),'t',n-1-t)) for t in range(n)])
    assert set(st) <= {frozenset()}
    return st.get(frozenset(), 0)

def rotations(pos, edges, mirror=False):
    rot = {}
    for v,(x,y) in pos.items():
        nb = [u for e in edges for u in e if v in e and u != v]
        rot[v] = sorted(nb, key=lambda u: math.atan2(pos[u][1]-y, pos[u][0]-x), reverse=mirror)
    return rot
