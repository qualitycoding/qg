"""D-003 staircase P_T (repo cylinder_projector) against the D-004 tent product (repo vertex_projectors)
on odd-degree surfaces; and a parity check of Lemma R's phase over all face-admissible (x,y,t)."""
import numpy as np
from tvtorus.lattice import Triangulation
from tvtorus.projectors import cylinder_projector, vertex_projectors
from own import *
def T_of(S):
    tris, V, E = S
    ed = {}
    for p,q,r,a,b,c in tris:
        ed[a]=(p,q); ed[b]=(q,r); ed[c]=(p,r)
    return Triangulation(name="t", n_vertices=V, edges=tuple((e,*ed[e]) for e in range(E)), triangles=tuple(tris))
TET = from_faces([(0,1,2),(0,1,3),(0,2,3),(1,2,3)])
BIP = from_faces([(0,1,3),(0,1,4),(1,2,3),(1,2,4),(0,2,3),(0,2,4)])
for name,S,k in [("tet",TET,1),("tet",TET,2),("bip3",BIP,1)]:
    T = T_of(S)
    P = cylinder_projector(T,k)
    A = np.eye(len(P))
    for Pv in vertex_projectors(T,k): A = A @ Pv.toarray()
    print(name,k,"P_T idem err",np.abs(P@P-P).max(),"tr",np.trace(P),"| tents idem err",np.abs(A@A-A).max(),"tr",np.trace(A),"| max||P_T|-|A||",np.abs(np.abs(P)-np.abs(A)).max(),flush=True)
for name,S,k in [("tet",TET,4),("bip3",BIP,3),("T22_split1",lattice(2,2,[0]),2),("T22_split2",lattice(2,2,[0,3]),1)]:
    T = Tents(k,*S); bad=n=0
    for v in range(T.V):
        loc,inc = T.star(v)
        for x in T.B:
            for y in extend(T.F,T.tris,T.E,x,inc):
                for t in range(k+1):
                    s=0
                    for e1,e2,el in loc:
                        six=(t,y[e1],x[e1],x[el],x[e2],y[e2])
                        if T.F.sixj(six) is None: break
                        s+=sum(six)
                    else:
                        n+=1; bad+=(-s+sum(x[e]%2+y[e]%2 for e in inc))%2
    print("parity",name,k,"terms",n,"non-real phases",bad,flush=True)
