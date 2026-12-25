"""Exact check of the TV-gauge Biedenharn-Elliott (2-3) identity up to symmetry (issue #38; extends M-005 / issue #17).

Identity (TV-BE), points a,b,c,d,e, nine labels on all edges except de, tau = i^{-sum j} * sixj (``exact_k.Tet``):

    tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde].

Symmetry reduction.  Write Phi_L(x), Phi_R(x) for the two sides as functions of the label 9-tuple
x = (ab, ac, bc, ad, bd, cd, ae, be, ce).  By tetrahedral symmetry (S) of tau (exact for k <= 18, results/m008_exact.json) a
tetrahedron amplitude depends only on the labelled tetrahedron, so for sigma in S3 (permuting a,b,c) x Z2 (swapping d,e)
Phi_L and Phi_R are invariant under the induced permutation of the nine labels (the left side is a product of the two
tetrahedra on abc+d, abc+e, the right side a sum, over the label of de, of the product of the three tetrahedra on
de + {ab, bc, ac}).  Hence Phi_L(x) = Phi_R(x) holds for all x in an orbit iff it holds for one representative.
``orbit_representatives`` yields one representative per orbit with the orbit size, so that
sum of sizes = the full count of tuples (checked against the full enumeration for k <= 12 in the committed results).
"""
from __future__ import annotations

import itertools

from .exact_k import KField, Tet, product, reduce_faces, real_sign

# label order: 0 ab, 1 ac, 2 bc, 3 ad, 4 bd, 5 cd, 6 ae, 7 be, 8 ce
_EDGE = {"ab": 0, "ac": 1, "bc": 2, "ad": 3, "bd": 4, "cd": 5, "ae": 6, "be": 7, "ce": 8}


def _perm_of_points(sigma):
    """sigma: dict point -> point on {a,b,c,d,e}; induced permutation of the nine label slots."""
    inv = {}
    for name, idx in _EDGE.items():
        u, v = sigma[name[0]], sigma[name[1]]
        key = "".join(sorted((u, v)))
        inv[idx] = _EDGE[key]
    return tuple(inv[i] for i in range(9))


def symmetry_perms():
    perms = []
    for abc in itertools.permutations("abc"):
        for de in (("d", "e"), ("e", "d")):
            sigma = dict(zip("abc", abc))
            sigma["d"], sigma["e"] = de
            perms.append(_perm_of_points(sigma))
    if len(set(perms)) != 12:
        raise RuntimeError("symmetry group does not have 12 elements")
    return perms


PERMS = symmetry_perms()


def image(x, p):
    """Label tuple y with y[p[i]] = x[i] (relabelling points moves label i to slot p[i])."""
    y = [0] * 9
    for i in range(9):
        y[p[i]] = x[i]
    return tuple(y)


def orbit_of(x):
    return {image(x, p) for p in PERMS}


def tuples_six_faces(k):
    """All label 9-tuples (ab,ac,bc,ad,bd,cd,ae,be,ce) in 0..k for which the six faces abd, abe, bcd, bce, acd, ace are admissible
    (the same set as scripts/verify_m005_local_exact.check_BE), in lexicographic order of loop nesting."""
    L = range(k + 1)

    def adm(a, b, c):
        return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k

    for ab in L:
        for ac in L:
            for ad in L:
                for bd in L:
                    if not adm(ab, ad, bd):
                        continue
                    for cd in L:
                        if not adm(ac, ad, cd):
                            continue
                        for bc in L:
                            if not adm(bc, bd, cd):
                                continue
                            for ae in L:
                                for be in L:
                                    if not adm(ab, ae, be):
                                        continue
                                    for ce in L:
                                        if adm(bc, be, ce) and adm(ac, ae, ce):
                                            yield (ab, ac, bc, ad, bd, cd, ae, be, ce)


def orbit_representatives(k):
    """Yield (x, orbit_size) with x the lexicographically smallest element of its orbit."""
    for x in tuples_six_faces(k):
        imgs = {image(x, p) for p in PERMS}
        if x == min(imgs):
            yield x, len(imgs)


def be_instance(F: KField, x):
    """(lhs, rhs) in K_k of (TV-BE) for the label tuple x, after removing the common phase and radical part; None if both sides
    vanish identically by inadmissibility.  Raises AssertionError if radical parts or phases are not comparable."""
    ab, ac, bc, ad, bd, cd, ae, be, ce = x
    lhs = None
    if F.adm(ab, ac, bc) and F.adm(ab, ad, bd) and F.adm(ac, ad, cd) and F.adm(bc, bd, cd) \
            and F.adm(ab, ae, be) and F.adm(ac, ae, ce) and F.adm(bc, be, ce):
        lhs = product(F, [Tet(F, (ab, ac, bc, cd, bd, ad)), Tet(F, (ab, ac, bc, ce, be, ae))])
    terms = []
    adm = F.adm
    for r in range(F.k + 1):
        if not (adm(ad, ae, r) and adm(bd, be, r) and adm(cd, ce, r)):
            continue
        ts = [Tet(F, (ab, ad, bd, r, be, ae)), Tet(F, (bc, bd, cd, r, ce, be)), Tet(F, (ac, ad, cd, r, ce, ae))]
        terms.append((r, product(F, ts)))
    if lhs is None and not terms:
        return None
    if lhs is not None:
        ph0, fc0, coef0 = lhs
        el0, odd0 = reduce_faces(F, fc0)
        lhs_val = F.mul(coef0, el0)
    else:
        ph0 = odd0 = None
        lhs_val = F.zero
    total = F.zero
    for r, (ph, fc, coef) in terms:
        el, odd = reduce_faces(F, fc)
        if ph0 is None:
            ph0, odd0 = ph, odd
        if odd != odd0:
            raise RuntimeError("radical parts differ")
        term = F.mul(F.mul(coef, el), F.w2(r))
        total = total + (term if real_sign(ph - ph0) == 1 else -term)
    return F.red(lhs_val), F.red(total)


def check_BE_orbits(k, cache_cap=1_500_000, progress=None):
    """Exact (TV-BE) at level k on one representative per symmetry orbit.  Returns a result dict."""
    F = KField(k)
    reps = covered = nontrivial = bad = 0
    bad_examples = []
    for x, size in orbit_representatives(k):
        reps += 1
        covered += size
        if len(F._cT) > cache_cap:
            F._cT.clear()
        res = be_instance(F, x)
        if res is None:
            continue
        nontrivial += 1
        if not F.is_zero(res[0] - res[1]):
            bad += 1
            if len(bad_examples) < 5:
                bad_examples.append(x)
        if progress and reps % progress == 0:
            print(k, reps, flush=True)
    return {"k": k, "orbit_representatives": reps, "tuples_covered": covered, "nontrivial_representatives": nontrivial,
            "failures": bad, "failure_examples": bad_examples, "field_degree": F.deg}
