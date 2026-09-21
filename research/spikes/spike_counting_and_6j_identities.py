"""Spike S-04: (a) admissible-labelling count on a connected trivalent graph with F triangles (dual vertices)
equals sum_j S_{0j}^{-F}, checked by brute force on Lx x Ly lattices; (b) q-6j orthogonality with
[n]=sin(n pi/(k+2))/sin(pi/(k+2)); (c) the half-power convention in generate_6j_symbols.py breaks [k+2]=0."""
import numpy as np, itertools
from spike_tv_cylinder_projector import setup
from spike_tent_vertex_projectors import lattice, basis_states
def S0(k): return np.array([np.sqrt(2/(k+2))*np.sin((2*j+1)*np.pi/(k+2)) for j in [i/2 for i in range(k+1)]])
print("(a) counts")
for k in [1,2,3,4]:
    spins,adm,qn,w6=setup(k)
    for (Lx,Ly) in [(1,1),(2,1),(2,2),(3,1)]:
        ne,edges,tris=lattice(Lx,Ly)
        if len(spins)**ne>5e6 and (Lx,Ly)!=(1,1): continue
        n=len(basis_states(k,ne,tris,spins,adm)); F=len(tris)
        print(f"  k={k} {Lx}x{Ly} F={F}: brute={n} formula={np.sum(S0(k)**(-F)):.6f}")
print("  k=3 2x2 formula:",round(np.sum(S0(3)**-8)),"  k=3 3x2 formula:",round(np.sum(S0(3)**-12)),"  (paper: 1152, 39304)")
print("(b) orthogonality  sum_x d_x d_f {a b x; c d f}{a b x; c d g} = delta_fg (admissible)")
for k in [3,4,5,6]:
    spins,adm,qn,w6=setup(k); d=lambda j: qn(2*j+1); worst=0
    for a,b,c,dd in itertools.product(spins,repeat=4):
        for f in spins:
            for g in spins:
                if not (adm(a,dd,f) and adm(b,c,f) and adm(a,dd,g) and adm(b,c,g)) : continue
                s=sum(d(x)*d(f)*w6(a,b,x,c,dd,f)*w6(a,b,x,c,dd,g) for x in spins)
                worst=max(worst,abs(s-(f==g)))
    print(f"  k={k}: max deviation {worst:.2e}")
print("(c) half-power convention (generate_6j_symbols.py): [n]_bad = sin(n pi/(2k+4))/sin(pi/(2k+4))")
for k in [3,4,12]:
    th=np.pi/(k+2); bad=lambda n: np.sin(n*th/2)/np.sin(th/2); good=lambda n: np.sin(n*th)/np.sin(th)
    print(f"  k={k}: [2] good={good(2):.6f} bad={bad(2):.6f}; [k+2] good={good(k+2):.1e} bad={bad(k+2):.4f}")
