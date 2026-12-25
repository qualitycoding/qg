import sys, time
from own import *
TET = from_faces([(0,1,2),(0,1,3),(0,2,3),(1,2,3)])
BIP = from_faces([(0,1,3),(0,1,4),(1,2,3),(1,2,4),(0,2,3),(0,2,4)])
BIP5 = from_faces([(i, j, a) for i, j in [(0,1),(1,2),(2,3),(3,4),(0,4)] for a in (5, 6)])
PSEUDO = from_faces([(0,1,2),(0,1,2),(0,3,4),(0,3,4)])
cases = {"tet": TET, "bip3": BIP, "bip5": BIP5,
         "T22_split1": lattice(2,2,[0]), "T22_split2": lattice(2,2,[0,3]),
         "T32_split1": lattice(3,2,[0]), "T33_split1": lattice(3,3,[0])}
def go(name, S, k, variant="note", **kw):
    t0 = time.time()
    deg = check_surface(*S) if name != "pseudo" else "-"
    T = Tents(k, *S, variant=variant)
    r = T.run(**kw)
    print(f"{name} k={k} {variant} deg={deg} N={len(T.B)} p={T.F.p} fail={r} {time.time()-t0:.0f}s", flush=True)
    return T
what = sys.argv[1]
if what == "small":
    for n in ("tet", "bip3", "bip5"):
        for k in (1, 2, 3, 4):
            if n == "bip5" and k > 3: continue
            go(n, cases[n], k)
    for k in (5, 6, 7):
        go("tet", TET, k)
elif what == "torus":
    for n, k in [("T22_split1",1),("T22_split2",1),("T32_split1",1),("T33_split1",1),("T22_split1",2),("T22_split2",2),("T32_split1",2)]:
        go(n, cases[n], k)
elif what == "trace":
    for n, k in [("tet",1),("tet",2),("tet",3),("bip3",2),("T22_split1",1),("T22_split1",2),("T32_split1",1),("T22_split2",1)]:
        S = cases[n]; T = Tents(k, *S)
        print(n, k, "tr prod P_v =", T.trace_prod(), "(k+1)^2 =", (k+1)**2, "sphere expects 1", flush=True)
elif what == "neg":
    for variant in ("posw", "nophase"):
        for n, k in [("tet",2),("bip3",3),("T22_split1",1),("T22_split1",2)]:
            go(n, cases[n], k, variant=variant)
    for k in (2,3):
        T = Tents(k, *PSEUDO)
        for v in range(5):
            print("pseudo k", k, "v", v, T.run(verts=[v], pairs=[]))
