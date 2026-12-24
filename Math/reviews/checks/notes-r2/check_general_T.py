"""Is D-003's P_T idempotent on every torus Delta-complex? (bears on ambient-space-sources.md, Step 3 / section 4).
T = T_min with one triangle split 1->3 (new vertex 1 of degree 3). Object under test: cylinder_projector."""
import numpy as np
from tvtorus.lattice import Triangulation, admissible_basis, count_formula
from tvtorus.projectors import cylinder_projector
a,b,c,d,e,f = range(6)
T = Triangulation("T_min_stellar", 2,
    ((a,0,0),(b,0,0),(c,0,0),(d,0,1),(e,0,1),(f,0,1)),
    ((0,0,1,a,e,d), (0,0,1,b,f,e), (0,0,1,c,f,d), (0,0,0,b,a,c)))
print("Euler characteristic", T.n_vertices - T.n_edges + T.n_triangles)
for k in (1,2):
    B = admissible_basis(T,k)
    assert len(B) == count_formula(T.n_triangles,k)
    P = np.asarray(cylinder_projector(T,k,assume_symmetric=False))
    print(f"k={k} N={len(B)} sym_err={np.abs(P-P.T).max():.2e} idem_err={np.abs(P@P-P).max():.3f} "
          f"trace={np.trace(P):.6f} (k+1)^2={(k+1)**2} eig range=({np.linalg.eigvalsh((P+P.T)/2).min():.3f},{np.linalg.eigvalsh((P+P.T)/2).max():.3f})")
    s = np.linalg.svd(P, compute_uv=False)
    print(f"      numerical rank {(s>1e-8).sum()}")
# positive control: same call on a lattice that the note lists as numerically idempotent
from tvtorus.lattice import torus_lattice
P = np.asarray(cylinder_projector(torus_lattice(2,1),1,assume_symmetric=False))
print(f"control T_2x1 k=1 sym_err={np.abs(P-P.T).max():.2e} idem_err={np.abs(P@P-P).max():.2e}")
