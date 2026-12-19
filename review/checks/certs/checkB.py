"""Independent ball (mpmath.iv interval) check of M-006 / issue-41 enclosures for k=3,4.
Reuses only tvtorus.legacy.legacy_operator (the float64 matrix = the certified object) and numpy eigh (witness only).
Own code for: non-idempotence witness, Rayleigh bound, Ostrowski+Weyl eigenvalue enclosures, hi-precision cross-check
(mpmath eigsy at 60 digits of the exact matrix I-P)."""
import sys, json
sys.path.insert(0,'/home/claude/wt/review-39-certs/src')
import numpy as np, mpmath as mp
from mpmath import iv
from scipy.linalg import eigh
from tvtorus.legacy import legacy_operator
iv.prec=200
def ivm(A): return iv.matrix([[iv.mpf(float(x)) for x in row] for row in A])
def fro_ub(M, skipdiag=False, minusI=False):
    s=iv.mpf(0)
    for i in range(M.rows):
        for j in range(M.cols):
            if skipdiag and i==j: continue
            x=M[i,j]-(1 if minusI and i==j else 0)
            s+=x*x
    return iv.sqrt(s).b
for k in (3,4):
    P=np.ascontiguousarray(legacy_operator(k,True)); N=P.shape[0]
    assert (P==P.T).all()                      # hypothesis for Rayleigh / Ostrowski / Weyl
    Pi=ivm(P); H=iv.eye(N)-Pi
    # 1 non-idempotence witness
    R=Pi*Pi-Pi
    best=max(abs(R[i,j]).a for i in range(N) for j in range(N))
    # 2 Rayleigh
    ev,V=eigh(np.eye(N)-P); v=ivm(V[:,[0]])
    num=(v.T*(H*v))[0,0]; den=(v.T*v)[0,0]
    ray=(num/den).b
    # 3 Ostrowski + Weyl
    X=ivm(V); Xt=X.T
    S=Xt*X; M=Xt*(H*X)
    eta=fro_ub(S,minusI=True); eps=fro_ub(M,skipdiag=True)
    assert eta<1
    d=sorted([M[i,i] for i in range(N)], key=lambda t: float(t.mid))
    lam=[]
    for j in range(N):
        lo=min(iv.mpf(x).a for x in [d[j]]); 
        # j-th smallest of diag lies in [j-th smallest lowers, j-th smallest uppers]
    lows=sorted([M[i,i].a for i in range(N)]); ups=sorted([M[i,i].b for i in range(N)])
    for j in range(N):
        mu=iv.mpf([lows[j]-eps, ups[j]+eps])
        lam.append(mu/iv.mpf([1-eta,1+eta]))
    # 4 independent high precision eigenvalues of exact I-P
    mp.mp.dps=60
    Hm=mp.matrix(N,N)
    for i in range(N):
        for j in range(N): Hm[i,j]=(1 if i==j else 0)-mp.mpf(float(P[i,j]))
    E=sorted(mp.eigsy(Hm,eigvals_only=True))
    inside=all(lam[j].a<=E[j]<=lam[j].b for j in range(N))
    print(f"k={k}: max lower bound |P^2-P| = {float(best):.4f}; Rayleigh upper bound lambda_min <= {float(ray):.6f}")
    print(f"  eta={float(eta):.3e} eps={float(eps):.3e}; mp eigsy eigenvalues inside all {N} enclosures: {inside}; max width {max(float(l.delta) for l in lam):.3e}")
    for j in (0,5,k+1):
        print(f"  lambda_{j}: enclosure [{float(lam[j].a):.14f}, {float(lam[j].b):.14f}], mp eigsy {mp.nstr(E[j],16)}")
    absl=min(float(min(abs(l.a),abs(l.b))) if not (l.a<0<l.b) else 0.0 for l in lam)
    print(f"  min|lambda| lower bound {absl:.10f}; negatives certified: {sum(1 for l in lam if l.b<0)}")
    # negative control: break symmetry assumption -> Weyl/Rayleigh use on raw (unsymmetrised) matrix
    Praw=np.ascontiguousarray(legacy_operator(k,False))
    print(f"  raw matrix asymmetry max|P-P^T| = {np.abs(Praw-Praw.T).max():.3f} (Weyl/Ostrowski/Rayleigh hypotheses fail for raw; not used)")
