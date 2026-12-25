"""Is '1-3 on every triangle, then flip every old edge' the barycentric subdivision? Count cells on T_min and on
the corrected sequence (old edges split by 1-3 followed by 2-2). Surface = list of triangles of edge ids."""
from dc import surface_lattice, surf_edges, side_key
# orientation-free combinatorics: triangle = set of three (edge, (vertex, vertex))
def tris0(L):
    out=[]
    for verts,sides in L:
        out.append([(sides[s], (verts[s[0]], verts[s[1]])) for s in ((0,1),(1,2),(0,2))])
    return out
class S:
    def __init__(s,T): s.T=[list(t) for t in T]; s.n=0
    def new(s,p): s.n+=1; return (p,s.n)
    def one_three(s,i):
        t=s.T[i]; m=s.new("m")
        verts=sorted({v for _,vs in t for v in vs},key=repr); assert len(verts)==3
        e={v:(s.new("e"),(v,m)) for v in verts}
        s.T[i]=[t[0],e[t[0][1][0]],e[t[0][1][1]]]
        for side in t[1:]: s.T.append([side,e[side[1][0]],e[side[1][1]]])
        return m
    def flip(s,eid):
        i,j=[k for k,t in enumerate(s.T) if any(x[0]==eid for x in t)]
        (e,(u,w)),=[x for x in s.T[i] if x[0]==eid]
        ri=[x for x in s.T[i] if x[0]!=eid]; rj=[x for x in s.T[j] if x[0]!=eid]
        a,=set(v for _,vs in ri for v in vs)-{u,w}; b,=set(v for _,vs in rj for v in vs)-{u,w}
        f=(s.new("e"),(a,b))
        has=lambda L,v:[x for x in L if v in x[1]][0]
        s.T[i]=[f,has(ri,u),has(rj,u)]; s.T[j]=[f,has(ri,w),has(rj,w)]
    def counts(s):
        return (len({v for t in s.T for _,vs in t for v in vs}), len({e for t in s.T for e,_ in t}), len(s.T))
# use distinct vertex names on a 3x3 torus so that the bookkeeping is unambiguous
for L in (3,4):
    T=tris0(surface_lattice(L,L)); old=sorted({e for t in T for e,_ in t},key=repr)
    V,E,F=L*L,3*L*L,2*L*L
    A=S(T)
    for i in range(F): A.one_three(i)
    for e in old: A.flip(e)
    B=S(T)
    for i in range(F): B.one_three(i)
    for e in old:
        i=next(k for k,t in enumerate(B.T) if any(x[0]==e for x in t)); B.one_three(i); B.flip(e)
    print(f"{L}x{L}: (V,E,F) paper recipe {A.counts()}, corrected {B.counts()}, barycentric {(V+E+F, 2*E+6*F, 6*F)}")
