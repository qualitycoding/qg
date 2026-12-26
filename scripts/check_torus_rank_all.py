"""Independent numeric check for Math/Proofs/torus-rank.md (issue #80).

Its own 6j symbols, state sum and complexes; the repository's D-003 / D-004 code is used only as the object compared with.
Torus N3: the lattice torus Z^2 / {x + y = 0 mod 3} (3 vertices, 9 edges, 6 triangles); not one of torus_lattice(Lx, Ly).
Torus N3s: N3 with triangle 0 split 1 -> 3 (a vertex of degree 3, so hypothesis (b) of Theorem I fails).

usage: PYTHONPATH=src python scripts/check_torus_rank_all.py results/torus_rank_all_check.json
Exit status 1 if a check or a negative control does not behave as stated.  The controls are required on N3s only: on N3 (all
degrees 6) the plain-6j tent product is itself a projector, which is recorded.
"""
from __future__ import annotations

import itertools
import math
import sys
import time

import numpy as np

from tvtorus.lattice import Triangulation
from tvtorus.projectors import cylinder_projector, vertex_projectors
from tvtorus.provenance import write_result

TOL = 1e-9


def twisted_torus() -> Triangulation:
    h, v, d = (lambda i: 3 * (i % 3)), (lambda i: 3 * (i % 3) + 1), (lambda i: 3 * (i % 3) + 2)
    edges, tris = [None] * 9, []
    for i in range(3):
        for e, head in ((h(i), i + 1), (v(i), i + 1), (d(i), i + 2)):
            edges[e] = (e, i, head % 3)
        tris.append((i, (i + 1) % 3, (i + 2) % 3, h(i), v(i + 1), d(i)))
        tris.append((i, (i + 1) % 3, (i + 2) % 3, v(i), h(i + 1), d(i)))
    return Triangulation(name="N3", n_vertices=3, edges=tuple(edges), triangles=tuple(tris))


def split_triangle0(T) -> Triangulation:
    p, q, r, pq, qr, pr = T.triangles[0]
    m, a, b, c = T.n_vertices, T.n_edges, T.n_edges + 1, T.n_edges + 2
    edges = T.edges + ((a, p, m), (b, q, m), (c, r, m))
    tris = ((p, q, m, pq, b, a), (q, r, m, qr, c, b), (p, r, m, pr, c, a)) + T.triangles[1:]
    return Triangulation(name=T.name + "s", n_vertices=m + 1, edges=edges, triangles=tris)


class Data:
    def __init__(self, k):
        self.k = k
        n = k + 1
        br = [math.sin(m * math.pi / (k + 2)) / math.sin(math.pi / (k + 2)) for m in range(2 * k + 3)]
        fac = [1.0]
        for m in range(1, k + 2):
            fac.append(fac[-1] * br[m])
        self.d = np.array([br[m + 1] for m in range(n)])
        self.D2 = float((self.d ** 2).sum())
        self.v = np.array([1j ** m for m in range(n)]) * np.sqrt(self.d)
        self.adm = np.zeros((n, n, n), bool)
        for a, b, c in itertools.product(range(n), repeat=3):
            self.adm[a, b, c] = (a + b + c) % 2 == 0 and a + b + c <= 2 * k and abs(a - b) <= c <= a + b
        self.plain = np.zeros((n,) * 6)
        delta = lambda a, b, c: math.sqrt(fac[(a + b - c) // 2] * fac[(a - b + c) // 2] * fac[(-a + b + c) // 2]
                                          / fac[(a + b + c) // 2 + 1])
        for j in itertools.product(range(n), repeat=6):
            a, b, e, c, dd, f = j
            faces = ((a, b, e), (a, dd, f), (c, b, f), (c, dd, e))
            if not all(self.adm[x] for x in faces):
                continue
            low = [sum(x) // 2 for x in faces]
            high = [(a + b + c + dd) // 2, (a + e + c + f) // 2, (b + e + dd + f) // 2]
            s = 0.0
            for z in range(max(low), min(high) + 1):
                if z + 1 > k + 1:  # [z+1]! = 0
                    continue
                den = 1.0
                for x in low:
                    den *= fac[z - x]
                for x in high:
                    den *= fac[x - z]
                s += (-1) ** z * fac[z + 1] / den
            self.plain[j] = s * math.prod(delta(*x) for x in faces)
        self.tau = self.plain * np.array([1j ** (-sum(j) % 4) for j in itertools.product(range(n), repeat=6)]
                                         ).reshape((n,) * 6)


def prisms(T, rank=None):
    """Tetrahedra of T x I as lists of edge keys in 6j slot order.  rank None: vertex order of each triangle = its slots
    (D-003); otherwise the global vertex order given by rank."""
    tets = []
    for p, q, r, pq, qr, pr in T.triangles:
        vid = (p, q, r)
        side = {frozenset((0, 1)): pq, frozenset((1, 2)): qr, frozenset((0, 2)): pr}
        o = (0, 1, 2) if rank is None else tuple(sorted(range(3), key=lambda s: rank[vid[s]]))
        A, B, C = ((s, 0) for s in o)
        A1, B1, C1 = ((s, 1) for s in o)

        def key(a, b):
            (s, l), (t, m) = a, b
            if s == t:
                return ("t", vid[s])
            e = side[frozenset((s, t))]
            return (("x", "y")[l], e) if l == m else ("d", e)

        for w in ((A, B, C, C1), (A, B, B1, C1), (A, A1, B1, C1)):
            tets.append([key(w[i], w[j]) for i, j in ((0, 1), (1, 2), (0, 2), (2, 3), (0, 3), (1, 3))])
    return tets


def basis_of(T, D):
    n = D.k + 1
    out = [x for x in itertools.product(range(n), repeat=T.n_edges)
           if all(D.adm[x[a], x[b], x[c]] for *_, a, b, c in T.triangles)]
    return out


def state_sum(T, D, table, rank=None, signed=True):
    """The cylinder operator of T x I as a matrix in basis_of(T, D).  signed=True: (E1) with v and `table`;
    signed=False: the positive D-003 formula (weights sqrt d / d)."""
    n = D.k + 1
    tets = prisms(T, rank)
    faces = [[(t[0], t[1], t[2]), (t[0], t[4], t[5]), (t[3], t[1], t[5]), (t[3], t[4], t[2])] for t in tets]
    order, seen = [], set()
    todo = list(range(len(tets)))
    while todo:  # edge order that completes tetrahedra early
        i = min(todo, key=lambda i: len(set(tets[i]) - seen))
        todo.remove(i)
        new = [e for e in dict.fromkeys(tets[i]) if e not in seen]
        order += new
        seen.update(new)
    pos = {e: i for i, e in enumerate(order)}
    f_at, t_at = {}, {}
    for fs, t in zip(faces, tets):
        for f in fs:
            f_at.setdefault(max(pos[e] for e in f), set()).add(f)
        t_at.setdefault(max(pos[e] for e in t), []).append(t)
    vert = D.v if signed else np.sqrt(D.d).astype(complex)
    N = len(basis_of(T, D))
    xk, yk = [("x", e) for e in range(T.n_edges)], [("y", e) for e in range(T.n_edges)]
    base = n ** np.arange(T.n_edges)[::-1]
    codes = np.array([int(np.dot(x, base)) for x in basis_of(T, D)])
    A = np.zeros((N, N), complex)

    def go(i, cols, w):
        if i == len(order):
            ix = np.searchsorted(codes, sum(cols[:, pos[e]].astype(np.int64) * b for e, b in zip(xk, base)))
            iy = np.searchsorted(codes, sum(cols[:, pos[e]].astype(np.int64) * b for e, b in zip(yk, base)))
            flat = ix * N + iy
            A.ravel()[:] += np.bincount(flat, w.real, N * N) + 1j * np.bincount(flat, w.imag, N * N)
            return
        e = order[i]
        m = len(w)
        cols = np.concatenate([np.repeat(cols, n, 0), np.tile(np.arange(n, dtype=np.int8), m)[:, None]], 1)
        w = np.repeat(w, n)
        for f in f_at.get(i, ()):
            ok = D.adm[tuple(cols[:, pos[g]] for g in f)]
            cols, w = cols[ok], w[ok]
        lab = cols[:, i]
        if e[0] in ("x", "y"):
            w = w * vert[lab]
        else:
            w = w * (vert[lab] ** 2)
        for t in t_at.get(i, []):
            w = w * table[tuple(cols[:, pos[g]] for g in t)]
        for s in range(0, len(w), 200_000):
            go(i + 1, cols[s:s + 200_000], w[s:s + 200_000])

    go(0, np.zeros((1, 0), np.int8), np.ones(1, complex))
    return A / D.D2 ** T.n_vertices  # 2V boundary vertices, D^-1 each


def phi_split(T, Ts, D):
    """Layer isometry of the 1-3 move on triangle 0: H(T) -> H(Ts)."""
    bx, by = basis_of(T, D), basis_of(Ts, D)
    ix = {x: i for i, x in enumerate(bx)}
    *_, a, b, c = T.triangles[0]
    Phi = np.zeros((len(by), len(bx)), complex)
    for i, y in enumerate(by):
        x = y[:T.n_edges]
        p, q, r = y[T.n_edges:]  # edges to the new vertex from corners 0, 1, 2
        # tetrahedron [0,1,2,m]: e01=a, e12=b, e02=c, e23=r, e03=p, e13=q
        if x not in ix:  # the old triangle is then inadmissible and tau = 0
            continue
        Phi[i, ix[x]] = D.v[p] * D.v[q] * D.v[r] * D.tau[x[a], x[b], x[c], r, p, q] / math.sqrt(D.D2)
    return Phi


def err(a, b=0):
    return float(np.abs(a - b).max())


def rank_of(a):
    return int((np.linalg.svd(a, compute_uv=False) > 1e-7).sum())


def projector_facts(A):
    return {"imag": err(A.imag), "asym": err(A, A.T), "idem": err(A @ A, A), "trace": float(np.trace(A).real),
            "rank": rank_of(A)}


def gauge(labels, n_edges):
    return np.array([(-1.0) ** sum(v // 2 for v in x[:n_edges]) for x in labels])


def balanced_gauge_defect(A, P):
    """min over diagonal +-1 G of max |A - G P G| (G found by search on the support)."""
    N = len(A)
    g = np.zeros(N)
    for s in range(N):
        if g[s]:
            continue
        g[s], st = 1, [s]
        while st:
            i = st.pop()
            for j in np.nonzero((np.abs(A[i]) > 1e-9) & (g == 0))[0]:
                g[j] = g[i] * np.sign((A[i, j] * P[i, j]).real or 1)
                st.append(j)
    return err(A, np.outer(g, g) * P)


def require(rec, ok, what):
    if not ok:
        raise SystemExit(f"FAILED: {what}: {rec}")


def check(T, k, repo_cylinder):
    t0 = time.time()
    D = Data(k)
    basis = basis_of(T, D)
    A = state_sum(T, D, D.tau)
    want = (k + 1) ** 2
    rec = {"torus": T.name, "k": k, "N": len(basis), "expected": want,
           "degrees": [sum((t == u) + (h == u) for _, t, h in T.edges) for u in range(T.n_vertices)],
           "A_E1": projector_facts(A)}
    f = rec["A_E1"]
    require(rec, max(f["imag"], f["asym"], f["idem"]) < TOL and abs(f["trace"] - want) < TOL and f["rank"] == want, "A")
    A = A.real
    order = list(range(T.n_vertices))
    stack = state_sum(T, D, D.tau, rank={u: -i for i, u in enumerate(order)})
    rec["vertex_ordered_cylinder_minus_A"] = err(stack, A)
    Ps = vertex_projectors(T, k, basis=basis)
    Pi = np.eye(len(basis))
    for P in Ps:
        Pi = np.asarray(P @ Pi)
    E = gauge(basis, T.n_edges)
    rec["tent_product_minus_EAE"] = err(Pi, np.outer(E, E) * A)
    H = sum(np.eye(len(basis)) - P.toarray() for P in Ps)
    ev = np.linalg.eigvalsh(H)
    rec["Hloc"] = {"kernel": int((np.abs(ev) < 1e-7).sum()), "non_integrality": err(ev, np.round(ev)),
                   "max_level": int(round(ev.max())), "commutator": max(err((P @ Q - Q @ P).toarray()) for P in Ps for Q in Ps)}
    require(rec, rec["vertex_ordered_cylinder_minus_A"] < TOL and rec["tent_product_minus_EAE"] < TOL
            and rec["Hloc"]["kernel"] == want and rec["Hloc"]["non_integrality"] < 1e-7, "tents")
    positive = state_sum(T, D, D.plain, signed=False).real
    rec["P_T_formula"] = projector_facts(positive)
    rec["gauge_defect_A_vs_P_T"] = balanced_gauge_defect(A, positive)
    if repo_cylinder:
        rec["repo_cylinder_minus_own_P_T"] = err(cylinder_projector(T, k, basis=basis, assume_symmetric=False), positive)
        require(rec, rec["repo_cylinder_minus_own_P_T"] < TOL, "repository P_T")
    bad = vertex_projectors(T, k, basis=basis, tv_normalisation=False)
    prod = np.eye(len(basis))
    for P in bad:
        prod = np.asarray(P @ prod)
    rec["control_plain_6j_tents"] = {"product_idem_error": err(prod @ prod, prod),
                                     "moduli_minus_A": err(np.abs(prod), np.abs(A))}
    rec["seconds"] = round(time.time() - t0, 1)
    return rec, A


def main():
    T = twisted_torus()
    Ts = split_triangle0(T)
    records = []
    for k in (1, 2, 3):
        rec, A = check(T, k, repo_cylinder=(k == 1))
        require(rec, rec["gauge_defect_A_vs_P_T"] < TOL and rec["P_T_formula"]["idem"] < TOL, "Theorem I on N3")
        records.append(rec)
        print(rec, flush=True)
    for k in (1, 2):
        rec, As = check(Ts, k, repo_cylinder=False)
        _, A = check(T, k, repo_cylinder=False)
        Phi = phi_split(T, Ts, Data(k))
        rec["layer"] = {"Phi_imag": err(Phi.imag), "isometry": err(Phi.T @ Phi, np.eye(len(A))),
                        "A_split_minus_Phi_A_PhiT": err(Phi @ A @ Phi.T, As)}
        require(rec, max(rec["layer"].values()) < TOL, "layer")
        require(rec, rec["P_T_formula"]["idem"] > 1e-3, "control: D-003 formula on the split torus")
        require(rec, rec["control_plain_6j_tents"]["product_idem_error"] > 1e-3, "control: plain 6j tents")
        records.append(rec)
        print(rec, flush=True)
    write_result(sys.argv[1], {"records": records}, params={"task": "torus_rank_all", "tol": TOL, "rank_threshold": 1e-7})


if __name__ == "__main__":
    main()
