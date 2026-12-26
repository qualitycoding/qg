"""Independent (E1) evaluator for arbitrary Delta surfaces N (no vertex order needed): C = coned prisms.
Reuses only SU2k.sixj / SU2k.dim of the repository."""
import itertools, math
import numpy as np
from tvtorus.qgroup import SU2k

class Data:
    def __init__(s,k):
        G=SU2k(k); s.k=k; n=s.n=k+1
        s.d=np.array([G.dim(a) for a in range(n)])
        s.D2=float((s.d**2).sum())
        s.v=np.array([1j**a for a in range(n)])*np.sqrt(s.d)
        s.tau=np.zeros((n,)*6,complex)
        for j in itertools.product(range(n),repeat=6):
            s.tau[j]=(1j**(-sum(j)%4))*G.sixj(*j)
        s.adm=np.zeros((n,n,n),bool)
        for a,b,c in itertools.product(range(n),repeat=3): s.adm[a,b,c]=G.admissible(a,b,c)

# surface: list of triangles; triangle = [side0,side1,side2], side k opposite corner k = (edge, corner_of_end0, corner_of_end1)
class Surf:
    def __init__(s,tris):
        s.tris=[list(t) for t in tris]
        s.edges=sorted({sd[0] for t in s.tris for sd in t})
        assert s.edges==list(range(len(s.edges)))
        cnt={e:0 for e in s.edges}
        for t in s.tris:
            for k,(e,a,b) in enumerate(t):
                cnt[e]+=1; assert {a,b,k}=={0,1,2}
        assert all(c==2 for c in cnt.values())
        par={(f,p):(f,p) for f in range(len(s.tris)) for p in range(3)}
        def find(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        ends={}
        for f,t in enumerate(s.tris):
            for (e,a,b) in t:
                for i,c in enumerate((a,b)):
                    if (e,i) in ends: par[find((f,c))]=find(ends[(e,i)])
                    else: ends[(e,i)]=(f,c)
        roots=sorted({find(x) for x in par})
        s.V=len(roots)
        s.vert={x:roots.index(find(x)) for x in par}
        s.E=len(s.edges); s.F=len(s.tris)
        assert s.V-s.E+s.F==0, "not a torus (chi)"
    def degrees(s):
        deg=[0]*s.V
        for e in s.edges:
            for f,t in enumerate(s.tris):
                for (g,a,b) in t:
                    if g==e: deg[s.vert[(f,a)]]+=1; deg[s.vert[(f,b)]]+=1
        return [d//2 for d in deg]
    def H1(s): return all(len({s.vert[(f,p)] for p in range(3)})==3 for f in range(s.F))
    def basis(s,D):
        out=[]; n=D.n
        last={}
        for t in s.tris: last.setdefault(max(sd[0] for sd in t),[]).append([sd[0] for sd in t])
        x=[0]*s.E
        def rec(i):
            if i==s.E: out.append(tuple(x)); return
            for a in range(n):
                x[i]=a
                if all(D.adm[x[p],x[q],x[r]] for p,q,r in last.get(i,())): rec(i+1)
        rec(0); return out

def split(S,f):
    """1-3 move on triangle f; returns new surface, data"""
    t=S.tris[f]; E=S.E
    g=[E,E+1,E+2]   # g[i]: end0 at corner i, end1 at new vertex
    new=[]
    for k in range(3):
        i,j=[c for c in range(3) if c!=k]
        e,a,b=t[k]; m={i:0,j:1}
        new.append([(g[j],1-1,2) if False else (g[j],1,2),(g[i],0,2),(e,m[a],m[b])])
    tris=S.tris[:f]+[new[0]]+S.tris[f+1:]+new[1:]
    return Surf(tris),(t,g)

def flip(S,e):
    occ=[(f,k) for f,t in enumerate(S.tris) for k,sd in enumerate(t) if sd[0]==e]
    (f,k),(h,l)=occ
    assert f!=h
    tf,th=S.tris[f],S.tris[h]
    _,U,W=tf[k]; A=k
    _,U2,W2=th[l]; B=l
    def side(tri,opp,mapping):
        g,a,b=tri[opp]; return (g,mapping[a],mapping[b])
    # T1 = corners (U,A,B) ; T2 = corners (W,A,B)
    T1=[(e,1,2), side(th,W2,{U2:0,B:2}), side(tf,W,{U:0,A:1})]
    T2=[(e,1,2), side(th,U2,{W2:0,B:2}), side(tf,U,{W:0,A:1})]
    tris=list(S.tris); tris[f]=T1; tris[h]=T2
    # outer edges of the tetrahedron U W A B
    ed=dict(UA=tf[W][0], WA=tf[U][0], UB=th[W2][0], WB=th[U2][0])
    return Surf(tris),ed

def phi_split(S,K,info,f,D):
    t,g=info; bx=S.basis(D); by=K.basis(D); ix={b:i for i,b in enumerate(bx)}
    P=np.zeros((len(by),len(bx)),complex)
    for j,y in enumerate(by):
        x=y[:S.E]
        if x not in ix: continue
        a,b,c=(x[t[0][0]],x[t[1][0]],x[t[2][0]])  # sides opposite corners 0,1,2
        p,q,r=(y[g[0]],y[g[1]],y[g[2]])
        # tetra 0,1,2,m: e01=c, e12=a, e02=b, e23=r, e03=p, e13=q
        P[j,ix[x]]=D.v[p]*D.v[q]*D.v[r]*D.tau[c,a,b,r,p,q]/math.sqrt(D.D2)
    return P

def phi_flip(S,K,ed,e,D):
    bx=S.basis(D); by=K.basis(D)
    P=np.zeros((len(by),len(bx)),complex)
    for j,y in enumerate(by):
        for i,x in enumerate(bx):
            if any(x[g]!=y[g] for g in range(S.E) if g!=e): continue
            P[j,i]=D.v[x[e]]*D.v[y[e]]*D.tau[x[e],x[ed['WA']],x[ed['UA']],y[e],x[ed['UB']],x[ed['WB']]]
    return P

def contract(tensors,out):
    """tensors: list of (ids(list, distinct), array)"""
    T=[(list(i),a) for i,a in tensors]
    cnt={}
    for i,_ in T:
        for x in i: cnt[x]=cnt.get(x,0)+1
    outset=set(out)
    where={}
    while len(T)>1:
        best=None
        for a in range(len(T)):
            sa=set(T[a][0])
            for b in range(a+1,len(T)):
                sb=set(T[b][0])
                if not (sa&sb): continue
                res=[x for x in sa|sb if x in outset or cnt[x]>(x in sa)+(x in sb)]
                cost=(len(res)-0.0, len(sa|sb))
                n=int(round(tensors[0][1].shape[0]))
                score=(n**len(res)-n**len(sa)-n**len(sb), len(sa|sb))
                if best is None or score<best[0]: best=(score,a,b,res)
        if best is None:
            best=(0,0,1,list(set(T[0][0])|set(T[1][0])))
        _,a,b,res=best
        ia,xa=T[a]; ib,xb=T[b]
        lab={x:n for n,x in enumerate(dict.fromkeys(ia+ib))}
        assert len(res)<=24, f"too large {len(res)}"
        r=np.einsum(xa,[lab[x] for x in ia],xb,[lab[x] for x in ib],[lab[x] for x in res])
        for x in ia: cnt[x]-=1
        for x in ib: cnt[x]-=1
        for x in res: cnt[x]+=1
        T=[t for n,t in enumerate(T) if n not in (a,b)]+[(res,r)]
    i,a=T[0]
    lab={x:n for n,x in enumerate(i)}
    return np.einsum(a,[lab[x] for x in i],[lab[x] for x in out])

def state_sum(tets,bottom,top,nVb,nVi,D,basis,bedges_interior_check=True):
    """tets: list of 6 edge keys in slot order; bottom/top: lists of edge keys"""
    keys={}
    for t in tets:
        for e in t: keys.setdefault(e,len(keys))
    bset=set(bottom)|set(top)
    tensors=[]
    for t in tets:
        ids=[keys[e] for e in t]; u=list(dict.fromkeys(ids))
        arr=np.einsum(D.tau,[u.index(i) for i in ids],list(range(len(u))))
        tensors.append((u,np.array(arr)))
    for e,i in keys.items():
        w=D.v if e in bset else D.v**2
        tensors.append(([i],w.copy()))
    out=[keys[e] for e in bottom]+[keys[e] for e in top]
    R=contract(tensors,out)
    E=len(bottom); n=D.n
    flat=R.reshape(n**E,n**E)
    idx=[int(sum(a*n**(E-1-i) for i,a in enumerate(b))) for b in basis]
    return flat[np.ix_(idx,idx)]*D.D2**(-(nVb/2+nVi))

def check_faces(tets,S):
    # every interior triangular face (as a multiset of edge keys) occurs an even number of times, boundary faces once
    from collections import Counter
    C=Counter()
    for t in tets:
        for f in ((0,1,2),(0,4,5),(3,1,5),(3,4,2)):
            C[tuple(sorted((t[i] for i in f),key=repr))]+=1
    B=Counter(tuple(sorted(((nm,sd[0]) for sd in t),key=repr)) for t in S.tris for nm in 'xy')
    bad=[f for f,m in C.items() if (m-B[f])%2 or m<B[f]]
    return bad

def facts(A):
    return dict(imag=float(np.abs(A.imag).max()),asym=float(np.abs(A-A.T).max()),idem=float(np.abs(A@A-A).max()),
                tr=round(float(np.trace(A).real),9),rank=int((np.linalg.svd(A,compute_uv=False)>1e-7).sum()))

def tmin():
    # one vertex; U sides (opp0,opp1,opp2)=(b,c,a) ; corners U:0,1,2 with e01=a,e12=b,e02=c ; L: e01=b,e12=a,e02=c
    a,b,c=0,1,2
    U=[(b,1,2),(c,0,2),(a,0,1)]
    L=[(a,1,2),(c,0,2),(b,0,1)]
    return Surf([U,L])

def from_ordered(tris):
    """tris: (e01,e12,e02) with compatible directions"""
    return Surf([[(q,1,2),(r,0,2),(p,0,1)] for p,q,r in tris])

def coned(S,diag_choice=None):
    """squares split by a diagonal (end0,0)-(end1,1) (or (end1,0)-(end0,1) if diag_choice[e]==1), prism coned from its centre"""
    tets=[]
    dc=diag_choice or {}
    for f,t in enumerate(S.tris):
        c=lambda pos,l: ('c',f,pos,l)
        for l,nm in ((0,'x'),(1,'y')):
            e=[(nm,t[k][0]) for k in range(3)]
            tets.append([e[2],e[0],e[1],c(2,l),c(0,l),c(1,l)])
        for k,(e,a,b) in enumerate(t):
            corner={0:a,1:b}
            z=lambda end:('z',S.vert[(f,corner[end])])
            s=dc.get(e,0); p,q=s,1-s     # diagonal from (p,0) to (q,1)
            nmv={(p,0):('x',e)}
            # triangle A: (p,0),(q,0),(q,1) ; triangle B: (p,0),(p,1),(q,1)
            for V3,E3 in ((((p,0),(q,0),(q,1)), (('x',e),z(q),('d',e))),
                          (((p,0),(p,1),(q,1)), (z(p),('y',e),('d',e)))):
                u,v,w=V3; uv,vw,uw=E3
                P=lambda vv:c(corner[vv[0]],vv[1])
                # vertices 0=u,1=v,2=w,3=centre : e01,e12,e02,e23,e03,e13
                tets.append([uv,vw,uw,P(w),P(u),P(v)])
    return tets

def A_coned(S,D,diag_choice=None):
    tets=coned(S,diag_choice)
    assert not check_faces(tets,S)
    return state_sum(tets,[('x',e) for e in S.edges],[('y',e) for e in S.edges],2*S.V,S.F,D,S.basis(D))

def A_prismwise(S,D,diag_choice=None):
    """same complex C, contracted prism by prism (reduces memory)"""
    tets=coned(S,diag_choice); assert not check_faces(tets,S)
    n=D.n; groups=[[] for _ in range(S.F)]
    for t in tets:
        f=next(e[1] for e in t if e[0]=='c'); groups[f].append(t)
    bkeys=[('x',e) for e in S.edges]+[('y',e) for e in S.edges]
    keys={}
    for t in tets:
        for e in t: keys.setdefault(e,len(keys))
    bset=set(bkeys)
    owner_count={}
    for g,grp in enumerate(groups):
        for e in {e for t in grp for e in t}: owner_count.setdefault(e,set()).add(g)
    blocks=[]
    done_weight=set()
    for g,grp in enumerate(groups):
        tensors=[]
        for t in grp:
            ids=[keys[e] for e in t]; u=list(dict.fromkeys(ids))
            tensors.append((u,np.array(np.einsum(D.tau,[u.index(i) for i in ids],list(range(len(u)))))))
        es=list(dict.fromkeys(e for t in grp for e in t))
        for e in es:
            if len(owner_count[e])==1 and e not in bset: tensors.append(([keys[e]],D.v**2))
        out=[keys[e] for e in es if e in bset or len(owner_count[e])>1]
        blocks.append((out,contract(tensors,out)))
    for e,i in keys.items():
        if e in bset: blocks.append(([i],D.v.copy()))
        elif len(owner_count[e])>1: blocks.append(([i],D.v**2))
    out=[keys[e] for e in bkeys]
    R=contract(blocks,out)
    basis=S.basis(D); E=S.E
    idx=[int(sum(a*n**(E-1-i) for i,a in enumerate(b))) for b in basis]
    return R.reshape(n**E,n**E)[np.ix_(idx,idx)]*D.D2**(-(S.V+S.F))
