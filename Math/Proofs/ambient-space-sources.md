# Ambient space of the TV cylinder projector: sources and chained argument (issue #24)

**Status of this note.** It records locators and a reduction; it does not change any evidence class. It has been reviewed in three rounds (`Math/reviews/AMBIENT-r1.md`, `-r2.md`, `-r3.md`; accept-with-fixes); the round-3 wording fixes have not been re-reviewed. Everything marked READ was extracted from the full text on 2026-12-18 (arXiv PDFs via `pdftotext`; TV92 via the author's page, through WebFetch, which returns a model-mediated extract, not raw text, so TV92 quotations are second-hand and should be re-checked against the PDF). Everything marked NOT READ was inaccessible or not examined.

## 0. The statement to be justified

(A) *The Turaev–Viro state space of a closed surface Σ with triangulation T is the image of the cylinder operator P_T = Z(Σ×[0,1]) acting on 𝓗_T, the span of admissible edge labellings of T (NOTATION: 𝓗_T; N_T = dim 𝓗_T = Σ_j S_{0j}^{-F}, M-003).*

Two sub-claims: (A1) the *ambient* space on which the cylinder acts is the span of admissible colourings of the edges; (A2) the TV state space is the image (equivalently coimage) of that operator. The repo's P_T acts on `admissible_basis(T,k)`; the question is whether restricting to admissible labellings, rather than all labellings, loses anything.

**Scope of (A) for the repository's formula (review AMBIENT-r2).** The cited theorems concern the cylinder operator A_N = Z_TV(Σ×I), a projector for every decomposition. The D-003 formula P_T is **not** a symmetric idempotent on every torus Δ-complex (Step 3), so (A) with this P_T is not claimed for general T: it is restricted at most to triangulations on which P_T is a symmetric idempotent (computed cases below), and nothing here proves which those are.

## 1. Chained argument

**Step 1 (definition of the ambient space; cited).** For a spherical fusion category C, a cell decomposition Δ of Σ and simple colouring l of the edges, the state space is H_TV(Σ,Δ) = ⊕_l ⊗_C H(C,l), with H(C,l) = Hom_C(1, X_1⊗…⊗X_n) for a 2-cell C with boundary colours X_1,…,X_n in cyclic order.
- READ: Balsam–Kirillov, arXiv:1004.1533v3, §4, Definition 4.1 and Eq. (4.1)–(4.2): "H(N) = ⊕_l H(N,l), where the sum is over all simple labelings up to equivalence", followed by "In the case when N is a triangulated surface, this definition coincides with the one in [BW1996]."
- READ: Kirillov, arXiv:1106.6033v1, §4, Eq. (4.1) and Fig. 7: H_TV(Σ,Δ) = ⊕_l ⊗_C H(C,l); H(C) = Hom_A(1, X_1⊗…⊗X_n); Δ may be any PLCW decomposition (the text before Eq. (4.1) allows a polygon's edges or vertices to be identified, e.g. the one-vertex torus).
- READ: Turaev–Virelizier, arXiv:1006.3501v5, §3.1 (H(G;Σ)=⊗_v H_v(G), H_v = H(X_1ε_1,…,X_nε_n)) and §9.4 (skeleton version): |G;Σ|° = ⊕_{c∈col(G)} H((G,c);Σ), for any skeleton G of Σ. The dual graph of a triangulation is a skeleton (graph whose complement is a union of open discs; §9.3 says vertices and edges of a triangulation form one, and the dual-graph version is the one that matches Step 1 via the "last remark of §3.1", H(G^op;−Σ)^⋆ ≃ H(G;Σ)). I did not check that remark's text in detail.
- READ: Turaev–Viro 1992 (Topology 31, 865–902), §2.1, p. 870: "For each triangulated closed surface F we define a K-module C(F) to be the module freely generated over K by admissible colorings of F." Colouring: §1.3, p. 869 (a map from edges to I; admissible = each 2-simplex has an admissible triple). TV92 states 1.3 for 3-manifolds; its application to a surface F is by inference, not an explicit sentence in §2.1. Concrete SU(2) data, §7.1, p. 887: for r>3, I = {0,½,…,(r−2)/2}; (i,j,k) admissible iff i+j+k ∈ ℤ, the three triangle inequalities hold and i+j+k ≤ r−2. With r = k+2 this is exactly NOTATION's L_k and admissibility. (TV92's §7.1 says r>3 where its introduction says r>2; not reconciled.)

**Step 2 (specialisation to SU(2)_k; this repo).** SU(2)_k is multiplicity-free and self-dual: N_{ab}^c ∈ {0,1}, and equals 1 iff (a,b,c) is admissible (M-003 hypothesis H1, itself cited, Ver88/standard; not re-read here). For a triangle C with colours (a,b,c), H(C,l) = Hom(1, V_a⊗V_b⊗V_c) is therefore one-dimensional if (a,b,c) is admissible and zero otherwise. Hence ⊗_C H(C,l) ≠ 0 iff l is an admissible labelling, in which case it is a line, and H_TV(Σ,Δ) has a basis indexed by admissible labellings: it is 𝓗_T of NOTATION, and dim = N_T (M-003). A choice of generator of each line (a gauge) is implicit; the repo's orthonormal basis |ℓ⟩ is such a choice.

**Step 3 (the TV state space is the image of the cylinder on this space; cited).**
- READ: BK10 Theorem 4.4 (3)–(4): A_N = Z_TV(N×I) is a projector, A_N² = A_N, and "Z_TV(N) = Im(A_N : H(N) → H(N))" (Eq. (4.5)–(4.6)); part (4) gives a canonical isomorphism Z(N′) ≃ Z(N″) for two decompositions of the same surface, via Z(N×I) between them (proof following the statement).
- READ: Kirillov 1106.6033, §4, text after Eq. (4.1): "Z_TV(Σ,Δ) = Im(Z(M×I))" (sic, M×I for Σ×I), with independence of Δ cited to [BalK2010].
- READ: TV92 §2.3, p. 871: "Q(F) = Coim(Θ_{id_F}) = C(F)/Ker Θ_{id_F}", well defined "by 2.1.A", independent of the triangulation by Theorem 2.2.A (via the F×[0,1] argument). (Extract via WebFetch; Θ is rendered as "8" in the PDF text layer.)
- READ: Turaev–Virelizier §9.4: p(G_0,G_0) = |Σ×[0,1],…|° is a projector onto a direct summand |G_0;Σ| of |G_0;Σ|° and |Σ| is the projective limit over skeletons; the text itself says the cylinder "is not the identity" in general and cites [Tu, §VII.3] for the standard procedure.
- READ: Koenig–Kuperberg–Reichardt, arXiv:1002.2816, §7.2: "Define the Turaev-Viro code on Σ as the range of TV_C(Σ×[−1,1])", an operator on the Hilbert space (ℂ^m)^{⊗|E|} of *all* labellings of the edges (Eq. (84)); the paper notes that it is a projection.

For a real symmetric idempotent, image and coimage coincide, so (A2) holds once P_T is such an operator and is identified with the cited one (convention item 3).

What is known about that premise on main:
- **It fails for some triangulations.** Split one triangle of T_min 1→3 from a new interior vertex (V=2, E=6, F=4; the new vertex has degree 3). Then P_T is not symmetric (max|P−Pᵀ| = 0.50 at k=1, 0.27 at k=2) and not idempotent (max|P²−P| = 0.250, 0.243); its trace is 2.00 and 2.50 instead of (k+1)² = 4 and 9 (ranks 4 and 16). The control T_{2×1}, k=1, passes. (`scripts/check_general_T_projector.py`, `results/ambient_general_T.json`; test in `tests/test_ambient_space.py`.) So D-003's formula does not represent A_N on an arbitrary triangulation.
- For T_min, `M-007-exact-certificate.md` certifies exactly that P_{T_min} is a symmetric idempotent of rank (k+1)², for the certified k only (M-001 is the conditional spectral lemma for such a P and does not itself prove the premise).
- For lattices the evidence is numerical: `results/lattice_staircase.json` (T_{2×1}, k = 1, 2; T_{2×2}, k = 1), `results/m005_staircase_fast.json` (also T_{2×1} up to k = 6, T_{3×1} at k = 2, T_{3×2} at k = 1, T_{2×2} at k = 2) and `results/m005_staircase_fast_k78.json` (T_{2×1}, k = 7, 8).

*(2026-12-26.)* `projector-identification.md` is merged, and idempotence of P_T for every closed, connected, orientable T satisfying (b) now follows in reviewed drafts for every k without (C1): its Theorem I with `singular-complexes.md` 3.5 (conditions: the relative Alexander theorem, standard PL facts, and the identities at level k through `BE-specialisation.md`, resting on Sears, or `skein-normalisation.md`, resting on Masbaum-Vogel and Wenzl). For a triangulated torus with a triangulated staircase, A is literally Turaev-Viro's `Phi_{id}` (pp. 870-872 and 888, read from the PDF), whose coimage is their Q(F). The rest of this paragraph records the position on 2026-12-25.

Draft PR #46 (`projector-identification.md`, head `e9061b6`, then not merged) had been reviewed twice since its first version: PROJID-r2 (PR #57) reviewed `524096b` and found its Theorem I false as then stated, without connectedness and orientability; the draft at `e9061b6` applies that review, and PROJID-r3 (PR #64) accepts it with wording fixes. Theorem I now assumes T closed, connected, orientable and satisfying (b) each edge is the long edge of both of its triangles or of neither; (a) every vertex has even degree follows from (b). It proves h = g, so that P_T = G A G with A the Turaev–Viro cylinder amplitude and G a single diagonal ±1 matrix. The counterexample above violates (a), hence (b). Idempotence of P_T for tori satisfying (b) then follows only conditionally on the draft's open inputs: (C1) (identification of the categorical tetrahedron amplitudes with Dittrich–Geiller's G) and, for singular complexes, (C2) (applicability of the cited theorems). It was therefore **open** on main at that date beyond the computed cases (it remains unaddressed for triangulations not satisfying (b); the draft's section 4 reports failures there). Nothing here relies on it for a class.

**Step 4 (restriction to admissible labellings loses nothing).** KKR work on all labellings, the repo on admissible ones. The operator on the full label space is meant here as the same D-003 formula with the q-6j symbol **extended by zero**: by convention it is zero off admissible triads (NOTATION; `SU2k.sixj` returns 0 explicitly). This is a definition, matching Hom(1, V_a⊗V_b⊗V_c) = 0; it does not follow from the Racah formula, whose factorials are undefined for some inadmissible triads. Argument: in the D-003 amplitude, every boundary triangle of the staircase T×[0,1] occurs as a face of a tetrahedron whose 6j symbol vanishes unless all four of its triads are admissible; in particular {x_01 x_12 x_02; …} (bottom triangle) and {t y_01 δ_01; y_12 δ_02 y_02} (top triangle, triad (y_12,y_01,y_02)) vanish unless the bottom, respectively top, triangle is admissible (NOTATION: 6j "zero unless all four triads admissible"). So, by that convention, each term of the sum vanishes: rows P_T[x,·] with x inadmissible (bottom-triangle factor) and columns P_T[·,y] with y inadmissible (top-triangle factor) are zero, and therefore im P_T ⊂ 𝓗_T for the extended operator. This observation is mine, from the repo's formula, not from a cited source. `tests/test_ambient_space.py` (§3) calls the repository's own `sixj`, so it cannot test the convention; it checks that the code implements the zero extension and that idempotence and rank are the same on the full space. It is the analogue for the repo's formula of KKR §6.6/Eq. (79), where the vertex projection Q_v = Σ δ_{ijk}|ijk⟩⟨ijk| (the "fusion rules at v") is a separate projection of the Levin–Wen Hamiltonian.

**Step 5 (Levin–Wen / string-net ground space; cited).**
- READ: Kirillov 1106.6033, Theorem 5.1 (canonical isomorphism H^string(Σ) ≃ Z_TV(Σ) for closed oriented Σ), with Lemma 5.3 (H_TV(Σ,Δ) ≅ H^string_Δ) and Lemma 5.4 (Z(Σ×I) corresponds to ∏_p B_p, the plaquette operators of Theorem 3.9). The Hamiltonian description is explicitly *not* used in that paper (Introduction); the identification of Z_TV(Σ) with the common +1 eigenspace of the B_p on the vertex-constrained space follows from Lemma 5.4 and is the content of Step 5's "ground space" statement. The Introduction also remarks that the equivalence had previously been asserted without full proof in [KMR2009] and [KKR2010].
- READ: KKR §6.6 (Eq. (79) vertex projection Q_v, Eq. (80) plaquette projection B_p), p. 31–32: the simultaneous +1 eigenspace of all Q_v and B_p is isomorphic to the ribbon-graph space (Lemma 4.1 there); §7.2–7.3, Eq. (85)–(88): B_p equals the "blister" TV amplitude, and "∏_p B_p = TV(Σ×[−1,1])" (Eq. (86)), hence "the Turaev-Viro code equals the simultaneous +1-eigenspace of the B_p projections". KKR treat the multiplicity-free case (stated in their §6.3/§6.6 setting; §6.2 notes that otherwise triangles also need qudits). SU(2)_k is multiplicity-free.
- READ (limited): Levin–Wen, cond-mat/0404617v2, Hamiltonian (10) and Eq. (11): the vertex term Q_I imposes the branching rules δ_{ijk} and "the low energy Hilbert space is essentially the set of all allowed string-net configurations". LW05 contains no ground-state-degeneracy theorem identifying the ground space with the TV space; that identification is Kirillov's Theorem 5.1 and KKR §7. The repo's earlier note (research/SOURCES.md, LW05 row) that an exact equation could not be fetched is superseded for Eq. (10)–(11) only.

**Step 6 (hypotheses).**
- Spherical fusion category over an algebraically closed field with dim ≠ 0: BK10 §1 (spherical fusion category, standing assumption of §4); Turaev–Virelizier §9.2 (dim(C) invertible in k), Theorem 11.1 (algebraically closed field, dim C ≠ 0). SU(2)_k over ℂ at q = e^{iπ/(k+2)} has dim = D² = (k+2)/(2 sin²(π/(k+2))) > 0 (NOTATION), is multiplicity-free, and is modular and spherical. READ in TV92 §7.1: the concrete SU(2) case at r = k+2 (Step 1). NOT READ: any source *proving* that SU(2)_k is a spherical fusion category (standard; e.g. via Turaev's book, not accessed).
- KKR assume unitary spherical C and tetrahedral symmetry of F (§7.1): satisfied by the Racah–Wigner q-6j of NOTATION (M-008, itself only numerically supported).

## 2. Convention differences (repo vs. cited constructions)

1. **Basis/normalisation.** BK10/Kirillov take a generator of each Hom(1,X_a⊗X_b⊗X_c). Kirillov's map (5.1) to string nets inserts ∏_e d_{l(e)}^{1/2}; the repo's orthonormal |ℓ⟩ and the √(∏ d) factors in D-003 are of the same type. Such diagonal positive rescalings preserve rank and image dimension but change the inner product; I did not derive the exact diagonal matrix relating the repo's symmetric P_T to BK10's A_N. This is why the identification below (item 3) is "validated numerically", not "derived".
2. **Cell structure.** BK10 and Kirillov allow PLCW/polytope decompositions (BK10 §3–4); TV92 speaks of triangulations (whether TV92's definition admits one-vertex Δ-complexes such as T_min was not established; the TV92 independence statement of §2.3 is for triangulations). The repo uses Δ-complexes; independence of the decomposition is BK10 Thm 4.4(4), which covers T_min.
3. **Cylinder amplitude.** KKR Eq. (83): T V = D^{−2|V_M|+|V_∂M|} Σ_φ ∏_{interior e} d_{φ(e)} ∏_{∂ e} √d_{φ(e)} ∏_t g_t^φ, with g_t = F-symbol / √(d_m d_n) (Eq. (81)). For the staircase on T×[0,1], |V_M| = |V_∂M| = 2V, giving D^{−2V}, which is the prefactor in D-003; the √(∏ d_x d_y) boundary factor and ∏ d_t ∏ d_δ interior factor also match the structure of D-003. D-003 uses plain Racah–Wigner 6j and positive dimensions ("signs cancel globally; verified"), whereas the TV phases i^{−Σ} and w_j² = (−1)^{2j} d_j appear in D-004 (tents). I did not verify that KKR's unitary F-symbol equals √(d_m d_n)·{6j} for SU(2)_k; the equality of the repo's P_T with the TV cylinder operator therefore rests on D-003's own validation (idempotence, symmetry, rank checks; T-030..T-036) plus the cited gluing/independence results, not on a term-by-term match to a source.
4. **Ambient space.** KKR use all (ℂ^m)^{⊗|E|}; TV92, BK10 and Kirillov use admissible colourings (via H(C,l)=0 for inadmissible triples). Step 4 and the test below show the two agree for the repo's operator.
5. **Orientation/duality.** BK10 and Kirillov colour oriented edges with l(e)=l(e)^*; SU(2)_k objects are self-dual, so edge orientations do not affect the label space. The Frobenius–Schur sign of half-integer spins is a gauge/phase matter handled by D-003/D-004, not a dimension matter.

## 3. Numerical consistency checks (new, not frozen)

`tests/test_ambient_space.py` (run: `PYTHONPATH=src python -m pytest -q tests/test_ambient_space.py`; 12 passed):
- dim of the enumerated admissible basis equals `count_formula(F,k)` (= N_T) for T_min at k=1,2,3, T_{2×1} at k=1,2, T_{2×2} at k=1 (the frozen T-020..T-022 already cover several of these; included for self-containment);
- for T_min at k=1,2,3 and T_{2×1} at k=1, the D-003 amplitude is evaluated on the *full* label space (all (k+1)^E labellings, inadmissible ones included): every row and column of an inadmissible labelling is exactly 0.0, the admissible block equals the projector built on `admissible_basis` (to 1e-12), the full operator is idempotent (1e-10), and its rank equals that of the admissible block.
- for T_min with one triangle split 1→3 (the split torus of Step 3) at k=1,2, the D-003 P_T is neither symmetric nor idempotent and its trace is not (k+1)² (`test_cylinder_formula_is_not_a_projector_on_split_minimal_torus`).
The first two support Step 4 as an implementation check (they use the repository's `sixj`, so the zero-off-admissible convention is an input, not something tested); they do not test the identification of P_T with the cited operator (item 3 above).

## 4. Summary of what remains an input

- READ and cited with locators: Steps 1, 3, 5 (BK10 Def. 4.1, Eq. (4.1)–(4.2), Thm 4.4(3)(4); Kirillov Eq. (4.1), Thm 5.1, Lemmas 5.3–5.4; KKR §6.6 Eq. (79)–(80), §7.2 Eq. (84), §7.3 Eq. (86); TV-V §3.1, §9.4; TV92 §2.1, §2.3, §7.1).
- From the convention that the q-6j symbol is zero off admissible triads (Step 4): vanishing of the cylinder amplitude on inadmissible labellings; the code's implementation of it is checked numerically.
- The repository's fusion rule is identified with the truncated Clebsch-Gordan rule and the Verlinde formula in `SU2kFusionRules.lean` (see `SU2k-fusion-identification.md`).
- NOT READ: Turaev's book, ch. VII (cited by TV-V §9.4 as [Tu, VII.3]); Barrett–Westbury 1996 (cited by BK10 as [BW1996], the source for "this definition coincides with the one in [BW1996]"); Robert 1995; any source proving SU(2)_k is spherical fusion; the BK10 identification with TV92 beyond BK10's own sentence.
- Term-by-term identification of the repo's P_T (D-003) with the cylinder operator (convention item 3), updated 2026-12-26: reviewed drafts, not `proved`: `projector-identification.md` Theorem I (to the (E1) sum), and `skein-normalisation.md` Theorem D (to Balsam-Kirillov's amplitude for its category C). KKR's unitary F-symbols are still not compared.
- FALSE for general torus Δ-complexes: idempotence and symmetry of the D-003 P_T (Step 3, counterexample).
- Idempotence of P_T for T satisfying the hypotheses of Theorem I (connected, orientable, (b)), `T_min` included, updated 2026-12-26: covered for every k by reviewed drafts, conditional as stated in Step 3; not `proved`.
- Pointer, not used for any class: TV-V Theorem 11.2 (|Σ|_C ≅ τ_{Z(C)}(Σ)) and Lemma 11.3 (equal dimensions, only Σ=T² needed for Thm 11.1) are the route to dim Z_TV(T²) = rank Z(C); for modular C, Z(C) ≃ C⊠C̄ (KKR §6.1, citing Müger) would give (k+1)². The Müger step was not read when this was written (see the next section), and M-004 is not addressed here.

## Locator verification, issue #40 (2026-12-19; additive; no class change)

- "NOT READ: any source proving SU(2)_k is spherical fusion" is updated: Rowell, arXiv:math/0503226v3, Sections 3.1, 4.1, 4.2 and Theorems 4.1-4.2 (READ) state that C(sl_2, l, q = e^{pi i/l}) is a semisimple Hermitian ribbon category, modular (Bruguieres criterion; [TW1] for invertibility of S), unitary (Wenzl/Xu). It is a survey citing primary proofs (not read): status SECOND-HAND for the primary theorem. Details: M-004-sources.md, final section.
- "NOT READ: Turaev's book, ch. VII": still UNOBTAINABLE first-hand. Second-hand, via Turaev-Virelizier arXiv:1006.3501 (READ): [Tu] Section VII.3 is the procedure removing skeletons ("pseudo-TQFT" to TQFT); Chapter IV the graph-TQFT extension; Chapter III Section 3 the isomorphism criterion.
- "The Müger step was not read": READ now: [Mü2] Theorem 7.10 (published JPAA 180 (2003) p. 206; same number in arXiv v1); details in M-004-sources.md.
- Barrett-Westbury 1996, Robert 1995: not re-attempted beyond a search that found no free copy of Roberts's *Skein theory and Turaev-Viro invariants*, Topology 34 (1995) 771-787 (UNOBTAINABLE).

## Changes after review r1 (2026-12-24)

Review: `Math/reviews/AMBIENT-r1.md` (branch `review-39-x001-amb`, PR #48). No evidence class is changed.

| finding | change |
|---|---|
| Error 1 (M-001/M-005 cited for idempotence of P_T) | Step 3: replaced by M-007 for T_min (certified k), numerical results for the small lattices, open otherwise; PR #46 noted as pending. §4 lists the open point. |
| Gap 2.1, nit 1 (nature of Step 4) | Step 4 now says the vanishing follows from the zero-off-admissible-triads convention, not from the Racah formula. |
| Gap 2.2 (test not independent) | Step 4, §3: the test cannot test the convention; says what it does check. |
| Gap 2.3 (full-space operator definition) | Step 4: defined by the D-003 formula with the zero extension; rows and columns both stated. |
| Gap 2.4 (P_T = A_N not derived) | Not fixed here: open on main, flagged in convention item 3 and §4; draft PR #46 is pending. |
| Nit 2 | No change requested. |
| Nit 3 | §4 now points to `SU2kFusionRules.lean`. |

## Changes after review r2 (2026-12-24)

Review: `Math/reviews/AMBIENT-r2.md`. No evidence class is changed.

| finding | change |
|---|---|
| Error 1 (idempotence for general T is not open but false) | Section 0: scope of (A) restricted. Step 3 and section 4 rewritten; counterexample committed (`scripts/check_general_T_projector.py`, `results/ambient_general_T.json`, test); related to the hypotheses (a), (b) of the sign lemma in draft PR #46, cited as pending. Step 4 unaffected. |
| Nit 1 (commit reviewed by PROJID-r1) | Step 3 names `2824ffc` and `524096b`. |
| Nit 2 (lattice evidence incomplete) | Step 3 lists the further committed cases. |
| Nit 3 (G1 = G2 sufficient, not necessary) | Step 3: the condition is G₂G₁ = 1 on the image of A. |

## Changes after review r3 (2026-12-25)

Review: `Math/reviews/AMBIENT-r3.md` (PR #61), accept-with-fixes (minor). No evidence class is changed.

| finding | change |
|---|---|
| Error 1 (review status of PR #46) | Step 3 rewritten: PROJID-r2, PROJID-r3 and head `e9061b6`; hypotheses, h = g, and idempotence conditional on (C1), (C2). Section 4 OPEN bullet matched. |
| Error 2 (test count) | Section 3: 12 passed; split-torus test listed. |
| Gap 1 (`Math/NOTATION.md` row 𝓗_TV(T²)) | Resolved after the review by commit `9b3e69f` (NOTATION-D1 in `DEVIATIONS.md`): the rows now restrict the realisation as im P_T to T_min and T_{Lx×Ly}. |
| Nit 1 (section 0) | "restricted at most to". |
| PROJID-r3 W5 (`Math/reviews/PROJID-r3.md`, PR #64; description of the draft out of date) | Step 3 now carries a dated description (2026-12-25) of the draft at `e9061b6`. |

## Changes of 2026-12-26 (not reviewed)

Step 3 and section 4 brought up to date with the merged reviewed drafts; TV92 pp. 870-872 and 888 read from the PDF (the operator printed as Θ in the earlier WebFetch extract is Φ there; independence of the triangulation is stated on p. 872). No evidence class is changed.
