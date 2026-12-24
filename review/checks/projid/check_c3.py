"""C3 closure: P_v = E Z_v E with ONE global E(x) = (-1)^{sum_e floor(x_e/2)}  (so prod P_v = E (prod Z_v) E)."""
import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
from check_tents import Zball
from tvtorus.lattice import torus_lattice, admissible_basis
from tvtorus.projectors import vertex_projectors
for (Lx,Ly,k) in [(2,2,1),(2,2,2),(3,2,1),(3,2,2)]:
    T=torus_lattice(Lx,Ly); tris=[tuple(t) for t in T.triangles]
    q=Q(k); B=[tuple(b) for b in admissible_basis(T,k)]
    E=np.array([(-1)**sum(e//2 for e in x) for x in B],dtype=float)
    Ps=[p.toarray() for p in vertex_projectors(T,k,basis=B)]
    Zs=[Zball(q,tris,v,B,q.v_dg) for v in range(T.n_vertices)]
    w=max(np.abs(Ps[v]-E[:,None]*Zs[v]*E[None,:]).max() for v in range(T.n_vertices))
    Pi=np.eye(len(B)); Zp=np.eye(len(B),dtype=complex)
    for v in range(T.n_vertices): Pi=Pi@Ps[v]; Zp=Zp@Zs[v]
    print(f"T_{Lx}x{Ly} k={k} N={len(B)}: max|P_v - E Z_v E| = {w:.1e}; max|Pi - E (prod Z) E| = {np.abs(Pi-E[:,None]*Zp*E[None,:]).max():.1e}; trace Pi={np.trace(Pi):.6f}",flush=True)
