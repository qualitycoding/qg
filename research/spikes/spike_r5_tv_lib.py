# Independent TV/SU(2)_k toolkit (no imports from spikes)
import numpy as np, itertools
from functools import lru_cache
class SU2k:
    def __init__(s,k):
        s.k=k; th=np.pi/(k+2); s.th=th
        s.spins=[i/2 for i in range(k+1)]
        s.fact=[1.0]
        for n in range(1,3*k+12): s.fact.append(s.fact[-1]*np.sin(n*th)/np.sin(th))
        s.D2=sum(s.d(j)**2 for j in s.spins)
        s._c={}
    def qn(s,n): return np.sin(n*s.th)/np.sin(s.th)
    def d(s,j): return s.qn(int(round(2*j))+1)
    def adm(s,a,b,c):
        A,B,C=int(round(2*a)),int(round(2*b)),int(round(2*c))
        return A<=B+C and B<=A+C and C<=A+B and (A+B+C)%2==0 and A+B+C<=2*s.k
    def F(s,x): return s.fact[int(round(x))]
    def tri(s,a,b,c): return np.sqrt(s.F(a+b-c)*s.F(a-b+c)*s.F(-a+b+c)/s.F(a+b+c+1))
    def rw(s,j1,j2,j3,j4,j5,j6):
        key=(j1,j2,j3,j4,j5,j6)
        if key in s._c: return s._c[key]
        T=[(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
        if not all(s.adm(*t) for t in T): s._c[key]=0.0; return 0.0
        a=[sum(t) for t in T]; b=[j1+j2+j4+j5,j2+j3+j5+j6,j1+j3+j4+j6]
        tot=0.0
        for z in range(int(round(max(a))),int(round(min(b)))+1):
            den=1.0
            for x in a: den*=s.F(z-x)
            for y in b: den*=s.F(y-z)
            tot+=(-1)**z*s.F(z+1)/den
        v=tot*np.prod([s.tri(*t) for t in T]); s._c[key]=v; return v
def basis(G,ne,tris):
    # tris: list of (p,q,r,epq,eqr,epr)
    out=[]; lab=[None]*ne; last={}
    for t in tris: last.setdefault(max(t[3:]),[]).append(t)
    def rec(i):
        if i==ne: out.append(tuple(lab)); return
        for s in G.spins:
            lab[i]=s
            if all(G.adm(lab[t[3]],lab[t[4]],lab[t[5]]) for t in last.get(i,[])): rec(i+1)
        lab[i]=None
    rec(0); return out
def lattice(Lx,Ly):
    E={}
    for x in range(Lx):
        for y in range(Ly):
            for t in 'hvd': E[(x,y,t)]=len(E)
    V=lambda x,y:(x%Lx,y%Ly); tris=[]
    for x in range(Lx):
        for y in range(Ly):
            a=V(x+1,y); b=V(x,y+1)
            tris.append(((x,y),a,V(x+1,y+1),E[(x,y,'h')],E[a+('v',)],E[(x,y,'d')]))
            tris.append(((x,y),b,V(x+1,y+1),E[(x,y,'v')],E[b+('h',)],E[(x,y,'d')]))
    return len(E),tris
