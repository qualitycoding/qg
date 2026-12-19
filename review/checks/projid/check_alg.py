import sys, itertools, math
import numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
out=[]
for k in range(1,7):
    q=Q(k); K=k+1
    # cross-check own 6j against repo (basic data function only)
    from tvtorus.qgroup import SU2k
    R=SU2k(k)
    mx=0
    for idx in itertools.product(range(K),repeat=6):
        mx=max(mx,abs(q.six[idx]-R.sixj(*idx)))
    # Claim 1: G = i^{-sum n} 6j (DG branch) and 24-fold symmetry
    nz=[idx for idx in itertools.product(range(K),repeat=6) if q.six[idx]!=0]
    e1=0; e1pr=0; symdg=0; sympr=0
    perms=[]
    # tetrahedral symmetries acting on (i,j,m,k,l,n) = 6j args j1..j6 ; triads (1,2,3),(1,5,6),(4,2,6),(4,5,3)
    # Generate group as permutations of 6 slots preserving the triad set, by closure
    tri=lambda p:frozenset(frozenset(p[x] for x in t) for t in [(0,1,2),(0,4,5),(3,1,5),(3,4,2)])
    base=tri(tuple(range(6)))
    perms=[p for p in itertools.permutations(range(6)) if tri(p)==base]
    assert len(perms)==24
    for idx in nz:
        g=q.G(*idx,q.v_dg); tau=np.exp(-1j*math.pi*sum(idx)/2)*q.six[idx]
        e1=max(e1,abs(g-tau))
        for p in perms:
            idp=tuple(idx[p[x]] for x in range(6))
            symdg=max(symdg,abs(g-q.G(*idp,q.v_dg)))
            sympr=max(sympr,abs(q.G(*idx,q.v_pr)-q.G(*idp,q.v_pr)))
    # (3.9b) three relations and (3.9e), DG branch and principal branch
    def chk(v):
        m1=m2=m3=m4=0; bad=[0,0,0,0]; tot=0
        for idx in nz:
            i,j,m,kk,l,n=idx
            F0=q.F(*idx)
            r1=q.F(j,i,m,l,kk,n); r2=q.F(l,kk,m,j,i,n); r3=q.F(i,m,j,kk,n,l)*v[m]*v[n]/(v[j]*v[l])
            for t,(r) in enumerate((r1,r2,r3)):
                if abs(F0-r)>1e-10: bad[t]+=1
            m1=max(m1,abs(F0-r1)); m2=max(m2,abs(F0-r2)); m3=max(m3,abs(F0-r3)); tot+=1
        # (3.9e) F^{ii0}_{jjk} = v_k/(v_i v_j) delta_ijk
        b5=0; n5=0; mx5=0
        for i in range(K):
            for j in range(K):
                for kk in range(K):
                    lhs=q.F(i,i,0,j,j,kk)
                    rhs=v[kk]/(v[i]*v[j]) if q.adm(i,j,kk) else 0.0
                    mx5=max(mx5,abs(lhs-rhs)); n5+=1
                    if abs(lhs-rhs)>1e-10: b5+=1
        return m1,m2,m3,bad,mx5,b5,tot
    c_dg=chk(q.v_dg); c_pr=chk(q.v_pr)
    # (3.9c) orthogonality sum_n F^{ijm}_{kln} F^{ijp}_{kln} = delta_mp (for admissible)
    orth=0
    for i in range(K):
      for j in range(K):
        for kk in range(K):
          for l in range(K):
            for m in range(K):
              for p in range(K):
                if not (q.adm(i,j,m) and q.adm(kk,l,m) and q.adm(i,j,p) and q.adm(kk,l,p)): continue
                s=sum(q.F(i,j,m,kk,l,n)*q.F(i,j,p,kk,l,n) for n in range(K))
                orth=max(orth,abs(s-(1.0 if m==p else 0.0)))
    print(f"k={k} nonzero6j={len(nz)} own-vs-repo 6j max={mx:.1e} | G-tau(DG)={e1:.1e} sym24(DG)={symdg:.1e} sym24(principal)={sympr:.1e}")
    print(f"   (3.9b) DG-branch maxdiff rel1,2,3={c_dg[0]:.1e},{c_dg[1]:.1e},{c_dg[2]:.1e} fails={c_dg[3]}; (3.9e) max={c_dg[4]:.1e} fails={c_dg[5]}  (of {c_dg[6]} symbols / {K**3} triples)")
    print(f"   principal-branch: (3.9b) fails={c_pr[3]} (3.9e) fails={c_pr[5]} max39e={c_pr[4]:.2e}; orthogonality(3.9c)={orth:.1e}")
