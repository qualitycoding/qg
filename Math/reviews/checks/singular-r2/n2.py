"""SINGULAR r2: does step 2 of Theorem B need the edge move with n = 2 (excluded by the text's "n >= 3")?
One tetrahedron with two faces glued (a ball) and with all faces glued (S^3); count degrees of the edge moves."""
import itertools
from collections import Counter
from tvtorus.delta_moves import Complex

def one_tet(pairs):
    X = Complex(); t = X.add()
    for a, b in pairs:
        p = {i: i for i in range(4)}; p[a], p[b] = b, a
        X.join(t, a, t, p)
    X.check_manifold()
    return X

for name, pairs in (("ball, faces 0~1", [(0, 1)]), ("S^3, 0~1 and 2~3", [(0, 1), (2, 3)])):
    X = one_tet(pairs)
    degrees = Counter()
    orig = Complex.subdivide_edge
    def logged(self, key, check=None):
        t, e = self.markers[key]
        degrees[len(self.edge_cycle(t, e))] += 1
        return orig(self, key, check)
    Complex.subdivide_edge = logged
    for round_ in (1, 2):
        X.markers.clear()
        X.interior_barycentric(check=lambda c: c.check_manifold())
        print(name, "round", round_, "tets", len(X.glue), "edge-move degrees", dict(degrees), "simplicial", X.is_simplicial())
    Complex.subdivide_edge = orig
