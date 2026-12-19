"""Exact tent projectors in the square-root-free gauge (issue #17 / M-005).  Requires python-flint.

Gauge.  Write D-004 as  P_v(x,y) = D^{-2} sum_t w_t^2 prod_{star triangles} tau_j  prod_{e in inc(v)} w_{x_e} w_{y_e},  with
tau_j = i^{-S_j} sqrt(Delta^2(t,y1,x1) Delta^2(t,x2,y2) Delta^2(l,y1,y2) Delta^2(l,x2,x1)) T_j  (T_j the Racah sum, S_j the
sum of the six labels).  Every inc(v)-edge lies in exactly two star triangles, so the fusion faces (t,y_e,x_e) occur squared, and
  P_v(x,y) = Gamma_v(x) Gamma_v(y) Qhat_v(x,y),
  Gamma_v(x)^2 = M_v(x) := prod_j Delta^2(l_j, x_{e1_j}, x_{e2_j}) * prod_{e in inc(v)} d_{x_e},
  Qhat_v(x,y) = D^{-2} sum_t w_t^2 i^{E} prod_{e in inc(v)} Delta^2(t,y_e,x_e) prod_j T_j,
  E = sum_j (-S_j) + sum_e ([x_e odd] + [y_e odd])  (mod 4), which is even whenever the vertex degree is even.
All of Qhat_v, M_v lie in K_k.  With the global diagonal matrix  G(x) = prod_{triangles} sqrt(Delta^2(x_tri)) prod_{edges}
sqrt(d_{x_e})  one gets  Ptilde_v := G^{-1} P_v G,  Ptilde_v(x,y) = Qhat_v(x,y) M_v(y)  (entries in K_k; similar to P_v, so
idempotence, commutation and traces of products are the same statements for Ptilde_v).
"""
from __future__ import annotations

import itertools
from collections import defaultdict

from flint import fmpq, fmpq_mat, fmpq_poly

from tvtorus.exact_k import KField
from tvtorus.lattice import admissible_basis
from tvtorus.projectors import _vertex_star


class KMat:
    """Matrix over K_k stored as deg(K_k) rational coefficient matrices (entry = sum_m A_m c^m)."""

    def __init__(self, F: KField, coeffs):
        self.F = F
        self.c = coeffs
        # reduction table c^j = sum_i R[j][i] c^i for j < 2 deg - 1
        d = F.deg
        self.shape = (coeffs[0].nrows(), coeffs[0].ncols())
        self.R = _reduction_table(F)

    @staticmethod
    def zeros(F: KField, n: int, m: int):
        return KMat(F, [fmpq_mat(n, m) for _ in range(F.deg)])

    @staticmethod
    def from_entries(F: KField, n: int, m: int, entries):
        """entries: iterable of (i, j, fmpq_poly element of K_k)."""
        d = F.deg
        data = [[fmpq(0)] * (n * m) for _ in range(d)]
        for i, j, e in entries:
            co = e.coeffs()
            for p in range(len(co)):
                data[p][i * m + j] = co[p]
        return KMat(F, [fmpq_mat(n, m, data[p]) for p in range(d)])

    def __mul__(self, other):
        F = self.F
        d = F.deg
        n, _ = self.shape
        _, m = other.shape
        conv = [None] * (2 * d - 1)
        for a in range(d):
            for b in range(d):
                prod = self.c[a] * other.c[b]
                conv[a + b] = prod if conv[a + b] is None else conv[a + b] + prod
        out = []
        for i in range(d):
            acc = None
            for j in range(2 * d - 1):
                r = self.R[j][i]
                if r == 0:
                    continue
                term = conv[j] * r
                acc = term if acc is None else acc + term
            out.append(acc if acc is not None else fmpq_mat(n, m))
        return KMat(F, out)

    def __sub__(self, other):
        return KMat(self.F, [a - b for a, b in zip(self.c, other.c)])

    def __add__(self, other):
        return KMat(self.F, [a + b for a, b in zip(self.c, other.c)])

    def is_zero(self) -> bool:
        n, m = self.shape
        z = fmpq_mat(n, m)
        return all(a == z for a in self.c)

    def equals(self, other) -> bool:
        return all(a == b for a, b in zip(self.c, other.c))

    def trace(self):
        """Trace as an element of K_k (fmpq_poly)."""
        return fmpq_poly([sum((a[i, i] for i in range(self.shape[0])), fmpq(0)) for a in self.c])

    def to_float(self, cval: float):
        import numpy as np

        n, m = self.shape
        out = np.zeros((n, m))
        for p, a in enumerate(self.c):
            out += (cval ** p) * np.array([[float(a[i, j]) for j in range(m)] for i in range(n)])
        return out


def _reduction_table(F: KField):
    d = F.deg
    tab = []
    for j in range(2 * d - 1):
        r = fmpq_poly([0] * j + [1]) % F.m
        co = r.coeffs()
        tab.append([co[i] if i < len(co) else fmpq(0) for i in range(d)])
    return tab


class ExactTents:
    def __init__(self, T, k: int, basis=None):
        self.T = T
        self.k = k
        self.F = KField(k)
        self.basis = admissible_basis(T, k) if basis is None else basis
        self.N = len(self.basis)
        self.star = [_vertex_star(T, v) for v in range(T.n_vertices)]
        for v, (loc, inc) in enumerate(self.star):
            if len(loc) % 2:
                raise ValueError(f"vertex {v} has odd degree {len(loc)}: outside the hypotheses of the exact gauge")
            cnt = defaultdict(int)
            for (e1, e2, _el) in loc:
                cnt[e1] += 1
                cnt[e2] += 1
            assert all(c == 2 for c in cnt.values()), "each edge at v must lie in exactly two star triangles"

    # local gauge weights ---------------------------------------------------------------------
    def M_v(self, v: int, x):
        F = self.F
        loc, inc = self.star[v]
        m = F.one
        for (e1, e2, el) in loc:
            m = F.mul(m, F.D2face(x[el], x[e1], x[e2]))
        for e in inc:
            m = F.mul(m, F.d[x[e]])
        return m

    def qhat_terms(self, v: int, x, y):
        """List over t of the signed K_k element  s_t * prod_e Delta^2(t,y_e,x_e) prod_j T_j  (zero terms omitted):
        Lambda-tilde_t(x,y) / M_v(y) up to the common factor.  The phase i^E is real for even degree."""
        F = self.F
        loc, inc = self.star[v]
        odd = sum(x[e] % 2 + y[e] % 2 for e in inc)
        out = {}
        for t in range(self.k + 1):
            Ssum = 0
            ok = True
            coef = F.one
            for (e1, e2, el) in loc:
                j = (t, y[e1], x[e1], x[el], x[e2], y[e2])
                Tj = F.T(j)
                if Tj is None:
                    ok = False
                    break
                coef = F.mul(coef, Tj)
                Ssum += sum(j)
            if not ok:
                continue
            for e in inc:
                coef = F.mul(coef, F.D2face(t, y[e], x[e]))
            E = (-Ssum + odd) % 4
            if E % 2:
                raise AssertionError("non-real phase: odd-degree vertex or parity violation")
            out[t] = coef if E == 0 else -coef
        return out

    def qhat_entry(self, v: int, x, y, t=None):
        """Qhat_v(x,y) (t=None) or the single-t term  i^E prod Delta^2 prod T  (t given, without D^{-2} w_t^2)."""
        F = self.F
        terms = self.qhat_terms(v, x, y)
        if t is not None:
            return terms.get(t, F.zero)
        tot = F.zero
        for tt, c in terms.items():
            tot = tot + F.mul(c, F.w2(tt))
        return F.mul(F.red(tot), F.D2inv)

    def groups(self, v: int, key_edges=None):
        """Row indices grouped by the labels on the edges outside inc(v) (the blocks of Lemma A)."""
        _loc, inc = self.star[v]
        incs = set(inc)
        spec = [e for e in range(self.T.n_edges) if e not in incs]
        g = defaultdict(list)
        for i, x in enumerate(self.basis):
            g[tuple(x[e] for e in spec)].append(i)
        return list(g.values())

    def block_entries(self, v: int, rows):
        """Dense list of (i_local, j_local, Qhat entry) for one block (rows = global indices)."""
        out = []
        for a, i in enumerate(rows):
            for b, j in enumerate(rows):
                q = self.qhat_entry(v, self.basis[i], self.basis[j])
                if q != 0:
                    out.append((a, b, q))
        return out

    # exact checks ----------------------------------------------------------------------------
    def check_idempotent_exact(self, v: int):
        """For every block: Qhat M Qhat == Qhat (equivalently Ptilde_v^2 = Ptilde_v).  Returns summary incl. the exact rank
        tr P_v = sum over blocks of tr(Qhat M) (an element of K_k, asserted to be an integer)."""
        F = self.F
        nblocks = 0
        bad = 0
        maxb = 0
        trace = F.zero
        for rows in self.groups(v):
            b = len(rows)
            nblocks += 1
            maxb = max(maxb, b)
            ent = self.block_entries(v, rows)
            Q = KMat.from_entries(F, b, b, ent)
            Mv = [self.M_v(v, self.basis[i]) for i in rows]
            QM = KMat.from_entries(F, b, b, [(a, c, F.mul(q, Mv[c])) for (a, c, q) in ent])  # Ptilde block
            if not (QM * QM).equals(QM):
                bad += 1
            trace = trace + QM.trace()
        trace = F.red(trace)
        assert trace.degree() <= 0, "tr P_v is not rational"
        return {"vertex": v, "blocks": nblocks, "max_block": maxb, "failures": bad, "rank": int(trace[0]) if trace != 0 else 0}

    def class_matrices(self, v: int, w: int):
        """Group rows by labels outside inc(v) u inc(w); yield (rows, Ptilde_v|class, Ptilde_w|class)."""
        F = self.F
        iv = set(self.star[v][1])
        iw = set(self.star[w][1])
        spec = [e for e in range(self.T.n_edges) if e not in iv and e not in iw]
        g = defaultdict(list)
        for i, x in enumerate(self.basis):
            g[tuple(x[e] for e in spec)].append(i)
        for rows in g.values():
            n = len(rows)
            mats = []
            for u in (v, w):
                inc = set(self.star[u][1])
                comp = [e for e in range(self.T.n_edges) if e not in inc]
                sub = defaultdict(list)
                for a, i in enumerate(rows):
                    sub[tuple(self.basis[i][e] for e in comp)].append(a)
                ent = []
                for loc in sub.values():
                    for a in loc:
                        for b in loc:
                            q = self.qhat_entry(u, self.basis[rows[a]], self.basis[rows[b]])
                            if q != 0:
                                ent.append((a, b, F.mul(q, self.M_v(u, self.basis[rows[b]]))))
                mats.append(KMat.from_entries(F, n, n, ent))
            yield rows, mats[0], mats[1]

    def check_commute_exact(self, v: int, w: int):
        classes = 0
        bad = 0
        maxc = 0
        for rows, A, B in self.class_matrices(v, w):
            classes += 1
            maxc = max(maxc, len(rows))
            if not (A * B).equals(B * A):
                bad += 1
        return {"pair": [v, w], "classes": classes, "max_class": maxc, "failures": bad}

    def loop_block_matrices(self, v: int, rows):
        """Lambda-tilde_t restricted to one block (rows = global indices): list over t of KMat (b x b), entries Qhat_t(x,y) M_v(y)."""
        F = self.F
        b = len(rows)
        ent = {t: [] for t in range(self.k + 1)}
        for a, i in enumerate(rows):
            for c, j in enumerate(rows):
                terms = self.qhat_terms(v, self.basis[i], self.basis[j])
                if not terms:
                    continue
                m = self.M_v(v, self.basis[j])
                for t, q in terms.items():
                    ent[t].append((a, c, F.mul(q, m)))
        return [KMat.from_entries(F, b, b, ent[t]) for t in range(self.k + 1)]

    def check_fusion_exact(self, v: int):
        """Theorem A, exactly:  Lambda-tilde_t Lambda-tilde_u = sum_r N_{tu}^r Lambda-tilde_r on every block of vertex v."""
        F = self.F
        k = self.k
        bad = 0
        nblocks = 0
        for rows in self.groups(v):
            nblocks += 1
            L = self.loop_block_matrices(v, rows)
            for t in range(k + 1):
                for u in range(k + 1):
                    lhs = L[t] * L[u]
                    rhs = None
                    for r in range(k + 1):
                        if F.adm(t, u, r):
                            rhs = L[r] if rhs is None else rhs + L[r]
                    if rhs is None:
                        if not lhs.is_zero():
                            bad += 1
                    elif not lhs.equals(rhs):
                        bad += 1
        return {"vertex": v, "blocks": nblocks, "failures": bad}

    def check_loop_commute_exact(self, v: int, w: int):
        """Theorem B, exactly:  Lambda-tilde^v_t Lambda-tilde^w_u = Lambda-tilde^w_u Lambda-tilde^v_t for every (t,u), class by class."""
        F = self.F
        k = self.k
        iv = set(self.star[v][1])
        iw = set(self.star[w][1])
        spec = [e for e in range(self.T.n_edges) if e not in iv and e not in iw]
        g = defaultdict(list)
        for i, x in enumerate(self.basis):
            g[tuple(x[e] for e in spec)].append(i)
        bad = 0
        classes = 0
        for rows in g.values():
            classes += 1
            n = len(rows)
            mats = []
            for u_ in (v, w):
                inc = set(self.star[u_][1])
                comp = [e for e in range(self.T.n_edges) if e not in inc]
                sub = defaultdict(list)
                for a, i in enumerate(rows):
                    sub[tuple(self.basis[i][e] for e in comp)].append(a)
                ent = {t: [] for t in range(k + 1)}
                for loc in sub.values():
                    for a in loc:
                        for b in loc:
                            terms = self.qhat_terms(u_, self.basis[rows[a]], self.basis[rows[b]])
                            if not terms:
                                continue
                            m = self.M_v(u_, self.basis[rows[b]])
                            for t, q in terms.items():
                                ent[t].append((a, b, F.mul(q, m)))
                mats.append([KMat.from_entries(F, n, n, ent[t]) for t in range(k + 1)])
            for t in range(k + 1):
                for u in range(k + 1):
                    if not (mats[0][t] * mats[1][u]).equals(mats[1][u] * mats[0][t]):
                        bad += 1
        return {"pair": [v, w], "classes": classes, "failures": bad}

    def dense_ptilde(self, v: int):
        F = self.F
        ent = []
        for rows in self.groups(v):
            for a, i in enumerate(rows):
                for b, j in enumerate(rows):
                    q = self.qhat_entry(v, self.basis[i], self.basis[j])
                    if q != 0:
                        ent.append((i, j, F.mul(q, self.M_v(v, self.basis[j]))))
        return KMat.from_entries(F, self.N, self.N, ent)

    def exact_rank_of_product(self):
        """tr(Ptilde_0 ... Ptilde_{V-1}) exactly (dense; only for small N)."""
        P = self.dense_ptilde(0)
        for v in range(1, self.T.n_vertices):
            P = P * self.dense_ptilde(v)
        return P
