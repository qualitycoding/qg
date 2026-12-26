"""SKEIN-r4 check of section 8.8. Own 6j (mpmath, 50 digits), own staircase amplitudes.
From the repository only: lattice.minimal_torus / admissible_basis (data) and, as a final
cross-comparison, projectors.cylinder_projector."""
import itertools
from functools import lru_cache
from mpmath import mp, mpf, mpc, sin, pi, sqrt, matrix
from tvtorus.lattice import minimal_torus, admissible_basis
from tvtorus.projectors import cylinder_projector
mp.dps = 50

T = minimal_torus()
U, L = [t[3:] for t in T.triangles]          # edge ids in slot order (01, 12, 02)
TRIS = [U, L]

def lab(u, l, P, Q):
    """Edge name of the staircase edge P-Q in prism of triangle number u; P=(slot, level)."""
    tri = TRIS[u]
    (i, a), (j, b) = sorted([P, Q], key=lambda p: (p[1], p[0]))
    if i == j:
        assert a != b
        return ('t', 0)                       # one vertex
    i2, j2 = sorted([i, j])
    e = tri[{(0, 1): 0, (1, 2): 1, (0, 2): 2}[(i2, j2)]]
    if a == b:
        return ('x' if a == 0 else 'y', e)
    assert i < j                              # diagonal goes from lower slot up
    return ('d', e)

PRISM = [((0,0),(1,0),(2,0),(2,1)), ((0,0),(1,0),(1,1),(2,1)), ((0,0),(0,1),(1,1),(2,1))]
TETS = [(u, v) for u in (0, 1) for v in PRISM]

def topology():
    # surface: each edge in two triangle sides, the vertex link is one circle, orientable
    sides = {}
    for u, tri in enumerate(TRIS):
        for s, e in enumerate(tri):
            sides.setdefault(e, []).append((u, s))
    assert all(len(v) == 2 for v in sides.values())
    ends = {0: (0, 1), 1: (1, 2), 2: (0, 2)}
    # link graph: nodes = edge ends (e, 0 tail / 1 head), arcs = triangle corners
    adj = {}
    for tri in TRIS:
        for c in range(3):
            n = [(tri[s], ends[s].index(c)) for s in range(3) if c in ends[s]]
            adj.setdefault(n[0], []).append(n[1]); adj.setdefault(n[1], []).append(n[0])
    seen, st = set(), [next(iter(adj))]
    while st:
        z = st.pop()
        if z not in seen: seen.add(z); st += adj[z]
    sign = {0: 1, 1: 1, 2: -1}
    orient = [1, -1]
    bdry = {e: sum(orient[u] * sign[s] for u, s in sides[e]) for e in sides}
    long_ok = all((sides[e][0][1] == 2) == (sides[e][1][1] == 2) for e in sides)
    return dict(edges_two_sided=True, link_connected=len(seen) == 6, all_degree_2=all(len(v) == 2 for v in adj.values()),
                orientable=all(v == 0 for v in bdry.values()), condition_b=long_ok, chi=1 - 3 + 2)

def automorphism(exchange):
    """(slot i, level l) -> (2-i, 1-l); returns True iff tets permuted and labels act as claimed."""
    f = lambda P: (2 - P[0], 1 - P[1])
    tetset = {(u, frozenset(v)) for u, v in TETS}
    ren = {}
    for u, v in TETS:
        w = 1 - u if exchange else u
        if (w, frozenset(map(f, v))) not in tetset: return False
        for P, Q in itertools.combinations(v, 2):
            a, b = lab(u, 0, P, Q), lab(w, 0, f(P), f(Q))
            if ren.setdefault(a, b) != b: return False
    want = {('t', 0): ('t', 0)}
    for e in range(3):
        want[('x', e)] = ('y', e); want[('y', e)] = ('x', e); want[('d', e)] = ('d', e)
    return ren == want

def run(k):
    q = lambda n: sin(n * pi / (k + 2)) / sin(pi / (k + 2))
    fac = [mpf(1)]
    for n in range(1, 4 * k + 6): fac.append(fac[-1] * q(n))
    def adm(a, b, c): return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b and a+b+c <= 2*k
    def Delta(a, b, c):
        return sqrt(fac[(a+b-c)//2] * fac[(a-b+c)//2] * fac[(-a+b+c)//2] / fac[(a+b+c)//2 + 1])
    @lru_cache(None)
    def six(a, b, e, c, d, f):
        tr = [(a,b,e), (a,d,f), (c,b,f), (c,d,e)]
        if not all(adm(*t) for t in tr): return mpf(0)
        al = [sum(t)//2 for t in tr]
        be = [(a+b+c+d)//2, (a+e+c+f)//2, (b+e+d+f)//2]
        s = mpf(0)
        for z in range(max(al), min(be)+1):
            den = mpf(1)
            for x in al: den *= fac[z-x]
            for x in be: den *= fac[x-z]
            s += (-1)**z * fac[z+1] / den
        for t in tr: s *= Delta(*t)
        return s
    ph = [mpc(1), mpc(0,-1), mpc(-1), mpc(0,1)]   # i^{-n}
    B = admissible_basis(T, k)
    N = len(B); D2 = sum(q(n+1)**2 for n in range(k+1))
    P, A, Aplain = matrix(N), matrix(N), matrix(N)
    faces = set()
    for u, v in TETS:
        for F in itertools.combinations(v, 3):
            faces.add(tuple(lab(u, 0, a, b) for a, b in itertools.combinations(F, 2)))
    # labels as a list of 10
    names = [('x',e) for e in range(3)] + [('y',e) for e in range(3)] + [('t',0)] + [('d',e) for e in range(3)]
    idx = {n: i for i, n in enumerate(names)}
    fi = [tuple(idx[n] for n in f) for f in faces]
    ti = [tuple(idx[lab(u,0,v[i],v[j])] for i,j in ((0,1),(1,2),(0,2),(2,3),(0,3),(1,3))) for u, v in TETS]
    for a, x in enumerate(B):
        for b, y in enumerate(B):
            sP = mpf(0); sA = mpc(0); sQ = mpf(0); sW = mpf(0)
            for t in range(k+1):
                for d in itertools.product(range(k+1), repeat=3):
                    n = list(x) + list(y) + [t] + list(d)
                    if not all(adm(n[i], n[j], n[m]) for i, j, m in fi): continue
                    pr = mpf(1); tot = 0
                    for tt in ti:
                        s = six(*[n[i] for i in tt]); pr *= s; tot += sum(n[i] for i in tt)
                    w = q(t+1) * q(d[0]+1) * q(d[1]+1) * q(d[2]+1) * pr
                    sg = (-1)**(t + sum(d)); sW += w / (q(d[2]+1))
                    sP += w; sA += sg * ph[tot % 4] * w; sQ += sg * w
            bw = mpf(1)
            for e in range(3): bw *= sqrt(q(x[e]+1) * q(y[e]+1))
            ib = ph[(-(sum(x)+sum(y))) % 4]        # i^{+sum}
            P[a,b] = bw * sP / D2; Aplain[a,b] = bw * sW / D2
            z = ib * bw * sA / D2; assert abs(z.imag) < mpf(10)**-40; A[a,b] = z.real
    mx = lambda M: max(abs(M[i,j]) for i in range(N) for j in range(N))
    g = [(-1)**(x[2]//2) for x in B]          # explicit gauge: floor(x_c/2)
    gPg = matrix([[g[i]*g[j]*P[i,j] for j in range(N)] for i in range(N)])
    h = [(-1)**(x[0]//2) for x in B]
    hPh = matrix([[h[i]*h[j]*P[i,j] for j in range(N)] for i in range(N)])
    print(f"     control: k={k} wrong gauge floor(x_a/2): A-hPh={mp.nstr(mx(A-hPh),3)}")
    rep = cylinder_projector(T, k, B)
    s = lambda v: mp.nstr(v, 3)
    tr = sum(P[i,i] for i in range(N))
    print(f"k={k} N={N} A-gPg={s(mx(A-gPg))} A-A^T={s(mx(A-A.T))} P-P^T={s(mx(P-P.T))} A^2-A={s(mx(A*A-A))} "
          f"P^2-P={s(mx(P*P-P))} trP={s(tr)} (k+1)^2={(k+1)**2} binom(k+1,3)={N-(k+1)**2} "
          f"P-repo={s(max(abs(P[i,j]-mpf(float(rep[i,j]))) for i in range(N) for j in range(N)))}")
    print(f"     control: A-P (no gauge)={s(mx(A-P))}  weight d(delta_c) dropped: idempotence={s(mx(Aplain*Aplain-Aplain))}")

print("topology", topology())
print("automorphism with U<->L:", automorphism(True), "| control without exchange:", automorphism(False))
TRIS[1] = U; print("control L=U order (a,b,c), exchange:", automorphism(True)); TRIS[1] = L
import math
assert all(math.comb(k+3,3)-(k+1)**2 == math.comb(k+1,3) for k in range(1, 2000))
for k in range(1, 2001):
    pass
for k in range(1, 9):
    assert len(admissible_basis(T, k)) == math.comb(k+3, 3)
print("N = C(k+3,3) for k<=8; N-(k+1)^2 = C(k+1,3) for k<2000")
for k in (1, 2, 3, 4): run(k)
