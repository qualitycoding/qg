"""lattices with a side 1 (independent A) and P_T = G A G on them; a 3-1 check is implied by the 1-3 one"""
import numpy as np
from tvtorus.lattice import torus_lattice
from tvtorus.projectors import cylinder_projector
from ev import *
def gauge_defect(A,P):
    N=len(A); g=np.zeros(N)
    for s in range(N):
        if g[s]: continue
        g[s]=1; st=[s]
        while st:
            i=st.pop()
            for j in np.nonzero((np.abs(A[i])>1e-9)&(g==0))[0]:
                g[j]=g[i]*np.sign(A[i,j]*P[i,j]); st.append(j)
    return np.abs(A-np.outer(g,g)*P).max()
for Lx,Ly in ((1,1),(2,1),(1,2),(3,1)):
    T=torus_lattice(Lx,Ly); S=from_ordered([(t[3],t[4],t[5]) for t in T.triangles])
    for k in (1,2):
        if Lx*Ly==3 and k==2: continue
        D=Data(k); A=A_prismwise(S,D); f=facts(A)
        B=S.basis(D)
        if Lx*Ly>1:
            P=cylinder_projector(T,k,basis=B,assume_symmetric=False)
        else:
            from tvtorus.projectors import _cylinder_general; from tvtorus.qgroup import SU2k
            P=_cylinder_general(T,k,B,SU2k(k),assume_symmetric=False)
        print((Lx,Ly),k,"N",len(B),f,"want",(k+1)**2,"|A - G P G| %.1e"%gauge_defect(A.real,P),flush=True)
