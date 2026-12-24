import sys, itertools
sys.path.insert(0,'.')
from q6j import *
mp.mp.dps=30
k=int(sys.argv[1]); Qk=Q(k); L=range(k+1)
names=['ab','ac','bc','ad','bd','cd','ae','be','ce']
def tet(E,X,Y,Z,W):
    g=lambda A,B:E[frozenset((A,B))]
    return Qk.tau(g(X,Y),g(Y,Z),g(X,Z),g(Z,W),g(X,W),g(Y,W))
cnt=0;worst=0;zero=0
for lab in itertools.product(L,repeat=9):
    ab,ac,bc,ad,bd,cd,ae,be,ce=lab
    A=Qk.adm
    if not(A(ab,ad,bd) and A(ab,ae,be) and A(bc,bd,cd) and A(bc,be,ce) and A(ac,ad,cd) and A(ac,ae,ce)): continue
    E={frozenset(n):l for n,l in zip(names,lab)}
    lhs=tet(E,'a','b','c','d')*tet(E,'a','b','c','e'); rhs=0
    for r in L:
        E[frozenset('de')]=r
        rhs+=Qk.w2(r)*tet(E,'a','b','d','e')*tet(E,'b','c','d','e')*tet(E,'a','c','d','e')
    cnt+=1; worst=max(worst,abs(lhs-rhs))
    if abs(lhs)<1e-25 and abs(rhs)<1e-25: zero+=1
print('k',k,'six-face tuples',cnt,'(both sides zero:',zero,') max err',mp.nstr(worst,3))
