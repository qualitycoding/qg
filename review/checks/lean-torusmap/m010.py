# Numeric check of the 8.5 assembly and of M-010: A from the six symbols vs A = P_{T_min} up to diagonal signs.
# Uses from the repo: SU2k.sixj (6j values) and projectors.cylinder_projector with minimal_torus (compared object).
import sys, itertools, math
import numpy as np
sys.path.insert(0, sys.argv[1])
from tvtorus.qgroup import SU2k
from tvtorus.lattice import minimal_torus, admissible_basis
from tvtorus.projectors import cylinder_projector
for k in range(1,7):
    S=SU2k(k); R=range(k+1)
    d=[math.sin((n+1)*math.pi/(k+2))/math.sin(math.pi/(k+2)) for n in R]
    D2=sum(x*x for x in d); v=[(1j)**n*math.sqrt(d[n]) for n in R]; Dl=[(-1)**n*d[n] for n in R]
    cache={}
    def G(*j):
        if j not in cache: cache[j]=(1j)**(-sum(j))*float(S.sixj(*j))
        return cache[j]
    def adm(a,b,c): return abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*k
    T=minimal_torus(); B=admissible_basis(T,k)   # labels (e0,e1,e2)=(a,p,y)
    A=np.zeros((len(B),len(B)),complex)
    for i,(a2,p2,y2) in enumerate(B):
      for j,(a,p,y) in enumerate(B):
        s=0
        for x,u,z,r in itertools.product(R,repeat=4):
            if not(adm(x,a,u) and adm(a2,x,u)): continue
            m=(G(u,z,p, *()) if False else 1)
            # M1 faces (uzp),(xau),(yxz),(yap) = G{y a p; u z x}; M2 faces (uzp),(a'xu),(za'r),(pxr) = G{p x r; a' z u}
            t=G(y,a,p,u,z,x)*G(p,x,r,a2,z,u)
            if t==0: continue
            t*=G(a,y,p,x,r,z)*G(x,z,y2,a2,p2,r)*G(x,a,u,z,p2,r)*G(a2,x,u,z,p2,y2)
            s+=Dl[x]*Dl[u]*Dl[z]*Dl[r]*t
        A[i,j]=s*v[a]*v[p]*v[y]*v[a2]*v[p2]*v[y2]/D2
    P=cylinder_projector(T,k); P=P.toarray() if hasattr(P,"toarray") else np.asarray(P)
    ev=np.linalg.eigvalsh((P+P.T)/2)
    print(f"k={k} N={len(B)} |A^2-A|={np.abs(A@A-A).max():.1e} |A-A^T|={np.abs(A-A.T).max():.1e} |Im A|={np.abs(A.imag).max():.1e} "
          f"tr={A.trace().real:.6f} |(|A|-|P|)|={np.abs(np.abs(A)-np.abs(P)).max():.1e} |P^2-P|={np.abs(P@P-P).max():.1e} "
          f"spec(1-P): 0x{sum(ev>.5)} 1x{sum(ev<=.5)} expect {(k+1)**2},{math.comb(k+3,3)-(k+1)**2}")
