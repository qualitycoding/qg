"""Referee checks part 2: H_loc kernel two ways, integrality, result-file consistency."""
import json, math
import numpy as np
from tvtorus.lattice import torus_lattice, admissible_basis
from tvtorus.projectors import vertex_projectors, hamiltonian_local
from tvtorus.spectrum import commutator_err
for (k, Lx, Ly) in ((1, 2, 2), (2, 2, 2), (1, 3, 2)):
    T = torus_lattice(Lx, Ly); B = admissible_basis(T, k)
    Ps = vertex_projectors(T, k, basis=B)
    H = hamiltonian_local(T, k, basis=B).toarray()
    ev = np.linalg.eigvalsh(H)
    Q = np.eye(len(B))
    for P in Ps: Q = Q @ P.toarray()
    print((k, Lx, Ly), "N", len(B), "ker(H) by eig<1e-8:", int((abs(ev) < 1e-8).sum()),
          "rank(prod P) by svd>0.5:", int((np.linalg.svd(Q, compute_uv=False) > 0.5).sum()),
          "max dist to integer:", float(np.abs(ev - np.round(ev)).max()),
          "comm:", commutator_err(Ps), "ranks P_v:", sorted({int(round(P.diagonal().sum())) for P in Ps}))
# result-file consistency: claimed ker_dim vs levels[0] multiplicity
for f in ("results/minimal_k2_12.json", "results/lattice_tents.json", "results/lattice_staircase.json", "results/explore_x001.json"):
    d = json.load(open(f))
    recs = d["payload"]["records"]
    bad = []
    for r in recs:
        lv = r.get("levels")
        if lv and r.get("ker_dim") is not None and abs(lv[0][0]) < 1e-8 and lv[0][1] != r["ker_dim"]:
            bad.append(r)
    print(f, "records:", len(recs), "records whose ker_dim != multiplicity of the zero level:", len(bad))
