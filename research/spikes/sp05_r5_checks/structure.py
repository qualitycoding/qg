"""R5 adversarial check of C-013, C-014, C-016, C-018, C-019, C-020, C-021 with a third, self-contained build of
F_a, F_b, F_c (own Racah formula in mpmath at 40 digits, no truncation break, labels n = 2j; shares neither
tvtorus nor legacy code).  Part 2: 50-digit eigenvalues of H_TN for k = 3, 4, 6 (mpmath.eigsy).
Usage: python research/spikes/sp05_r5_checks/structure.py > structure.out"""
import itertools, json, sys
import numpy as np
import mpmath
from mpmath import mp, mpf

def flips(k, dps=40, as_mp=False):
    mp.dps = dps
    th = mp.pi / (k + 2)
    qi = lambda n: mp.sin(n * th) / mp.sin(th)
    qf = [mpf(1)]
    for i in range(1, 3 * k + 10):
        qf.append(qf[-1] * qi(i))
    adm = lambda a, b, c: abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k
    tri = lambda a, b, c: mp.sqrt(qf[(a + b - c) // 2] * qf[(a - b + c) // 2] * qf[(-a + b + c) // 2] / qf[(a + b + c) // 2 + 1])
    def sixj(j1, j2, j3, j4, j5, j6):
        s = [(j1 + j2 + j3) // 2, (j1 + j5 + j6) // 2, (j4 + j2 + j6) // 2, (j4 + j5 + j3) // 2]
        m = [(j1 + j2 + j4 + j5) // 2, (j2 + j3 + j5 + j6) // 2, (j1 + j3 + j4 + j6) // 2]
        t = mpf(0)
        for z in range(max(s), min(m) + 1):
            t += (-1) ** z * qf[z + 1] / (qf[z - s[0]] * qf[z - s[1]] * qf[z - s[2]] * qf[z - s[3]] * qf[m[0] - z] * qf[m[1] - z] * qf[m[2] - z])
        return tri(j1, j2, j3) * tri(j1, j5, j6) * tri(j4, j2, j6) * tri(j4, j5, j3) * t
    B = [t for t in itertools.product(range(k + 1), repeat=3) if adm(*t)]
    idx = {t: i for i, t in enumerate(B)}; N = len(B)
    F = [mpmath.zeros(N, N) for _ in range(3)]
    for i, t in enumerate(B):
        for e in range(3):
            o = [t[x] for x in range(3) if x != e]
            for new in range(k + 1):
                s = list(t); s[e] = new; s = tuple(s)
                if s in idx:
                    F[e][i, idx[s]] = mp.sqrt(qi(t[e] + 1) * qi(new + 1)) * sixj(o[0], o[1], t[e], o[0], o[1], new)
    if as_mp:
        return B, F
    return B, [np.array(f.tolist(), dtype=float) for f in F]

out = {}
print("k N inv_err proj_err comm_min_pair comm_max S3 ker_eig ker_svd 2k+2 sep gap mult evmin evmax")
for k in range(1, 21):
    B, F = flips(k); N = len(B); I = np.eye(N)
    H = 3 * I - sum(F)
    ev = np.linalg.eigvalsh(H)
    inv = max(float(abs(f @ f - I).max()) for f in F)
    proj = min(float(abs(f @ f - f).max()) for f in F)
    comms = [float(abs(F[i] @ F[j] - F[j] @ F[i]).max()) for i, j in [(0, 1), (0, 2), (1, 2)]]
    idx = {t: i for i, t in enumerate(B)}; s3 = 0.0
    for p in itertools.permutations(range(3)):
        Pm = np.zeros((N, N))
        for i, t in enumerate(B): Pm[idx[tuple(t[p[x]] for x in range(3))], i] = 1
        s3 = max(s3, float(abs(Pm @ H - H @ Pm).max()))
    S = np.linalg.svd(np.vstack([I - f for f in F]), compute_uv=False)
    z = int((S < 1e-8).sum())
    sep = float(S[S >= 1e-8].min() / S[S < 1e-8].max()) if z and (S[S < 1e-8].max() > 0) else None
    kz = int((ev < 1e-8).sum()); pos = ev[ev > 1e-8]; g = float(pos[0]); mult = int((abs(ev - g) < 1e-9).sum())
    r = dict(N=N, inv=inv, proj_min=proj, comm_min_pair=min(comms), comm_max=max(comms), S3=s3, ker_eig=kz, ker_svd=z,
             twok2=2 * k + 2, sep=sep, largest_zero_sv=float(S[S < 1e-8].max()) if z else None,
             smallest_nonzero_sv=float(S[S >= 1e-8].min()), gap=g, mult=mult, evmin=float(ev.min()), evmax=float(ev.max()))
    out[k] = r
    print(k, N, f"{inv:.1e}", f"{proj:.2f}", f"{min(comms):.3f}", f"{max(comms):.3f}", f"{s3:.1e}", kz, z, 2 * k + 2,
          None if sep is None else f"{sep:.2e}", f"{g:.6f}", mult, f"{ev.min():.1e}", f"{ev.max():.6f}", flush=True)

print("\n50-digit eigenvalues of H_TN (mpmath.eigsy, dps=50)")
mp50 = {}
for k in (3, 4, 6):
    B, F = flips(k, dps=60, as_mp=True)
    mp.dps = 50
    N = len(B); H = mpmath.eye(N) * 3 - F[0] - F[1] - F[2]
    E = sorted(mpmath.eigsy(H, eigvals_only=True))
    zero = [e for e in E if abs(e) < mpf("1e-30")]
    pos = [e for e in E if e > mpf("1e-30")]
    gap = pos[0]; mult = sum(1 for e in E if abs(e - gap) < mpf("1e-30"))
    maxzero = max(abs(e) for e in zero) if zero else None
    mp50[k] = dict(ker=len(zero), max_abs_zero=mpmath.nstr(maxzero, 5) if zero else None, gap=mpmath.nstr(gap, 30), mult=mult,
                   smallest_nonzero=mpmath.nstr(min(abs(e) for e in E if abs(e) >= mpf("1e-30")), 10))
    print(k, N, mp50[k], flush=True)
# closed forms at k=3: gap should be (3-sqrt5)/2 = 0.381966...
print("(3-sqrt5)/2 =", mpmath.nstr((3 - mpmath.sqrt(5)) / 2, 30))
json.dump({"float": out, "mp50": mp50}, open(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", "w"), indent=1)
