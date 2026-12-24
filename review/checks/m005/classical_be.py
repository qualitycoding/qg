import random, itertools, cmath
from sympy.physics.wigner import wigner_6j
from functools import lru_cache
@lru_cache(None)
def sj(*j):
    j=[x/2 for x in j]
    try: return float(wigner_6j(*j))
    except Exception: return 0.0
def adm(a,b,c): return abs(a-b)<=c<=a+b and (a+b+c)%2==0
def tau(*j):
    v=sj(*j); return 0 if v==0 else (-1j)**(sum(j)%4)*v
names=['ab','ac','bc','ad','bd','cd','ae','be','ce']
random.seed(5); worst=0; cnt=0; tries=0
while cnt<300:
    tries+=1
    lab=[random.randint(0,10) for _ in range(9)]
    ab,ac,bc,ad,bd,cd,ae,be,ce=lab
    if not(adm(ab,ad,bd) and adm(ab,ae,be) and adm(bc,bd,cd) and adm(bc,be,ce) and adm(ac,ad,cd) and adm(ac,ae,ce)): continue
    E={frozenset(n):l for n,l in zip(names,lab)}
    g=lambda A,B:E[frozenset((A,B))]
    def tet(X,Y,Z,W): return tau(g(X,Y),g(Y,Z),g(X,Z),g(Z,W),g(X,W),g(Y,W))
    lhs=tet('a','b','c','d')*tet('a','b','c','e'); rhs=0
    for r in range(0,25):
        E[frozenset('de')]=r
        rhs+=(-1)**r*(r+1)*tet('a','b','d','e')*tet('b','c','d','e')*tet('a','c','d','e')
    cnt+=1; worst=max(worst,abs(lhs-rhs))
print('classical (k=inf) TV-BE, labels<=10, instances',cnt,'(tries',tries,') max err',worst)
