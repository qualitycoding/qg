"""R5: C-136/C-137 — legacy operator P_leg (tvtorus.legacy, mirrored as in the v1 code, and raw) at k=3:
trace, eigenvalues of H_leg near zero, min eigenvalue; TV projector trace.  C-131: spectra_data.csv vs v1 Table I.
Usage: python research/spikes/sp05_r5_checks/v1_checks.py"""
import numpy as np, csv
from tvtorus.legacy import legacy_operator, legacy_hamiltonian
from tvtorus.lattice import minimal_torus
from tvtorus.projectors import cylinder_projector
for k in range(3, 13):
    for sym in (True, False):
        P = np.asarray(legacy_operator(k, symmetrise=sym)); H = np.eye(len(P)) - P
        ev = np.linalg.eigvals(H) if not sym else np.linalg.eigvalsh(H)
        ev = np.sort(ev.real) if sym else ev
        nz14 = int((abs(ev) < 1e-14).sum()); nz8 = int((abs(ev) < 1e-8).sum())
        print(f"k={k} mirrored={sym} Tr(P_leg)={np.trace(P):.6f} #|E|<1e-14={nz14} #|E|<1e-8={nz8} min|E|={abs(ev).min():.3e} "
              f"minRe(E)={ev.real.min():.4f} maxRe(E)={ev.real.max():.4f}")
    if k == 3:
        Ptv = np.asarray(cylinder_projector(minimal_torus(), 3)); print("TV projector trace k=3:", round(float(np.trace(Ptv)), 10))
TI = [0.40729490, 0.34115610, 0.29170078, 0.25326069, 0.22310540, 0.19910277, 0.17960522, 0.16344206, 0.15000510, 0.13842055]
rows = list(csv.reader(open('/tmp/r5legacy/spectra_data.csv'))); print(rows[0]); 
for r, t in zip(rows[1:], TI): print(r, "ratio to Table I:", [round(float(x) / t, 9) for x in r[1:] if x.replace('.', '').replace('-', '').isdigit()][-1:])
