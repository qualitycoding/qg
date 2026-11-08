"""R5 adversarial check: can any alternative reading of the legacy Edge-Flip script reproduce the technical
note's Table 1 rows k = 3, 4, 6, 12?  Self-contained (own Racah formula in mpmath, no tvtorus, no legacy code).
Each variant changes one thing relative to calc-for-k-16.py; for each we report zero-mode count at several
thresholds and several gap definitions, and compare with the note's (zero modes, gap).
Usage: python research/spikes/sp05_r5_checks/variants.py > research/spikes/sp05_r5_checks/variants.out"""
import itertools, json, sys
import numpy as np
from mpmath import mp, mpf, sin, sqrt, pi

mp.dps = 40
TN = {3: (8, 0.252313), 4: (10, 0.165412), 6: (14, 0.086431), 12: (26, 0.024561), 16: (34, 0.010145)}


def build(k, theta_den=None, q_level=None, norm="sqrtdd", integer_spins=False, trunc_basis=True, sign=1):
    """Return H = 3I - sum_x F_x (float64) for the legacy construction with one modification.
    Labels n = 2j.  theta = pi/theta_den(k) at level q_level (default k)."""
    ql = k if q_level is None else q_level
    th = pi / (ql + 2) if theta_den is None else pi / theta_den(ql)
    qi = lambda n: sin(n * th) / sin(th)
    qf = [mpf(1)]
    for i in range(1, 4 * ql + 20):
        qf.append(qf[-1] * qi(i))

    def adm(a, b, c):  # twice-spins
        return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and (a + b + c <= 2 * k if trunc_basis else True)

    def tri(a, b, c):
        return sqrt(qf[(a + b - c) // 2] * qf[(a - b + c) // 2] * qf[(-a + b + c) // 2] / qf[(a + b + c) // 2 + 1])

    def sixj(j1, j2, j3, j4, j5, j6):  # twice-spins, Racah formula, no truncation break
        s = [(j1 + j2 + j3) // 2, (j1 + j5 + j6) // 2, (j4 + j2 + j6) // 2, (j4 + j5 + j3) // 2]
        m = [(j1 + j2 + j4 + j5) // 2, (j2 + j3 + j5 + j6) // 2, (j1 + j3 + j4 + j6) // 2]
        tot = mpf(0)
        for z in range(max(s), min(m) + 1):
            den = qf[z - s[0]] * qf[z - s[1]] * qf[z - s[2]] * qf[z - s[3]] * qf[m[0] - z] * qf[m[1] - z] * qf[m[2] - z]
            tot += (-1) ** z * qf[z + 1] / den
        return tri(j1, j2, j3) * tri(j1, j5, j6) * tri(j4, j2, j6) * tri(j4, j5, j3) * tot

    labels = range(0, k + 1, 2) if integer_spins else range(k + 1)
    if integer_spins:  # integer spins j = 0..k (n = 0,2,..,2k), a+b+c <= k in spin units
        labels = range(0, 2 * k + 1, 2)
    B = [t for t in itertools.product(labels, repeat=3) if adm(*t)]
    idx = {t: i for i, t in enumerate(B)}
    N = len(B)
    H = np.zeros((N, N))
    d = lambda n: qi(n + 1)
    for i, t in enumerate(B):
        H[i, i] += 3
        for e in range(3):
            o = [t[x] for x in range(3) if x != e]
            for new in labels:
                s = list(t); s[e] = new; s = tuple(s)
                if s not in idx:
                    continue
                v = sixj(o[0], o[1], t[e], o[0], o[1], new)
                if norm == "sqrtdd":
                    w = sqrt(d(t[e]) * d(new))
                elif norm == "none":
                    w = 1
                elif norm == "dnew":
                    w = d(new)
                elif norm == "dd_over":  # sqrt(d_a d_a') * sqrt? : use d_a d_a' / ... alternative: full dims product
                    w = d(t[e]) * d(new)
                H[i, idx[s]] -= sign * float(w * v)
    return N, H


def summarise(ev, k):
    e0 = ev[0]
    res = {}
    for thr in (1e-12, 1e-7, 1e-5, 1e-3, 1e-2):
        z = int((ev < thr).sum())
        g = float(ev[ev >= thr][0] - e0) if (ev >= thr).any() else None
        res[f"thr{thr:g}"] = (z, g)
    zt = 2 * (k + 1)
    res["ev[2(k+1)]-ev0"] = float(ev[zt] - e0) if len(ev) > zt else None
    res["ev[k+1]-ev0"] = float(ev[k + 1] - e0) if len(ev) > k + 1 else None
    pos = ev[ev > 1e-7]
    lv = np.unique(np.round(pos, 9))
    res["second_level"] = float(lv[1]) if len(lv) > 1 else None
    res["first_over_k"] = float(pos[0] / k) if len(pos) else None
    res["ev[k+1]-ev0 over k"] = float((ev[k + 1] - e0) / k) if len(ev) > k + 1 else None
    return res


variants = {
    "legacy": {},
    "theta=pi/k": {"theta_den": lambda l: l},
    "theta=pi/(k+1)": {"theta_den": lambda l: l + 1},
    "theta=2pi/(k+2) (q=e^{2pi i/(k+2)})": {"theta_den": lambda l: (l + 2) / 2},
    "q fixed at level 16, basis at k": {"q_level": 16},
    "no sqrt(d d') normalisation": {"norm": "none"},
    "weight d_a'": {"norm": "dnew"},
    "weight d_a d_a'": {"norm": "dd_over"},
    "integer spins only (j=0..k)": {"integer_spins": True},
    "H = 3I + sum F (sign flip)": {"sign": -1},
}

out = {}
for name, kw in variants.items():
    out[name] = {}
    print(f"\n=== {name}")
    for k in (3, 4, 6, 12):
        if k == 12 and name not in ("legacy", "q fixed at level 16, basis at k", "theta=pi/(k+1)", "no sqrt(d d') normalisation"):
            continue
        try:
            N, H = build(k, **kw)
        except Exception as ex:  # e.g. zero divisions for theta=pi/k at labels near k
            print(f"k={k}: build failed: {type(ex).__name__}: {ex}")
            out[name][k] = {"error": str(ex)}
            continue
        ev = np.linalg.eigvalsh((H + H.T) / 2)
        asym = float(abs(H - H.T).max())
        s = summarise(ev, k)
        out[name][k] = {"N": N, "asym": asym, **{kk: v for kk, v in s.items()}}
        hits = [kk for kk, v in s.items() if isinstance(v, tuple) and v[1] is not None and abs(v[1] - TN[k][1]) < 5e-6]
        hits += [kk for kk, v in s.items() if isinstance(v, float) and abs(v - TN[k][1]) < 5e-6]
        print(f"k={k} N={N} asym={asym:.1e} TN=(zero {TN[k][0]}, gap {TN[k][1]})  "
              + " ".join(f"{kk}:{v if not isinstance(v, tuple) else (v[0], None if v[1] is None else round(v[1], 6))}"
                         if not isinstance(v, float) else f"{kk}:{v:.6f}" for kk, v in s.items())
              + f"  MATCH:{hits}")
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", "w"), indent=1, default=str)
