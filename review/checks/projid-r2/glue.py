"""All closed connected Delta-surfaces from F ordered triangles satisfying (b): orientable => dual graph bipartite (hence (a))."""
import itertools
SLOTS=[(0,1),(1,2),(0,2)]
def matchings(items):
    if not items: yield []; return
    a=items[0]
    for i in range(1,len(items)):
        for rest in matchings(items[1:i]+items[i+1:]): yield [(a,items[i])]+rest
for F in (2,4):
    sides=[(f,s) for f in range(F) for s in range(3)]
    stats={}
    for m in matchings(sides):
        if not all((a[1]==2)==(b[1]==2) for a,b in m): continue  # (b)
        par={(f,i):(f,i) for f in range(F) for i in range(3)}
        def fd(u):
            while par[u]!=u: u=par[u]
            return u
        for (f,s),(g,t) in m:
            for i,j in zip(SLOTS[s],SLOTS[t]): par[fd((f,i))]=fd((g,j))
        V=len({fd(u) for u in par}); chi=V-3*F//2+F
        sg=lambda s:-1 if s==2 else 1
        def two_col(rel):
            col={0:1}; changed=True; ok=True
            while changed:
                changed=False
                for (f,s),(g,t) in m:
                    for a,sa,b,sb in ((f,s,g,t),(g,t,f,s)):
                        if a in col:
                            c=col[a]*rel(sa,sb)
                            if b not in col: col[b]=c; changed=True
                            elif col[b]!=c: ok=False
            return ok,len(col)==F
        ori,conn=two_col(lambda s,t:-sg(s)*sg(t)); 
        if not conn: continue
        bip,_=two_col(lambda s,t:-1)
        deg={}
        for u in par: deg[fd(u)]=deg.get(fd(u),0)+1
        even=all(d%2==0 for d in deg.values())
        key=(ori,bip,even,chi); stats[key]=stats.get(key,0)+1
    print("F",F,"(orientable,bipartite,degrees even,chi): count",stats)
