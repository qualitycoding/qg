"""Exact K_k checks on odd-degree surfaces: the repo's ExactTents with ONLY its 'odd degree' guard removed
(source patched in memory; the per-entry 'non-real phase' assertion is kept)."""
import sys, types, time
import tvtorus.exact_tents as m
src = open(m.__file__).read()
old = 'if len(loc) % 2:'
assert src.count(old) == 1
mod = types.ModuleType("et_odd"); exec(compile(src.replace(old, 'if False:'), "et_odd", "exec"), mod.__dict__)
from own import from_faces, lattice
from tvtorus.lattice import Triangulation
def T_of(S):
    tris, V, E = S
    ed = {}
    for p,q,r,a,b,c in tris:
        ed[a]=(p,q); ed[b]=(q,r); ed[c]=(p,r)
    return Triangulation(name="t", n_vertices=V, edges=tuple((e,*ed[e]) for e in range(E)), triangles=tuple(tris))
TET = from_faces([(0,1,2),(0,1,3),(0,2,3),(1,2,3)])
BIP = from_faces([(0,1,3),(0,1,4),(1,2,3),(1,2,4),(0,2,3),(0,2,4)])
for name,S,k in [("tet",TET,1),("tet",TET,2),("tet",TET,3),("tet",TET,4),("bip3",BIP,1),("bip3",BIP,2),("T22_split1",lattice(2,2,[0]),1),("T22_split1",lattice(2,2,[0]),2)]:
    t0=time.time(); T=T_of(S); ET=mod.ExactTents(T,k); V=T.n_vertices
    idem=[ET.check_idempotent_exact(v)["failures"] for v in range(V)]
    fus=[ET.check_fusion_exact(v)["failures"] for v in range(V)]
    com=[ET.check_commute_exact(v,w)["failures"] for v in range(V) for w in range(v+1,V)]
    loop=[ET.check_loop_commute_exact(v,w)["failures"] for v in range(V) for w in range(v+1,V)] if ET.N<300 else []
    extra=""
    if ET.N<=600:
        P=ET.exact_rank_of_product(); extra=f" trPi={P.trace()} Pi^2=Pi:{(P*P).equals(P)}"
    print(name,k,"N",ET.N,"idem",sum(idem),"fusion",sum(fus),"comm",sum(com),"loopcomm",sum(loop) if loop else "not run",extra,f"{time.time()-t0:.0f}s",flush=True)
