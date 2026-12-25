"""State-sum checks with the reviewer's own contraction (6j and d_n from tvtorus.qgroup)."""
import itertools, random, sys
import numpy as np
from dc import *

def identities(k, plain=False):
    s = SS(k, plain); K = k+1; t = s.tau; w2 = s.v**2
    # tau[0123] as {e01 e12 e02; e23 e03 e13}
    def T(a,b,c,d,L):  # tensor over labels of edges of tet abcd with letters from L
        return [L[frozenset(p)] for p in ((a,b),(b,c),(a,c),(c,d),(a,d),(b,d))]
    names = ['ab','bc','ac','ad','bd','cd','ae','be','ce','de']
    L = {frozenset(n): i for i,n in enumerate(names)}
    out = [L[frozenset(n)] for n in names[:9]]
    lhs = np.einsum(t,T(*'abcd',L), t,T(*'abce',L), out)
    r = L[frozenset('de')]
    rhs = np.einsum(w2,[r], t,T(*'abde',L), t,T(*'bcde',L), t,T(*'acde',L), out, optimize=True)
    be = abs(lhs-rhs).max()
    # (I)
    S = s.sixj
    I = np.einsum('p,q,r,abcpqr,abcpqr->abc', s.d,s.d,s.d,S,S)/s.D2
    adm = I[np.abs(I)>1e-9]
    return be, abs(adm-1).max()

def cylinder(ss, D, bnd, edges):
    n = ss.k+1; m = len(edges); order = boundary_order(bnd, edges)
    if ss.k == 1: A = ss.Z(D, order)
    else:
        A = np.array([ss.Z(D, order, fix=dict(zip(order[:m], x))) for x in itertools.product(range(n), repeat=m)])
    return A.reshape(n**m, n**m)

def cone_surface():
    # sphere = two cones; each triangle has sides 01 and 02 on one edge (violates S)
    tris=[]
    for a in ('a1','a2'):
        apex = 'P'+a
        tris.append(((apex,'Q','Q'), {(0,1):[a,{0:0,1:1}], (0,2):[a,{0:0,2:1}], (1,2):['b',{1:0,2:1}]}))
    return tris

def one_tet_closed():
    res=[]
    perms=list(itertools.permutations(range(4)))
    for pairs in (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))):
        for p in perms:
            for q in perms:
                (i,j),(m,n)=pairs
                if p[i]!=j or q[m]!=n: continue
                inv=lambda r: [r.index(v) for v in range(4)]
                g={(0,i):(0,list(p)),(0,j):(0,inv(p)),(0,m):(0,list(q)),(0,n):(0,inv(q))}
                try: D=Delta(3,1,g)
                except AssertionError: continue
                if D.count(0)-D.count(1)+D.count(2)-D.N==0: res.append(D)
    return res

def random_closed(N, rng):
    while True:
        fs=[(t,i) for t in range(N) for i in range(4)]; rng.shuffle(fs); g={}
        for (t,i),(u,j) in zip(fs[::2],fs[1::2]):
            p=[None]*4; p[i]=j
            rest=[v for v in range(4) if v!=j]; rng.shuffle(rest)
            for v,w in zip([v for v in range(4) if v!=i],rest): p[v]=w
            g[t,i]=(u,p); g[u,j]=(t,[p.index(v) for v in range(4)])
        try: D=Delta(3,N,g)
        except AssertionError: continue
        if D.count(0)-D.count(1)+D.count(2)-D.N==0: return D

def orientable(D):
    def sign(p): return (-1)**sum(p[a]>p[b] for a,b in itertools.combinations(range(4),2))
    o={0:1}; st=[0]
    while st:
        t=st.pop()
        for i in range(4):
            u,p=D.glue[t,i]; s=-o[t]*sign(p)
            if u not in o: o[u]=s; st.append(u)
            elif o[u]!=s: return False
    return True

if __name__=="__main__":
    for k in (1,2,3,4):
        print("k",k,"max |2-3 defect|, |identity (I)-1|:", identities(k), " plain 6j 2-3 defect:", identities(k,True)[0], flush=True)
    # closed: D against sd D
    rng=random.Random(1)
    Ds=one_tet_closed(); seen={}
    for D in Ds: seen.setdefault((D.count(0),D.count(1),orientable(D),D.condition_S()),D)
    Ds=one_tet_closed()+[random_closed(2,rng) for _ in range(6)]+[random_closed(3,rng) for _ in range(6)]
    for k in (1,2,3):
        ss=SS(k); pl=SS(k,plain=True); worst=0; ctl=0; vals=[]; skipped=0; done={}
        for D in Ds:
            a=ss.Z(D,[]); X,_=D.sd()
            try: b=ss.Z(X,[])
            except (AssertionError, MemoryError): skipped+=1; continue
            done[D.N]=done.get(D.N,0)+1; worst=max(worst,abs(a-b)); vals.append(round(float(a.real),5))
            ctl=max(ctl,abs(pl.Z(D,[])-pl.Z(X,[])))
        print(f"closed k={k}: {len(Ds)} Delta manifolds (non-orientable {sum(not orientable(D) for D in Ds)}, violating S {sum(not D.condition_S() for D in Ds)}) max|Z(D)-Z(sd D)|={worst:.1e}; plain-6j control {ctl:.3g}; values {sorted(set(vals))}; compared by #tets {done}, out of budget {skipped}", flush=True)
    # boundary, k=1: all 27 coned-prism structures and the staircase on Tmin x I (k=2,3: t_ss2.py)
    tris=surface_lattice(1,1); edges=surf_edges(tris)
    variants={f"coned {c}":coned_prisms(tris,dict(zip(edges,c))) for c in itertools.product([0,1,'m'],repeat=3)}
    variants["staircase"]=staircase(tris)
    base=variants["coned (0, 0, 0)"]; ss=SS(1); A=cylinder(ss,*base,edges)
    worst=max(abs(cylinder(ss,*v,edges)-A).max() for v in variants.values())
    half=SS(1,dexp=1)
    ctl=abs(cylinder(half,*variants["coned ('m', 'm', 'm')"],edges)-cylinder(half,*base,edges)).max()
    print(f"Tmin k=1: {len(variants)} structures, max spread {worst:.1e}; |A^2-A|={abs(A@A-A).max():.1e}; trace {np.trace(A).real:.6f} rank {np.linalg.matrix_rank(A,1e-8)}")
    print(f"  negative control (interior vertex D^-1 instead of D^-2) spread {ctl:.3g}")
