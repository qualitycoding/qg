"""Own TV amplitude A and own D-003 P: trace against Verlinde squared, A = G P G, on sphere / genus 2, 3 surfaces; RP2."""
import itertools, math, random
import numpy as np
from own import *

def verlinde(k,g):
    r=k+2
    S=[math.sqrt(2/r)*math.sin(math.pi*(j+1)/r) for j in range(k+1)]
    return sum(s**(2-2*g) for s in S)**2

def surfaces(F,chi,n=1,seed=0):
    rng=random.Random(seed); out=[]
    while len(out)<n:
        A=list(range(F//2)); B=list(range(F//2,F))
        p=[((a,2),(b,2)) for a,b in zip(A,rng.sample(B,len(B)))]
        p+=list(zip([(a,s) for a in A for s in (0,1)], rng.sample([(b,s) for b in B for s in (0,1)],F)))
        V,E,tris=glue(p,F)
        if topology(p,F)==(True,True) and V-E+F==chi: out.append((V,E,tris))
    return out

def gauge(A,P):
    N=len(A); g=np.zeros(N)
    both=(np.abs(A)>1e-10)&(np.abs(P)>1e-10)
    for s in range(N):
        if g[s]: continue
        g[s]=1; st=[s]
        while st:
            i=st.pop()
            for j in np.nonzero(both[i])[0]:
                if not g[j]: g[j]=g[i]*np.sign(A[i,j]*P[i,j]); st.append(j)
    return float(np.abs(A-g[:,None]*P*g[None,:]).max())

def run(label,V,E,tris,k,full=True,diag=True):
    q=Q(k); C=Cyl(q,V,E,tris); B=basis(q,E,tris); chi=V-E+len(tris)
    ta=tp=0; im=0; dd=0
    for x in B:
        a=C.entry(x,x,True); p=C.entry(x,x,False); ta+=a.real; tp+=p.real; im=max(im,abs(a.imag)); dd=max(dd,abs(a-p))
    msg=f"{label} F={len(tris)} V={V} E={E} chi={chi} k={k} N={len(B)} trA={ta:.10f} trP={tp:.10f} max_diag|A-P|={dd:.1e} maxim={im:.1e}"
    if chi%2==0: msg+=f" Verlinde^2={verlinde(k,(2-chi)//2):.6f}"
    if full:
        A=np.array([[C.entry(x,y,True) for y in B] for x in B]).real
        P=np.array([[C.entry(x,y,False) for y in B] for x in B]).real
        msg+=f" idemA={np.abs(A@A-A).max():.1e} idemP={np.abs(P@P-P).max():.1e} |A-GPG|={gauge(A,P):.1e}"
    print(msg,flush=True)

for F,chi,ks in ((2,2,(1,2,3)),(4,2,(1,2)),(4,0,(1,2)),(6,-2,(1,))):
    V,E,t=surfaces(F,chi,seed=F+chi)[0]
    for k in ks: run("surface",V,E,t,k)
V,E,t=surfaces(6,-2,seed=11)[0]
run("genus2",V,E,t,2,full=False); run("genus2",V,E,t,3,full=False)
V,E,t=surfaces(10,-4,seed=3)[0]
run("genus3",V,E,t,1,full=False)
