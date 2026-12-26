#!/usr/bin/env python
"""Checks for Math/Proofs/singular-complexes.md (open point (C2)).

usage: PYTHONPATH=src python scripts/verify_singular_complexes.py configs/singular_complexes.json results/singular_complexes.json
Exit status 1 if a check or a negative control does not behave as stated.
"""
from __future__ import annotations

import itertools
import json
import math
import subprocess
import sys
import time
from collections import defaultdict

import numpy as np

from tvtorus.delta_moves import (SLOTS, CellDecomposition, Complex, Surface, admissible, barycentric, phi_columns,
                                 staircase, state_sum, tau_array, tent_stack)
from tvtorus.lattice import minimal_torus, torus_lattice
from tvtorus.qgroup import SU2k

TRI = list(minimal_torus().triangles)


def require(ok, what):
    if not ok:
        raise SystemExit(f"FAILED: {what}")


def key(x):
    return tuple(sorted(x.items()))


def amplitude_min(G, TAU, cx=None):
    """A_N for N = T_min on the staircase, in the admissible basis."""
    X, b, t = cx if cx else staircase(TRI)
    S = Surface(TRI, [b, t])
    eb, et = S.edge_cells(X, 0), S.edge_cells(X, 1)
    basis = admissible(TRI, G.k)
    A = np.array([[state_sum(X, G, TAU, {**{eb[e]: x[e] for e in eb}, **{et[e]: y[e] for e in et}}) for y in basis]
                  for x in basis])
    return A, basis


def reduction_checks(cfg):
    out = {}
    X, *_ = staircase(TRI)
    Y, _ = barycentric(X)
    Y2, _ = barycentric(Y)
    require(Y2.is_simplicial() and not Y.is_simplicial(), "sd^2 of the T_min staircase is simplicial, sd is not")
    for name, D in (("sd D -> D, D = T_min staircase", X), ("sd^2 D -> sd D, D = T_min staircase", Y)):
        D.check_manifold()
        C = CellDecomposition(D)
        C.reduce()
        out[name] = C.moves
    for a, b in cfg["staircases"]:
        X, *_ = staircase(torus_lattice(a, b).triangles)
        X.check_manifold()
        require(X.triangles_have_distinct_edges(), "(S) on staircases")
        C = CellDecomposition(X)
        C.reduce()
        out[f"staircase T_{a}x{b}"] = {"moves": C.moves, "simplicial": X.is_simplicial()}
    for a, b in cfg["stacks"]:
        S = tent_stack(torus_lattice(a, b))
        S.check_manifold()
        require(S.triangles_have_distinct_edges(), "(S) on tent stacks")
        C = CellDecomposition(S)
        C.reduce()
        out[f"tent stack T_{a}x{b}"] = {"moves": C.moves, "simplicial": S.is_simplicial()}
    # negative control: a one-tetrahedron S^3 has a triangle with two sides on one edge; M1 must be refused
    S = Complex()
    n = S.add()
    S.join(n, 0, n, {0: 1, 1: 0, 2: 2, 3: 3})
    S.join(n, 2, n, {0: 0, 1: 1, 2: 3, 3: 2})
    S.check_manifold()
    require(not S.triangles_have_distinct_edges(), "control violates (S)")
    try:
        CellDecomposition(S).reduce()
        require(False, "control was reduced")
    except AssertionError as exc:
        out["negative_control_repeated_edge"] = str(exc)
    return out, S


def interior_checks(levels):
    """Interior barycentric subdivision of the T_min staircase by 1-4, 2-3, 3-2 moves (boundary stays singular)."""
    out = {}
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    S.mark(X)
    X0 = X.copy()
    steps = [0]

    def check(Y):
        Y.check_manifold()
        steps[0] += 1

    X.interior_barycentric(check=check)
    out["moves_each_followed_by_manifold_check"] = steps[0]
    out["tetrahedra"] = [len(X0.glue), len(X.glue)]
    eb, et = S.marked_edge_cells(X, 0), S.marked_edge_cells(X, 1)
    eb0, et0 = S.marked_edge_cells(X0, 0), S.marked_edge_cells(X0, 1)
    for k in levels:
        G = SU2k(k)
        basis = admissible(TRI, k)[:3]
        for plain, tag in ((False, "max_abs_difference"), (True, "control_plain_6j")):
            TAU = tau_array(G, plain=plain)
            diff = 0.0
            for x in basis:
                for y in basis:
                    before = state_sum(X0, G, TAU, {**{eb0[e]: x[e] for e in eb0}, **{et0[e]: y[e] for e in et0}},
                                       sparse=True)
                    after = state_sum(X, G, TAU, {**{eb[e]: x[e] for e in eb}, **{et[e]: y[e] for e in et}},
                                      sparse=True)
                    diff = max(diff, float(abs(before - after)))
            out.setdefault(f"k={k}", {})[tag] = diff
        require(out[f"k={k}"]["max_abs_difference"] < 1e-10, "interior moves preserve Z")
        require(out[f"k={k}"]["control_plain_6j"] > 1e-3, "plain 6j control must fail")
    return out


def one_vertex_sphere(S3, levels):
    """A closed complex violating (S): Z is unchanged by the interior subdivision (Theorem B needs no (S))."""
    out = {}
    X = S3.copy()
    X.interior_barycentric(check=Complex.check_manifold)
    Y = X.copy()
    Y.interior_barycentric()
    require(Y.is_simplicial(), "two rounds give a simplicial complex")
    out["tetrahedra"] = [len(S3.glue), len(X.glue), len(Y.glue)]
    out["simplicial_after_two_rounds"] = True
    for k in levels:
        G = SU2k(k)
        TAU = tau_array(G)
        D2 = sum(float(G.dim(n)) ** 2 for n in range(k + 1))
        a = complex(state_sum(S3, G, TAU, sparse=True))
        b = complex(state_sum(X, G, TAU, sparse=True))
        out[f"k={k}"] = {"Z_before": a.real, "Z_after_one_round": b.real, "1/D^2": 1 / D2}
        require(abs(a - 1 / D2) < 1e-10 and abs(b - 1 / D2) < 1e-10, "Z(S^3)")
    return out


def star_move_checks(cfg):
    """Stellar subdivision of single interior triangles and edges (the moves of Theorem B, section 3.4), one at a time.

    All vertices of a staircase lie on the boundary, so every case has a simplex with boundary vertices only."""
    out = {}
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    for kind, arg in cfg["K7_moves"]:
        (S.move13 if kind == "13" else S.move22)(X, arg)
    Kt = S.ordered_simplicial()
    for name, tri in (("T_min staircase (singular)", TRI), ("7-vertex torus staircase (simplicial)", Kt)):
        X0, b, t = staircase(tri)
        S = Surface(tri, [b, t])
        S.mark(X0)
        cl, bd = X0.cells(), X0.boundary_cells()
        cells = {}
        for tt in X0.glue:
            for r in (3, 2):
                for s_ in itertools.combinations(SLOTS, r):
                    cid = cl[(tt, frozenset(s_))]
                    if cid not in bd:
                        cells.setdefault((r, cid), (tt, frozenset(s_)))
        cases = []
        for (r, cid), loc in cells.items():
            X = X0.copy()
            X.markers["E"] = loc
            degree = sum(1 for tt in X0.glue if any(cl[(tt, frozenset(s_))] == cid
                                                     for s_ in itertools.combinations(SLOTS, r)))
            (X.subdivide_face if r == 3 else X.subdivide_edge)("E", Complex.check_manifold)
            require(len(X.glue) - len(X0.glue) == (4 if r == 3 else degree), "number of tetrahedra of the star move")
            if X0.is_simplicial():
                require(X.is_simplicial() and vertex_sets(X) == starred(X0, loc), "result is the star subdivision")
            cases.append((r, degree, X))
        res = {"interior_triangles": sum(r == 3 for r, _, _ in cases), "interior_edges": sum(r == 2 for r, _, _ in cases),
               "edge_degrees": sorted({n for r, n, _ in cases if r == 2})}
        for k in cfg["levels"]:
            G = SU2k(k)
            basis = admissible(tri, k)
            pick = [basis[i] for i in np.linspace(0, len(basis) - 1, 4).astype(int)]
            row = {}
            for plain, tag in ((False, "max_abs_difference"), (True, "control_plain_6j")):
                TAU = tau_array(G, plain=plain)

                def values(Y):
                    eb, et = S.marked_edge_cells(Y, 0), S.marked_edge_cells(Y, 1)
                    return np.array([state_sum(Y, G, TAU, {**{eb[e]: x[e] for e in eb}, **{et[e]: y[e] for e in et}},
                                               sparse=True) for x in pick for y in pick])

                before = values(X0)
                for r, label in ((3, "triangles"), (2, "edges")):
                    row[f"{tag}_{label}"] = max(float(np.abs(values(X) - before).max()) for q, _, X in cases if q == r)
                if not plain:
                    row["largest_value"] = float(np.abs(before).max())
            res[f"k={k}"] = row
            big = row["largest_value"]  # of order D^-(number of boundary vertices): compare relatively
            require(max(row["max_abs_difference_triangles"], row["max_abs_difference_edges"]) < 1e-10 * big, f"star {row}")
            require(min(row["control_plain_6j_triangles"], row["control_plain_6j_edges"]) > 1e-3 * big, f"control {row}")
        out[name] = res
        print(name, res, flush=True)
    return out


def degree2_edge_checks(cfg):
    """The edge sequence with n = 2 (one 1-4, no 2-3, one 3-2; review SINGULAR-r2, G1) on a Delta-complex.

    D = one tetrahedron with face 0 glued to face 1 (a ball).  After the 1-4 moves and the triangle stars its edge of
    degree 1 has degree 2; that edge alone is then starred and Z compared on every labelling of the boundary."""
    D0 = Complex()
    t = D0.add()
    D0.join(t, 0, t, {0: 1, 1: 0, 2: 2, 3: 3})
    D0.check_manifold()
    cl, bd = D0.cells(), D0.boundary_cells()
    for s_ in itertools.combinations(SLOTS, 2):  # track the boundary edges through the moves
        if cl[(t, frozenset(s_))] in bd:
            D0.markers.setdefault(("bd", cl[(t, frozenset(s_))]), (t, frozenset(s_)))
    face = next(frozenset(s_) for s_ in itertools.combinations(SLOTS, 3) if cl[(t, frozenset(s_))] not in bd)

    def degrees(X):
        cl, bd, occ = X.cells(), X.boundary_cells(), defaultdict(list)
        for tt in X.glue:
            for s_ in itertools.combinations(SLOTS, 2):
                if cl[(tt, frozenset(s_))] not in bd:
                    occ[cl[(tt, frozenset(s_))]].append((tt, frozenset(s_)))
        return occ

    D1 = D0.copy()
    D1.markers["F"] = (t, face)
    D1.move14(t)
    D1.subdivide_face("F", Complex.check_manifold)
    two = [occ for occ in degrees(D1).values() if len(occ) == 2]
    require(len(two) == 1, "one interior edge of degree 2")
    D2 = D1.copy()
    D2.markers["E"] = two[0][0]
    before_cells = set(D1.cells()[(tt, frozenset([i]))] for tt in D1.glue for i in SLOTS)
    D2.subdivide_edge("E", Complex.check_manifold)
    D2.check_manifold()
    require(len(D2.glue) - len(D1.glue) == 2, "number of tetrahedra of the edge move, n = 2")
    cl = D2.cells()
    nverts = len(set(cl[(tt, frozenset([i]))] for tt in D2.glue for i in SLOTS))
    require(nverts == len(before_cells) + 1, "one new vertex")

    out = {"tetrahedra": [len(D0.glue), len(D1.glue), len(D2.glue)], "edge_degree": 2}
    keys = sorted(k_ for k_ in D0.markers if k_[0] == "bd")
    out["boundary_edges"] = len(keys)
    for k in cfg["levels"]:
        G = SU2k(k)
        row = {}
        for plain, tag in ((False, "max_abs_difference"), (True, "control_plain_6j")):
            TAU = tau_array(G, plain=plain)

            def values(X):
                cl = X.cells()
                return np.array([state_sum(X, G, TAU, {cl[X.markers[k_]]: x for k_, x in zip(keys, xs)}, sparse=True)
                                 for xs in itertools.product(range(k + 1), repeat=len(keys))])

            v0, v1, v2 = values(D0), values(D1), values(D2)
            row[f"{tag}_edge_move"] = float(np.abs(v2 - v1).max())
            if not plain:
                row["max_abs_difference_D_to_D1"] = float(np.abs(v1 - v0).max())
                row["largest_value"] = float(np.abs(v0).max())
        big = row["largest_value"]
        require(big > 0 and max(row["max_abs_difference_edge_move"], row["max_abs_difference_D_to_D1"]) < 1e-10 * big,
                f"degree-2 edge move {row}")
        require(row["control_plain_6j_edge_move"] > 1e-3 * big, f"degree-2 control {row}")
        out[f"k={k}"] = row
    return out


def vertex_names(X):
    """Name each vertex of a cylinder complex by the marked boundary edges at it (empty for an interior vertex)."""
    cl = X.cells()
    names = defaultdict(set)
    for k_, (t, s) in X.markers.items():
        if k_ != "E":
            for i in s:
                names[cl[(t, frozenset([i]))]].add(k_)
    return {cl[(t, frozenset([i]))]: frozenset(names[cl[(t, frozenset([i]))]]) for t in X.glue for i in SLOTS}


def vertex_sets(X):
    cl, nm = X.cells(), vertex_names(X)
    return {frozenset(nm[cl[(t, frozenset([i]))]] for i in SLOTS) for t in X.glue}


def starred(X, loc):
    """Vertex sets of the stellar subdivision of the simplicial complex X at the simplex loc (new vertex: empty name)."""
    cl, nm = X.cells(), vertex_names(X)
    t, s = loc
    E = frozenset(nm[cl[(t, frozenset([i]))]] for i in s)
    out = set()
    for tet in vertex_sets(X):
        if E <= tet:
            out.update((tet - {v}) | {frozenset()} for v in E)
        else:
            out.add(tet)
    return out


def barycentric_layer_checks(cfg):
    """sd T_min by boundary layers: Phi is an isometry and A_{sd N} = Phi A_N Phi^T on sampled entries."""
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    S.barycentric(X)
    X.check_manifold()
    Kt = S.ordered()
    Xk, bk, tk = staircase(Kt)
    Sk = Surface(Kt, [bk, tk])
    Xk.check_manifold()
    kb, kt = Sk.edge_cells(Xk, 0), Sk.edge_cells(Xk, 1)
    edges = sorted(kb)
    out = {"V_E_F": [len({v for vs, _ in S.tri for v in vs}), len({e for _, es in S.tri for e in es}), len(S.tri)],
           "tetrahedra_layered": len(X.glue), "tetrahedra_staircase_on_sdN": len(Xk.glue)}
    require(out["V_E_F"] == [6, 18, 12], "(V, E, F) of sd T_min")
    for k in cfg["levels"]:
        G = SU2k(k)
        TAU = tau_array(G)
        A, basis = amplitude_min(G, TAU)
        cols = phi_columns(G, TAU, TRI, S.history)
        keys = sorted({kk for _, st in cols for kk in st})
        pos = {kk: i for i, kk in enumerate(keys)}
        Phi = np.zeros((len(keys), len(basis)), complex)
        for j, (_, st) in enumerate(cols):
            for kk, amp in st.items():
                Phi[pos[kk], j] = amp
        PA = Phi @ A
        diff = big = 0.0
        for i in np.linspace(0, len(keys) - 1, 4).astype(int):
            x = dict(keys[i])
            row = PA[i] @ Phi.T
            for j in np.argsort(-np.abs(row), kind="stable")[:4]:
                y = dict(keys[j])
                val = state_sum(Xk, G, TAU, {**{kb[e]: x[e] for e in edges}, **{kt[e]: y[e] for e in edges}},
                                sparse=True)
                diff, big = max(diff, float(abs(val - row[j]))), max(big, float(abs(val)))
        r = {"rows_of_Phi_nonzero": len(keys), "max_PhiT_Phi_minus_1": float(np.abs(Phi.T @ Phi - np.eye(len(basis))).max()),
             "max_A_sdN_minus_Phi_A_PhiT": diff, "largest_entry_compared": big}
        require(r["max_PhiT_Phi_minus_1"] < 1e-10 and diff < 1e-9 * big, f"sd layers {r}")
        out[f"k={k}"] = r
        print("sd", k, r, flush=True)
    return out


def layer_checks(cfg):
    """T_min -> 7-vertex torus by boundary layers on both ends of T_min x I; compare with the simplicial staircase."""
    out = {}
    X, b, t = staircase(TRI)
    S = Surface(TRI, [b, t])
    for kind, arg in cfg["K7_moves"]:
        (S.move13 if kind == "13" else S.move22)(X, arg)
    X.check_manifold()
    require(S.is_simplicial() and len({v for vs, _ in S.tri for v in vs}) == 7 and len(S.tri) == 14, "7-vertex torus")
    Kt = S.ordered_simplicial()
    Xk, bk, tk = staircase(Kt)
    Sk = Surface(Kt, [bk, tk])
    Xk.check_manifold()
    out["tetrahedra_layered_complex"] = len(X.glue)
    out["tetrahedra_staircase_on_K"] = len(Xk.glue)
    eb, et = S.edge_cells(X, 0), S.edge_cells(X, 1)
    kb, kt = Sk.edge_cells(Xk, 0), Sk.edge_cells(Xk, 1)
    edges = sorted(eb)
    # two rounds of interior moves on the layered complex give a triangulation (combinatorial check only)
    Y = X.copy()
    Y.interior_barycentric()
    n1 = len(Y.glue)
    Y.interior_barycentric()
    require(Y.is_simplicial(), "layered complex becomes simplicial")
    out["tetrahedra_after_interior_rounds"] = [len(X.glue), n1, len(Y.glue)]

    for k in cfg["levels"]:
        t0 = time.time()
        G = SU2k(k)
        TAU = tau_array(G)
        A, basis = amplitude_min(G, TAU)
        cols = phi_columns(G, TAU, TRI, S.history)
        keys = sorted({kk for _, st in cols for kk in st})
        pos = {kk: i for i, kk in enumerate(keys)}
        Phi = np.zeros((len(keys), len(basis)), complex)
        for j, (x, st) in enumerate(cols):
            require([key(b_) for b_ in basis][j] == key(x), "basis order")
            for kk, amp in st.items():
                Phi[pos[kk], j] = amp
        r = {"dim_H_Tmin": len(basis), "dim_H_K": len(admissible(Kt, k)), "rows_of_Phi_nonzero": len(keys),
             "max_Phi_imag": float(np.abs(Phi.imag).max()),
             "max_PhiT_Phi_minus_1": float(np.abs(Phi.T @ Phi - np.eye(len(basis))).max())}
        cols_bad = phi_columns(G, TAU, TRI, S.history, vertex_weight=False)
        r["control_no_vertex_weight_norm"] = float(sum(abs(a) ** 2 for a in cols_bad[0][1].values()))
        PA = Phi @ A

        def predicted(i, Phi=Phi, PA=PA):  # row i of Phi A Phi^T (never formed as a whole: 31552^2 at k = 2)
            return PA[i] @ Phi.T
        r["trace_A_Tmin"] = float(np.trace(A).real)
        r["max_A2_minus_A_Tmin"] = float(np.abs(A @ A - A).max())
        # sample rows x (boundary labelling of K at the bottom), all y
        nrows = min(cfg["rows_per_level"][str(k)], len(keys))
        rows = [keys[i] for i in np.linspace(0, len(keys) - 1, nrows).astype(int)]
        d_stair = d_layer = 0.0
        biggest = 0.0
        AK_rows = {}
        layered_rows = set(rows[:: cfg["layered_every"]])
        r["layered_rows_compared"] = len(layered_rows)
        for xk in rows:
            x = dict(xk)
            row = predicted(pos[xk])
            full_k = state_sum(Xk, G, TAU, {kb[e]: x[e] for e in edges}, out=[kt[e] for e in edges], sparse=True) \
                if k == 1 else None
            full_l = state_sum(X, G, TAU, {eb[e]: x[e] for e in edges}, out=[et[e] for e in edges], sparse=True) \
                if k == 1 and xk in layered_rows else None
            if k == 1:
                want = np.zeros_like(full_k)
                for j, yk in enumerate(keys):
                    y = dict(yk)
                    want[tuple(y[e] for e in edges)] = row[j]
                d_stair = max(d_stair, float(np.abs(full_k - want).max()))
                if full_l is not None:
                    d_layer = max(d_layer, float(np.abs(full_l - want).max()))
                biggest = max(biggest, float(np.abs(want).max()))
                AK_rows[xk] = np.array([full_k[tuple(dict(yk)[e] for e in edges)] for yk in keys])
            else:  # entries: the y with the largest predicted values, plus spread ones
                order = np.argsort(-np.abs(row), kind="stable")
                for j in list(order[:6]) + list(order[-2:]):
                    y = dict(keys[j])
                    vk = state_sum(Xk, G, TAU, {**{kb[e]: x[e] for e in edges}, **{kt[e]: y[e] for e in edges}},
                                   sparse=True)
                    vl = state_sum(X, G, TAU, {**{eb[e]: x[e] for e in edges}, **{et[e]: y[e] for e in edges}},
                                   sparse=True)
                    d_stair = max(d_stair, float(abs(vk - row[j])))
                    d_layer = max(d_layer, float(abs(vl - row[j])))
                    biggest = max(biggest, float(abs(vk)))
        # labellings of K outside the image of Phi: A_K is positive semidefinite, so a zero diagonal entry kills the row
        missing = [kk for kk in (key(x_) for x_ in admissible(Kt, k)) if kk not in pos]
        off = 0.0
        for kk in missing[:8]:
            x = dict(kk)
            off = max(off, float(abs(state_sum(Xk, G, TAU, {**{kb[e]: x[e] for e in edges},
                                                            **{kt[e]: x[e] for e in edges}}, sparse=True))))
        require(off < 1e-12, "A_K vanishes off the image of Phi")
        r.update(labellings_of_K_outside_image=len(missing), max_diagonal_of_A_K_there=off)
        r.update(rows_compared=nrows, max_stairK_minus_Phi_A_PhiT=d_stair, max_layered_minus_Phi_A_PhiT=d_layer,
                 largest_entry_compared=biggest)
        if k == 1:
            require(len(keys) == r["dim_H_K"] == len(AK_rows), "Phi reaches all of H(K) and all rows were computed")
            M = np.array([AK_rows[kk] for kk in keys])
            r["max_AK2_minus_AK"] = float(np.abs(M @ M - M).max())
            r["trace_AK"] = float(np.trace(M).real)
            require(r["max_AK2_minus_AK"] < 1e-10, "A_K idempotent")
        r.update(relative_difference=max(d_stair, d_layer) / biggest if biggest else float("inf"))
        require(r["relative_difference"] < 1e-9, f"A_K = Phi A Phi^T {r}")
        require(r["max_PhiT_Phi_minus_1"] < 1e-10 and r["max_Phi_imag"] < 1e-12, "Phi real isometry")
        require(abs(r["control_no_vertex_weight_norm"] - 1) > 0.5, "control without D^-1 must fail")
        r["seconds"] = round(time.time() - t0, 1)
        out[f"k={k}"] = r
        print(k, r, flush=True)
    return out


def main(cfg_path, out_path):
    cfg = json.load(open(cfg_path))
    res = {"config": cfg}
    try:
        res["git_commit"] = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except Exception:  # pragma: no cover
        res["git_commit"] = None
    res["theorem_A_moves"], s3 = reduction_checks(cfg)
    print("A done", flush=True)
    res["theorem_B_interior"] = interior_checks(cfg["levels"])
    print("interior done", flush=True)
    res["theorem_B_closed_one_vertex_S3"] = one_vertex_sphere(s3, cfg["levels"])
    res["theorem_B_star_moves"] = star_move_checks(cfg)
    res["theorem_B_degree2_edge_move"] = degree2_edge_checks(cfg)
    print("degree 2", res["theorem_B_degree2_edge_move"], flush=True)
    res["theorem_B_barycentric_layers"] = barycentric_layer_checks(cfg)
    res["theorem_B_layers"] = layer_checks(cfg)
    json.dump(res, open(out_path, "w"), indent=1)
    print("all checks passed")


if __name__ == "__main__":
    main(*sys.argv[1:3])
