"""Exact-arithmetic certificate that P_{T_min} is a symmetric idempotent of rank (k+1)^2 (issue #16, M-007 premise).

All arithmetic is exact, in the real cyclotomic field K = Q(c), c = 2cos(pi/m) = zeta + zeta^-1, zeta = exp(i pi/m),
m = k+2, [K:Q] = phi(2m)/2, represented as Q[x]/(Psi_{2m}(x)) with python-flint ``fmpq_poly``.
See Math/Proofs/M-007-exact-certificate.md for the argument and its rigour.

Structure used (verified, not assumed, by the code):
  * quantum integers [n] = U_{n-1}(c/2) in Z[c]  (recurrence [n+1] = c [n] - [n-1]);
  * the staircase amplitude of ``tvtorus.projectors._cylinder_minimal`` is
        P_ij = bw_i bw_j / D^2 * sum_{t,d0,d1,d2} dim_t dim_d0 dim_d1 dim_d2 * U_i * M_ij * V_j,
    where every q-6j symbol is  (prod_{4 triads} sqrt(Delta^2)) * (sum over z, in K);
  * for every summand, each triad Delta^2 occurs an even number of times (checked symbolically in
    ``_triad_plan``), so all square roots of Delta's cancel and R_ij = P_ij/(bw_i bw_j) lies in K;
  * the only remaining square roots are bw_i = sqrt(d_a d_b d_c), so P = S R S with S = diag(bw) and
    S^2 = W = diag(d_a d_b d_c) in K.  Then  P^2 = P  <=>  R W R = R,  P = P^T <=> R = R^T, and
    P is similar to the K-matrix R W, so rank P = rank (RW) = tr(RW) once RW is idempotent.
"""
from __future__ import annotations

import itertools
import math
from collections import Counter

import flint
from flint import fmpq_poly, fmpz, fmpz_mat, fmpz_poly

# ---------------------------------------------------------------------------------------------------------
# the number field
# ---------------------------------------------------------------------------------------------------------


def real_cyclotomic_minpoly(n: int) -> fmpz_poly:
    """Minimal polynomial Psi_n of 2cos(2 pi/n) over Q, found as prod_{a<n/2, gcd(a,n)=1}(x - 2cos(2 pi a/n)) at
    high precision and rounded, then VERIFIED EXACTLY by x^d Psi_n(x + 1/x) == Phi_n(x) (d = phi(n)/2), which
    characterises Psi_n (Phi_n irreducible => Psi_n irreducible)."""
    import mpmath

    d = sum(1 for a in range(1, n) if math.gcd(a, n) == 1) // 2
    with mpmath.workdps(80):
        roots = [2 * mpmath.cos(2 * mpmath.pi * a / n) for a in range(1, n // 2 + 1) if math.gcd(a, n) == 1]
        assert len(roots) == d
        coeffs = [mpmath.mpf(1)]
        for r in roots:
            new = [mpmath.mpf(0)] * (len(coeffs) + 1)
            for i, cf in enumerate(coeffs):
                new[i + 1] += cf
                new[i] -= r * cf
            coeffs = new
        ints = []
        for cf in coeffs:
            ci = int(mpmath.nint(cf))
            assert abs(cf - ci) < mpmath.mpf(10) ** -40
            ints.append(ci)
    psi = fmpz_poly(ints)  # low-to-high
    # exact verification: sum_t a_t (x^2+1)^t x^(d-t) == Phi_n(x)
    x = fmpz_poly([0, 1])
    lhs = fmpz_poly([0])
    for t, a in enumerate(ints):
        lhs += a * (x * x + 1) ** t * x ** (d - t)
    if lhs != fmpz_poly.cyclotomic(n):
        raise AssertionError(f"real cyclotomic minimal polynomial check failed for n={n}")
    return psi


class KField:
    """Q[c]/(Psi_{2m}(c)), c = 2cos(pi/m)."""

    def __init__(self, m: int):
        self.m = m
        self.psi = real_cyclotomic_minpoly(2 * m)
        self.mp = fmpq_poly(self.psi.coeffs())
        self.deg = self.psi.degree()
        self.zero = fmpq_poly([0])
        self.one = fmpq_poly([1])
        self.c = self.red(fmpq_poly([0, 1]))
        qi = [self.zero, self.one]
        for n in range(1, 4 * m + 8):
            qi.append(self.red(self.c * qi[n] - qi[n - 1]))
        self.qi = qi  # qi[n] = [n]
        self.qf = [self.one]
        for n in range(1, 2 * m + 4):
            self.qf.append(self.red(self.qf[-1] * qi[n]))
        if m <= 2 * m + 3 and any(self.is_zero(self.qf[n]) for n in range(m)):
            raise AssertionError("[n]! vanishes below m")
        self._inv_qf: dict[int, fmpq_poly] = {}

    def red(self, p):
        return p % self.mp

    def is_zero(self, p) -> bool:
        return self.red(p) == 0

    def inv(self, p):
        p = self.red(p)
        g, s, _t = p.xgcd(self.mp)
        if g.degree() != 0:
            raise ZeroDivisionError("non-invertible element of K")
        return self.red(s / g.coeffs()[0])

    def inv_qfact(self, n: int):
        v = self._inv_qf.get(n)
        if v is None:
            v = self._inv_qf[n] = self.inv(self.qf[n])
        return v

    def dim(self, n: int):
        return self.qi[n + 1]

    def to_float(self, p, dps: int = 50):
        import mpmath

        with mpmath.workdps(dps):
            c0 = 2 * mpmath.cos(mpmath.pi / self.m)
            return sum((mpmath.mpf(int(cf.p)) / int(cf.q)) * c0**i for i, cf in enumerate(p.coeffs()))


# ---------------------------------------------------------------------------------------------------------
# q-6j data in K (no square roots)
# ---------------------------------------------------------------------------------------------------------


def _adm(a, b, c, k):
    return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k


def _triads(j):
    j1, j2, j3, j4, j5, j6 = j
    return [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]


class SixJ:
    """Exact 6j data. ``body(j)`` = sum_z (-1)^z [z+1]!/(...)  in K (None if some triad inadmissible);
    the 6j symbol is sqrt(prod Delta^2 of the four triads) * body(j), with Delta^2(A,B,C) in K (``delta2``)."""

    def __init__(self, K: KField, k: int):
        self.K, self.k = K, k
        self._body: dict = {}
        self._d2: dict = {}

    def delta2(self, A, B, C):
        key = tuple(sorted((A, B, C)))
        v = self._d2.get(key)
        if v is None:
            K = self.K
            m1, m2, m3, m4 = (A + B - C) // 2, (A - B + C) // 2, (-A + B + C) // 2, (A + B + C) // 2 + 1
            v = K.red(K.qf[m1] * K.qf[m2] * K.qf[m3] * K.inv_qfact(m4))
            self._d2[key] = v
        return v

    def body(self, j):
        if j in self._body:
            return self._body[j]
        K, k = self.K, self.k
        if not all(_adm(*t, k) for t in _triads(j)):
            self._body[j] = None
            return None
        j1, j2, j3, j4, j5, j6 = j
        a = [sum(t) // 2 for t in _triads(j)]
        b = [(j1 + j2 + j4 + j5) // 2, (j2 + j3 + j5 + j6) // 2, (j1 + j3 + j4 + j6) // 2]
        tot = K.zero
        for z in range(max(a), min(b) + 1):
            den = K.one
            for ai in a:
                den = den * K.inv_qfact(z - ai)
            for bi in b:
                den = den * K.inv_qfact(bi - z)
            term = K.red(K.qf[z + 1] * den)
            tot = tot - term if z % 2 else tot + term
        tot = K.red(tot)
        self._body[j] = tot
        return tot


# ---------------------------------------------------------------------------------------------------------
# symbolic square-root bookkeeping
# ---------------------------------------------------------------------------------------------------------

_TRIS = ((0, 1, 2), (1, 0, 2))  # (e01, e12, e02) for the two triangles, as in projectors._cylinder_minimal


def _sym_6js():
    """The 6 six-j's of one summand, with symbolic variables: x0..x2 (basis i), y0..y2 (basis j), t, d0..d2.
    Returns three lists (u, v, m) of symbolic 6-tuples."""
    u, v, m = [], [], []
    for (e01, e12, e02) in _TRIS:
        D01, D12, D02 = f"d{e01}", f"d{e12}", f"d{e02}"
        x01, x12, x02 = f"x{e01}", f"x{e12}", f"x{e02}"
        y01, y12, y02 = f"y{e01}", f"y{e12}", f"y{e02}"
        u.append((x01, x12, x02, "t", D02, D12))
        v.append(("t", y01, D01, y12, D02, y02))
        m.append((x01, "t", D01, y12, D02, D12))
    return u, v, m


def _triad_plan():
    """Multiset of symbolic triad types (sorted variable names) over the 24 triad occurrences; asserts every
    multiplicity is even and no type mixes x- and y-variables.  Returns {'x':[(type,mult/2)], 'y':[...], 's':[...]}."""
    u, v, m = _sym_6js()
    cnt = Counter()
    for j in u + v + m:
        for tr in _triads(j):
            cnt[tuple(sorted(tr))] += 1
    plan = {"x": [], "y": [], "s": []}
    for tr, mult in sorted(cnt.items()):
        if mult % 2:
            raise AssertionError(f"odd multiplicity {mult} for triad type {tr}: square roots do not cancel")
        hx = any(s.startswith("x") for s in tr)
        hy = any(s.startswith("y") for s in tr)
        if hx and hy:
            raise AssertionError(f"triad type {tr} mixes x and y")
        plan["x" if hx else "y" if hy else "s"].append((tr, mult // 2))
    return plan


# ---------------------------------------------------------------------------------------------------------
# the matrix R and the checks
# ---------------------------------------------------------------------------------------------------------


def _basis(k: int):
    """Admissible labellings (a,b,c) of T_min in lexicographic order (same as tvtorus.lattice.admissible_basis)."""
    out = []
    for a in range(k + 1):
        for b in range(k + 1):
            for c in range(k + 1):
                if _adm(a, b, c, k):
                    out.append((a, b, c))
    return out


def compute_R(k: int, K: KField | None = None, verbose: bool = False):
    """Return (K, basis, R, W): R = dict {(i,j): K-element} (i<=j stored, symmetric by construction is NOT assumed:
    both (i,j) and (j,i) are computed independently), W = list of K elements d_a d_b d_c."""
    m = k + 2
    K = K or KField(m)
    S = SixJ(K, k)
    basis = _basis(k)
    N = len(basis)
    plan = _triad_plan()
    u_sym, v_sym, m_sym = _sym_6js()
    L = range(k + 1)

    # 1/D^2 = sum-of-squares inverse, exact
    D2 = K.red(sum((K.dim(n) ** 2 for n in L), K.zero))
    invD2 = K.inv(D2)

    def val(sym, env):
        return tuple(env[s] if isinstance(s, str) else s for s in sym)

    def triad_factor(types, env):
        """prod Delta^2(triad)^(mult/2) over the given types, or None if some triad inadmissible."""
        out = K.one
        for tr, e in types:
            A, B, C = (env[s] for s in tr)
            if not _adm(A, B, C, k):
                return None
            d2 = S.delta2(A, B, C)
            for _ in range(e):
                out = K.red(out * d2)
        return out

    W = [K.red(K.dim(a) * K.dim(b) * K.dim(c)) for (a, b, c) in basis]
    acc: dict[tuple[int, int], fmpq_poly] = {}

    for t in L:
        for dd in itertools.product(L, repeat=3):
            sdict = {"t": t, "d0": dd[0], "d1": dd[1], "d2": dd[2]}
            ps = triad_factor(plan["s"], sdict)
            if ps is None:
                continue
            w_s = K.red(K.dim(t) * K.dim(dd[0]) * K.dim(dd[1]) * K.dim(dd[2]) * ps)
            # U_i(s): the two u-type 6j bodies times x-type triad factors
            Ui = {}
            for i, x in enumerate(basis):
                env = dict(sdict, x0=x[0], x1=x[1], x2=x[2])
                pf = triad_factor(plan["x"], env)
                if pf is None:
                    continue
                prod = pf
                ok = True
                for sym in u_sym:
                    bd = S.body(val(sym, env))
                    if bd is None or bd == 0:
                        ok = False
                        break
                    prod = K.red(prod * bd)
                if ok:
                    Ui[i] = prod
            Vj = {}
            for j, y in enumerate(basis):
                env = dict(sdict, y0=y[0], y1=y[1], y2=y[2])
                pf = triad_factor(plan["y"], env)
                if pf is None:
                    continue
                prod = K.red(pf * w_s)
                ok = True
                for sym in v_sym:
                    bd = S.body(val(sym, env))
                    if bd is None or bd == 0:
                        ok = False
                        break
                    prod = K.red(prod * bd)
                if ok:
                    Vj[j] = prod
            if not Ui or not Vj:
                continue
            # M-tables: Z1[x0, y1] (triangle (0,1,2)), Z2[x1, y0] (triangle (1,0,2))
            Z = []
            for tri_idx, (xl, yl) in enumerate((("x0", "y1"), ("x1", "y0"))):
                tab = {}
                sym = m_sym[tri_idx]
                for a in L:
                    for b in L:
                        env = dict(sdict)
                        env[xl] = a
                        env[yl] = b
                        bd = S.body(val(sym, env))
                        if bd is not None and bd != 0:
                            tab[(a, b)] = bd
                Z.append(tab)
            Z1, Z2 = Z
            for i, ui in Ui.items():
                xi = basis[i]
                for j, vj in Vj.items():
                    yj = basis[j]
                    z1 = Z1.get((xi[0], yj[1]))
                    if z1 is None:
                        continue
                    z2 = Z2.get((xi[1], yj[0]))
                    if z2 is None:
                        continue
                    term = K.red(K.red(ui * z1) * K.red(z2 * vj))
                    key = (i, j)
                    acc[key] = acc[key] + term if key in acc else term
        if verbose:
            print(f"  k={k}: t={t} done, {len(acc)} nonzero entries", flush=True)
    R = {key: K.red(v * invD2) for key, v in acc.items()}
    R = {key: v for key, v in R.items() if v != 0}
    return K, basis, R, W


def to_planes(K: KField, N: int, entries: dict):
    """Integer planes: returns (den, [fmpz_mat plane_0..plane_{deg-1}]) with  entries[(i,j)] = (1/den) sum_a plane_a[i,j] c^a."""
    den = 1
    for v in entries.values():
        den = math.lcm(den, int(v.denom()))
    planes = [[[0] * N for _ in range(N)] for _ in range(K.deg)]
    for (i, j), v in entries.items():
        sc = v * den
        for a, cf in enumerate(sc.coeffs()):
            assert int(cf.q) == 1
            planes[a][i][j] = int(cf.p)
    return den, [fmpz_mat(p) for p in planes]


def planes_mul(K: KField, A, B):
    """Product of two K-matrices given as integer planes (c-power coefficient matrices), reduced modulo Psi."""
    d = K.deg
    prod = [None] * (2 * d - 1)
    for a in range(d):
        for b in range(d):
            if A[a].is_zero() or B[b].is_zero():
                continue
            pm = A[a] * B[b]
            prod[a + b] = pm if prod[a + b] is None else prod[a + b] + pm
    N = A[0].nrows()
    zero = fmpz_mat(N, N)
    prod = [p if p is not None else zero for p in prod]
    # reduce: c^d = -sum_{r<d} psi_r c^r (psi monic integer)
    psi = [int(cf) for cf in K.psi.coeffs()]
    assert psi[d] == 1
    for e in range(2 * d - 2, d - 1, -1):
        top = prod[e]
        if top.is_zero():
            continue
        for r in range(d):
            if psi[r] != 0:
                prod[e - d + r] = prod[e - d + r] - psi[r] * top
        prod[e] = zero
    return prod[:d]


def planes_scale_diag(K: KField, A, Wd):
    """Right-multiply planes A by the diagonal K-matrix Wd (list of fmpq_poly with integer coefficients)."""
    N = A[0].nrows()
    d = K.deg
    # build W planes (integer) as diagonal matrices
    wp = [[[0] * N for _ in range(N)] for _ in range(d)]
    for i, w in enumerate(Wd):
        for a, cf in enumerate(w.coeffs()):
            assert int(cf.q) == 1
            wp[a][i][i] = int(cf.p)
    return planes_mul(K, A, [fmpz_mat(p) for p in wp])


def r_digest(K: KField, R: dict) -> str:
    """SHA-256 of a canonical text serialisation of R (sorted keys; coefficients as p/q), for the result file."""
    import hashlib

    h = hashlib.sha256()
    for (i, j) in sorted(R):
        h.update(f"{i},{j}:{';'.join(str(c) for c in R[(i, j)].coeffs())}\n".encode())
    return h.hexdigest()


def certify(k: int, verbose: bool = False) -> dict:
    """Run the exact certificate for one k (exact checks report False rather than raising)."""
    K, basis, R, W = compute_R(k, verbose=verbose)
    return check_R(k, K, basis, R, W)


def check_R(k: int, K: KField, basis, R: dict, W) -> dict:
    """Exact checks on a K-matrix R (dict of nonzero entries) and diagonal W: R = R^T, R W R = R, tr(RW) = (k+1)^2."""
    N = len(basis)
    d = K.deg
    den, Rp = to_planes(K, N, R)
    # symmetry: R = R^T exactly
    sym_ok = all((Rp[a] - Rp[a].transpose()).is_zero() for a in range(d))
    # RW R == R :  (Rp W Rp)/den^2 == Rp/den   <=>   Rp W Rp == den * Rp
    RW = planes_scale_diag(K, Rp, W)
    RWR = planes_mul(K, RW, Rp)
    idem_ok = all((RWR[a] - den * Rp[a]).is_zero() for a in range(d))
    # trace of RW (as K element) == (k+1)^2
    trace_planes = []
    for a in range(d):
        trace_planes.append(sum((int(RW[a][i, i]) for i in range(N)), 0))
    # RW planes are scaled by den: tr(RW) = (1/den) sum_a trace_planes[a] c^a
    expected = [(k + 1) ** 2 * den] + [0] * (d - 1)
    trace_ok = trace_planes == expected
    nnz = len(R)
    return {
        "k": k,
        "m": k + 2,
        "field_degree": d,
        "minpoly_coeffs_low_to_high": [int(c) for c in K.psi.coeffs()],
        "N": N,
        "nnz_R": nnz,
        "R_common_denominator_bits": int(den).bit_length(),
        "symmetric": bool(sym_ok),
        "idempotent": bool(idem_ok),
        "trace_equals_(k+1)^2": bool(trace_ok),
        "rank": (k + 1) ** 2 if (idem_ok and trace_ok) else None,
        "R_sha256": r_digest(K, R),
        "_K": K, "_basis": basis, "_R": R, "_W": W,
    }


def compare_with_float(res: dict, k: int) -> float:
    """Max |P_float_ij - s_i s_j sigma(R_ij)| where P_float is tvtorus.projectors' matrix and sigma the standard
    embedding c -> 2cos(pi/m); ties the exact R to the repository's floating-point projector."""
    import numpy as np
    from tvtorus.lattice import admissible_basis, minimal_torus
    from tvtorus.projectors import cylinder_projector

    K, basis, R, W = res["_K"], res["_basis"], res["_R"], res["_W"]
    assert [tuple(b) for b in admissible_basis(minimal_torus(), k)] == basis
    P = np.asarray(cylinder_projector(minimal_torus(), k))
    N = len(basis)
    s = np.array([math.sqrt(float(K.to_float(w, 30))) for w in W])
    Pex = np.zeros((N, N))
    for (i, j), v in R.items():
        Pex[i, j] = s[i] * s[j] * float(K.to_float(v, 30))
    return float(np.abs(P - Pex).max())
