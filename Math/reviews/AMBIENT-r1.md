# Review AMBIENT, round 1 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/ambient-space-sources.md` (issue #24) at commit 33574f114e3e1dbbf51178532ddfe0bee47e9202
(origin/main): Step 4 (vanishing of the D-003 cylinder amplitude on inadmissible labellings), Step 2 (multiplicity-free
argument: the edge-label space is the span of admissible labellings, dimension N_T), and the logic of the chained citation
argument (Steps 1, 3, 5, 6). Sources spot-checked by reading the PDFs (arXiv, via `pdftotext`): Balsam-Kirillov
1004.1533, Kirillov 1106.6033, Koenig-Kuperberg-Reichardt 1002.2816. TV92 and Turaev-Virelizier were not re-read.

**Verdict: accept-with-fixes (minor).** Step 4 is true and, on the repository's convention for the 6j symbol, is
essentially immediate; the multiplicity-free argument of Step 2 is correct; the chain is logically sound as a *reduction*, and
the note is honest that the term-by-term identification of the repo's P_T with the cited operator is not derived. The fixes
are: one mis-attributed internal reference (error in a reference, not in the mathematics) and some wording about what the
Step 4 "derivation" is. No numerical or logical counterexample found.

## 1. Errors
1. **Mis-attributed internal reference (Step 3, last paragraph).** "Since P_T is real symmetric and idempotent (checked,
   M-005; proved for T_min, M-001) ..." M-001 is the *conditional* spectral lemma (for a symmetric idempotent P, spec(I-P) in
   {0,1}); it does not prove that P_{T_min} is idempotent. M-005 (now `M-005-commuting-tents.md`) concerns the D-004 *tent*
   projectors P_v, not the D-003 cylinder P_T. The relevant evidence is `Math/Proofs/M-007-exact-certificate.md` (exact
   certificate that P_{T_min} is a symmetric idempotent of rank (k+1)^2, for the certified k only) and the numerical results in
   `results/lattice_staircase.json` / `results/minimal_k2_12.json` for T_{2x1}, T_{2x2}. Fix: replace by "(P_{T_min}:
   exact certificate M-007 for the certified k; other lattices: numerically, `tests/test_ambient_space.py` and EVIDENCE_LOG M-005 row)".

## 2. Gaps (true but not proved as written)
1. **Nature of the Step 4 derivation.** The claim "P_T[x,y] = 0 whenever x or y is inadmissible" is correct, but it is a
   consequence of the *convention* that the q-6j symbol is defined as zero unless all four triads are admissible
   (NOTATION.md line 16; `qgroup.SU2k.sixj` returns 0 explicitly). Each term of the D-003 sum contains, for every triangle,
   the factor {x_pq x_qr x_pr; t_r d_pr d_qr} (triad (x_pq,x_qr,x_pr), the bottom face) and the factor
   {t_p y_pq d_pq; y_qr d_pr y_pr} (triad (y_qr,y_pq,y_pr), the top face). So the vanishing holds term by term and is a
   statement about the *extension by zero* of the amplitude from admissible to all labellings, not a theorem that the
   Racah formula forces. That is the right convention (it is what Hom(1, X_a x X_b x X_c) = 0 means, and what KKR's g_t does),
   but the note should say so: "by the standard convention that the 6j is zero off admissible triads". As written ("vanish
   unless all four of its triads are admissible ... my own derivation") the reader could think it is derived from the Racah
   formula, which is undefined (negative factorials) off admissible triads.
2. **The test is not independent of the convention.** `tests/test_ambient_space.py` calls the repository's own `sixj`, so it
   confirms that the code path implements the convention and that the *full-space* operator is still a symmetric idempotent
   with the same rank; it cannot confirm the convention. This is acceptable, but the note's sentence "checked numerically
   by tests/test_ambient_space.py" should say what is checked (code implements zero-extension; idempotence/rank unchanged).
3. **Step 4 conclusion "im P_T subset H_T for the full-label operator" needs both row and column vanishing** (which holds,
   bottom factor for x, top factor for y). The note states the double vanishing; fine. The note does not say that the
   full-space operator is *defined* by the same formula on inadmissible labels, so the statement is about that extension (see 2.1).
4. **Step 5 caveat is correctly flagged, not closed:** P_T = A_N (BK10) / TV(Sigma x [-1,1]) (KKR) is not derived term by
   term; Convention item 3 says so. I agree this is the one unproved link; it is an input, not a mistake.

## 3. Multiplicity-free argument (Step 2): correct
For multiplicity-free, self-dual C, dim Hom(1, V_a x V_b x V_c) = N_ab^{c*} = N_ab^c in {0,1}, and equals 1 iff (a,b,c)
admissible (the repository's rule, identified with the truncated-CG/Verlinde rule in `SU2kFusionRules.lean`). Hence
tensor_C H(C,l) is a line if every triangle is admissible and 0 otherwise, so H_TV(Sigma,Delta) has basis the admissible
labellings, dimension #{admissible l} = N_T. The cyclic order and edge orientation do not matter (self-dual, and the
dimension of Hom(1, X1 x X2 x X3) is cyclically invariant). The generator choice is a gauge. Verified independently:
own enumeration of admissible labellings gives T_min: 4, 10, 20, 35 (k = 1..4); T_{2x1}: 8, 36 (k = 1, 2); T_{2x2}: 32, 528
(k = 1, 2), each equal to the Verlinde sum_x S_0x^{-F} computed in my script (F = 2, 4, 8). Edge case: this uses that no
triangle contains the same edge twice; true for all the lattices used (T_min's two triangles are (a,b,c), (b,a,c)).

## 4. Citations (read from the PDFs)
All checked locators are real and say what is claimed:
- BK10 (arXiv:1004.1533): Def. 4.1 (labelling l with l(e) = l(e)^*, simple labelling; H(C,l) = <l(e1),...,l(en)>, Eq. (4.1)),
  Eq. (4.2) "H(N) = (+)_l H(N,l), where the sum is over all simple labelings up to equivalence", followed by "In the case
  when N is a triangulated surface, this definition coincides with the one in [BW1996]" (quoted accurately). Theorem 4.4 (3):
  A_N = Z_TV(N x I) is a projector (Eq. (4.5)); (4): Z_TV(N) = Im(A_N : H(N) -> H(N)) (Eq. (4.6)) and canonical isomorphism for
  two decompositions (proof given). The note's "(3)-(4)" and "(4.5)-(4.6)" are right. Note the note says "part (4) gives a canonical isomorphism" — correct.
- Kirillov (arXiv:1106.6033): Eq. (4.1) and Fig. 7 (H(C) = Hom_A(1, X1 x ... x Xn)), PLCW decompositions allowing identified
  edges/vertices (one-vertex torus example), "Z_TV(Sigma, Delta) = Im(Z(M x I))" (verbatim, with the typo M x I), Theorem 5.1
  (closed oriented Sigma: H^string(Sigma) = Z_TV(Sigma) canonically), Lemma 5.3 (H_TV(Sigma,Delta) -> H^string_Delta iso),
  Lemma 5.4 (Z(Sigma x I) corresponds to prod_{p in Delta_0} B_p of Theorem 3.9). Introduction remark that earlier
  works [KMR2009], [KKR2010] "contain no full proofs" is present (line 39 of the text). All as claimed.
- KKR (arXiv:1002.2816): "Define the Turaev-Viro code on Sigma as the range of TV_C(Sigma x [-1,1])"; the operator acts on
  (C^m)^{(x)|E|}, all labellings (Eq. (84) context); Eq. (86) prod_p B_p = TV(Sigma x [-1,1]); Eq. (79) Q_v = sum delta_ijk
  |ijk><ijk|; the sentence "Unless C is multiplicity-free, the triangles also need qudits" (line 1296; the note puts it in §6.2:
  I did not verify the section number); Lemma 4.1 (ribbon-graph space = ground space of vertex+plaquette terms).
- Not read by me: TV92, Turaev-Virelizier, Levin-Wen cond-mat/0404617, Turaev's book, Barrett-Westbury (the note itself
  flags the last two as NOT READ). The TV92 quotations are second-hand per the note (WebFetch extract).

## 5. Chained-argument logic
The chain is: H_T (admissible colourings) = H_TV(Sigma,Delta) [Step 1-2, BK10/Kirillov def.] ; Z_TV(Sigma) = Im A on it
[Step 3, BK10 Thm 4.4, Kirillov p. 11] ; A = prod B_p on the vertex-constrained space [Kirillov Lemma 5.4, KKR Eq. (86)];
hypotheses of the cited theorems (spherical fusion, multiplicity-free for KKR) hold for SU(2)_k [Step 6]. The logic is sound.
Two links are genuinely not derived and the note says so: (i) repo P_T (D-003) = A_N up to a positive diagonal rescaling
(Conventions item 1 and 3); (ii) "SU(2)_k is a spherical fusion category" (standard, no source read). Neither is hidden.
One extra observation: Step 3 uses "image and coimage coincide for a symmetric idempotent", which is fine; but BK10's A_N is
defined on H(N) with its own (non-orthonormal) basis, so symmetry of the repo's P_T is a statement in the repo's orthonormal
gauge only. This is covered by Conventions item 1 and is not an error.

## 6. Nits
1. Step 4: say "the 6j symbol is zero off admissible triads by definition" (see 2.1).
2. Step 1 bullet on TV92: "its application to a surface F is by inference" — good, keep.
3. Section 4 "NOT READ": add that SU(2)_k's fusion rule identification is now in `SU2kFusionRules.lean`.

## Independent checks
Script `review/checks/x001-amb/ambient_amplitude.py` (output `ambient_amplitude.out`; 71 s). Own q-numbers,
q-factorials and Racah-Wigner q-6j; own enumeration of labellings; own evaluation of the D-003 prism sum. Repository
use: only the triangle lists of `minimal_torus()`/`torus_lattice()`, and (as comparison oracles at the end) `SU2k.sixj`,
`admissible_basis`, `cylinder_projector`.
- Own 6j validated: tetrahedral symmetry (dev <= 1.1e-16) and q-orthogonality sum_x d_x d_e {abx;cde}{abx;cde'} = delta
  (dev <= 2.3e-15) for k = 1..4; equals the repo 6j to 2.2e-16 for k = 2, 3, 4. Negative control: removing the (-1)^z sign
  breaks orthogonality (deviation 1.24).
- Full label space ({0..k}^E) amplitude, every entry computed: T_min k = 1,2,3 and T_{2x1} k = 1: all rows and columns of
  inadmissible labellings are exactly 0.0; the full-space operator is symmetric, idempotent (<= 1e-15), with rank
  4, 9, 16, 4 and trace = rank (= (k+1)^2 for T_min, 4 for T_{2x1}, k = 1); the admissible block equals the repo's
  `cylinder_projector(basis=admissible_basis)` to <= 9e-16.
- T_{2x2}, k = 1 (full space 4096, 32 admissible): 900 sampled entries with an inadmissible row or column (including x = y
  and inadmissible-inadmissible pairs): max |amp| = 0.0; positive control: 4 of 30 random admissible-admissible entries nonzero.
- Negative control (can fail): deleting the bottom-triad factor from the amplitude makes the inadmissible rows nonzero:
  max |P| on inadmissible rows = 1.0, 2.03, 2.96, 0.5 for T_min k = 1,2,3 and T_{2x1} k = 1, and 6 nonzero entries (max 0.125) among
  the same 900 T_{2x2} samples. This shows the vanishing is caused by that specific factor, as the note says.
- Limits: the amplitude formula D-003 was transcribed from `projectors._cylinder_general`, so the check validates Step 4's
  logic and the 6j/convention, not the D-003 formula itself; the top-triad factor was not deleted separately in a control.
