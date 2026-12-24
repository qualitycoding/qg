"""Independent q-6j / TV tetrahedron (own code; nothing from tvtorus.qgroup)."""
import math, functools
import mpmath as mp
mp.mp.dps = 40

class Q:
    def __init__(s, k):
        s.k = k; s.th = mp.pi/(k+2)
        s.fact=[mp.mpf(1)]
        for n in range(1, 4*k+8): s.fact.append(s.fact[-1]*s.qi(n))
        s.cache={}
    def qi(s, n): return mp.sin(n*s.th)/mp.sin(s.th)
    def d(s, n): return s.qi(n+1)
    def D2(s): return sum(s.d(n)**2 for n in range(s.k+1))
    def adm(s,a,b,c): return abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*s.k
    def tri(s,a,b,c):
        f=s.fact
        return f[(a+b-c)//2]*f[(a-b+c)//2]*f[(-a+b+c)//2]/f[(a+b+c)//2+1]
    def sixj(s,j1,j2,j3,j4,j5,j6):
        key=(j1,j2,j3,j4,j5,j6)
        if key in s.cache: return s.cache[key]
        T=[(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
        if not all(s.adm(*t) for t in T):
            s.cache[key]=mp.mpf(0); return s.cache[key]
        f=s.fact
        pref=mp.sqrt(s.tri(*T[0])*s.tri(*T[1])*s.tri(*T[2])*s.tri(*T[3]))
        A=[sum(t)//2 for t in T]
        B=[(j1+j2+j4+j5)//2,(j2+j3+j5+j6)//2,(j1+j3+j4+j6)//2]
        tot=mp.mpf(0)
        for z in range(max(A),min(B)+1):
            den=1
            for a in A: den*=f[z-a]
            for b in B: den*=f[b-z]
            tot+=(-1)**z*f[z+1]/den
        s.cache[key]=pref*tot; return s.cache[key]
    def tau(s,*j):
        v=s.sixj(*j)
        if v==0: return mp.mpc(0)
        return mp.mpc(0,-1)**(sum(j)%4)*v   # i^{-S}: (-i)^S
    def w(s,n):
        d=s.d(n); return mp.sqrt(d) if n%2==0 else mp.mpc(0,1)*mp.sqrt(d)
    def w2(s,n): return (-1)**n*s.d(n)
