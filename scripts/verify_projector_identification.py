"""Issue #37: identification of the repository's projectors with the Turaev-Viro cylinder operator Z(T x I).

Every identity of Math/Proofs/projector-identification.md is checked here, with the independent evaluator
``tvtorus.tv_state_sum`` (Dittrich-Geiller (E1) / Balsam-Kirillov Definition 4.2 normalisation, DG branch
v_j = i^(2j) sqrt(d_j)).  Sections of the output JSON:

  algebra       : G^{ijm}_{kln} = F/(v_m v_n) (DG (A8), DG branch)  ==  i^{-sum 2j} {6j}  for all labels, all k <= KALG;
                  tetrahedral symmetry of G (24 permutations); the same with the principal branch (fails);  DG (3.9b), (3.9e).
  staircase     : A_DG[x,y] = Z_TV(T x I; staircase)[x,y]  versus the repository's D-003 matrix P_T: moduli, signs, the signed
                  graph Phi = A_DG / P_T is balanced (Phi(x,y) = g(x) g(y), g = +-1), idempotence of A_DG, trace.
  tents         : D-004 P_v versus the ball amplitude Z_TV(B_v) with the DG factor D^n / prod_l v_l, up to eps_v(x) eps_v(y);
                  the product of the DG-branch tents versus A_DG (exact equality, no gauge).
  combinatorics : face-parity lemma data (c_e, phi_e, psi_e, role consistency, relative cocycles) for T_min, T_{LxxLy}.
  residues_Tmin : exhaustive mod-4 check on T_min that the interior sign depends only on boundary residues.
  s3            : closed-manifold value on S^3 for six conventions (only the plain 6j is rejected).
  gauge_proof   : the steps of the proof of h = g (Theorem I; review PROJID r2, G2) on T_min, T_{LxxLy} and on every connected
                  orientable gluing of 2, 4 and 6 ordered triangles satisfying (b), up to relabelling of the triangles.
  other_genus   : A_DG = G P_T G on such surfaces of genus 0 and 2.
  rp2           : the non-orientable counterexample to Theorem I (review PROJID r2, E1).

Usage: python scripts/verify_projector_identification.py CONFIG.json OUT.json
"""
from __future__ import annotations

import itertools
import json
import math
import sys
import time

import numpy as np
import scipy.sparse as sps

from tvtorus import tv_state_sum as ts
from tvtorus.lattice import Triangulation, admissible_basis, minimal_torus, torus_lattice
from tvtorus.projectors import _vertex_star, cylinder_projector, vertex_projectors
from tvtorus.provenance import write_result
from tvtorus.qgroup import SU2k
from tvtorus.staircase_fast import staircase_projector_fast

TOL = 1e-12


# ---------------------------------------------------------------------------------------------
def algebra(kmax: int) -> dict:
    out = []
    perms = list(itertools.permutations(range(4)))
    pairs = {"j1": (0, 1), "j2": (1, 2), "j3": (0, 2), "j4": (2, 3), "j5": (0, 3), "j6": (1, 3)}
    order = ["j1", "j2", "j3", "j4", "j5", "j6"]
    inv = {frozenset(v): kk for kk, v in pairs.items()}

    def act(a, p):
        new = {}
        for idx, name in enumerate(order):
            u, v = pairs[name]
            new[inv[frozenset((p[u], p[v]))]] = a[idx]
        return tuple(new[nm] for nm in order)

    for k in range(1, kmax + 1):
        G = SU2k(k)
        n = k + 1
        v_dg = [ts.dg_v(G, m) for m in range(n)]
        v_pr = [G.edge_weight(m) for m in range(n)]
        rec = dict(k=k, n_nonzero=0, max_G_minus_tau=0.0, max_sym_dg=0.0, max_sym_principal=0.0, n_sym_fail_principal=0,
                   max_39b_dg=0.0, n_39b_fail_principal=0, max_39e_dg=0.0, n_39e_sign_fail_principal=0, v_sq_ok=True)
        for m in range(n):
            if abs(v_dg[m] ** 2 - ((-1) ** m) * float(G.dim(m))) > TOL or abs(v_pr[m] ** 2 - ((-1) ** m) * float(G.dim(m))) > TOL:
                rec["v_sq_ok"] = False
        Gdg = {}
        Gpr = {}
        for a in itertools.product(range(n), repeat=6):
            s = G.sixj(*a)
            if s == 0:
                continue
            rec["n_nonzero"] += 1
            tau = G.tet_phase(*a) * s
            F = ts.dg_F(G, *a)
            gdg = F / (v_dg[a[2]] * v_dg[a[5]])
            gpr = F / (v_pr[a[2]] * v_pr[a[5]])
            Gdg[a], Gpr[a] = gdg, gpr
            rec["max_G_minus_tau"] = max(rec["max_G_minus_tau"], abs(gdg - tau))
        for a in Gdg:
            for p in perms:
                b = act(a, p)
                rec["max_sym_dg"] = max(rec["max_sym_dg"], abs(Gdg[b] - Gdg[a]))
                d = abs(Gpr[b] - Gpr[a])
                rec["max_sym_principal"] = max(rec["max_sym_principal"], d)
                if d > 1e-9:
                    rec["n_sym_fail_principal"] += 1
        # DG (3.9b), third relation: F^{ijm}_{kln} = F^{imj}_{knl} v_m v_n / (v_j v_l); first two are 6j symmetries
        for (i, j, m, kk, l, nn) in Gdg:
            F1 = ts.dg_F(G, i, j, m, kk, l, nn)
            F3 = ts.dg_F(G, i, m, j, kk, nn, l)
            lhs_dg = F1
            rhs_dg = F3 * v_dg[m] * v_dg[nn] / (v_dg[j] * v_dg[l])
            rhs_pr = F3 * v_pr[m] * v_pr[nn] / (v_pr[j] * v_pr[l])
            rec["max_39b_dg"] = max(rec["max_39b_dg"], abs(lhs_dg - rhs_dg))
            if abs(lhs_dg - rhs_pr) > 1e-9:
                rec["n_39b_fail_principal"] += 1
        # DG (3.9e): F^{ii0}_{jjk} = v_k / (v_i v_j) for admissible (i,j,k)
        n39e = 0
        for i in range(n):
            for j in range(n):
                for kk in range(n):
                    if not G.admissible(i, j, kk):
                        continue
                    n39e += 1
                    F = ts.dg_F(G, i, i, 0, j, j, kk)
                    rec["max_39e_dg"] = max(rec["max_39e_dg"], abs(F - v_dg[kk] / (v_dg[i] * v_dg[j])))
                    if abs(F - v_pr[kk] / (v_pr[i] * v_pr[j])) > 1e-9:
                        rec["n_39e_sign_fail_principal"] += 1
        rec["n_39e_cases"] = n39e
        out.append(rec)
        print("algebra", k, rec, flush=True)
    return dict(records=out)


# ---------------------------------------------------------------------------------------------
def balanced_gauge(Phi: np.ndarray, support: np.ndarray):
    """Phi: matrix of +-1 on the boolean support (symmetric).  Returns (balanced, g, n_components, n_edges_checked) with
    Phi[x,y] = g[x] g[y] on the support, g = +-1, found by BFS on the graph whose edges are the off-diagonal support pairs."""
    N = Phi.shape[0]
    g = np.zeros(N, dtype=int)
    comps = 0
    ok = True
    for s in range(N):
        if g[s]:
            continue
        comps += 1
        g[s] = 1
        stack = [s]
        while stack:
            a = stack.pop()
            for b in np.nonzero(support[a])[0]:
                if b == a:
                    continue
                want = int(Phi[a, b]) * g[a]
                if g[b] == 0:
                    g[b] = want
                    stack.append(b)
    checked = 0
    for a, b in zip(*np.nonzero(support)):
        checked += 1
        if int(Phi[a, b]) != g[a] * g[b]:
            ok = False
    return ok, g, comps, checked


def staircase_case(T, k: int, ref: str = "fast") -> dict:
    G = SU2k(k)
    TAU = ts.tau_table(G)
    cx = ts.staircase_complex(T)
    basis = admissible_basis(T, k)
    Y = np.array(basis)
    N = len(basis)
    D2 = float(G.total_dim_sq())
    V = T.n_vertices
    ykeys = [("y", e) for e in range(T.n_edges)]
    wb = np.array([ts.boundary_weight(G, b) for b in basis])
    t0 = time.time()
    A = np.zeros((N, N), dtype=complex)
    leaves = 0
    for i, x in enumerate(basis):
        fixed = {("x", e): x[e] for e in range(T.n_edges)}
        vec, l = ts.row_amplitude(cx, G, TAU, fixed, ykeys, Y)
        leaves += l
        A[i] = vec * wb[i] * wb / D2**V
    t_eval = time.time() - t0
    P = np.asarray(cylinder_projector(T, k)) if T.n_vertices == 1 else staircase_projector_fast(T, k, basis=basis)[0]
    P = np.asarray(P)
    rec = dict(case=T.name, k=k, N=N, leaves=leaves, t_eval_s=round(t_eval, 2))
    rec["max_imag_A_DG"] = float(np.abs(A.imag).max())
    R = A.real
    rec["max_modulus_diff"] = float(np.abs(np.abs(R) - np.abs(P)).max())
    sup_A, sup_P = np.abs(R) > 1e-9, np.abs(P) > 1e-9
    rec["support_mismatch"] = int((sup_A != sup_P).sum())
    both = sup_A & sup_P
    Phi = np.where(both, np.sign(R * P), 0.0)
    ok, g, comps, checked = balanced_gauge(Phi, both)
    rec.update(n_support=int(both.sum()), phi_values=sorted({int(v) for v in Phi[both]}), phi_symmetric=bool(np.array_equal(Phi, Phi.T)),
               phi_diag_all_plus=bool(all(Phi[i, i] == 1 for i in range(N) if both[i, i])), gauge_balanced=ok,
               gauge_components=comps, gauge_edges_checked=checked)
    # A_DG = G P G
    Gd = np.diag(g.astype(float))
    rec["max_A_minus_GPG"] = float(np.abs(R - Gd @ P @ Gd).max())
    # control isolating the sign (-1)^n of the interior weights v_n^2 = (-1)^n d_n: replace by d_n and compare moduli with P_T
    Apos = np.zeros((N, N), dtype=complex)
    for i, x in enumerate(basis):
        fixed = {("x", e): x[e] for e in range(T.n_edges)}
        vec, _ = ts.row_amplitude(cx, G, TAU, fixed, ykeys, Y, signed_interior=False)
        Apos[i] = vec * wb[i] * wb / D2**V
    rec["max_modulus_diff_unsigned_interior_weights"] = float(np.abs(np.abs(Apos.real) - np.abs(P)).max())
    rec["max_A_unsigned_minus_A_DG"] = float(np.abs(Apos - A).max())
    rec["idem_A_DG"] = float(np.abs(A @ A - A).max())
    rec["idem_P_T"] = float(np.abs(P @ P - P).max())
    rec["trace_A_DG"] = float(np.trace(R))
    rec["trace_P_T"] = float(np.trace(P))
    rec["expected_rank"] = (k + 1) ** 2
    print("staircase", rec, flush=True)
    return rec, A


def staircase_rows_case(T, k: int, rows: list[int]) -> dict:
    """Rows of A_DG for a case where the full matrix is not needed, against the repository's staircase_rows."""
    from tvtorus.staircase_fast import staircase_rows

    G = SU2k(k)
    TAU = ts.tau_table(G)
    cx = ts.staircase_complex(T)
    basis = admissible_basis(T, k)
    Y = np.array(basis)
    D2 = float(G.total_dim_sq())
    ykeys = [("y", e) for e in range(T.n_edges)]
    wb = np.array([ts.boundary_weight(G, b) for b in basis])
    Rref, its, contrib = staircase_rows(T, k, rows, basis=basis, max_iterations=50_000_000)
    rec = dict(case=T.name, k=k, N=len(basis), rows=rows, td_assignments=its)
    mod, nent, bad_sign = 0.0, 0, False
    S = []
    for r, i in enumerate(rows):
        x = basis[i]
        fixed = {("x", e): x[e] for e in range(T.n_edges)}
        vec, _ = ts.row_amplitude(cx, G, TAU, fixed, ykeys, Y, max_leaves=50_000_000)
        a = vec * wb[i] * wb / D2**T.n_vertices
        assert np.abs(a.imag).max() < 1e-12
        a = a.real
        mod = max(mod, float(np.abs(np.abs(a) - np.abs(Rref[r])).max()))
        m = (np.abs(a) > 1e-9) & (np.abs(Rref[r]) > 1e-9)
        nent += int(m.sum())
        if ((np.abs(a) > 1e-9) != (np.abs(Rref[r]) > 1e-9)).any():
            bad_sign = True
        S.append(np.where(m, np.sign(a * Rref[r]), 0.0))
    ok = True
    for a_ in range(len(rows)):
        for b_ in range(a_ + 1, len(rows)):
            m = (S[a_] != 0) & (S[b_] != 0)
            if m.any() and len({float(v) for v in (S[a_][m] * S[b_][m])}) > 1:
                ok = False
    rec.update(max_modulus_diff=mod, n_entries_compared=nent, support_mismatch=bad_sign, sign_ratios_rank_one_on_rows=ok)
    print("staircase_rows", rec, flush=True)
    return rec


# ---------------------------------------------------------------------------------------------
def tent_case(T, k: int, A_stair: np.ndarray | None) -> dict:
    G = SU2k(k)
    TAU = ts.tau_table(G)
    basis = admissible_basis(T, k)
    N = len(basis)
    idx = {b: i for i, b in enumerate(basis)}
    D = math.sqrt(float(G.total_dim_sq()))
    Ps = vertex_projectors(T, k, basis=basis)
    rec = dict(case=T.name, k=k, N=N, vertices=[])
    Zs = []
    for v in range(T.n_vertices):
        loc, inc = _vertex_star(T, v)
        link = sorted({el for (_, _, el) in loc})
        n = len(loc)
        orders = ["reverse", "forward"]
        cxs = [ts.tent_complex(T, v, o) for o in orders]
        Pv = Ps[v].tocoo()
        # tabulate P_v sparse entries
        Pd = {(r, c): val for r, c, val in zip(Pv.row, Pv.col, Pv.data)}
        free = [("y", e) for e in inc]
        Yfull = np.array(list(itertools.product(range(k + 1), repeat=len(inc))), dtype=int)
        maxdiff = {o: 0.0 for o in orders}
        maxdiff_Z = 0.0
        max_order_diff = 0.0
        nz = 0
        zrows, zcols, zvals = [], [], []
        for i, x in enumerate(basis):
            fixed = {("x", e): x[e] for e in inc}
            fixed.update({("l", el): x[el] for el in link})
            vecs = {}
            for o, cx in zip(orders, cxs):
                vec, _ = ts.row_amplitude(cx, G, TAU, fixed, free, Yfull)
                vecs[o] = vec
            max_order_diff = max(max_order_diff, float(np.abs(vecs["reverse"] - vecs["forward"]).max()))
            vec = vecs["reverse"]
            # standalone ball in (E1) normalisation: D^-(n+2) prod_inc v_x v_y prod_link v_l * vec
            vx = ts.boundary_weight(G, [x[e] for e in inc])
            vl = ts.boundary_weight(G, [x[el] for (_, _, el) in loc])
            for j_, ylab in enumerate(Yfull):
                y = list(x)
                for e, s in zip(inc, ylab):
                    y[e] = int(s)
                y = tuple(y)
                jj = idx.get(y)
                vy = ts.boundary_weight(G, [int(s) for s in ylab])
                Zball = D ** (-(n + 2)) * vx * vy * vl * vec[j_]
                mapped = D**n / vl * Zball  # DG (4.25) factor D^s / prod_l v_l
                eps_x = (-1) ** sum(x[e] // 2 for e in inc)
                eps_y = (-1) ** sum(int(s) // 2 for s in ylab)
                if jj is None:
                    # y not admissible: amplitude must vanish
                    maxdiff["reverse"] = max(maxdiff["reverse"], abs(mapped))
                    continue
                ref = Pd.get((i, jj), 0.0)
                d = abs(eps_x * eps_y * mapped - ref)
                maxdiff["reverse"] = max(maxdiff["reverse"], d)
                nz += int(abs(ref) > 1e-12)
                zr = mapped
                zrows.append(i); zcols.append(jj); zvals.append(zr)
        Z = sps.csr_matrix((zvals, (zrows, zcols)), shape=(N, N), dtype=complex)
        Zs.append(Z)
        rec["vertices"].append(dict(v=v, degree=n, max_abs_diff_Pv_vs_eps_DG_ball=maxdiff["reverse"], max_order_dependence=max_order_diff,
                                    n_nonzero_entries=nz))
        print("tent", T.name, k, rec["vertices"][-1], flush=True)
    prod = Zs[0]
    for Z in Zs[1:]:
        prod = prod @ Z
    rec["trace_Z_product"] = float(np.real(prod.diagonal().sum()))
    rec["expected_rank"] = (k + 1) ** 2
    # the DG-branch tents Z_v = E_v P_v E_v: idempotent and pairwise commuting (so their product is a projector of rank = trace)
    Zd = [Z.toarray() for Z in Zs]
    rec["max_idem_Z_v"] = max(float(np.abs(Z @ Z - Z).max()) for Z in Zd)
    rec["max_commutator_Z_v"] = max(float(np.abs(Zd[a] @ Zd[b] - Zd[b] @ Zd[a]).max()) for a in range(len(Zd)) for b in range(a))
    Pi = Ps[0]
    for P in Ps[1:]:
        Pi = Pi @ P
    Pi = Pi.toarray()
    rec["trace_Pi_repository_tents"] = float(np.trace(Pi))
    # one global diagonal gauge E(x) = (-1)^{sum over ALL edges of floor(x_e/2)}: P_v = E Z_v E for every v, hence prod P_v = E (prod Z_v) E
    E = np.array([(-1) ** sum(e // 2 for e in x) for x in basis], dtype=float)
    gauge = lambda M: E[:, None] * M * E[None, :]
    rec["max_Pv_minus_E_Zv_E"] = max(float(np.abs(Ps[v].toarray() - gauge(Zd[v])).max()) for v in range(T.n_vertices))
    rec["max_Pi_minus_E_Zproduct_E"] = float(np.abs(Pi - gauge(prod.toarray())).max())
    if A_stair is not None:
        rec["max_Pi_minus_E_A_E"] = float(np.abs(Pi - gauge(A_stair)).max())
        rec["max_Zproduct_minus_A_DG_staircase"] = float(np.abs(prod.toarray() - A_stair).max())
        R = A_stair.real
        both = (np.abs(R) > 1e-9) & (np.abs(Pi) > 1e-9)
        rec["Pi_vs_A_DG_support_mismatch"] = int(((np.abs(R) > 1e-9) != (np.abs(Pi) > 1e-9)).sum())
        rec["Pi_vs_A_DG_max_modulus_diff"] = float(np.abs(np.abs(R) - np.abs(Pi)).max())
        ph = np.where(both, np.sign(R * Pi), 0.0)
        ok, g, comps, checked = balanced_gauge(ph, both)
        rec["Pi_vs_A_DG_sign_graph_balanced"] = ok
        rec["Pi_vs_A_DG_gauge_symmetric"] = bool(np.array_equal(ph, ph.T))
    print("tent product", rec["trace_Z_product"], rec.get("max_Zproduct_minus_A_DG_staircase"), flush=True)
    return rec


# ---------------------------------------------------------------------------------------------
def gf2_nullspace(M: np.ndarray) -> np.ndarray:
    """Basis (rows) of {z in GF(2)^m : M z = 0}."""
    M = (M % 2).astype(np.uint8).copy()
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        pr = None
        for i in range(r, rows):
            if M[i, c]:
                pr = i
                break
        if pr is None:
            continue
        M[[r, pr]] = M[[pr, r]]
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        piv.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        z = np.zeros(cols, dtype=np.uint8)
        z[f] = 1
        for i, c in enumerate(piv):
            if M[i, f]:
                z[c] = 1
        basis.append(z)
    return np.array(basis, dtype=np.uint8).reshape(len(basis), cols)


def face_edges_of_tet(edges):
    j1, j2, j3, j4, j5, j6 = edges
    return [(j1, j2, j3), (j1, j6, j5), (j3, j4, j5), (j2, j4, j6)]


def combinatorics(T) -> dict:
    cx = ts.staircase_complex(T)
    mult = cx.face_multiplicity()
    ok_mult = all(m in (1, 2) for m in mult.values())
    keys = sorted({e for t in cx.tets for e in t["edges"]})
    kid = {e: i for i, e in enumerate(keys)}
    # faces with their edge triples
    face_edges = {}
    for t in cx.tets:
        for fk, tri in zip(t["faces"], face_edges_of_tet(t["edges"])):
            face_edges.setdefault(fk, tri)
    c = cx.edge_tet_count()
    phi = {e: 0 for e in keys}
    for fk, tri in face_edges.items():
        if mult[fk] == 2:
            for e in tri:
                phi[e] += 1
    interior = [e for e in keys if cx.edge_kind[e] == "interior"]
    boundary = [e for e in keys if cx.edge_kind[e] == "boundary"]
    psi = {e: phi[e] + (2 if cx.edge_kind[e] == "interior" else 0) for e in keys}
    rec = dict(case=T.name, n_tets=len(cx.tets), n_faces=len(face_edges), n_interior_faces=sum(1 for m in mult.values() if m == 2),
               faces_multiplicity_ok=ok_mult, n_edges=len(keys), n_interior_edges=len(interior))
    rec["phi_equals_c_plus_0_interior_or_c_minus_1_boundary"] = all(
        phi[e] == (c[e] if cx.edge_kind[e] == "interior" else c[e] - 1) for e in keys)
    rec["psi_interior_all_even"] = all(psi[e] % 2 == 0 for e in interior)
    rec["sum_psi_vertical_and_diagonal_mod4"] = sum(psi[e] for e in interior) % 4
    # relative cocycles: face-parity matrix over GF(2), z = 0 on boundary edges
    rows = []
    for fk, tri in face_edges.items():
        r = np.zeros(len(keys), dtype=np.uint8)
        for e in tri:
            r[kid[e]] ^= 1
        rows.append(r)
    Mx = np.array(rows)
    cols_int = [kid[e] for e in interior]
    ns = gf2_nullspace(Mx[:, cols_int])  # cocycles supported on interior edges
    rec["dim_relative_cocycles_z_zero_on_boundary"] = int(ns.shape[0])
    vals = []
    for z in ns:
        vals.append(int(sum(psi[interior[j]] for j in range(len(interior)) if z[j])) % 4)
    rec["relative_cocycle_psi_sums_mod4"] = vals
    full_ns = gf2_nullspace(Mx)
    rec["dim_parity_admissible_labellings_mod2"] = int(full_ns.shape[0])
    # role consistency and degree evenness of T (conditions (a),(b) of the lemma)
    deg = {}
    for (p, q, r, *_ ) in T.triangles:
        for s in (p, q, r):
            deg[s] = deg.get(s, 0) + 1
    rec["vertex_degrees_even"] = all(d % 2 == 0 for d in deg.values())
    roles = {}
    for (p, q, r, e_pq, e_qr, e_pr) in T.triangles:
        roles.setdefault(e_pq, set()).add("short")
        roles.setdefault(e_qr, set()).add("short")
        roles.setdefault(e_pr, set()).add("long")
    rec["edge_roles_consistent"] = all(len(v) == 1 for v in roles.values())
    return rec


def residues_Tmin() -> dict:
    """T_min: all residue patterns mod 4 of the 10 edge labels (x:3, y:3, t:1, d:3) with every face sum even; the interior sign
    S0 = prod_{interior faces}(-1)^{m_f} prod_{interior edges}(-1)^{n_e} must depend only on (x,y) mod 4."""
    T = minimal_torus()
    cx = ts.staircase_complex(T)
    mult = cx.face_multiplicity()
    keys = [("x", 0), ("x", 1), ("x", 2), ("y", 0), ("y", 1), ("y", 2), ("t", 0), ("d", 0), ("d", 1), ("d", 2)]
    kid = {e: i for i, e in enumerate(keys)}
    face_edges = {}
    for t in cx.tets:
        for fk, tri in zip(t["faces"], face_edges_of_tet(t["edges"])):
            face_edges.setdefault(fk, tri)
    interior_faces = [tri for fk, tri in face_edges.items() if mult[fk] == 2]
    all_faces = list(face_edges.values())
    grid = np.array(list(itertools.product(range(4), repeat=10)), dtype=np.int8)
    ok = np.ones(len(grid), dtype=bool)
    for tri in all_faces:
        ok &= (grid[:, kid[tri[0]]] + grid[:, kid[tri[1]]] + grid[:, kid[tri[2]]]) % 2 == 0
    grid = grid[ok]
    S0 = np.ones(len(grid), dtype=int)
    for tri in interior_faces:
        m = (grid[:, kid[tri[0]]].astype(int) + grid[:, kid[tri[1]]] + grid[:, kid[tri[2]]]) // 2  # (a+b+c)/2 mod 2 depends on a+b+c mod 4 only
        # residues mod 4 suffice: a+b+c = 2 m_f, and (-1)^{m_f} = i^{a+b+c}
        S0 *= np.where((grid[:, kid[tri[0]]].astype(int) + grid[:, kid[tri[1]]] + grid[:, kid[tri[2]]]) % 4 == 0, 1, -1)
    for e in (("t", 0), ("d", 0), ("d", 1), ("d", 2)):
        S0 *= np.where(grid[:, kid[e]] % 2 == 0, 1, -1)
    bkey = grid[:, :6]
    codes = bkey[:, 0].astype(int)
    for j in range(1, 6):
        codes = codes * 4 + bkey[:, j]
    seen = {}
    bad = 0
    for c_, s in zip(codes, S0):
        if seen.setdefault(int(c_), int(s)) != int(s):
            bad += 1
    return dict(n_parity_admissible_residue_patterns=int(len(grid)), n_boundary_residue_classes=len(seen), n_violations=bad,
                S0_values=sorted({int(s) for s in S0}))


def s3_case(k: int) -> dict:
    """Closed-manifold check: S^3 = boundary of the 4-simplex (5 interior vertices, 10 interior edges, 5 tetrahedra).  (E1) must give
    D^-2.  The plain Racah-Wigner symbol (no tetrahedron phase) is rejected.  The check does NOT test the sign of the interior
    weights or the branch of v_j: positive weights and the principal-branch G also give D^-2 (recorded here)."""
    G = SU2k(k)
    n = k + 1
    edge_key = lambda a, b: ("e", min(a, b), max(a, b))
    face_key = lambda tri: tuple(sorted(tri))
    tets = [ts._tet_from_vertices(vs, edge_key, face_key) for vs in itertools.combinations(range(5), 4)]
    cx = ts.Complex3(tets, {e: "interior" for t in tets for e in t["edges"]}, 0, 5)
    D2 = float(G.total_dim_sq())
    plain = np.zeros((n,) * 6, dtype=complex)
    principal = np.zeros((n,) * 6, dtype=complex)
    for a in np.ndindex(*(n,) * 6):
        plain[a] = G.sixj(*a)
        if G.sixj(*a) != 0:
            principal[a] = ts.dg_F(G, *a) / (G.edge_weight(a[2]) * G.edge_weight(a[5]))
    empty = np.zeros((1, 0), dtype=int)
    value = lambda TAU, signed: complex(ts.row_amplitude(cx, G, TAU, {}, [], empty, signed_interior=signed)[0][0]) / D2**5  # D^-2 per vertex
    variants = {f"{nm}/{'signed' if sg else 'positive'}": value(TAU, sg)
                for nm, TAU in (("tau", ts.tau_table(G)), ("principal_G", principal), ("plain_6j", plain)) for sg in (True, False)}
    dg, ctrl = variants["tau/signed"], variants["plain_6j/signed"]
    rec = dict(k=k, target=1.0 / D2, value_DG=dg.real, imag_DG=dg.imag, value_plain_6j=ctrl.real, imag_plain_6j=ctrl.imag,
               variants={nm: [v.real, v.imag] for nm, v in variants.items()})
    print("s3", rec, flush=True)
    return rec


def simplicial_case(Lx: int, Ly: int) -> dict:
    """Are the staircase and the tent stack (vertices moved in the order 0..V-1) on torus_lattice(Lx, Ly) simplicial complexes: every
    tetrahedron on four distinct vertices, no two on the same set, and as many vertex pairs as edges of the glued complex (3E + V)?"""
    T = torus_lattice(Lx, Ly)
    stair, stack = [], []
    level = [0] * T.n_vertices
    for p, q, r, *_ in T.triangles:
        stair += [((p, 0), (q, 0), (r, 0), (r, 1)), ((p, 0), (q, 0), (q, 1), (r, 1)), ((p, 0), (p, 1), (q, 1), (r, 1))]
    for v in range(T.n_vertices):
        for p, q, r, *_ in T.triangles:
            if v in (p, q, r):
                stack.append(((v, 0), (v, 1)) + tuple((u, level[u]) for u in (p, q, r) if u != v))
        level[v] = 1

    def simplicial(tets):
        sets = [frozenset(t) for t in tets]
        pairs = {frozenset(c) for t in sets for c in itertools.combinations(t, 2)}
        return bool(all(len(t) == 4 for t in sets) and len(set(sets)) == len(sets) and len(pairs) == 3 * T.n_edges + T.n_vertices)

    rec = dict(Lx=Lx, Ly=Ly, staircase_simplicial=simplicial(stair), tent_stack_simplicial=simplicial(stack))
    print("simplicial", rec, flush=True)
    return rec


# ---------------------------------------------------------------------------------------------
# h = g (Theorem I): review PROJID r2, G2
SLOTS = ((0, 1), (1, 2), (0, 2))


def orientation_signs(tris):
    """Triangle signs e_f = +-1 (vertex order versus surface orientation) with opposite induced directions on every edge.  The induced
    direction of a side, relative to the edge direction, is e_f * s with s = +1 (slots 0-1, 1-2) or -1 (slots 0-2).  Returns
    (orientable, connected, signs of the component of triangle 0)."""
    sides = {}
    for f, t in enumerate(tris):
        for slot, e in enumerate(t[3:]):
            sides.setdefault(e, []).append((f, -1 if slot == 2 else 1))
    sign, stack, ok = {0: 1}, [0], True
    while stack:
        a = stack.pop()
        for pair in sides.values():
            for (f, sf), (g, sg) in (pair, pair[::-1]):
                if f != a:
                    continue
                want = -sign[f] * sf * sg
                if g not in sign:
                    sign[g] = want
                    stack.append(g)
                elif sign[g] != want:
                    ok = False
    return ok, len(sign) == len(tris), sign


def interior_sign_data(T):
    """(S0, psi): S0(n) evaluated directly from the faces and interior edges of the staircase, and the exponents psi_e of Lemma 2."""
    cx = ts.staircase_complex(T)
    mult = cx.face_multiplicity()
    face_edges = {}
    for t in cx.tets:
        for fk, tri in zip(t["faces"], face_edges_of_tet(t["edges"])):
            face_edges.setdefault(fk, tri)
    interior_faces = [tri for fk, tri in face_edges.items() if mult[fk] == 2]
    interior = [e for e, kind in cx.edge_kind.items() if kind == "interior"]
    psi = {e: (2 if kind == "interior" else 0) for e, kind in cx.edge_kind.items()}
    for tri in interior_faces:
        for e in tri:
            psi[e] += 1

    def S0(n):
        sign = 1
        for tri in interior_faces:
            total = sum(n[e] for e in tri)
            assert total % 2 == 0
            sign *= (-1) ** (total // 2)
        for e in interior:
            sign *= (-1) ** n[e]
        return sign

    return S0, psi


def gauge_proof_case(T) -> dict:
    E, F = T.n_edges, len(T.triangles)
    orientable, connected, sign = orientation_signs(T.triangles)
    roles = {}
    degree = [0] * T.n_vertices
    for t in T.triangles:
        for slot, e in enumerate(t[3:]):
            roles.setdefault(e, set()).add(slot == 2)
        for v in t[:3]:
            degree[v] += 1
    S0, psi = interior_sign_data(T)

    def diagonal(x):
        n = {("x", e): x[e] for e in range(E)}
        n.update({("y", e): x[e] for e in range(E)})
        n.update({("d", e): x[e] for e in range(E)})
        n.update({("t", v): 0 for v in range(T.n_vertices)})
        return n

    M = np.zeros((F, E), dtype=np.uint8)
    for f, t in enumerate(T.triangles):
        for e in t[3:]:
            M[f, e] ^= 1
    # generators of L_x = {x mod 4 : all face sums even}: 2 e_j and integer lifts of a GF(2) basis of the cocycles; x -> S0(x,x) is a
    # character of L_x, so its values on generators determine it.
    gens = [[2 * (j == i) for j in range(E)] for i in range(E)] + [[int(z) for z in row] for row in gf2_nullspace(M)]
    rec = dict(case=T.name, F=F, E=E, V=T.n_vertices, chi=T.n_vertices - E + F, orientable=orientable, connected=connected,
               condition_b=all(len(r) == 1 for r in roles.values()), degrees_even=all(d % 2 == 0 for d in degree),
               psi_per_edge=sorted({psi[("x", e)] + psi[("y", e)] + psi[("d", e)] for e in range(E)}),
               S0_xx_on_generators=sorted({S0(diagonal(x)) for x in gens}),
               sum_interior_psi=sum(v for e, v in psi.items() if e[0] in "td"))
    if orientable:
        rec["positive_triangles_meet_every_edge_once"] = sorted(
            e for f, t in enumerate(T.triangles) if sign[f] == 1 for e in t[3:]) == list(range(E))
    if E <= 9:  # exhaustive, independent of the character argument
        vals, count = set(), 0
        for x in itertools.product(range(4), repeat=E):
            if all((x[a] + x[b] + x[c]) % 2 == 0 for *_, a, b, c in T.triangles):
                count += 1
                vals.add(S0(diagonal(x)))
        rec.update(S0_xx_exhaustive=sorted(vals), n_exhaustive=count)
    return rec


def _matchings(items):
    if not items:
        yield []
        return
    for i in range(1, len(items)):
        for rest in _matchings(items[1:i] + items[i + 1:]):
            yield [(items[0], items[i])] + rest


def surfaces_b(F: int):
    """Connected orientable closed surfaces made of F ordered triangles satisfying (b), one per relabelling class of the triangles."""
    long_sides = [(f, 2) for f in range(F)]
    short_sides = [(f, s) for f in range(F) for s in (0, 1)]
    seen, out = set(), []
    for ml in _matchings(long_sides):
        for ms in _matchings(short_sides):
            pairs = ml + ms
            nb = {}
            for a, b in pairs:
                nb[a], nb[b] = b, a

            def relabel(start):
                order = [start]
                for f in order:
                    for s in range(3):
                        g = nb[(f, s)][0]
                        if g not in order:
                            order.append(g)
                if len(order) != F:
                    return None
                new = {f: i for i, f in enumerate(order)}
                return tuple((new[f], s) + (new[nb[(f, s)][0]], nb[(f, s)][1]) for f in order for s in range(3))

            key0 = relabel(0)
            if key0 is None:
                continue
            key = min([key0] + [relabel(f) for f in range(1, F)])
            if key in seen:
                continue
            seen.add(key)
            eid = {side: i for i, pair in enumerate(pairs) for side in pair}
            par = {(f, i): (f, i) for f in range(F) for i in range(3)}

            def find(u):
                while par[u] != u:
                    u = par[u]
                return u

            for (f, s), (g, t) in pairs:
                for i, j in zip(SLOTS[s], SLOTS[t]):
                    par[find((f, i))] = find((g, j))
            vid = {}
            for f in range(F):
                for i in range(3):
                    vid.setdefault(find((f, i)), len(vid))
            tris = tuple(tuple(vid[find((f, i))] for i in range(3)) + tuple(eid[(f, s)] for s in range(3)) for f in range(F))
            if not orientation_signs(tris)[0]:
                continue
            edges = {}
            for t in tris:
                for s, (i, j) in enumerate(SLOTS):
                    edges[t[3 + s]] = (t[3 + s], t[i], t[j])
            chi = len(vid) - len(pairs) + F
            out.append(Triangulation(name=f"F{F}_chi{chi}_{len(out)}", n_vertices=len(vid),
                                     edges=tuple(edges[e] for e in range(len(pairs))), triangles=tris))
    return out


def gauge_proof(cfg) -> dict:
    named = [minimal_torus()] + [torus_lattice(a, b) for a in range(1, cfg["lattice_max"] + 1) for b in range(1, cfg["lattice_max"] + 1)]
    glued = [T for F in cfg["gluings_F"] for T in surfaces_b(F)]
    recs = [gauge_proof_case(T) for T in named + glued]
    ok = [r["orientable"] and r["connected"] and r["condition_b"] and r["degrees_even"] and r["positive_triangles_meet_every_edge_once"]
          and r["psi_per_edge"] == [10] and r["S0_xx_on_generators"] == [1] and r.get("S0_xx_exhaustive", [1]) == [1]
          and r["sum_interior_psi"] == 14 * r["F"] + 2 * r["chi"] and r["sum_interior_psi"] % 4 == 0 for r in recs]
    counts = {}
    for r in recs[len(named):]:
        key = f"F={r['F']},chi={r['chi']}"
        counts[key] = counts.get(key, 0) + 1
    out = dict(n_named=len(named), n_glued=len(glued), glued_counts=counts, n_failures=len(ok) - sum(ok),
               n_exhaustive_cases=sum(1 for r in recs if "n_exhaustive" in r),
               named=recs[: len(named)])
    print("gauge_proof", {k: v for k, v in out.items() if k != "named"}, flush=True)
    return out


def surface_case(T, k: int) -> dict:
    """A_DG against the positive D-003 amplitude P_T for an arbitrary closed surface."""
    G = SU2k(k)
    TAU = ts.tau_table(G)
    cx = ts.staircase_complex(T)
    basis = admissible_basis(T, k)
    Y = np.array(basis)
    ykeys = [("y", e) for e in range(T.n_edges)]
    wb = np.array([ts.boundary_weight(G, b) for b in basis])
    D2 = float(G.total_dim_sq())
    A = np.zeros((len(basis),) * 2, dtype=complex)
    for i, x in enumerate(basis):
        vec, _ = ts.row_amplitude(cx, G, TAU, {("x", e): x[e] for e in range(T.n_edges)}, ykeys, Y)
        A[i] = vec * wb[i] * wb / D2**T.n_vertices
    P = np.asarray(cylinder_projector(T, k, basis=basis, assume_symmetric=False))
    R = A.real
    both = (np.abs(R) > 1e-9) & (np.abs(P) > 1e-9)
    ph = np.where(both, np.sign(R * P), 0.0)
    ok, g, _, _ = balanced_gauge(ph, both)
    rec = dict(case=T.name, k=k, N=len(basis), max_imag_A_DG=float(np.abs(A.imag).max()),
               max_modulus_diff=float(np.abs(np.abs(R) - np.abs(P)).max()),
               support_mismatch=int(((np.abs(R) > 1e-9) != (np.abs(P) > 1e-9)).sum()), gauge_balanced=bool(ok),
               max_A_minus_GPG=float(np.abs(R - g[:, None] * P * g[None, :]).max()), idem_A_DG=float(np.abs(A @ A - A).max()),
               idem_P_T=float(np.abs(P @ P - P).max()), trace_A_DG=float(np.trace(R)), trace_P_T=float(np.trace(P)))
    print("surface", rec, flush=True)
    return rec


def other_genus(cases) -> list:
    out = []
    for F, chi, k in cases:
        T = next(T for T in surfaces_b(F) if T.n_vertices - T.n_edges + F == chi)
        out.append(surface_case(T, k))
    return out


def rp2() -> dict:
    """Projective plane = octahedron modulo the antipodal map (review PROJID r2, E1): satisfies (a) and (b), is not orientable."""
    ab, bc, ac = {1: 0, -1: 1}, {1: 2, -1: 3}, {1: 4, -1: 5}
    tris = tuple((0, 1, 2, ab[a * b], bc[b * c], ac[a * c]) for a, b, c in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)))
    edges = tuple((e, *v) for e, v in enumerate(((0, 1), (0, 1), (1, 2), (1, 2), (0, 2), (0, 2))))
    T = Triangulation("RP2", 3, edges, tris)
    proof = gauge_proof_case(T)
    out = dict(steps=proof, cases=[surface_case(T, k) for k in (1, 2)])
    print("rp2", proof, flush=True)
    return out


# ---------------------------------------------------------------------------------------------
def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    payload = {}
    payload["algebra"] = algebra(cfg["kalg"])
    stair = []
    Astore = {}
    for name, k in cfg["staircase_full"]:
        T = minimal_torus() if name == "T_min" else torus_lattice(*[int(s) for s in name[2:].split("x")])
        rec, A = staircase_case(T, k)
        stair.append(rec)
        Astore[(name, k)] = A
    payload["staircase"] = stair
    rows = []
    for name, k, rr in cfg["staircase_rows"]:
        T = torus_lattice(*[int(s) for s in name[2:].split("x")])
        rows.append(staircase_rows_case(T, k, rr))
    payload["staircase_rows"] = rows
    tents = []
    for name, k in cfg["tents"]:
        T = torus_lattice(*[int(s) for s in name[2:].split("x")])
        tents.append(tent_case(T, k, Astore.get((name, k))))
    payload["tents"] = tents
    payload["combinatorics"] = [
        combinatorics(minimal_torus() if nm == "T_min" else torus_lattice(*[int(s) for s in nm[2:].split("x")])) for nm in cfg["combinatorics"]
    ]
    for r in payload["combinatorics"]:
        print("combinatorics", r, flush=True)
    payload["residues_Tmin"] = residues_Tmin()
    print("residues_Tmin", payload["residues_Tmin"], flush=True)
    payload["s3"] = [s3_case(k) for k in cfg["s3_k"]]
    payload["simplicial"] = [simplicial_case(*L) for L in cfg["simplicial"]]
    payload["gauge_proof"] = gauge_proof(cfg["gauge_proof"])
    payload["other_genus"] = other_genus(cfg["other_genus"])
    payload["rp2"] = rp2()
    write_result(out, payload, cfg)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
