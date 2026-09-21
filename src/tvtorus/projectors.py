"""TV projectors (D-003 staircase cylinder; D-004 TV-normalised tents) and Hamiltonians."""
from __future__ import annotations

def cylinder_projector(T, k: int, basis=None, max_dense_dim: int = 20000):
    """Dense real symmetric numpy array P_T = TV amplitude of the staircase triangulation of T x [0,1]
    in the basis admissible_basis(T,k) (or `basis`). Raises ResourceLimitError if len(basis) > max_dense_dim."""
    raise NotImplementedError("S-006")

def vertex_projectors(T, k: int, basis=None, tv_normalisation: bool = True) -> list:
    """List (indexed by vertex id) of scipy.sparse.csr_matrix P_v (tent amplitudes, D-004).
    tv_normalisation=False omits the i^{-2 sum j} tetra phase and uses positive weights (negative control; NOT a projector)."""
    raise NotImplementedError("S-008")

def hamiltonian_min(k: int):
    """Dense H_min = I - cylinder_projector(minimal_torus(), k)."""
    raise NotImplementedError("S-006")

def hamiltonian_local(T, k: int, basis=None):
    """scipy.sparse.csr_matrix H_loc = sum_v (I - P_v)."""
    raise NotImplementedError("S-008")
