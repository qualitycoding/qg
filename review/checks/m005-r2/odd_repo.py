"""Odd degrees with the REPOSITORY's vertex_projectors (it raises if an imaginary part exceeds 1e-12)."""
import numpy as np
from tvtorus.lattice import Triangulation
from tvtorus.projectors import vertex_projectors
from own import tetrahedron, bipyramid3, bipyramid5
for name, fn, k in (("tetrahedron", tetrahedron, 3), ("bipyramid3", bipyramid3, 3), ("bipyramid5", bipyramid5, 1), ("bipyramid5", bipyramid5, 2)):
    nv, ne, tris = fn()
    edges = {}
    for (a, b, c), es in tris:
        for e, p, q in zip(es, (a, b, a), (b, c, c)): edges[e] = (e, p, q)
    T = Triangulation(name=name, n_vertices=nv, edges=tuple(edges[e] for e in range(ne)), triangles=tuple(t+es for t, es in tris))
    P = vertex_projectors(T, k)
    idem = max(abs(p@p-p).max() for p in P)
    comm = max(abs(p@q-q@p).max() for p in P for q in P)
    print(f"{name} k={k}: N={P[0].shape[0]} idem={idem:.1e} comm={comm:.1e} (no imaginary-part assertion raised)")
