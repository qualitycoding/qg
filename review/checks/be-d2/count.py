import numpy as np
def total(k):
    n=k+1; T=np.zeros((n,n,n),dtype=np.int64)
    for a in range(n):
        for b in range(n):
            for c in range(n):
                if abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*k: T[a,b,c]=1
    X=np.einsum('xab,xcd->abcd',T,T)   # [bd,cd,be,ce]
    Z=np.einsum('xab,xcd->abcd',T,T)   # sum over ae: [ab,be | ac,ce] -> index (ab,be,ac,ce)
    W=np.einsum('xab,xcd->abcd',T,T)   # sum over ad: (ab,bd,ac,cd)
    # total = sum W[ab,bd,ac,cd] Z[ab,be,ac,ce] X[bd,cd,be,ce]
    return int(np.einsum('pqrs,ptru,qstu->',W,Z,X,optimize=True))
for k in (5,12,13,14,15,16,17):
    print(k,total(k),flush=True)
