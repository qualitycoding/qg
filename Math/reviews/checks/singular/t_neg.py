"""Negative controls for the move engine: moves that BK10 forbids must be refused."""
from dc import *
from moves import Cells
D,_=staircase(surface_lattice(1,1))
C=Cells(D)
e=sum(1 for c in C.cells_of_dim(1) if not C.regular(c)); f=sum(1 for c in C.cells_of_dim(2) if not C.regular(c))
print("Tmin staircase: non-regular edges",e,"of",len(C.cells_of_dim(1)),"; non-regular triangles",f,"of",len(C.cells_of_dim(2)))
print("legal removals on D itself:",sum(C.legal_remove(c) is not None for c in list(C.members)))
X,_=D.sd(); C=Cells(X)
print("legal M1 on fresh sd D:",sum(C.legal_vertex(v) is not None for v in range(X.nf) if X.dim[v]==0))
