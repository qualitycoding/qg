# Independent check of the six-tetrahedron table of skein-normalisation.md 8.5.
# Uses from the repo only: minimal_torus() and staircase_complex() (for one comparison); own prism, own G faces.
import sys, itertools
sys.path.insert(0, sys.argv[1])
from tvtorus.lattice import minimal_torus
from tvtorus.tv_state_sum import staircase_complex
F=lambda s: frozenset(tuple(sorted(x.split())) for x in s.split(","))
def G(t):                      # G{a b i; c d j}: faces (abi),(icd),(bcj),(adj)
    a,b,i,c,d,j=t.split()
    return F(f"{a} {b} {i},{i} {c} {d},{b} {c} {j},{a} {d} {j}")
claim={"M1":F("u z p,x a u,y x z,y a p"),"M2":F("u z p,a' x u,z a' r,p x r"),
 "H3":G("a y p x r z"),"K1":G("x z y' a' p' r"),"K2":G("x a u z p' r"),"K3":G("a' x u z p' y'")}
rows={("U",0):("a p y,a r z,y x z,p x r","H3"),("U",1):("a x u,u p' z,a r z,x p' r","K2"),
      ("U",2):("x a' u,a' p' y',u p' z,x y' z","K3"),("L",0):("p a y,p u z,y x z,a x u","M1"),
      ("L",1):("p x r,r a' z,p u z,x a' u","M2"),("L",2):("x p' r,p' a' y',r a' z,x y' z","K1")}
# own prisms: vertices (i,level); edge labels by vertex pair
def prism(s,t,y,ds,dt,z,sp,tp,yp):
    E={("00","10"):s,("10","20"):t,("00","20"):y,("01","11"):sp,("11","21"):tp,("01","21"):yp,
       ("00","11"):ds,("10","21"):dt,("00","21"):z,("00","01"):"x",("10","11"):"x",("20","21"):"x"}
    E={frozenset(k):v for k,v in E.items()}
    out=[]
    for vs in (("00","10","20","21"),("00","10","11","21"),("00","01","11","21")):
        out.append(frozenset(tuple(sorted(E[frozenset(p)] for p in itertools.combinations(f,2))) for f in itertools.combinations(vs,3)))
    return out
# T_min: U=(e0,e1,e2), L=(e1,e0,e2); e0,e1,e2 -> a,p,y ; diagonals -> u,r,z
P={"U":prism("a","p","y","u","r","z","a'","p'","y'"),"L":prism("p","a","y","r","u","z","p'","a'","y'")}
for (tri,i),(faces,name) in rows.items():
    assert P[tri][i]==F(faces),("faces column",tri,i)
    assert F(faces)==claim[name],("equals column",tri,i,name)
    print(tri,i,name,"ok")
assert len({claim[n] for n in claim})==6
ren={("x",0):"a",("x",1):"p",("x",2):"y",("y",0):"a'",("y",1):"p'",("y",2):"y'",("d",0):"u",("d",1):"r",("d",2):"z",("t",0):"x"}
cx=staircase_complex(minimal_torus())
# slot order e01 e12 e02 e23 e03 e13
idx=((0,1,2),(0,4,5),(2,4,3),(1,5,3))
rep=[frozenset(tuple(sorted(ren[t["edges"][i]] for i in f)) for f in idx) for t in cx.tets]
assert sorted(map(sorted,rep))==sorted(map(sorted,claim.values()))
print("repo staircase_complex = table (as multisets of face triples); every tet's 6 edges distinct:",
      all(len({e for f in r for e in f})==6 for r in rep))
# TV-BE step: outer faces of G0,H1,H2 equal outer faces of M1,M2; shared face uzp
from collections import Counter
def outer(*ts):
    c=Counter(f for t in ts for f in t); return sorted(f for f,n in c.items() if n%2)
g0,h1,h2=G("x a' w x a u"),G("y x z a' r w"),G("y a p x r w")
assert outer(g0,h1,h2)==outer(claim["M1"],claim["M2"]); assert claim["M1"]&claim["M2"]=={("p","u","z")}
print("G0 H1 H2 / M1 M2 have the same boundary; M1,M2 share (uzp)")
# negative control: swap the diagonals of L
bad=prism("p","a","y","u","r","z","p'","a'","y'")
print("control (L diagonals swapped) matches M1,M2,K1:",[b in claim.values() for b in bad])
