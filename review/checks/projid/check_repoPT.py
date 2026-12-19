import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
from stair import *
from tvtorus.lattice import minimal_torus, torus_lattice, admissible_basis
from tvtorus.projectors import cylinder_projector
for name,T,k in [('T_min',minimal_torus(),2),('T_min',minimal_torus(),3),('T_2x2',torus_lattice(2,2),1)]:
    B=[tuple(b) for b in admissible_basis(T,k)]
    tris=[tuple(t) for t in T.triangles]
    P=amplitudes(Q(k),tris,T.n_vertices,T.n_edges,'positive',B).real
    R=cylinder_projector(T,k,basis=B)
    print(name,k,"max|own D-003 - repo cylinder_projector| =",np.abs(P-R).max())
