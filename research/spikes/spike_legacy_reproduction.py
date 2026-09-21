# Spike S-05: independent reproduction of the legacy (published) code paths. Run from inside a clone of codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo at commit 3d5890d. Needs numpy scipy mpmath.
# Part A: minimal-torus Hamiltonian exactly as built in figure_4_breathing_mode.py, k=3..12
import numpy as np
from scipy.linalg import eigh
import sys
def build(k):
    th=np.pi/(k+2)
    spins=[i/2 for i in range(k+1)]
    qd=lambda j: np.sin((2*j+1)*th)/np.sin(th)
    def qf(n):
        r=1.0
        for i in range(1,int(n)+1): r*=np.sin(i*th)/np.sin(th)
        return r
    def dq(a,b,c):
        A,B,C=int(2*a),int(2*b),int(2*c)
        if not (abs(a-b)<=c<=a+b and a+b+c<=k): return 0.0
        return np.sqrt(qf((A+B-C)//2)*qf((A-B+C)//2)*qf((-A+B+C)//2)/qf((A+B+C)//2+1))
    def s6(j1,j2,j3,j4,j5,j6):
        d=dq(j1,j2,j3)*dq(j1,j5,j6)*dq(j4,j2,j6)*dq(j4,j5,j3)
        if d==0: return 0.0
        a=[j1+j2+j3,j1+j5+j6,j4+j2+j6,j4+j5+j3]; b=[j1+j2+j4+j5,j2+j3+j5+j6,j1+j3+j4+j6]
        s=0.0
        for z in range(int(max(a)),int(min(b))+1):
            s+=(-1)**z*qf(z+1)/(np.prod([qf(z-x) for x in a])*np.prod([qf(y-z) for y in b]))
        return d*s
    basis=[(a,b,c) for a in spins for b in spins for c in spins if abs(a-b)<=c<=a+b and a+b+c<=k and (a+b+c)%1==0]
    N=len(basis); D=np.sqrt(sum(qd(j)**2 for j in spins))
    P=np.zeros((N,N))
    for i,(a,b,c) in enumerate(basis):
        for j,(x,y,z) in enumerate(basis):
            P[i,j]=np.sqrt(qd(a)*qd(b)*qd(c)*qd(x)*qd(y)*qd(z))/D*s6(a,b,c,x,y,z)
    return basis,P
paper={3:0.40729490,4:0.34115610,5:0.29170078,6:0.25326069,7:0.22310540,8:0.19910277,9:0.17960522,10:0.16344206,11:0.15000510,12:0.13842055}
for k in range(3,13):
    basis,P=build(k)
    N=len(basis)
    Pu=np.triu(P); Ps=Pu+Pu.T-np.diag(np.diag(P))   # as in figure_4_breathing_mode.py
    H=np.eye(N)-Ps
    ev=eigh(H,eigvals_only=True)
    print(f"k={k}: TrP={np.trace(Ps):.3f} |P^2-P|max={np.abs(Ps@Ps-Ps).max():.2f} #|E|<1e-8={np.sum(abs(ev)<1e-8)} E[0:{k+3}]={np.round(ev[:k+3],3)} E[k+1]={ev[k+1]:.6f} E[5]={ev[5]:.6f} paper={paper[k]}")

# Part B: 6j generator, JSON table, fits, lattice basis sizes
# 1. Convention bug in generate_6j_symbols.py
import sys; sys.path.insert(0,'.')
from generate_6j_symbols import Quantum6jCalculator
c=Quantum6jCalculator(4)
print("[2]_q at k=4: generator gives", complex(c.q_int(2)).real, " correct 2cos(pi/6)=", 2*np.cos(np.pi/6))
print("[6]_q at k=4 (should be 0):", complex(c.q_int(6)).real)
# correct 6j calc (sin-based, from figure_4 code which uses right [n])
k=4; th=np.pi/6
def qf(n):
    r=1.0
    for i in range(1,int(n)+1): r*=np.sin(i*th)/np.sin(th)
    return r
def dq(a,b,c):
    if not (abs(a-b)<=c<=a+b and a+b+c<=k and (a+b+c)%1==0): return 0.0
    A,B,C=int(2*a),int(2*b),int(2*c)
    return np.sqrt(qf((A+B-C)//2)*qf((A-B+C)//2)*qf((-A+B+C)//2)/qf((A+B+C)//2+1))
def s6(j1,j2,j3,j4,j5,j6):
    d=dq(j1,j2,j3)*dq(j1,j5,j6)*dq(j4,j2,j6)*dq(j4,j5,j3)
    if d==0: return 0.0
    a=[j1+j2+j3,j1+j5+j6,j4+j2+j6,j4+j5+j3]; b=[j1+j2+j4+j5,j2+j3+j5+j6,j1+j3+j4+j6]
    return d*sum((-1)**z*qf(z+1)/(np.prod([qf(z-x) for x in a])*np.prod([qf(y-z) for y in b])) for z in range(int(max(a)),int(min(b))+1))
print("JSON checks (k=4, correct [n]):")
print(" {0 0 0;1 1 1} =", s6(0,0,0,1,1,1), " json 0.5")
print(" {1/2 1/2 1/2;1/2 1/2 1/2} =", s6(.5,.5,.5,.5,.5,.5), " json 0.57735 (triad 1/2,1/2,1/2 has half-integer sum -> inadmissible)")
print(" {1 1 1;1 1 1} =", s6(1,1,1,1,1,1), " json 0.5")
print(" generator's own {0 0 0;1 1 1}:", c.get_6j(0,0,0,1,1,1), " {1 1 1;1 1 1}:", c.get_6j(1,1,1,1,1,1))
# 2. fits
ks=np.arange(3,13); d=np.array([0.40729490,0.34115610,0.29170078,0.25326069,0.22310540,0.19910277,0.17960522,0.16344206,0.15000510,0.13842055])
from scipy.optimize import curve_fit
from scipy.stats import linregress
for lab,L in [("1/k^2",1/ks**2),("1/(k+2)^2",1/(ks+2)**2)]:
    for dp_lab,dp in [("d/k",d/ks),("d/(k+2)",d/(ks+2))]:
        r=linregress(np.log(L),np.log(dp)); print(f"Lambda~{lab}, Dphys={dp_lab}: gamma={r.slope:.4f}+-{r.stderr:.4f}")
p,cov=curve_fit(lambda k,A,B,b:A+B*k**-b,ks,d,p0=[0,1,0.8],maxfev=20000)
print("A+Bk^-b fit:",p,"sd",np.sqrt(np.diag(cov)))
r=linregress(np.log(ks),np.log(d)); print("pure power beta",-r.slope,"resid",np.round(np.log(d)-(r.intercept+r.slope*np.log(ks)),4))
print("extrapolated k=16 from power law:", np.exp(r.intercept)*16**r.slope, " repo k=16 file: 0.0101453 (and CSV uses 2x Table I:", 2*d[0],")")
# 3. Table II: count admissible labelings on triangulated LxxLy torus at k=3
def count(Lx,Ly,k=3):
    spins=[i/2 for i in range(k+1)]
    V=lambda x,y:(x%Lx,y%Ly)
    E={}; 
    for x in range(Lx):
        for y in range(Ly):
            for t in 'hvd': E[(x,y,t)]=len(E)
    tris=[]
    for x in range(Lx):
        for y in range(Ly):
            h=E[(x,y,'h')]; v=E[(x,y,'v')]; dd=E[(x,y,'d')]
            h2=E[(x,(y+1)%Ly,'h')]; v2=E[((x+1)%Lx,y,'v')]
            tris+= [(h,v2,dd),(v,h2,dd)]
    ok=lambda a,b,c: abs(a-b)<=c<=a+b and a+b+c<=k and (a+b+c)%1==0
    ne=len(E); lab=[None]*ne
    # order edges, check triangles when complete
    tri_of=[[] for _ in range(ne)]
    for t in tris: tri_of[max(t)].append(t)
    cnt=0
    def rec(i):
        nonlocal cnt
        if i==ne: cnt+=1; return
        for s in spins:
            lab[i]=s
            if all(ok(lab[a],lab[b],lab[c]) for a,b,c in tri_of[i]): rec(i+1)
        lab[i]=None
    rec(0); return ne,cnt
print("minimal 1x1:",count(1,1)); print("2x2:",count(2,2)); print("3x2:",count(3,2))
