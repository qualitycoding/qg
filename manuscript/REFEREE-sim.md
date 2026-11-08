# REFEREE-sim.md: simulated peer review of manuscript/main.tex

Step: S-016 action 4. Reviewer: independent fresh-context subagent (Claude), 2026-09-23. This is an **AI-simulated**
review. It is not peer review, and the manuscript's "Use of AI Tools" statement already says so.

Inputs read: `manuscript/main.tex` (348 lines), all `manuscript/generated/*.tex`, `manuscript/refs.bib`,
`math/EVIDENCE_LOG.md`, `math/STATEMENTS.md`, `math/proofs/M-003.md`, `math/EXPLORATION.md` (X-001 heuristic),
`manuscript/REVIEW-wording.md` (both passes), `research/NOVELTY.md`, `research/addendum_k16.md`,
`src/tvtorus/{projectors,spectrum,cli,legacy,qgroup}.py`, all `results/*.json`, `legacy/*.py`,
`legacy/spectra_data.csv`, and the legacy git history (`legacy.bundle`, 6 commits). No file other than this one was
created or edited.

The two referees below are written as if they could see the manuscript and its cited reproducibility archive.
Point numbers are stable (R1.n, R2.n, Ed.n) so that a response document can cite them. Every point is tagged
**[Major]** or **[Minor]**. main.tex line numbers refer to the 348-line version reviewed.

---

## Referee 1 report (TV/Levin–Wen TQFT, spin networks, 2+1 quantum gravity)

### Summary of the submission

The note corrects an earlier Zenodo record, which claimed that the "spectral gap of the Hamiltonian constraint" of a
Turaev–Viro (TV)-type model on the torus scales as a fractional power of Λ ∝ k⁻². It makes three points:

(a) The operator in the legacy code is not a projector.
(b) The TV cylinder projector P_{T_min} on the one-vertex torus is (numerically) an idempotent of rank (k+1)². So
    H_min = I − P_{T_min} has spectrum {0,1}, and by an elementary lemma its gap is exactly 1, for k = 2..12.
(c) On a few small lattices, the commuting-projector Hamiltonian H_loc = Σ_v (I − P_v) has an integer spectrum,
    with gap 2 at k = 1 and gap 1 at k = 2, 3. This is stated as a Conjecture restricted to six computed cases.

The note does not claim novelty, which is appropriate. The mathematics in Lemmas 1–3 and Proposition 1 is correct;
I checked each proof, including the archived M-003 counting proof. The central correction is right: a finite
commuting-projector Hamiltonian has an integer spectrum, and the v1 "Λ^0.895 gap" does not exist for such an
operator. My concerns are about four things:
- whether the computed operator has actually been shown to be the TV amplitude;
- what "gap exactly 1" means physically, and how that is framed;
- the status and novelty framing of Conjecture 1, whose content I believe follows from standard anyon theory;
- citation of results that are theorems in the literature but are treated here as merely numerically supported.

### Points

**R1.1 [Major]: The identification of the computed P_T with the TV cylinder amplitude is under-evidenced, and the
paper never writes the operator down.** The exactness claims (abstract l.19–22; Main result l.161–165) rest on
"P_{T_min} is the Turaev–Viro cylinder amplitude, an idempotent by the TV gluing axioms". But the manuscript gives
no formula for the matrix elements of P_T. It gives none for P_v either; "the Turaev–Viro tetrahedron phase" (l.98)
is never defined. So a reader cannot check that the object computed is the TV amplitude, and that is exactly the
failure the erratum attributes to v1.

The only evidence that the computed operator is the TV cylinder, and not some other idempotent of the same rank, is:
(i) idempotence and symmetry;
(ii) rank (k+1)²;
(iii) one gauge comparison with the TV-normalised tents, on T_{2×2} at k = 1 (l.146–148, caveat (i) l.233–236).

Idempotence plus the correct rank is a weak fingerprint, because many projectors of rank (k+1)² exist. The single
gauge check is at k = 1, which is the least discriminating level: SU(2)_1 is abelian, all 6j symbols have fixed
magnitude, and only signs are tested. It also runs on a lattice, not on T_min, which is the case every headline
number is about.

There is also an unexplained inconsistency. l.97–99 says a construction with "positive weights and no TV phase is
**not** a projector". Yet P_T is computed "in a positive-weight gauge" (l.233), and the code
(`_cylinder_minimal`/`_cylinder_general`) uses real dimensions d_t, d_δ with no phase. The reader needs to be told
why positive weights are admissible for the staircase but not for the tents.

Requested:
- (a) Write the explicit amplitude for P_T (the staircase prism: three tetrahedra per triangle, interior vertex and
  edge weights, normalisation D^{−2V}) and for P_v, including the phase convention, in the main text or an appendix.
- (b) Explain in one paragraph why the phase-free, positive-weight staircase is gauge-equivalent to the TV
  normalisation. For example, say which sign factors cancel pairwise across the glued prisms.
- (c) Add at least one independent consistency check at k ≥ 2 that goes beyond idempotence and rank. Options:
  - state and verify Tr P_{T_min} = Z_TV(T² × S¹);
  - compute the action of the modular S-transformation on im P_{T_min} and compare with S ⊗ S̄;
  - repeat the staircase/tents gauge comparison at k = 2 on the smallest lattice where it is feasible.
- (d) Until (c) is done, change "by construction" (l.233) to wording that states the evidence actually available.

**R1.2 [Major]: The headline "gap exactly 1, not k-dependent" conflicts with the paper's own statement that
nonzero eigenvalues are unphysical.** §2 (l.104–107) and caveat (ii) (l.237–238) say correctly that only the kernel
of a constraint operator is physical, and that f(H) with any positive f vanishing only at 0 has the same kernel.
Then "the gap" is a normalisation convention and has no invariant value. Yet the abstract, the Main result and the
Conclusions (l.305–307) lead with "gap exactly 1 ... not a k-dependent or Λ-dependent quantity" as the corrected
physics. That is the same category of statement as the withdrawn v1 claim, only with a different value.

The logically sound correction is: (1) the v1 "gap" is not an observable of a constraint operator; (2) for the
canonical commuting-projector normalisation the nonzero spectrum is integer, so no fractional power law can arise
from it.

Separately, "the correctly constructed operator" (l.47) and "the correct Turaev–Viro projector Hamiltonian"
(abstract) imply uniqueness. Hamiltonian-constraint operators whose solutions are TV amplitudes but which are
difference operators, not projectors [BDG14, already cited], have the same physical kernel and non-integer nonzero
spectra. Please:
- say that I − P is *a canonical choice* with the intended kernel, not *the* correct Hamiltonian constraint;
- state which reading the gap values are meant in. In the condensed-matter (Levin–Wen) reading, the gap is
  physical once couplings are fixed. In the constraint (gravity) reading, it is not.
- restructure the abstract and Conclusions so that the kernel statement (dim ker = (k+1)², v1's (k+1) is wrong) and
  the "v1 gap is not an observable" statement lead, with "gap = 1" presented as a property of the chosen
  normalisation.

**R1.3 [Major]: The relationship to gravity needs one more explicit hedge, and the Conclusions' "Λ-scaling"
sentence contradicts the Introduction.** The Introduction correctly calls the TV–gravity connection heuristic and
declines to state any Λ(k) relation (l.34–36). The Conclusions (l.311–314) then say "No power-law or Λ-scaling gap
can exist for a Hamiltonian built as a sum of commuting projectors". Without a Λ(k) map, "Λ-scaling" has no
content. What the lemma supports is "no non-integer, continuously varying k-dependence of the gap".

More substantively, the TV ↔ Euclidean-gravity-with-Λ correspondence is a semiclassical, large-k statement: 6j
asymptotics approach the Regge action with a cosmological term. Every computation here is at k ≤ 12 on
triangulations with at most 9 vertices, far from any semiclassical regime. So the correction's positive results say
nothing about gravity in either direction. The right claim is that the v1 inference was invalid, not that gravity
lacks such a gap.

Please:
- add one sentence to that effect;
- replace "Λ-scaling" in the Conclusions with the k-statement;
- note that "2+1D" in the corrected record's title refers to a Euclidean TV state sum. The title is inherited and I
  do not ask that it change.

**R1.4 [Major]: Conjecture 1 is a category error as stated. It "conjectures" six cases that have already been
computed.** The restriction added in response to the earlier scope-creep finding (REVIEW-wording Issue 4) fixed the
over-generalisation, but it created a statement with nothing conjectural in it. The six (k, L_x, L_y) values are
numerically supported facts, reported in Table 5, and the theorem-environment word "Conjecture" signals a claim
beyond the evidence. That is exactly what the bracketed title then denies. A referee reading "Conjecture" will
assume the authors conjecture the general pattern (gap 2 at k = 1 and gap 1 for all k ≥ 2, on all torus lattices),
which the text disclaims.

Choose one of:
- (a) relabel it Observation 2 (numerical, six cases);
- (b) state a genuine conjecture (general k ≥ 2, general lattice), explicitly labelled as extrapolation beyond the
  computed cases, supported by the six cases and by the argument in R1.5.

As written it is neither. Also: the Conclusions (l.309–311: "e.g., 2 at k = 1 and 1 at k = 2,3") give these values
with no lattice qualifier and read as general. Add "on the lattices of Table 5".

**R1.5 [Major]: The content of Conjecture 1 appears to follow from standard anyon counting in
Z(SU(2)_k) ≅ SU(2)_k ⊠ SU(2)_k-bar, and the "no prior published statement" sentence (l.209–211) is unsafe.**

A back-of-envelope argument, which the authors' own `math/EXPLORATION.md` sketches but the manuscript omits:
1. With the vertex (admissibility) constraints imposed on the Hilbert space, a violated tent carries a pure flux
   x = (a, a) with a ≠ 0.
2. A single such flux on a closed torus is allowed only if the once-punctured torus space is nonzero. Its dimension
   is Σ_y N_{xy}^y = (Σ_b N_{ab}^b)². This vanishes for every a ≠ 0 at k = 1 (doubled semion), so excitations come
   in pairs and the gap is 2.
3. For k ≥ 2 it is nonzero for a = 1, so the gap is 1.
4. The argument also predicts the multiplicities of the first excited level:
   - k = 2: one state per vertex, giving 4 on T_{2×2} and 6 on T_{3×2};
   - k = 3: (N_{1,½}^½ + N_{1,1}^1)² = 4 per vertex, giving 16 on T_{2×2};
   - k = 1: C(V,2) · 4 states at energy 2, giving 24 on T_{2×2}, 60 on T_{3×2} and 144 on T_{3×3}.

I checked these predictions against the level multiplicities archived in `results/explore_x001.json` and
`results/lattice_tents.json` (4, 6, 16; 24, 60, 144). All six match. The argument makes an identification that the
authors should verify: that a single tent violation carries a pure flux of type (a, a). Given that, it predicts the
pattern for all k and all torus lattices.

In addition, Vidal et al., "Partition function of the Levin–Wen model" (Phys. Rev. B 105, L041110;
arXiv:2108.13425) gives the full Levin–Wen spectrum with degeneracies on arbitrary surfaces for any input category.
If the tents Hamiltonian is the Levin–Wen plaquette Hamiltonian, the gap and its multiplicity are then a corollary.
The authors' novelty log shows they found this paper but assessed it from its abstract only.

Requested:
- cite Vidal et al.;
- include the anyon-counting argument as a Remark, clearly marked heuristic, or promote it to a proof;
- compare its predicted multiplicities with the computed levels, which would add a second, independent validation of
  the tents construction (see R1.1);
- delete the "no prior published statement" sentence, or replace it with "this pattern is expected from [Vidal et
  al.; anyon counting] and is confirmed on the cases computed".

A note that stresses it claims no novelty should not end on a priority-style claim for its one exploratory result.

**R1.6 [Major]: The TV state-space dimension and the LW = TV identification are theorems in the literature but are
under-cited here.** dim Z_TV(T²) = (k+1)² for SU(2)_k with all spins follows from TV_C ≅ RT_{Z(C)} with
Z(C) ≅ C ⊠ C̄ for modular C, and dim Z_RT(T²) = |Irr|. The main sources are Turaev's monograph (*Quantum Invariants
of Knots and 3-Manifolds*, de Gruyter 1994) and Turaev–Virelizier, *Monoidal Categories and Topological Field
Theory* (Progress in Math. 322, Birkhäuser 2017). As I understand it, the latter proves TV_C ≅ RT_{Z(C)} for
spherical fusion categories.

The manuscript instead supports this with "consistent with ... (see [TV92, Rob95, BK10])", where BK10 is an arXiv
preprint. A physics referee will read that as either under-citation or doubt about a textbook fact. I understand
the project's evidence-class rule requires a pinned source before calling something "cited". The fix is to pin one
of the monographs above, not to leave a standard theorem hedged.

Please also:
- cite Kirillov Jr., "String-net model of Turaev–Viro invariants" (arXiv:1106.6033), or equivalent, for the
  identification of the tents Hamiltonian with the TV/Levin–Wen commuting-projector model;
- confirm that the locator "[TV92, Thm. 1.3.A, §2.3]" (l.96, 163) really supports "realising H_TV(T²) as im P_T".
  The boundary-state-space/cylinder-projector construction is usually attributed to Turaev's book rather than to the
  closed-manifold invariant paper, and I could not confirm the locator from memory.
- make sure every source cited for a specific claim (Rob95 in particular) has actually been consulted for that
  claim.

**R1.7 [Minor]: Explain why k = 1 is excluded for H_min.** At k = 1, N_{T_min} = 4 = (k+1)², so
P_{T_min} = I, H_min ≡ 0, and Lemma 1's hypothesis rank P < N fails: there is no gap. That is presumably why the
range starts at k = 2. Say so in one sentence. It also illustrates R1.2: "the gap is 1 at every k" needs k ≥ 2.

**R1.8 [Minor]: Weights and reality.** The weights w_j² = (−1)^{2j} d_j (l.97) are negative for half-integer j,
so w_j is imaginary, yet Lemmas 1–2 are stated for real symmetric matrices. The code builds complex amplitudes and
discards an imaginary part below 10⁻¹². Please state that the TV phase i^{−2Σj} combined with these weights makes
every matrix element real, and give a one-line reason. It would also help to connect (−1)^{2j} to the
Frobenius–Schur indicator of spin j, which is why the signs are needed.

**R1.9 [Minor]: The lattices are small and T_{2×2}, T_{3×2} are not simplicial.** Both have multi-edges; TV and
Levin–Wen are fine on such pseudo-triangulations, and the code handles them. Say so, and avoid calling
T_{2×2}/T_{3×2} "refined" triangulations of T_min unless they are related by Pachner moves. Note that 9 vertices is
the largest case.

**R1.10 [Minor]: The `legacyquote` passage (l.41–45) is an italicised paraphrase, not a quotation.** Either quote
v1 verbatim with page numbers, or label it "(paraphrase of v1's abstract and §§...)". The phrase "of claimed
dimension (k+1)-fold" is not grammatical.

**R1.11 [Minor]: l.182–184, "The v1 value k+1 is instead the Reshetikhin–Turaev ... ground-state count for a
single chiral half".** This attributes a reason for v1's number that the evidence does not show. Say "coincides
with", and cite Witten (1989) or Verlinde (1988, already cited) for dim Z_{CS}(T²) = k+1 rather than BK10.

**R1.12 [Minor]: Proofs are deferred to the archive.** Lemma 2 ("full details in the archive"), Proposition 1
("proof sketch") and Lemma 3 ("full algebra") point to `math/proofs/*.md`. A journal version should put the short
proofs in an appendix. They are each half a page. Also note that N_T = Σ_m S_{0m}^{−F} is the Verlinde dimension
for genus F/2+1, which is the first Betti number of the dual graph, and cite it as such. It is a known identity.

**R1.13 [Minor]: Wrong cross-reference.** l.48–49: "the six lattice cases of §\ref{sec:erratum}'s companion
results". The six cases are in §3 (Table 5), not the Erratum.

**R1.14 [Minor]: Title versus body.** The title asserts generally that "Turaev–Viro projector Hamiltonians on the
torus have integer spectra". The body says commutation is "checked numerically before this lemma is invoked". Both
are defensible, but they should agree. Either treat commutation of TV/LW tent projectors as the cited theorem
([LW05, KKR10], and see R1.6) with numerical checks as confirmation, which supports the general title, or narrow
the title.

### Recommendation (Referee 1)

Major revision. The correction is valid in substance, but the paper must (i) show that it computes the operator it
names (R1.1), (ii) stop presenting a normalisation convention as the corrected physics (R1.2, R1.3), and (iii) fix
the status, and I believe the explanation, of its one exploratory result (R1.4, R1.5).

---

## Referee 2 report (numerical linear algebra, computational rigour, forensic claims about the legacy code)

### Summary of the submission

The note provides:
- a re-implementation of a published calculation (a legacy-faithful module);
- an erratum that catalogues specific defects in the legacy code and paper (E1–E4);
- a corrected computation: dense diagonalisation of H_min for k = 2..12 (N ≤ 455) and of H_loc on six small lattices
  (N ≤ 8256).

The numerical work is careful. Errors are at the 10⁻¹⁵ level, far inside the stated 10⁻¹⁰ tolerance. Tables and
macros are generated from JSON, and a previous audit (REVIEW-wording.md) found no remaining transcription errors. I
spot-checked the archive and agree.

My concerns are about three things:
- whether the exactness chain is logically tight, given how the matrices are built;
- whether the tables report the evidence that the lemmas actually need;
- whether the erratum's forensic statements are stated no more strongly than the evidence allows, and fairly.

Several erratum headings are stronger than the evidence behind them, and some important supporting facts sit in
the archive but are missing from the paper.

### Points

**R2.1 [Major]: The exactness chain has an unstated link, and one reported check is vacuous.** The headline
"spectrum exactly {0,1} ... not an approximation" (abstract; l.161–165) needs three things:
- (A) the computed P is the TV amplitude (see R1.1);
- (B) the TV gluing axiom implies P² = P;
- (C) P = Pᵀ, because Lemma 1 assumes a real symmetric matrix.

The cited gluing axiom delivers (B) only. (C) is never argued; it is only measured.

For the lattice staircase rows (Table 4, "cylinder"), symmetry is **imposed by construction**. `_cylinder_general`
computes only entries i ≤ j and mirrors them (`P[i, j] = P[j, i] = val`), and `results/lattice_staircase.json`
records sym_err = 0.0 exactly for all three rows. So the "sym" component of those rows' max(idem, sym, comm)
column carries no information. The idempotence check does, because a wrongly mirrored non-symmetric amplitude would
generically fail it. This is the same upper-triangle mirroring the legacy code uses (see R2.3), which makes it
especially important to disclose.

Requested:
- (a) note that idempotence alone gives spec ⊂ {0,1}, because idempotent matrices are diagonalisable, and restate
  Lemma 1, or add a remark, so the exactness argument does not depend on the numerically measured symmetry. PSD-ness
  of H and orthogonality of the eigenspaces then need symmetry, which should come from a cited reflection/unitarity
  property of the TV amplitude.
- (b) state in the caption of Table 4 that the staircase lattice matrices are symmetrised by construction. Better,
  compute the lower triangle independently for at least the smallest case and report the true asymmetry.

**R2.2 [Major]: The integer-spectrum evidence for H_loc is indirect and partly unreported, and the tables round
away what they should show.** Lemma 2 needs each P_v to be a symmetric idempotent and the P_v to commute pairwise.
Tables 4 and 5 report max(idem, sym, comm), where "idem" and "sym" are the errors of the **product** Q = ∏_v P_v
(`cli.py _record_lattice/_record_explore`), not of each P_v.

Per-P_v idempotence is checked in the test suite (T-035) but is not reported anywhere in the paper. sym_err is not
recorded at all for the T_{3×2} cases. The direct evidence, the deviation of each computed H_loc eigenvalue from the
nearest integer, is in the archive (`levels`, at most 1.6 × 10⁻¹⁴ over all cases) but is not reported. Only for
H_min is an analogous bound (\valMaxDevSpec) given.

Finally, the "gap" columns print round(gap). A non-integer gap such as 1.4 would print as "1", so the table cannot
by itself support "integer spectrum".

Requested:
- add a column, or a caption bound, for max_i |E_i − round(E_i)| of H_loc per case;
- report per-P_v max idempotence/symmetry errors (sparse, cheap);
- record sym_err for T_{3×2};
- either print the unrounded gap deviation or state explicitly that the printed gap is rounded and give the maximum
  deviation.

**R2.3 [Major]: E1 describes the legacy operator imprecisely and leaves out the facts that make the finding
decisive.** "builds a single Racah–Wigner 6j matrix element as its operator" (l.244) is not a definition: a matrix
element is a number. Please write the formula explicitly:

  P_leg[(abc),(a′b′c′)] = √(d_a d_b d_c d_{a′} d_{b′} d_{c′}) · D⁻¹ · {a b c; a′ b′ c′}

on the C(k+3,3)-dimensional span of admissible triples. Say explicitly that this is **the same Hilbert space as
H_min**, which is what makes the comparison in Figure 1(b) meaningful.

Then state two facts:
- the released code evaluates only the upper triangle and mirrors it. The matrix defined by the formula itself is
  far from symmetric: max |P − Pᵀ| ranges from 0.97 to 3.74 over k = 3..12 (`legacy.json` asym_raw). The negative
  eigenvalues and "no zero modes" therefore refer to the code's mirrored matrix, and the paper should say so.
- report the idempotence defect, which M-006 asserts but the text does not quote: ‖P² − P‖_max ranges from 5.9 to
  255 for the mirrored matrix and from 3.8 to 142 for the raw formula.

Optional, but valuable for fairness and pedagogy: one or two sentences diagnosing *why* the operator fails. The
normalisation is 1/D rather than a sum over an interior label with weight d_s/D², and there is a single 6j symbol
rather than the product the prism amplitude needs. The fact that P_leg has eigenvalues growing roughly as k² (min
eig(H_leg) runs from −2.4 to −55) is consistent with a normalisation error, and saying so would turn E1 from a
verdict into an explanation.

Also note that the smallest |E| is 1.0 × 10⁻³ (k = 12). "No zero modes" is therefore robust to any near-zero
threshold below about 10⁻³, not only to the 10⁻⁸ used. Say this, because 10⁻³ is not large.

**R2.4 [Major]: E2's heading is a universal negative stronger than the evidence shown, and parts of E2 are not
characterised fairly.** "the published Table I values are not produced by any code in the legacy repository"
(l.259). The text supports this with a single case (k = 4). For a claim of this kind I would expect:
- (a) a statement that all k = 3..12 were run;
- (b) a statement that the **whole history** was checked. The repository has six commits. `figure_4_breathing_mode.py`
  and `figure_5_final_scaling.py` were each added once (commit e407c4a) and never modified. I checked `legacy.bundle`.
- (c) acknowledgement that both legacy scripts carry comments ("UPDATED: Single-vertex formulation", "values from
  the revised Table I"). These indicate an earlier, unreleased formulation. So the most defensible statement is "not
  reproduced by the released code at any commit of the repository", not "not produced by any code".
- (d) clarity that the published Table I values are **exactly half** of the values in the repository's own
  `spectra_data.csv`. The published numbers are therefore a factor-2 rescaling of a data file that is in the
  repository, even though the code that generated that file is not. The current wording ("holds exactly twice the
  published Table I values") is accurate, but it follows the "not produced by any code" heading in a way that
  suggests fabrication rather than an undocumented processing step. Please phrase neutrally.

Table III: the text says the printed probabilities "are reproduced only as an average of the five lowest
eigenvectors". The released script does exactly that (`prob_vac = sum(evecs[:,0:5]**2)/5`), so Table III **is**
reproduced by the released code. The problem is interpretive. H_leg has no degenerate ground space, so averaging
|ψ|² over its five lowest eigenvectors does not define a ground-state property. Reword E2 so that this is not
presented as a reproduction failure.

**R2.5 [Major]: The statistics in E3 are misapplied, and the most telling check is left out.**
- (a) The Table I values are deterministic outputs of a computation, not measurements. The OLS standard errors
  (γ ± 0.0094, A ± 0.037) are residual-scatter diagnostics, not uncertainties. So "A ≠ 0" (l.287) is not a
  statistically meaningful statement, and neither is v1's own "±0.01".
- (b) The three-parameter fit has A = −0.215 < 0, which implies a *negative* asymptotic "gap". It is also a
  three-parameter fit to ten points with strongly correlated parameters, and no goodness-of-fit comparison is given.
  (REVIEW-wording already removed "equally good"; the remaining text still implies the alternative is a serious
  competitor.) Present it purely as an illustration of non-identifiability over a narrow k range, report the
  residuals of both fits, and drop the significance language.
- (c) The archive already contains a stronger and more physical demonstration that is not used. With the
  standard shift k → k+2 (Λ ∝ (k+2)⁻², natural for q = e^{iπ/(k+2)}), the same Table I data give γ ≈ 1.03
  (`legacy.json` fits.gamma_kplus2 = 1.028; macro \valGammaKplusTwo defined but unused). The v1 "physical exponent"
  moves by more than ten of its own quoted error bars under a routine convention change. That point belongs in E3.
- (d) "the published pair, obtained independently by the original authors" (l.285–286). The manuscript cannot
  know that β and γ were obtained independently, and the v1 record appears to have the same author group as this
  note (see Ed.2). Say instead that the published pair satisfies the identity to the precision reported, so the
  quoted γ carries no information beyond β.

**R2.6 [Major]: E4 overstates in two places and is imprecise in a third.**
- (a) "both are impossible admissible-labelling counts" (l.292). What is shown is that 1152 and 39304 differ from
  the admissible-labelling count for v1's own stated triangulations and label set. v1 Table II lists V = 4, E = 12
  and V = 6, E = 18, which match T_{2×2} and T_{3×2}, and the correct counts at k = 3 are 5600 and 288000.
  "Impossible" suggests no convention could produce them, which is not shown. Say "inconsistent with the count for
  the triangulations and label set stated in v1".
- (b) "uses half powers of q" is not in itself an error, because many conventions use q^{1/2}. The error is the
  combination: the legacy `generate_6j_symbols.py` computes sin(nπ/(2k+4))/sin(π/(2k+4)), i.e. quantum integers at
  level 2k+2. State this formula.
- (c) k = 16 addendum: that script and its outputs were committed on 1 June 2026, after v1 was published (26–27 May
  2026). They are therefore not part of v1's published claims; say so. "its own two output files report
  contradictory gap values for the same computation" is accurate but opaque. The two files read the *same* spectrum
  at different indices (k+1 = 17 versus 34), giving Δ = 0 and Δ = 0.0101. They also find 34 = 2(k+1) zero modes
  where the script itself expects 17. State this directly.
- Also quantify the 6j_table_k4.json finding: how many entries break tetrahedral symmetry, and by how much. The
  inadmissible triple is (½, ½, ½).

**R2.7 [Major]: Reproducibility and availability statements are not publication-ready.** The typeset Data
Availability section (PDF text, from \valZenodoConceptDOI / \valZenodoDOI) currently prints internal process text:
"Concept DOI: unavailable (robots-blocked API path this session; see research/addendum_k16.md) -- needs
authenticated ZENODO_TOKEN access (S-017/S-019) or the human to confirm. This version's DOI: (version DOI not
assigned: Zenodo v2 not yet published)".

The Codeberg "mirror" address given for the new code (`codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo`) is the
address of the **legacy** repository. Either the correction is being pushed into the legacy repository, in which
case say so, or the address is wrong.

The legacy snapshot is described as "at the pinned commit used throughout" without giving the hash (3d5890d…). The
software environment (numpy/scipy/LAPACK versions) is not stated in the text.

All of these must be fixed before publication.

**R2.8 [Minor]: Define the error measures.** idem_err, sym_err and comm_err are entrywise max-abs, absolute rather
than relative norms. Rank is the number of eigenvalues of the symmetrised (P + Pᵀ)/2 above ½. Levels are clustered
at 10⁻⁸, and the gap is the first eigenvalue above λ_min + 10⁻⁸. None of this is stated in the manuscript, and a
reader needs it to interpret τ = 10⁻¹⁰.

**R2.9 [Minor]: Kernel dimension is computed one way and should be cross-checked the other way.** dim ker H_loc is
reported as rank(∏ P_v). The zero-eigenvalue count of H_loc from the same diagonalisation is also available, and
the two agree in the archive. Report both, because their agreement is a cheap independent check of Lemma 2's
kernel statement.

**R2.10 [Minor]: Observation 1 is ambiguous about "the corresponding operator P" for H_loc.** Say it is ∏_v P_v.
Also note that H_loc's rank statement is covered only for k ≤ 3.

**R2.11 [Minor]: Disclose attempted-but-failed cases.** (k, L_x, L_y) = (4, 2, 2) and (3, 3, 2) were attempted and
ran out of memory (`lattice_tents_optional.json`, "not computed"). The paper says only that other cases "were not
computed". Selection disclosure matters for an exploratory numerical result. State in one sentence which cases were
attempted and why they failed.

**R2.12 [Minor]: Upper-bound macros are rounded to nearest.** Today \valMaxDevSpec 3.553 → 3.6 and
\valMaxIdemErrAll 1.665 → 1.7 happen to round up. A future rerun could print a "within X" bound below the true
maximum. Round bound macros upward.

**R2.13 [Minor]: The notation "10⁻³" for 1.0489 × 10⁻³** (\valLegacyMinAbsE; Table 3, k = 12 row) reads as an
order of magnitude next to "1.2 × 10⁻³". Print 1.0 × 10⁻³.

**R2.14 [Minor]: Figure 1(b)** puts a legacy quantity (min eig of H_leg, growing to −55) and H_min's minimum
eigenvalue (about 10⁻¹⁶) on one axis. Say in the caption that both operators act on the same space (see R2.3). If
it is a log axis, say how the sign is shown.

### Recommendation (Referee 2)

Major revision. The corrected numerics are sound, and I expect the core results to survive unchanged. But the
paper currently (i) reports a vacuous symmetry check alongside real ones (R2.1), (ii) omits the direct evidence for
its H_loc claim while showing rounded values (R2.2), and (iii) frames several erratum findings more strongly or less
charitably than its own archive supports (R2.3–R2.6). A correction that criticises another calculation's rigour has
to meet a higher bar than usual on exactly these points.

---

## Editor's decision

**Decision: Major revision.**

Both referees agree that the substance of the correction is sound. The legacy operator is not a projector. The
properly constructed commuting-projector operator has, on every computed case, an integer spectrum with ground-space
dimension (k+1)² rather than v1's k+1. Lemma 3 shows correctly that v1's "physical exponent" is an algebraic image
of β. Neither referee expects these conclusions to be overturned.

The revision is nonetheless major, not minor, for three reasons:
1. Several requested items need new computation or re-analysis, not rewording: an independent check at k ≥ 2 that
   the computed P_T is the TV amplitude (R1.1c); an unmirrored staircase check (R2.1b); per-P_v and
   integer-deviation reporting for H_loc (R2.2); and comparison of the H_loc multiplicities with anyon-counting and
   Levin–Wen partition-function predictions (R1.5).
2. The status of Conjecture 1 has to change, one way or the other (R1.4, R1.5).
3. The framing of "gap exactly 1" as the corrected physics is internally inconsistent with the paper's own caveat
   that nonzero eigenvalues are unphysical (R1.2, R1.3).

The erratum's forensic claims must be restated so that each is exactly as strong as the evidence shown, and fair
to the v1 record (R2.3–R2.6). In addition, the following editorial requirements are independent of the referees:

**Ed.1 [Major]: Remove all internal/process text from the typeset manuscript**, starting with the Data Availability
placeholders (R2.7), and resolve the Codeberg-address ambiguity.

**Ed.2 [Major]: Authorship and accountability.** The byline "G. H. S. C. Research" names no individual and gives
no affiliation or corresponding author. The AI-use statement refers to "the named authors" taking full
responsibility, but none are named. The journal requires at least one named human corresponding author who
accepts responsibility. The v1 record appears to have the same author group, so the note should also say
explicitly that it is the authors' own correction of their v1 record, and phrases like "the original authors"
(l.285) should be adjusted to match.

**Ed.3 [Minor]: The AI-use statement** says the proofs were "each independently re-derived and checked". Say by
whom: a named human, or AI tooling.

**Ed.4 [Minor]: Self-containment.** Move the short proofs now in the archive into an appendix (R1.12), and define
all notation used in the Setup, including the TV phase and the prism amplitude (R1.1a), in the paper itself.

The response should address each numbered point (R1.1–R1.14, R2.1–R2.14, Ed.1–Ed.4). For any point that the
authors decline, or that would require changing reported results, the response should say so explicitly, together
with the reasons.
