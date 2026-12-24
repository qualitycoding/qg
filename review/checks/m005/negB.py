import sys; sys.path.insert(0,'.')
from tents_check import *
T=torus_lattice(2,2); k=2
N,Q_,Ln=build(T,k,'nophase')
m=max(nrm(Ln[v][t]@Ln[w][u]-Ln[w][u]@Ln[v][t]) for v in range(4) for w in range(v+1,4) for t in range(k+1) for u in range(k+1))
print('[neg control B] no-phase tents, T_2x2 k=2: max per-label commutator =',m)
