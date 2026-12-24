"""h = g: (i) sign S0 at (x, y=x, t=0, d=x); (ii) A = G P G with G = diag(g); (iii) orientable + (b) => dual bipartite."""
import numpy as np, itertools
from own import *
from tvtorus.lattice import torus_lattice, minimal_torus

def S0(tris,V,E,x):
    n={('x',e):x[e] for e in range(E)}; n.update({('y',e):x[e] for e in range(E)}); n.update({('d',e):x[e] for e in range(E)}); n.update({('t',v):0 for v in range(V)})
    faces={}
    for t in stair_tets(tris):
        j1,j2,j3,j4,j5,j6=t
        for f in ((j1,j2,j3),(j1,j6,j5),(j3,j4,j5),(j2,j4,j6)):
            faces.setdefault(tuple(sorted(f)),[0]); faces[tuple(sorted(f))][0]+=1
    s=1
    for f,(c,) in faces.items():
        if c==2: s*=(-1)**(sum(n[e] for e in f)//2)
    for e in n:
        if e[0] in 'td': s*=(-1)**n[e]
    return s
Qk=Q(2)
for T in [minimal_torus()]+[torus_lattice(a,b) for a,b in ((1,2),(2,2),(2,3),(3,3))]:
    B=basis(T.triangles,T.n_edges,Qk) if T.n_edges<=12 else None
    if B is None:
        rng=np.random.default_rng(1); B=[]
        # parity-admissible labellings mod 2: coboundaries plus random face-check
        while len(B)<200:
            t=rng.integers(0,2,T.n_vertices); B.append(tuple(int(t[a]^t[b]) for _,a,b in T.edges))
    print(T.name,"S0(x,x) values",sorted({S0(T.triangles,T.n_vertices,T.n_edges,x) for x in B}),"over",len(B))

def bfs(M):
    N=len(M); g=np.zeros(N)
    for s in range(N):
        if g[s]: continue
        g[s]=1; st=[s]
        while st:
            a=st.pop()
            for b in np.nonzero(M[a])[0]:
                if not g[b]: g[b]=g[a]*M[a,b]; st.append(b)
    return g
for T,k in [(minimal_torus(),2),(minimal_torus(),4),(torus_lattice(1,2),1),(torus_lattice(1,2),2),(torus_lattice(2,2),1)]:
    A,P,B=both(T.triangles,T.n_vertices,T.n_edges,Q(k))
    A=A.real; M=np.where((abs(A)>1e-9)&(abs(P)>1e-9),np.sign(A*P.real),0); g=bfs(M)
    print(T.name,k,"N",len(B),"max|A-GPG|",f"{np.abs(A-np.outer(g,g)*P.real).max():.1e}","diag signs",sorted({M[i,i] for i in range(len(B)) if M[i,i]}))
