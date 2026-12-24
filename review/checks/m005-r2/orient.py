"""Euler characteristic and orientability of the test complexes."""
import own
def info(K):
    nv, ne, tris = K
    sides = {}
    for f, (t, es) in enumerate(tris):
        # boundary of the face traversed 0->1->2->0; sign relative to the edge direction fixed by vertex order
        for (p, q), e in zip(((t[0], t[1]), (t[1], t[2]), (t[2], t[0])), (es[0], es[1], es[2])):
            sides.setdefault(e, []).append((f, 1 if p < q else -1))
    orient = {0: 1}; ok = True; stack = [0]
    while stack:
        f = stack.pop()
        for (a, sa), (b, sb) in sides.values():
            for x, y, sx, sy in ((a, b, sa, sb), (b, a, sb, sa)):
                if x == f:
                    want = -orient[f]*sx*sy
                    if y not in orient: orient[y] = want; stack.append(y)
                    elif orient[y] != want: ok = False
    return nv-ne+len(tris), ok
for n in ("sphere2", "rp2", "susp2", "klein", "octahedron", "tetrahedron", "bipyramid3", "bipyramid5"):
    print(n, "chi=%d orientable=%s" % info(getattr(own, n)()), own.check_complex(getattr(own, n)()))
