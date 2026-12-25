#!/usr/bin/env python
"""Exact checks for Math/Proofs/BE-specialisation.md, section 5a (issue #38).

Special value {a b x; b a 0}, the reduction of (BE-R) at r = 0, and the
orthogonality relations (O) (M-008) and (TV-O) (M-005) at level k.  Arithmetic
is that of check_be_specialisation.py: exact over Z[v]; "zero at v0" means a
positive Phi_{2(k+2)}-adic valuation.  All labels, k = 1..KMAX.

Usage: check_be_orthogonality.py OUT.json
Exit status 1 if a check fails or a negative control does not fail.
"""
import importlib.util
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

from tvtorus.provenance import write_result

_SPEC = importlib.util.spec_from_file_location(
    "check_be_specialisation", Path(__file__).resolve().with_name("check_be_specialisation.py"))
m = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(m)

KMAX = 8


def one(sign=1):
    return m.Val([m.Mono(sign)])


def check_special_value(labels_max, fails, counts):
    """D(abx) R{abx; ba0} = (-1)^{(a+b+x)/2} as an identity in Q(v)."""
    n = control = 0
    for a, b, x in itertools.product(range(labels_max + 1), repeat=3):
        if not m.tri(a, b, x):
            continue
        s = (a + b + x) // 2
        value = m.racah((a, b, x, b, a, 0)) * m.delta2(a, b, x)
        n += 1
        if not (value - one((-1) ** s)).is_zero():
            fails.append(("special", (a, b, x)))
        control += not (value - one()).is_zero()  # sign (-1)^s dropped
    counts["special_value"] = {"labels_max": labels_max, "triples": n,
                               "control_no_sign_detected": control}
    if control == 0:
        fails.append(("control", "special value without sign never failed"))


def check_level(k, fails, counts):
    h = k + 2
    c = Counter()
    for a, b, cc, d, p, q in itertools.product(range(k + 1), repeat=6):
        common = [(a, d, p), (cc, b, p), (a, d, q), (cc, b, q)]
        xs = [x for x in range(k + 1) if m.level(a, b, x, k) and m.level(cc, d, x, k)]
        admissible = all(m.level(*t, k) for t in common)
        if not admissible:
            # the repository symbols make every term 0, while delta_pq / [p+1] need not be:
            # the admissibility hypothesis of (O) is necessary
            c["inadmissible_tuples"] += 1
            c["inadmissible_with_p_equal_q"] += p == q
            continue
        c["admissible_tuples"] += 1
        c["admissible_p_ne_q"] += p != q
        # radicals of {abx;cdp}{abx;cdq}: D(abx) D(cdx) times an x-independent root
        core = {x: m.racah((a, b, x, cc, d, p)) * m.racah((a, b, x, cc, d, q))
                * m.delta2(a, b, x) * m.delta2(cc, d, x) for x in xs}
        lhs = m.total(core[x] * m.Mono().num(x + 1) for x in xs)
        wrong_weight = m.total(core.values())  # [x+1] replaced by 1
        # TV-O: w_x^2 = (-1)^x [x+1] and the two phases i^-(sum of labels)
        phase = {x: (-1) ** ((2 * (a + b + cc + d + x) + p + q) // 2) for x in xs}
        tv = m.total(core[x] * m.Mono(phase[x] * (-1) ** x).num(x + 1) for x in xs)
        no_x_sign = m.total(core[x] * m.Mono(phase[x]).num(x + 1) for x in xs)  # d_x for w_x^2
        if p == q:
            rest = m.Mono().num(p + 1).times(m.delta2(a, d, p)).times(m.delta2(cc, b, p))
            residuals = {"O": lhs * rest - one(), "TV-O": tv * rest - one((-1) ** p)}
            controls = {"unit_weight": wrong_weight * rest - one(),
                        "d_for_w2": no_x_sign * rest - one((-1) ** p)}
        else:
            residuals = {"O": lhs, "TV-O": tv}
            controls = {"unit_weight": wrong_weight, "d_for_w2": no_x_sign}
        for name, value in residuals.items():
            if value.ord(h) < 1:
                fails.append((name, k, (a, b, cc, d, p, q)))
        for name, value in controls.items():
            c["control_%s_detected" % name] += value.ord(h) < 1
        # reduction of (BE-R) at r = 0, e = a, f = b: the sign is that of section 5a
        if p == q:
            for x in xs:
                s9 = 2 * a + 2 * b + 2 * p + cc + d
                c["sign_cases"] += 1
                if ((s9 + x) // 2 + (a + b + x) // 2 - (a + b + cc + d) // 2 - p) % 2:
                    fails.append(("sign", k, (a, b, cc, d, p), x))
    counts["level_k%d" % k] = dict(c)


def main(out):
    fails, counts = [], {}
    check_special_value(12, fails, counts)
    for k in range(1, KMAX + 1):
        check_level(k, fails, counts)
    for name in ("control_unit_weight_detected", "control_d_for_w2_detected"):
        if not any(counts["level_k%d" % k].get(name) for k in range(1, KMAX + 1)):
            fails.append(("control", name))
    write_result(out, {"script": "scripts/check_be_orthogonality.py", "checks": counts,
                       "n_failures": len(fails), "first_failures": [repr(f) for f in fails[:10]]},
                 {"kmax": KMAX})
    print(json.dumps(counts, sort_keys=True))
    print("failures:", len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
