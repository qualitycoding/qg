import sys, numpy as np
from own import *
def mx(M): return float(abs(M).max()) if M.nnz else 0.0
def run(name, k, positive=False):
    K = globals()[name](); deg, comps = check_complex(K); G = Q(k); B = basis(K, G)
    ww = [math.sqrt(d) for d in G.d] if positive else None
    L = [tents(K, G, B, v, ww) for v in range(K[0])]
    imag = max(mx(m.imag) for l in L for m in l); sym = max(mx(m-m.T) for l in L for m in l)
    P = [sum(((-1)**t*G.d[t]/G.D2)*L[v][t] for t in range(k+1)) for v in range(K[0])]
    A = []
    for v in range(K[0]):
        A.append(max(mx(L[v][t]@L[v][u]-sum((L[v][r] for r in range(k+1) if G.adm(t, u, r)), 0*L[v][0]))
                     for t in range(k+1) for u in range(k+1)))
    Bc = max([mx(L[v][t]@L[w][u]-L[w][u]@L[v][t]) for v in range(K[0]) for w in range(v+1, K[0])
              for t in range(k+1) for u in range(k+1)] or [0])
    idem = [mx(p@p-p) for p in P]
    Pi = None
    if len(B) < 3000:
        Pi = P[0]
        for p in P[1:]: Pi = Pi@p
    print(f"{name} k={k}{' positive-weights' if positive else ''}: V,E,F={K[0]},{K[1]},{len(K[2])} deg={deg} linkcomps={comps} N={len(B)} "
          f"imag={imag:.1e} asym={sym:.1e} ThmA_by_vertex={['%.1e'%a for a in A]} ThmB={Bc:.1e} idem={max(idem):.1e} trPi={'not formed' if Pi is None else '%.6f' % Pi.diagonal().sum().real}", flush=True)
for a in sys.argv[1:]:
    p = a.split(':'); run(p[0], int(p[1]), len(p) > 2)
