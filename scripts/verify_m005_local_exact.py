#!/usr/bin/env python3
"""Exact verification, in K_k = Q(2cos(pi/(k+2))), of the local identities used in Math/Proofs/M-005-commuting-tents.md.

tau(j) = i^{-(j1+...+j6)} * sixj(j)  (the TV tetrahedron amplitude of D-004), w_n^2 = (-1)^n d_n.

 (TV-BE)  2-3 move.  For labels on the 9 edges of five points a,b,c,d,e other than de:
            tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde]      (r = label of de)
          for ALL 9-tuples of labels in 0..k (both sides vanish together unless an admissibility pattern allows them).
 (TV-O)   bubble.  For a,b,c,d and f,g with (a,d,f),(c,b,f),(a,d,g),(c,b,g) admissible:
            sum_x w_x^2 tau(a,b,x;c,d,f) tau(a,b,x;c,d,g) = delta_fg / w_f^2.
 (FUS)    sum_{t,u} w_t^2 w_u^2 N_{tu}^r = D^2 w_r^2   (N = SU(2)_k fusion multiplicity = admissibility of (t,u,r)).
 (BE-R)   Racah form of the Biedenharn-Elliott identity for the repository's 6j (the form that the literature states):
            sum_x (-1)^{(S9+x)/2} d_x {a b x; c d p}{c d x; e f q}{e f x; b a r} = {q p r; a e d}{q p r; b f c},
          S9 = a+b+c+d+e+f+p+q+r (twice-spin labels).  (TV-BE) is (BE-R) times a phase; the phase relation is Lemma S of the note.
 (PH)     Lemma S (phase conversion BE-R <-> TV-BE), verified exhaustively over residues mod 4 of the 10 labels subject to
          the parity conditions of the admissible triads.

No square root is evaluated: each side is written as (phase) * (radical part) * (element of K_k); the radical parts (faces of odd
multiplicity) are asserted to coincide and the K_k coefficients are compared exactly.

Usage: verify_m005_local_exact.py KMAX_BE KMAX_O [OUT.json]
"""
import itertools
import sys
import time

import flint

from tvtorus.provenance import write_result
from tvtorus.exact_k import KField, Tet, product, reduce_faces, real_sign, try_tet


def be_instance(F, lab):
    """lab: dict with keys ab ac bc ad bd cd ae be ce.  Returns (lhs, rhs) as K_k elements after removing the common
    phase of the lhs and the common radical part; raises AssertionError on a radical/phase mismatch."""
    ab, ac, bc, ad, bd, cd, ae, be, ce = (lab[x] for x in "ab ac bc ad bd cd ae be ce".split())
    lhs = None
    try:
        t1 = Tet(F, (ab, ac, bc, cd, bd, ad))
        t2 = Tet(F, (ab, ac, bc, ce, be, ae))
        lhs = product(F, [t1, t2])
    except ValueError:
        lhs = None
    terms = []
    for r in range(F.k + 1):
        try:
            ts = [
                Tet(F, (ab, ad, bd, r, be, ae)),
                Tet(F, (bc, bd, cd, r, ce, be)),
                Tet(F, (ac, ad, cd, r, ce, ae)),
            ]
        except ValueError:
            continue
        terms.append((r, product(F, ts)))
    if lhs is None and not terms:
        return None
    # reference phase and radical
    if lhs is not None:
        ph0, fc0, coef0 = lhs
        el0, odd0 = reduce_faces(F, fc0)
        lhs_val = F.mul(coef0, el0)
    else:
        ph0 = None
        odd0 = None
        lhs_val = F.zero
    total = F.zero
    for r, (ph, fc, coef) in terms:
        el, odd = reduce_faces(F, fc)
        if ph0 is None:
            ph0, odd0 = ph, odd
        assert odd == odd0, "radical parts differ"
        s = real_sign(ph - ph0)
        term = F.mul(F.mul(F.mul(coef, el), F.w2(r)), F.one)
        total = total + (term if s == 1 else -term)
    return F.red(lhs_val), F.red(total)


def check_BE(k):
    F = KField(k)
    L = range(k + 1)
    adm = F.adm
    n = 0
    nz = 0
    bad = 0
    # six faces common to every nonzero term: abd, abe, bcd, bce, acd, ace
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
                                        if not (adm(bc, be, ce) and adm(ac, ae, ce)):
                                            continue
                                        lab = dict(ab=ab, ac=ac, bc=bc, ad=ad, bd=bd, cd=cd, ae=ae, be=be, ce=ce)
                                        n += 1
                                        res = be_instance(F, lab)
                                        if res is None:
                                            continue
                                        nz += 1
                                        if not F.is_zero(res[0] - res[1]):
                                            bad += 1
    return {"k": k, "tuples_with_six_common_faces": n, "nontrivial_instances": nz, "failures": bad}


def check_O(k):
    F = KField(k)
    L = range(k + 1)
    n = 0
    bad = 0
    for a, b, c, d in itertools.product(L, repeat=4):
        fs = [f for f in L if F.adm(a, d, f) and F.adm(c, b, f)]
        xs = [x for x in L if F.adm(a, b, x) and F.adm(c, d, x)]
        for f in fs:
            for g in fs:
                if g < f:
                    continue
                n += 1
                tot = F.zero
                odd_ref = None
                ph_ref = None
                for x in xs:
                    tf = try_tet(F, (a, b, x, c, d, f))
                    tg = try_tet(F, (a, b, x, c, d, g))
                    if tf is None or tg is None:
                        continue
                    ph, fc, coef = product(F, [tf, tg])
                    el, odd = reduce_faces(F, fc)
                    if ph_ref is None:
                        ph_ref, odd_ref = ph, odd
                    assert odd == odd_ref
                    s = real_sign(ph - ph_ref)
                    term = F.mul(F.mul(coef, el), F.w2(x))
                    tot = tot + (term if s == 1 else -term)
                tot = F.red(tot)
                if f != g:
                    if not F.is_zero(tot):
                        bad += 1
                else:
                    # f == g: no radical part; the sum equals i^{ph_ref} * tot and must equal 1/w_f^2
                    if ph_ref is None:
                        bad += 1
                        continue
                    assert odd_ref == frozenset()
                    val = tot if real_sign(ph_ref) == 1 else -tot
                    if not F.is_zero(val - F.inv(F.w2(f))):
                        bad += 1
    return {"k": k, "pairs": n, "failures": bad}


def check_FUS(k):
    F = KField(k)
    L = range(k + 1)
    bad = 0
    for r in L:
        s = F.zero
        for t in L:
            for u in L:
                if F.adm(t, u, r):
                    s = s + F.mul(F.w2(t), F.w2(u))
        if not F.is_zero(F.red(s) - F.mul(F.D2, F.w2(r))):
            bad += 1
    return {"k": k, "failures": bad}


def check_PH():
    """Lemma S (phase conversion between (BE-R) and (TV-BE)).  With S_L, S_R(r) the sums of the twelve, respectively
    eighteen, labels of the two, respectively three, tetrahedra, (TV-BE) is (BE-R) iff for every nonzero term
         (-1)^{(S9 + r)/2} = (-1)^r i^{S_L - S_R(r)},          S9 = ab+ac+bc+ad+bd+cd+ae+be+ce.
    Both sides depend on the labels only mod 4; the admissibility parity conditions (all ten faces of the five points have even
    label sum) depend only on the labels mod 2.  Checked for all 4^10 residue patterns satisfying them."""
    ok = True
    n = 0
    for ab, ac, bc, ad, bd, cd, ae, be, ce, r in itertools.product(range(4), repeat=10):
        fcs = [(ab, ac, bc), (ab, ad, bd), (ac, ad, cd), (bc, bd, cd), (ab, ae, be), (ac, ae, ce), (bc, be, ce),
               (ad, ae, r), (bd, be, r), (cd, ce, r)]
        if any(sum(f) % 2 for f in fcs):
            continue
        n += 1
        SL = (ab + ac + bc + cd + bd + ad) + (ab + ac + bc + ce + be + ae)
        SR = (ab + ad + bd + r + be + ae) + (bc + bd + cd + r + ce + be) + (ac + ad + cd + r + ce + ae)
        S9 = ab + ac + bc + ad + bd + cd + ae + be + ce
        if (S9 + r) % 2:
            ok = False
            break
        lhs = (-1) ** (((S9 + r) // 2) % 2)
        rel = (SL - SR) % 4
        if rel % 2:
            ok = False
            break
        rhs = (-1) ** (r % 2) * (1 if rel == 0 else -1)
        if lhs != rhs:
            ok = False
            break
    return {"residue_patterns_checked": n, "ok": ok}


if __name__ == "__main__":
    kbe = int(sys.argv[1])
    ko = int(sys.argv[2])
    outp = sys.argv[3] if len(sys.argv) > 3 else None
    doc = {"BE": [], "O": [], "FUS": []}
    for k in range(1, max(kbe, ko) + 1):
        t0 = time.time()
        if k <= kbe:
            r = check_BE(k)
            r["seconds"] = round(time.time() - t0, 1)
            doc["BE"].append(r)
            print("BE", r, flush=True)
        t0 = time.time()
        if k <= ko:
            r = check_O(k)
            r["seconds"] = round(time.time() - t0, 1)
            doc["O"].append(r)
            print("O", r, flush=True)
            r = check_FUS(k)
            doc["FUS"].append(r)
            print("FUS", r, flush=True)
    doc["PH"] = check_PH()
    print("PH", doc["PH"])
    doc["python_flint"] = flint.__version__
    doc["all_ok"] = (
        all(r["failures"] == 0 for r in doc["BE"])
        and all(r["failures"] == 0 for r in doc["O"])
        and all(r["failures"] == 0 for r in doc["FUS"])
        and doc["PH"]["ok"]
    )
    print("all_ok", doc["all_ok"])
    if outp:
        write_result(outp, doc, {"kmax_BE": kbe, "kmax_O": ko})
