import sys, itertools, random
sys.path.insert(0,'.')
from q6j import *
mp.mp.dps=40
def run(k, sample=None, seed=1):
    Qk=Q(k); L=range(k+1)
    # points a,b,c,d,e ; edges ab ac bc ad bd cd ae be ce
    def tt(Q_,p,q,r,s,t_,u): return Q_.tau(p,q,r,s,t_,u)
    # tetra with vertices (X,Y,Z,W): edges XY,XZ,XW,YZ,YW,ZW ; six-j columns = opposite pairs
    def tet(E,X,Y,Z,W,sym=lambda x:x):
        g=lambda A,B: E[frozenset((A,B))]
        return Qk.tau(g(X,Y),g(Y,Z),g(X,Z),g(Z,W),g(X,W),g(Y,W))  # faces (XY,YZ,XZ),(XY,XW,YW),(ZW,YZ,YW),(ZW,XW,XZ)
    worst_be=0; n=0; worst_neg=0; nneg=0; nonzero=0
    pts='abcde'
    names=['ab','ac','bc','ad','bd','cd','ae','be','ce']
    allt=itertools.product(L,repeat=9)
    if sample:
        random.seed(seed); allt=(tuple(random.randrange(k+1) for _ in range(9)) for _ in range(sample))
    for lab in allt:
        E={frozenset(n_):l for n_,l in zip(names,lab)}
        lhs=tet(E,'a','b','c','d')*tet(E,'a','b','c','e')
        rhs=0; rhsneg=0
        for r in L:
            E[frozenset('de')]=r
            term=tet(E,'a','b','d','e')*tet(E,'b','c','d','e')*tet(E,'a','c','d','e')
            rhs+=Qk.w2(r)*term; rhsneg+=Qk.d(r)*term   # negative control: wrong weight
        e=abs(lhs-rhs); worst_be=max(worst_be,e); n+=1
        if abs(lhs)>1e-20 or abs(rhs)>1e-20:
            nonzero+=1; worst_neg=max(worst_neg,abs(lhs-rhsneg)); 
    return n,nonzero,worst_be,worst_neg
for k,s in ((1,None),(2,None),(3,200000),(5,60000)):
    # note: all-tuples at k=2 is 3^9=19683 ; k=3 4^9=262144 sampled
    print('TV-BE k=%d'%k, run(k,s)); sys.stdout.flush()
