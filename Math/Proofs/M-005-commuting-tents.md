# M-005: idempotence, rank and commutation of the tent projectors on larger triangulations (draft, issue #17)

**Status: DRAFT. Not reviewed; nothing here changes the evidence class of M-005 (numerically-supported).** The author decides whether any of it is promoted. Gaps are flagged G1 to G4 and must be closed or accepted before any promotion.

## 0. Setting

T is a triangulation of the torus (Delta-complex, every triangle with three distinct vertices, as required by `vertex_projectors`), V its vertices, E its edges. The Hilbert space has the admissible edge labellings of `admissible_basis(T,k)` as an orthonormal basis. For a vertex v let `inc(v)` be the edges at v, `link(v)` the edges opposite v in the triangles of its star. The tent projector P_v is the matrix of D-004:

P_v[x->y] = D^{-2} sum_t (-1)^t d_t prod_{star triangles} i^{-(sum of the six labels)} {t, y_e1, x_e1; x_l, x_e2, y_e2} prod_{e in inc(v)} w_{x_e} w_{y_e},

zero unless x = y off inc(v).

## 1. What is proved here (elementary, from the formula)

**Lemma A (locality; proved).** (i) P_v[x->y] depends only on x restricted to inc(v) union link(v) and on y restricted to inc(v). (ii) P_v is block diagonal over the labelling s of E minus inc(v): P_v = (+)_s B_s, each block a small dense matrix over the admissible labellings of inc(v) compatible with s. (iii) Hence P_v is symmetric/idempotent iff every block is, and tr P_v is the sum of the block traces.

*Proof.* Immediate from the formula: the six-j symbols involve only x_e1, x_e2, y_e1, y_e2 (inc(v)) and x_l (link(v)); y differs from x only on inc(v); link(v) and inc(v) are disjoint because every triangle in the star has three distinct vertices. The target labelling y must be admissible; every triangle containing an edge of inc(v) contains v, hence lies in star(v), and its triad is already forced to be admissible by the non-vanishing of the six-j symbol. So no other triangle constrains the change x -> y. ∎

`src/tvtorus/tent_blocks.py` evaluates exactly this block structure; `results/m005_tents_blocked.json` records the block-wise idempotence/symmetry errors (all below 2e-15).

**Lemma B (non-adjacent tents commute; proved).** If v and w are not joined by an edge, then [P_v, P_w] = 0.

*Proof.* inc(w) does not meet inc(v) (no edge joins v and w) and does not meet link(v) (an edge of link(v) has both ends among the neighbours of v, so an edge of link(v) is incident to w only if w is a neighbour of v). By Lemma A(i) the matrix elements of P_v are unchanged by any change of labels on inc(w), and symmetrically with v and w exchanged. So both products (P_vP_w)[x->z] and (P_wP_v)[x->z] equal P_v[x->y] P_w[x->y'] with y = x modified on inc(v), y' = x modified on inc(w), z = x modified on both. ∎

Lemma B is vacuous on T_{2x2} and T_{3x2} (every two vertices are adjacent) and non-trivial on T_{3x3} and larger.

## 2. Reduction to cited statements (not a proof)

Let Gamma be the dual trivalent graph of T on the torus; vertices of T correspond to faces (plaquettes) of Gamma, edge labellings of T to string-net labellings of Gamma.

**Identification I (G1, unproved here).** P_v coincides, up to conjugation by one diagonal matrix G (G a function of the edge labels, the same G for every v), with the Levin-Wen plaquette operator B_p = sum_s a_s B_p^s, a_s = d_s / sum_j d_j^2 [Levin-Wen, cond-mat/0404617, Eq. (10), with B_p^s given by six F-symbols, Eq. (13) as read; Sec. IV.B states that B_p acts on the 12 links adjacent to a plaquette, matching inc(v) union link(v) here]. In D-004 the sum over t with weights (-1)^t d_t / D^2 is the s-sum; the tetrahedron phases and the weights w_x w_y are the gauge (the TV-normalised symmetric splitting of the F-symbol). I have not carried out the matching of conventions symbolically. It is supported numerically by the checks below, which would fail for a wrong normalisation (T-038 in `tests/test_projectors.py` shows the un-normalised variant is not idempotent).

Given Identification I:

**Idempotence (reduction).** Levin-Wen, Appendix C, Eq. (C3), as read: B_p^{s2} B_p^{s1} = sum_k delta_{k* s2 s1} B_p^k (graphical derivation with their rules (4)-(7); I could not read rules (4)-(7), which precede the excerpt I accessed). With N_{st}^u = delta_{u*, s t} and the quantum-dimension identity sum_{s,t} d_s d_t N_{st}^u = D^2 d_u, where D^2 = sum_j d_j^2,

B_p^2 = D^{-4} sum_{s,t} d_s d_t B_p^s B_p^t = D^{-4} sum_u (sum_{s,t} d_s d_t N_{st}^u) B_p^u = D^{-2} sum_u d_u B_p^u = B_p.

The identity sum_{s,t} d_s d_t N_{st}^u = D^2 d_u follows from sum_t N_{st}^u d_t = d_s d_u. Levin-Wen only say "using (C3) one can show that B_p is a projector" (as read); the display above is mine and uses only Eq. (C3).

**Commutation (reduction).** Levin-Wen, Sec. IV.B, property 1: "The B_p^s and Q_I's all commute with each other" (as read); Appendix C argues graphically that B_{p2}^{s2} B_{p1}^{s1} and B_{p1}^{s1} B_{p2}^{s2} have the same matrix elements (same figure, their Fig. 18b) for adjacent plaquettes. Independently, Kirillov, arXiv:1106.6033, Theorem 3.9 (1)-(2) (as read from the extracted PDF text, which is partly garbled): each B_p is a projector, and the operators for different punctures commute; Section 7, proof of Theorem 7.3: "the operators B_p are mutually commuting projectors" for surfaces with boundary. Kirillov's B_p adds a small loop around a puncture, so matching it with the vertex operator again needs Identification I (G1).

**Rank (reduction).** The common image of the commuting projectors is the string-net space; Kirillov Theorem 3.9(3) identifies the image of the product with H^string(Sigma) and Theorem 5.1 gives H^string(Sigma) = Z_TV(Sigma) for closed oriented Sigma (both as read). For the torus, dim Z_TV(T^2) = number of simple objects of the Drinfeld centre of SU(2)_k = (k+1)^2; the repo already has this count in M-003/M-004 (M-004 is itself numerically-supported at present). Since the product of commuting orthogonal projectors is an orthogonal projector, its rank equals its trace; this is how `results/m005_tents_blocked.json` records rank.

## 3. Gaps

- **G1.** Identification I (D-004 formula = Levin-Wen B_p up to a common diagonal gauge) is not proved.
- **G2.** The graphical commutation argument of Levin-Wen is for adjacent plaquettes sharing one edge. On T_{2x2}, T_{3x2} two plaquettes share several edges (multi-adjacency), and T is a Delta-complex with parallel edges. I did not verify that the cited argument covers shared multiple edges; it is the natural region where the numerical evidence is the only evidence.
- **G3.** Kirillov's and Levin-Wen's relevant passages were read through a text extraction (garbled equations, appendix excerpt only); locators are as extracted and the sources' hypotheses (spherical fusion category, unitary structure, the chosen F-symbol gauge) are not checked against the repo's SU(2)_k conventions.
- **G4.** Rank (k+1)^2 depends on M-004 (the dimension of Z_TV(T^2)), still numerically-supported.

## 4. Numerical evidence added by this branch (not a proof)

All from committed results: `results/m005_tents_blocked.json` (config `configs/m005_tents_blocked.json`, script `scripts/verify_m005_blocked.py`) and `results/m005_staircase_fast.json` (config `configs/m005_staircase_fast.json`, script `scripts/verify_m005_staircase.py`); see the PR description for the table. Cases newly covered include T_{2x2} k=4 and T_{3x2} k=3 (the D-006 optional cases), with the full pairwise commutator and the trace of the product computed exactly on the sparse matrices (no stochastic estimates).
