"""Odd vertex degree, three distinct vertices per triangle: repository tents P_v (object under test) against own TV cylinder A
and own D-003 P_T.  From the repository: lattice, vertex_projectors."""
import itertools, math
import numpy as np
from own import *
from tvtorus.lattice import Triangulation, admissible_basis, torus_lattice
from tvtorus.projectors import vertex_projectors

def mk(name,V,tris_v,ekey):
    edges={}; tris=[]
    for t in tris_v:
        es=[]
        for (i,j),kind in zip(SL,ekey(t)):
            es.append(edges.setdefault(kind,(len(edges),t[i],t[j]))[0])
        tris.append(tuple(t)+tuple(es))
    return Triangulation(name,V,tuple(sorted(edges.values())),tuple(tris))

tet=mk("bdry_tetrahedron",4,[(0,1,2),(0,1,3),(0,2,3),(1,2,3)],lambda t:[(t[i],t[j]) for i,j in SL])
base=torus_lattice(2,2)
(p,q,r,a,b,c),rest=base.triangles[0],base.triangles[1:]
E0=base.n_edges; n=base.n_vertices
split=Triangulation("T2x2_split",n+1,base.edges+((E0,p,n),(E0+1,q,n),(E0+2,r,n)),
    ((p,q,n,a,E0+1,E0),(q,r,n,b,E0+2,E0+1),(p,r,n,c,E0+2,E0))+rest)

for T,ks in ((tet,(1,2,3)),(split,(1,))):
    V,E=T.n_vertices,T.n_edges; tris=list(T.triangles)
    deg=[sum(t[:3].count(v) for t in tris) for v in range(V)]
    for k in ks:
        q=Q(k); C=Cyl(q,V,E,tris); B=admissible_basis(T,k)
        A=np.array([[C.entry(x,y,True) for y in B] for x in B]); P=np.array([[C.entry(x,y,False) for y in B] for x in B])
        Ps=[M.toarray() for M in vertex_projectors(T,k,basis=B)]
        Pi=np.linalg.multi_dot(Ps)
        Eg=np.array([(-1)**sum(m//2 for m in x) for x in B])
        print(T.name,"k",k,"N",len(B),"degrees",deg,
          "max idem Pv %.1e"%max(np.abs(M@M-M).max() for M in Ps),
          "|Pi-EAE| %.1e"%np.abs(Pi-Eg[:,None]*A*Eg[None,:]).max(),
          "idem A %.1e"%np.abs(A@A-A).max(), "trA %.6f"%np.trace(A).real,
          "idem P_T %.3f"%np.abs(P@P-P).max(), "trP_T %.6f"%np.trace(P).real,
          "| |A|-|P_T| | %.3f"%np.abs(np.abs(A)-np.abs(P)).max(), flush=True)
