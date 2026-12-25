"""Z(T^3) of the state sum on the 6-tetrahedron one-vertex Delta-complex of the 3-torus, signed weights,
G = i^{-sum} {6j}. Delta-complex, not a triangulation: numerical evidence only."""
import itertools
from tvtorus.qgroup import SU2k
P=list(itertools.permutations(range(3)))
for k in range(1,7):
    S=SU2k(k); d=[(-1)**n*S.sixj(0,0,0,0,0,0)*0+(-1)**n*__import__('math').sin((n+1)*__import__('math').pi/(k+2))/__import__('math').sin(__import__('math').pi/(k+2)) for n in range(k+1)]
    D2=sum(x*x for x in d)
    # edges = nonzero 0/1 vectors
    edges=[e for e in itertools.product((0,1),repeat=3) if any(e)]
    tets=[]
    for p in P:
        v=[(0,0,0)]
        for ax in p:
            w=list(v[-1]); w[ax]=1; v.append(tuple(w))
        L=lambda i,j: edges.index(tuple(v[j][t]-v[i][t] for t in range(3)))
        tets.append((L(0,1),L(0,2),L(1,2),L(0,3),L(1,3),L(2,3)))
    tot=0
    for l in itertools.product(range(k+1),repeat=7):
        w=1
        for (e01,e02,e12,e03,e13,e23) in tets:
            a,b,c,x,y,z=(l[e] for e in (e01,e02,e12,e03,e13,e23))
            # faces 012=(a,b,c), 013=(a,x,y), 023=(b,x,z), 123=(c,y,z); symbol triads (123),(156),(426),(453)
            s=S.sixj(a,b,c,z,y,x)
            if s==0: w=0; break
            w*=(1j)**(-(a+b+c+x+y+z))*s
        if w:
            for n in l: w*=d[n]
            tot+=w
    print(k,tot/D2,(k+1)**2,flush=True)
