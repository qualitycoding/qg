"""Round-2 check with the repository's SU2k (only repo code used: sixj, tet_phase, edge_weight, admissible, qint).
(a) (BE-R) at r=0, e=a, f=b, term by term: third factor, symmetry of the second, middle face.
(b) (TV-O) exactly in the form M-005 applies it, all six free labels, admissible or not.
(c) Theorem A tuple (t,a,b;c,u,r,r') and the bubble of (LC) read off a labelled tetrahedron E."""
import itertools, math, random
import numpy as np
from tvtorus.qgroup import SU2k

worst = {"BEr0":0.0,"TVO":0.0,"LC":0.0}; n = {k:0 for k in worst}; ctl = 0
for k in range(1,9):
    A = SU2k(k); L = range(k+1); S = A.sixj
    tau = lambda *j: A.tet_phase(*j)*S(*j)
    w2 = [A.edge_weight(x)**2 for x in L]
    # table of all symbols as arrays over x
    for a,b,c,d in itertools.product(L,repeat=4):
        T = np.array([[tau(a,b,x,c,d,f) for f in L] for x in L])
        G = (np.array(w2)[:,None]*T).T @ T
        for f in L:
            for g in L:
                adm = all(A.admissible(*t) for t in ((a,d,f),(c,b,f),(a,d,g),(c,b,g)))
                want = 1/w2[f] if (adm and f==g) else 0
                worst["TVO"] = max(worst["TVO"], abs(G[f,g]-want)); n["TVO"] += 1
                # control: claim delta without admissibility
                if f==g and not adm and abs(G[f,g]-1/w2[f])>1e-6: ctl += 1
    print("TVO k=%d done, worst %.1e"%(k,worst["TVO"]), flush=True)
    if k <= 6:
        for a,b,c,d,p,q in itertools.product(L,repeat=6):
            if not all(A.admissible(*t) for t in ((a,d,p),(c,b,p),(c,b,q),(a,d,q))): continue
            e,f,r = a,b,0
            S9 = a+b+p+c+d+e+f+q+r
            lhs = 0.0
            for x in L:
                if not (A.admissible(a,b,x) and A.admissible(c,d,x)): continue
                assert abs(S(c,d,x,a,b,q)-S(a,b,x,c,d,q)) < 1e-12
                lhs += (-1)**((S9+x)//2)*A.qint(x+1)*S(a,b,x,c,d,p)*S(c,d,x,e,f,q)*S(e,f,x,b,a,r)
            # middle face (q p r)
            rhs = S(q,p,r,a,e,d)*S(q,p,r,b,f,c)
            worst["BEr0"] = max(worst["BEr0"],abs(lhs-rhs)); n["BEr0"] += 1
            want = 0 if p!=q else (-1)**((2*p+a+b+c+d)//2)/(A.qint(p+1)*math.sqrt(A.qint(a+1)*A.qint(b+1)))
            assert abs(rhs-want) < 1e-12, (k,a,b,c,d,p,q,rhs,want)
    # (LC) bubble: E = [v,v',w,w'] edges t=vv', u=ww', s=vw, s'=v'w', y=v'w, m=vw'
    rng = random.Random(k)
    def tet(t,u,s,s2,y,m):
        # columns are opposite edges: (t,u),(s,s'),(y,m)
        return tau(t,s,y,u,s2,m)
    for _ in range(3000):
        t,u,s,s2 = (rng.choice(L) for _ in range(4))
        ms = [m for m in L if A.admissible(s,u,m) and A.admissible(t,s2,m)]   # faces vww', vv'w'
        if not ms: continue
        m = rng.choice(ms); m2 = rng.choice(ms)
        tot = sum(w2[y]*tet(t,u,s,s2,y,m)*tet(t,u,s,s2,y,m2) for y in L)
        want = 1/w2[m] if m==m2 else 0
        worst["LC"] = max(worst["LC"],abs(tot-want)); n["LC"] += 1
print("counts",n,"worst",worst,"negative control (delta without admissibility) detected",ctl)
