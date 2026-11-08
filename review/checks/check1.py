"""Independent referee checks (not part of the frozen suite)."""
import itertools, math, sys, time
import numpy as np
from tvtorus.qgroup import SU2k
from tvtorus.lattice import minimal_torus, torus_lattice, admissible_basis
from tvtorus import projectors as pr
from tvtorus.spectrum import check_projector, levels, commutator_err
from tvtorus import legacy as lg

print("== 1. T_min: vectorised path vs general (independent loop) path")
for k in (2, 3, 4):
    T = minimal_torus(); B = admissible_basis(T, k); G = SU2k(k)
    A = pr._cylinder_minimal(k, B, G); Bm = pr._cylinder_general(T, k, B, G)
    print(k, "max|vec-gen| =", np.abs(A - Bm).max(), "raw asym(vec) =", np.abs(A - A.T).max())

print("== 2. float64 vs mp50 6j, all admissible 6-tuples sampled, k=12")
import random; random.seed(0)
G = SU2k(12); H = SU2k(12, "mp50"); worst = 0.0; n = 0
labs = range(13)
for _ in range(200000):
    t = tuple(random.choice(labs) for _ in range(6))
    a = G.sixj(*t)
    if a == 0: continue
    b = float(H.sixj(*t)); n += 1
    worst = max(worst, abs(a - b))
print("nonzero sampled:", n, "max abs err:", worst)

print("== 3. single-edge-triangle pathology: tents on Ly=1 lattices")
for (k, Lx, Ly) in ((1, 2, 1), (1, 3, 1), (2, 2, 1)):
    T = torus_lattice(Lx, Ly)
    loc0, _ = pr._vertex_star(T, 0)
    try:
        Ps = pr.vertex_projectors(T, k)
        errs = [check_projector(P)["idem_err"] for P in Ps]
        print((k, Lx, Ly), "triangles touching v0:", sum(1 for t in T.triangles if 0 in t[:3]), "kept in star:", len(loc0), "max idem_err:", max(errs))
    except Exception as e:
        print((k, Lx, Ly), "error:", type(e).__name__, e)

print("== 4. general cylinder: compute lower triangle independently (no mirroring)")
def entry(T, k, x, y, G):
    V, E = T.n_vertices, T.n_edges; labels = range(k + 1)
    dv = [G.dim(n) for n in labels]; D2V = G.total_dim_sq() ** V
    tot = 0.0
    for ta in itertools.product(labels, repeat=V):
        for da in itertools.product(labels, repeat=E):
            amp = 1.0
            for (p, q, r, a, b, c) in T.triangles:
                v = G.sixj(x[a], x[b], x[c], ta[r], da[c], da[b])
                if v: v *= G.sixj(x[a], ta[q], da[a], y[b], da[c], da[b])
                if v: v *= G.sixj(ta[p], y[a], da[a], y[b], da[c], y[c])
                if not v: amp = 0.0; break
                amp *= v
            if amp:
                w = 1.0
                for t in ta: w *= dv[t]
                for d in da: w *= dv[d]
                tot += amp * w
    bw = math.sqrt(np.prod([dv[e] for e in x])) * math.sqrt(np.prod([dv[e] for e in y]))
    return tot * bw / D2V
for (k, Lx, Ly) in ((1, 2, 1), (2, 2, 1)):
    T = torus_lattice(Lx, Ly); B = admissible_basis(T, k); G = SU2k(k); N = len(B)
    F = np.array([[entry(T, k, B[i], B[j], G) for j in range(N)] for i in range(N)])
    c = check_projector(F)
    print((k, Lx, Ly), "unmirrored: sym_err", c["sym_err"], "idem_err", c["idem_err"], "rank", c["rank"],
          "max|full - code|", np.abs(F - pr.cylinder_projector(T, k)).max())

print("== 5. legacy checks")
pub = [0.40729490, 0.34115610, 0.29170078, 0.25326069, 0.22310540, 0.19910277, 0.17960522, 0.16344206, 0.15000510, 0.13842055]
csv = [0.81458980, 0.68231221, 0.58340157, 0.50652138, 0.44621081, 0.39820554, 0.35921044, 0.32688412, 0.30001021, 0.27684110]
print("csv/TableI ratios:", sorted(set(round(c / p, 7) for c, p in zip(csv, pub))))
for k in (3, 4):
    ev = np.linalg.eigvalsh(lg.legacy_hamiltonian(k))
    print(k, "E[k+1] =", ev[k + 1], "published:", pub[k - 3], "lowest 6:", np.round(ev[:6], 4))
f = lg.legacy_scaling_fits(range(3, 13), pub)
print("refit beta %.4f gamma %.4f +- %.4f gamma(k+2) %.4f" % (f["beta"], f["gamma"], f["gamma_se"], f["gamma_kplus2"]))
