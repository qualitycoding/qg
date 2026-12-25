"""Own Racah code (r3_check.make) against the repository's SU2k.sixj; (S) on the repository's sixj itself."""
import math, random, r3_check as R
from tvtorus.qgroup import SU2k
for k in (3, 8, 18, 30):
    f, adm, six = R.make(k, float, math.sin, math.pi, math.sqrt); G = SU2k(k); rng = random.Random(k)
    pool = list(R.adm_sextuples(min(k, 8), R.make(min(k, 8))[1])) if k <= 8 else None
    n = 0; d = s = 0.0
    while n < 2000:
        t = rng.choice(pool) if pool else tuple(rng.choice([0, 1, k // 2, k - 1, k, rng.randrange(k + 1)]) for _ in range(6))
        v = G.sixj(*t)
        if v == 0: continue
        n += 1
        d = max(d, abs(v - six(*t)))
        s = max(s, max(abs(G.sixj(*[t[i] for i in p]) - v) for p in R.PERMS))
    print(f"k={k}: own-vs-repo {d:.1e}; repo 24-fold spread {s:.1e}")
