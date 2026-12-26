"""P_T: (i) ordering hypothesis, (ii) tents on an (H1) torus with odd degrees"""
import itertools,numpy as np
from tvtorus.lattice import Triangulation,torus_lattice,minimal_torus,admissible_basis
from tvtorus.projectors import cylinder_projector,vertex_projectors
from ev import *
def rev(T,i):
    """relabel corners of triangle i by 0<->2: long side stays long, so (b) still holds; side directions now disagree"""
    tr=list(T.triangles); p,q,r,pq,qr,pr=tr[i]; tr[i]=(r,q,p,qr,pq,pr)
    return Triangulation(name=T.name+"_rev%d"%i,n_vertices=T.n_vertices,edges=T.edges,triangles=tuple(tr))
def b_holds(T):
    L=[0]*T.n_edges
    for t in T.triangles: L[t[5]]+=1
    return all(x in (0,2) for x in L)
for T in (minimal_torus(),torus_lattice(2,1)):
    for U in [T]+[rev(T,i) for i in range(T.n_triangles)]:
        for k in (1,2):
            B=admissible_basis(U,k)
            if U.name.startswith("T_min"):
                from tvtorus.projectors import _cylinder_general; from tvtorus.qgroup import SU2k
                P=_cylinder_general(U,k,B,SU2k(k),assume_symmetric=False)
            else: P=cylinder_projector(U,k,basis=B,assume_symmetric=False)
            print(U.name,k,"(b)",b_holds(U),"asym %.3f idem %.3f tr %.4f"%(np.abs(P-P.T).max(),np.abs(P@P-P).max(),np.trace(P)),"want",(k+1)**2,flush=True)

# tents: torus_lattice(2,2) with one diagonal flipped
base=torus_lattice(2,2)
S=from_ordered([(t[3],t[4],t[5]) for t in base.triangles])
d=base.triangles[0][5]
K,ed=flip(S,d)
assert K.H1(); print("flipped 2x2: V",K.V,"degrees",K.degrees())
# ordered Triangulation for the repository's tent code: slots sorted by vertex id
tris=[];edges={}
for f,t in enumerate(K.tris):
    order=sorted(range(3),key=lambda p:K.vert[(f,p)])
    ids=[K.vert[(f,p)] for p in order]
    def side(i,j): 
        k=3-order[i]-order[j]; e=t[k][0]; edges[e]=(e,ids[i],ids[j]); return e
    tris.append((ids[0],ids[1],ids[2],side(0,1),side(1,2),side(0,2)))
T=Triangulation(name="flip22",n_vertices=K.V,edges=tuple(edges[e] for e in range(K.E)),triangles=tuple(tris))
print("(b) holds:",b_holds(T))
E=lambda B:np.array([(-1.0)**sum(a//2 for a in x) for x in B])
for k in (1,2):
    D=Data(k); B=K.basis(D); Ps=[p.toarray() for p in vertex_projectors(T,k,basis=B)]
    prods=[]
    for perm in itertools.permutations(range(K.V)):
        M=np.eye(len(B))
        for v in perm: M=M@Ps[v]
        prods.append(M)
    Pi=prods[0]
    ev=np.linalg.eigvalsh(sum(np.eye(len(B))-p for p in Ps))
    print(k,"N",len(B),"order spread %.1e"%max(np.abs(M-Pi).max() for M in prods),facts(Pi),"H spectrum",sorted(set(np.round(ev,8))),"ker",int((np.abs(ev)<1e-7).sum()))
    P=cylinder_projector(T,k,basis=B,assume_symmetric=False) if k==1 else None
    if P is not None: print("   D-003 formula: idem %.3f asym %.3f tr %.3f"%(np.abs(P@P-P).max(),np.abs(P-P.T).max(),np.trace(P)))
    if k==1:
        A=A_prismwise(K,D); e=E(B)
        print("   Pi - E A E: %.1e ; A"%np.abs(Pi-np.outer(e,e)*A.real).max(),facts(A))
