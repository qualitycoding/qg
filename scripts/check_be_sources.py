#!/usr/bin/env python3
"""Floating-point and symbolic checks of the source forms of the Biedenharn-Elliott (BE) identity against the repository's 6j
(issue #38; Math/Proofs/BE-gauge.md).  Twice-spin labels throughout (spins j = label/2).

 (DG)   Dittrich-Geiller arXiv:1604.05195 (3.9f) with F from (A8):
          sum_n F^{ijm}_{kln} F^{pql}_{nir} F^{rqn}_{kjs} = F^{ijm}_{spr} F^{pql}_{kms},   F^{ijm}_{kln} = (-1)^{i+j+k+l} sqrt(d_m d_n) {i j m; k l n}.
 (DG6)  its 6j form after cancelling the radicals (derived in BE-gauge.md section 2):
          sum_n (-1)^{S10/2} d_n {i j m; k l n}{p q l; n i r}{r q n; k j s} = {i j m; s p r}{p q l; k m s},  S10 = sum of all ten twice-spins.
 (TW)   Taylor-Woodward arXiv:math/0305113 eq. (5) (spins j_ab, 1 <= a < b <= 5, z = sum of the ten spins):
          {j23 j34 j24; j14 j12 j13}{j23 j34 j24; j45 j25 j35} = sum_{j15} (-1)^z [2 j15 + 1] {j13 j34 j14; j45 j15 j35}{j12 j24 j14; j45 j15 j25}{j12 j23 j13; j35 j15 j25}.
 (BER)  the form (BE-R) of M-005: sum_x (-1)^{(S9+x)/2} d_x {a b x; c d p}{c d x; e f q}{e f x; b a r} = {q p r; a e d}{q p r; b f c}.
 (TV)   (TV-BE) in float: tau = i^{-sum j} sixj, w_r^2 = (-1)^r d_r.
Every form is evaluated on ALL label tuples (all nine free labels in 0..k whose six common faces are admissible; if one of these is
inadmissible both sides vanish identically) for k = 1..KMAX.  The exact verification is in scripts/verify_be_orbits.py.
Also checked symbolically: the label bijections between the forms (as bijections of the sets of four faces of each 6j).

Usage: check_be_sources.py KMAX OUT.json
"""
import itertools
import math
import sys
from collections import Counter
from functools import lru_cache

import flint  # noqa: F401  (recorded in provenance only)

from tvtorus.provenance import write_result
from tvtorus.qgroup import SU2k


def faces(j1, j2, j3, j4, j5, j6):
    return frozenset(frozenset(t) for t in ((j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)))


DG_L = [("i", "j", "m", "k", "l", "n"), ("p", "q", "l", "n", "i", "r"), ("r", "q", "n", "k", "j", "s")]
DG_R = [("i", "j", "m", "s", "p", "r"), ("p", "q", "l", "k", "m", "s")]
TW_L = [("j13", "j34", "j14", "j45", "j15", "j35"), ("j12", "j24", "j14", "j45", "j15", "j25"), ("j12", "j23", "j13", "j35", "j15", "j25")]
TW_R = [("j23", "j34", "j24", "j14", "j12", "j13"), ("j23", "j34", "j24", "j45", "j25", "j35")]
BER_L = [("a", "b", "x", "c", "d", "p"), ("c", "d", "x", "e", "f", "q"), ("e", "f", "x", "b", "a", "r")]
BER_R = [("q", "p", "r", "a", "e", "d"), ("q", "p", "r", "b", "f", "c")]
TV_L = [("ab", "ad", "bd", "r", "be", "ae"), ("bc", "bd", "cd", "r", "ce", "be"), ("ac", "ad", "cd", "r", "ce", "ae")]
TV_R = [("ab", "ac", "bc", "cd", "bd", "ad"), ("ab", "ac", "bc", "ce", "be", "ae")]


# Figure 4 of TW with the RAW change-of-basis coefficient M(a b x; c t y) = 6j_0 of p. 8 (BE-gauge.md section 5.4), summed label j24.
RAW_PAIR = [("j12", "j23", "j13", "j35", "j15", "j25"), ("j13", "j34", "j14", "j45", "j15", "j35")]
RAW_SUM = [("j23", "j34", "j24", "j45", "j25", "j35"), ("j12", "j24", "j14", "j45", "j15", "j25"), ("j12", "j23", "j13", "j34", "j14", "j24")]


def raw_pentagon_bookkeeping():
    """Exact check of the substitution of the p. 8 definition into the raw pentagon: with f = sqrt|theta|, symmetric,
    M(a b x; c t y) = (-1)^{a+b+c+t} d_x f(bcy) f(ayt) / (f(abx) f(xct)) S{a b x; c t y}.  Returns True if every term of both sides
    carries the same f factors, d's differ by d_{j24} alone and the signs differ by (-1)^z, z the sum of the ten spins."""
    def weight(term):
        fs, ds, signs = Counter(), Counter(), Counter()
        for a, b, x, c, t, y in term:
            fs.update(frozenset(u) for u in ((b, c, y), (a, y, t)))
            fs.subtract(frozenset(u) for u in ((a, b, x), (x, c, t)))
            ds[x] += 1
            signs.update((a, b, c, t))
        return fs, ds, signs

    lf, ld, ls = weight(RAW_PAIR)
    rf, rd, rs = weight(RAW_SUM)
    same_f = all(lf[u] == rf[u] for u in set(lf) | set(rf))
    d_ratio = all(rd[x] - ld[x] == (1 if x == "j24" else 0) for x in set(ld) | set(rd))
    # spin sums: (signs_R - signs_L) - z must be twice the face sum j13 + j15 + j35
    z = Counter(["j12", "j13", "j14", "j15", "j23", "j24", "j25", "j34", "j35", "j45"])
    rest = {x: rs[x] - ls[x] - z[x] for x in set(ls) | set(rs) | set(z)}
    sign_ok = {x: v for x, v in rest.items() if v} == {"j13": -2, "j15": -2, "j35": -2}
    return same_f and d_ratio and sign_ok


# The label maps quoted in BE-gauge.md section 2 (source letter -> BE-R letter), verified directly in run().
STATED = {
    "DG": dict(zip("ijklmpqrsn", "adcbprfeqx")),
    "TW": {"j12": "a", "j13": "d", "j14": "e", "j23": "p", "j24": "r", "j25": "b", "j34": "q", "j35": "c", "j45": "f", "j15": "x"},
    "RAW": {"j12": "a", "j13": "p", "j14": "b", "j15": "r", "j23": "d", "j25": "e", "j34": "c", "j35": "q", "j45": "f", "j24": "x"},
}


def require(cond, what):
    """Explicit check: unlike ``assert`` it also runs under ``python -O``."""
    if not cond:
        raise RuntimeError(f"check failed: {what}")


def maps_faces(m, src_L, src_R):
    def img(side):
        return sorted(tuple(sorted(tuple(sorted(f)) for f in faces(*[m[x] for x in t]))) for t in side)

    def tgt(side):
        return sorted(tuple(sorted(tuple(sorted(f)) for f in faces(*t))) for t in side)

    return img(src_L) == tgt(BER_L) and img(src_R) == tgt(BER_R)


def find_bijections(src_L, src_R, s_src, tgt_L, tgt_R, s_tgt):
    sl = sorted({x for t in src_L + src_R for x in t} - {s_src})
    tl = sorted({x for t in tgt_L + tgt_R for x in t} - {s_tgt})
    TL = {faces(*t) for t in tgt_L}
    TR = {faces(*t) for t in tgt_R}
    out = []
    for perm in itertools.permutations(tl):
        m = dict(zip(sl, perm))
        m[s_src] = s_tgt
        if {faces(*[m[x] for x in t]) for t in src_L} == TL and {faces(*[m[x] for x in t]) for t in src_R} == TR:
            out.append(m)
    return out


def run(kmax):
    out = {"bijections": {}, "float_checks": []}
    forms = {"DG": (DG_L, DG_R, "n"), "TW": (TW_L, TW_R, "j15"), "TV": (TV_L, TV_R, "r")}
    for name, (L, R, s) in forms.items():
        bs = find_bijections(L, R, s, BER_L, BER_R, "x")
        out["bijections"][name + "_to_BER"] = {"count": len(bs), "example": bs[0] if bs else None}
        require(bs, f"face bijection {name} -> BER")
    require(maps_faces(STATED["DG"], DG_L, DG_R) and maps_faces(STATED["TW"], TW_L, TW_R), "stated maps of section 2")
    out["bijections"]["stated_maps_of_BE-gauge_section_2_verified"] = True
    bookkeeping = raw_pentagon_bookkeeping()
    require(bookkeeping, "raw pentagon bookkeeping (section 5.4)")
    require(maps_faces(STATED["RAW"], RAW_SUM, RAW_PAIR), "stated relabelling of section 5.4")
    raw = find_bijections(RAW_SUM, RAW_PAIR, "j24", BER_L, BER_R, "x")
    require(raw, "face bijection raw pentagon -> BER")
    out["bijections"]["raw_pentagon_section_5.4_to_BER"] = {"count": len(raw), "example": raw[0], "bookkeeping_verified": bookkeeping}
    # the TV points (d,a,b,c,e) = Taylor-Woodward points (1,2,3,4,5)
    tvtw = {"ab": "j23", "ac": "j24", "bc": "j34", "ad": "j12", "bd": "j13", "cd": "j14", "ae": "j25", "be": "j35", "ce": "j45", "r": "j15"}
    require({faces(*[tvtw[x] for x in t]) for t in TV_L} == {faces(*t) for t in TW_L}, "TV is TW, side L")
    require({faces(*[tvtw[x] for x in t]) for t in TV_R} == {faces(*t) for t in TW_R}, "TV is TW, side R")
    out["bijections"]["TV_is_TW_with_points_d,a,b,c,e=1,2,3,4,5"] = True

    for k in range(1, kmax + 1):
        G = SU2k(k)
        L = G.labels
        sj = lru_cache(maxsize=None)(G.sixj)
        d = [G.dim(n) for n in L]
        adm = G.admissible
        stats = {"k": k, "tuples": 0}
        worst = {"DG": 0.0, "DG6": 0.0, "TW": 0.0, "BER": 0.0, "TV": 0.0}
        nonvac = {"max_abs_rhs_BER": 0.0, "negative_control_BER_without_sign_max_abs_diff": 0.0,
                  "negative_control_TV_no_phase_max_abs_diff": 0.0, "negative_control_TV_no_sign_r_max_abs_diff": 0.0,
                  "control_TV_conjugate_phase_max_abs_diff (NOT a failing control: identity is conjugation-invariant)": 0.0}

        def F(I, J, M, K, Q, N):
            if (I + J + K + Q) % 2:
                return 0.0
            return (-1) ** ((I + J + K + Q) // 2) * math.sqrt(d[M] * d[N]) * sj(I, J, M, K, Q, N)

        # nine free labels of the DG form: i j m k l p q r s; six n-free faces ijm klm pql pir rjs kqs
        for i, j, m in itertools.product(L, repeat=3):
            if not adm(i, j, m):
                continue
            for kk, l in itertools.product(L, repeat=2):
                if not adm(kk, l, m):
                    continue
                for p, q in itertools.product(L, repeat=2):
                    if not adm(p, q, l):
                        continue
                    for r in L:
                        if not adm(p, i, r):
                            continue
                        for s in L:
                            if not (adm(r, j, s) and adm(kk, q, s)):
                                continue
                            stats["tuples"] += 1
                            S9 = i + j + m + kk + l + p + q + r + s
                            lhs = rhs = lhs6 = 0.0
                            for n in L:
                                lhs += F(i, j, m, kk, l, n) * F(p, q, l, n, i, r) * F(r, q, n, kk, j, s)
                                if (S9 + n) % 2 == 0:
                                    lhs6 += (-1) ** ((S9 + n) // 2) * d[n] * sj(i, j, m, kk, l, n) * sj(p, q, l, n, i, r) * sj(r, q, n, kk, j, s)
                            rhs = F(i, j, m, s, p, r) * F(p, q, l, kk, m, s)
                            rhs6 = sj(i, j, m, s, p, r) * sj(p, q, l, kk, m, s)
                            worst["DG"] = max(worst["DG"], abs(lhs - rhs))
                            worst["DG6"] = max(worst["DG6"], abs(lhs6 - rhs6))
                            # the same instance in the letters of BE-R, Taylor-Woodward and TV-BE through the face bijections
                            mp = out["bijections"]["DG_to_BER"]["example"]  # DG letter -> BER letter
                            lab = {mp[x]: v for x, v in zip("ijmklpqrs", (i, j, m, kk, l, p, q, r, s))}
                            a, b, c, dd, e, f, pp, qq, rr = (lab[x] for x in "abcdefpqr")
                            S9b = a + b + c + dd + e + f + pp + qq + rr
                            lb = sum((-1) ** ((S9b + x) // 2) * d[x] * sj(a, b, x, c, dd, pp) * sj(c, dd, x, e, f, qq) * sj(e, f, x, b, a, rr)
                                     for x in L if (S9b + x) % 2 == 0)
                            rb = sj(qq, pp, rr, a, e, dd) * sj(qq, pp, rr, b, f, c)
                            worst["BER"] = max(worst["BER"], abs(lb - rb))
                            nonvac["max_abs_rhs_BER"] = max(nonvac["max_abs_rhs_BER"], abs(rb))
                            lb_nosign = sum(d[x] * sj(a, b, x, c, dd, pp) * sj(c, dd, x, e, f, qq) * sj(e, f, x, b, a, rr)
                                            for x in L if (S9b + x) % 2 == 0)
                            nonvac["negative_control_BER_without_sign_max_abs_diff"] = max(
                                nonvac["negative_control_BER_without_sign_max_abs_diff"], abs(lb_nosign - rb))
                            # (TW): letters j_ab; use the DG -> BER and TV -> BER maps to transport the labels
                            mt = out["bijections"]["TW_to_BER"]["example"]  # TW letter -> BER letter
                            t = {u: lab[mt[u]] for u in mt if u != "j15"}
                            z2 = sum(t.values())
                            tw_rhs = 0.0
                            for x in L:
                                if (z2 + x) % 2:
                                    continue
                                tw_rhs += (-1) ** ((z2 + x) // 2) * d[x] * sj(t["j13"], t["j34"], t["j14"], t["j45"], x, t["j35"]) * sj(
                                    t["j12"], t["j24"], t["j14"], t["j45"], x, t["j25"]) * sj(t["j12"], t["j23"], t["j13"], t["j35"], x, t["j25"])
                            tw_lhs = sj(t["j23"], t["j34"], t["j24"], t["j14"], t["j12"], t["j13"]) * sj(t["j23"], t["j34"], t["j24"], t["j45"], t["j25"], t["j35"])
                            worst["TW"] = max(worst["TW"], abs(tw_lhs - tw_rhs))
                            # (TV): tau = i^{-S} sixj, in float with complex numbers
                            mv = out["bijections"]["TV_to_BER"]["example"]  # TV letter -> BER letter
                            v = {u: lab[mv[u]] for u in mv if u != "r"}

                            def tau(*j):
                                return (1j) ** (-sum(j)) * sj(*j)

                            tl = tau(v["ab"], v["ac"], v["bc"], v["cd"], v["bd"], v["ad"]) * tau(v["ab"], v["ac"], v["bc"], v["ce"], v["be"], v["ae"])
                            tr = sum((-1) ** x * d[x] * tau(v["ab"], v["ad"], v["bd"], x, v["be"], v["ae"]) * tau(v["bc"], v["bd"], v["cd"], x, v["ce"], v["be"])
                                     * tau(v["ac"], v["ad"], v["cd"], x, v["ce"], v["ae"]) for x in L)
                            worst["TV"] = max(worst["TV"], abs(tl - tr))
                            # Controls.  The three that must fail: no phase, no (-1)^r in w_r^2, (BE-R) without (-1)^{(S9+x)/2} (above).
                            # Flipping i^{-Sum} to i^{+Sum} is complex conjugation of both sides and is NOT a failing control (recorded for the record).
                            def tau_np(*j):
                                return sj(*j)

                            def tau_cj(*j):
                                return (1j) ** (sum(j)) * sj(*j)

                            def tvdiff(tf, sg):
                                l_ = tf(v["ab"], v["ac"], v["bc"], v["cd"], v["bd"], v["ad"]) * tf(v["ab"], v["ac"], v["bc"], v["ce"], v["be"], v["ae"])
                                r_ = sum(sg(x) * d[x] * tf(v["ab"], v["ad"], v["bd"], x, v["be"], v["ae"]) * tf(v["bc"], v["bd"], v["cd"], x, v["ce"], v["be"])
                                         * tf(v["ac"], v["ad"], v["cd"], x, v["ce"], v["ae"]) for x in L)
                                return abs(l_ - r_)

                            kk_ = "negative_control_TV_no_phase_max_abs_diff"
                            nonvac[kk_] = max(nonvac[kk_], tvdiff(tau_np, lambda x: (-1) ** x))
                            kk_ = "negative_control_TV_no_sign_r_max_abs_diff"
                            nonvac[kk_] = max(nonvac[kk_], tvdiff(tau, lambda x: 1))
                            kk_ = "control_TV_conjugate_phase_max_abs_diff (NOT a failing control: identity is conjugation-invariant)"
                            nonvac[kk_] = max(nonvac[kk_], tvdiff(tau_cj, lambda x: (-1) ** x))
        stats.update({"max_abs_diff": worst, "nonvacuity": nonvac, "ok": all(w < 1e-9 for w in worst.values()) and all(nonvac[c] > 1e-3 for c in ("negative_control_BER_without_sign_max_abs_diff", "negative_control_TV_no_phase_max_abs_diff", "negative_control_TV_no_sign_r_max_abs_diff")) and nonvac["control_TV_conjugate_phase_max_abs_diff (NOT a failing control: identity is conjugation-invariant)"] < 1e-9})
        out["float_checks"].append(stats)
        print(stats, flush=True)
    out["all_ok"] = all(s["ok"] for s in out["float_checks"])
    return out


if __name__ == "__main__":
    kmax = int(sys.argv[1])
    doc = run(kmax)
    print("all_ok", doc["all_ok"])
    write_result(sys.argv[2], doc, {"kmax": kmax})
    sys.exit(0 if doc["all_ok"] else 1)
