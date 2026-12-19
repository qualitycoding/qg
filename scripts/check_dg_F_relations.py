#!/usr/bin/env python3
"""Floating-point check of Dittrich-Geiller (arXiv:1604.05195) relations (3.9b),(3.9c),(3.9e) with F from (A8),
using the repository's SU2k (twice-spin labels).  Usage: check_dg_F_relations.py K OUT.json"""
import itertools, json, math, sys
from tvtorus.qgroup import SU2k

k = int(sys.argv[1]); G = SU2k(k); L = G.labels; v = G.edge_weight
F = lambda I, J, M, K, Q, N: (-1) ** ((I + J + K + Q) // 2) * math.sqrt(G.dim(M) * G.dim(N)) * G.sixj(I, J, M, K, Q, N)
c = dict(tuples=0, sym1_fail=0, sym2_fail=0, sym3_fail=0, orth_cases=0, orth_fail=0, norm_cases=0, norm_sign_fail=0, norm_abs_fail=0)
for I, J, M, K, Q, N in itertools.product(L, repeat=6):
    if (I + J + K + Q) % 2: continue
    a = F(I, J, M, K, Q, N)
    if a == 0: continue
    c["tuples"] += 1
    c["sym1_fail"] += abs(a - F(J, I, M, Q, K, N)) > 1e-12
    c["sym2_fail"] += abs(a - F(Q, K, M, J, I, N)) > 1e-12
    c["sym3_fail"] += abs(a - F(I, M, J, K, N, Q) * v(M) * v(N) / (v(J) * v(Q))) > 1e-12  # as read from garbled PDF text
for I, J, K, Q in itertools.product(L, repeat=4):
    if (I + J + K + Q) % 2: continue
    for M in L:
        for P in L:
            if all(G.admissible(*t) for t in [(I, J, M), (K, Q, M), (I, J, P), (K, Q, P)]):
                c["orth_cases"] += 1
                c["orth_fail"] += abs(sum(F(I, J, M, K, Q, N) * F(I, J, P, K, Q, N) for N in L) - (M == P)) > 1e-12
for i, j, kk in itertools.product(L, repeat=3):  # (3.9e) as read: F^{ii0}_{jjk} = v_k/(v_i v_j)
    if G.admissible(i, j, kk):
        c["norm_cases"] += 1
        a = F(i, i, 0, j, j, kk); t = v(kk) / (v(i) * v(j))
        c["norm_abs_fail"] += abs(abs(a) - abs(t)) > 1e-12
        c["norm_sign_fail"] += abs(a - t) > 1e-12
c = {x: int(y) for x, y in c.items()}
json.dump({"k": k, "script": "scripts/check_dg_F_relations.py", "counts": c}, open(sys.argv[2], "w"), indent=1)
print(c)
