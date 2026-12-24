"""M-006 r2: own exact-rational recomputation of the Riesz-projector/ordering certificate (note sec. 1)
for k=3 and k=4: exact X^{-1}, exact T = X^{-1} H X, rigorous rational upper bounds for the norms."""
import json, sys
from fractions import Fraction as Q
from math import isqrt
import numpy as np, mpmath as mp
from scipy.linalg import eigh
from tvtorus.legacy import legacy_operator, legacy_basis
import os; SRC=os.environ.get("M006_SRC", ".")
tab=json.load(open(SRC+"/results/legacy_eig_certificate.json"))["payload"]
def find(o):
    if isinstance(o,dict):
        if "lambda_4_5_6" in o: yield o
        for v in o.values(): yield from find(v)
    elif isinstance(o,list):
        for v in o: yield from find(v)
tab=next(find(tab))
def sqrt_up(x):  # rational upper bound of sqrt
    s=1<<200
    return Q(isqrt(x.numerator*s*s//x.denominator)+1, s)
def mul(A,B):
    Bt=list(zip(*B)); return [[sum(a*b for a,b in zip(r,c)) for c in Bt] for r in A]
def inverse(A):
    n=len(A); M=[r[:]+[Q(int(i==j)) for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=next(r for r in range(c,n) if M[r][c]); M[c],M[p]=M[p],M[c]
        inv=1/M[c][c]; M[c]=[v*inv for v in M[c]]
        for r in range(n):
            if r!=c and M[r][c]:
                f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return [r[n:] for r in M]
for k in (3,4):
    P=legacy_operator(k,True); N=len(P)
    H=[[Q(int(i==j))-Q(float(P[i,j])) for j in range(N)] for i in range(N)]
    _,V=eigh(np.eye(N)-P)
    X=[[Q(float(V[i,j])) for j in range(N)] for i in range(N)]
    Y=inverse(X)
    assert mul(Y,X)==[[int(i==j) for j in range(N)] for i in range(N)]
    T=mul(Y,mul(H,X)); D=[T[i][i] for i in range(N)]
    eps=sqrt_up(sum(T[i][j]**2 for i in range(N) for j in range(N) if i!=j))
    nXY=sqrt_up(sum(x*x for r in X for x in r))*sqrt_up(sum(x*x for r in Y for x in r))
    print(f"k={k} eps={float(eps):.3e} ||X||F||X^-1||F={float(nXY):.3f}")
    mp.mp.dps=60
    Hm=mp.matrix([[mp.mpf(h.numerator)/h.denominator for h in r] for r in H])
    E,U=mp.eigsy(Hm); order=sorted(range(N),key=lambda i:E[i])
    for S in ([0,1,2,3,4],[5]):
        d=min(abs(D[i]-D[j]) for i in S for j in range(N) if j not in S)
        ordering=all(D[l]<D[i] for l in range(min(S)) for i in S) and all(D[i]<D[u] for i in S for u in range(max(S)+1,N))
        bound=2*len(S)*eps/(d-2*eps); slack=nXY*bound
        print(f"  S={S}: delta={float(d):.10f} delta>2eps={d>2*eps} ordering={ordering} entry error <= {float(slack):.2e}")
        mine=[sum(X[i][s]*Y[s][i] for s in S) for i in range(N)]
        key,div=("p_vac",5) if len(S)==5 else ("p_exc",1)
        inter=all(float((mine[i]-slack)/div)<=tab["rows"][i][key][1] and float((mine[i]+slack)/div)>=tab["rows"][i][key][0] for i in range(N)) if k==4 else None
        hp=[sum(U[i,order[s]]**2 for s in S)/div for i in range(N)]
        inmine=all(abs(hp[i]-mp.mpf((mine[i]/div).numerator)/(mine[i]/div).denominator)<=float(slack/div) for i in range(N))
        print(f"    60-digit eigsy inside own enclosure: {inmine}")
        if k==4:
            out=[i for i in range(N) if not (mp.mpf(tab['rows'][i][key][0])-mp.mpf('1e-16')<=hp[i]<=mp.mpf(tab['rows'][i][key][1])+mp.mpf('1e-16'))]
            strict=sum(1 for i in range(N) if tab['rows'][i][key][0]<=hp[i]<=tab['rows'][i][key][1])
            print(f"    committed {key}: intersects own={inter}; 60-digit value inside committed: strict {strict}/{N}, outliers(tol 1e-16)={out}")
    # negative control: wrong block (0..3 plus index 5) must fail the ordering/contiguity test
    S=[0,1,2,3,5]
    print("  control: non-contiguous S ordering:", all(D[i]<D[u] for i in S for u in range(N) if u not in S and u>max(S)) and all(D[4]>D[i] for i in S))
    if k==4:
        hp6=[U[i,order[6]]**2 for i in range(N)]
        print("  control: eigenvector 6 inside committed p_exc on", sum(1 for i in range(N) if tab['rows'][i]['p_exc'][0]<=hp6[i]<=tab['rows'][i]['p_exc'][1]),"of",N)
