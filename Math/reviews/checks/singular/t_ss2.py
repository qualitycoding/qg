"""Boundary-singular N x I, k=2,3: compare different Delta structures entry by entry (all boundary labels fixed)."""
import itertools, sys, time
import numpy as np
from dc import *
from t_ss import cone_surface

def matrix(ss, D, bnd, edges, rows):
    order = boundary_order(bnd, edges); m=len(edges); n=ss.k+1
    cols = list(itertools.product(range(n), repeat=m))
    return np.array([[complex(ss.Z(D, order, fix=dict(zip(order, x+y)))) for y in cols] for x in rows])

t0=time.time()
for k in (2,3):
    ss=SS(k); n=k+1
    for name,tris in (("Tmin",surface_lattice(1,1)),("cone-sphere(violates S)",cone_surface())):
        edges=surf_edges(tris); rows=list(itertools.product(range(n), repeat=len(edges)))
        base=coned_prisms(tris,dict(zip(edges,[0]*len(edges)))); A=matrix(ss,*base,edges,rows)
        print(f"{name} k={k}: |A^2-A|={abs(A@A-A).max():.1e} trace {np.trace(A).real:.6f} rank {np.linalg.matrix_rank(A,1e-8)}", flush=True)
        others=[(1,0,0),(1,1,0),(0,1,1),(1,1,1),('m',0,0)]
        if name=="Tmin": others.append("staircase")
        for c in others:
            if time.time()-t0>1500: print("  time budget reached"); break
            V = staircase(tris) if c=="staircase" else coned_prisms(tris,dict(zip(edges,c)))
            # rows: all at k=2, every 7th at k=3
            sel = list(range(len(rows))) if k==2 else list(range(0,len(rows),7))
            try:
                B=matrix(ss,*V,edges,[rows[i] for i in sel])
                print(f"  vs {c}: max diff {abs(B-A[sel]).max():.1e} on {len(sel)} rows ({int(time.time()-t0)} s)", flush=True)
            except (AssertionError, MemoryError) as e:
                print(f"  vs {c}: out of budget {e}")
