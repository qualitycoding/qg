# M-008: sources and exact verification of the q-6j identities (SU(2)_k)

**Statement (frozen, Math/STATEMENTS.md).** The q-6j symbols of Math/NOTATION.md satisfy (S) tetrahedral symmetry; (O) orthogonality
Σ_x d_x d_f {a b x; c d f}{a b x; c d g} = δ_fg for admissible data; (V) {a b c; 0 c b} = (−1)^{a+b+c}/√(d_b d_c); (D) D² = (k+2)/(2 sin²(π/(k+2))).

**Status after this note.** Evidence class unchanged (numerically-supported). New evidence: (i) open-access sources whose conventions match
the repository's, with locators from text actually read; (ii) an exact algebraic verification of (S), (O), (V), (D) for every k = 1..KMAX
(KMAX = 18, `results/m008_exact.json`); (iii) a complete proof of (D) for all k. (S), (O), (V) are *not* proved for general k here. *(Updated 2026-12-26: reviewed drafts, none `proved`, now cover them for every k >= 1: (S) `BE-gauge.md` section 2, from the Racah formula; (O) `BE-specialisation.md` Theorem O, resting on its Theorem B and Sears' transformation; (V), including its sign, the special value in section 5a of the same note, from the one-term Racah sum. This note does not rely on them, and no class changes.)*

## 1. Sources (all read in this session; see "not accessed")

**Primary convention match: Dittrich–Geiller, "Quantum gravity kinematics from extended TQFTs", arXiv:1604.05195 (open access).**
Appendix A (SU(2)_k data), read in full from the PDF text:
- (A3): [n] = sin(nπ/(k+2))/sin(π/(k+2)), [0]=1; d_j = [2j+1]; v_j² = (−1)^{2j} d_j. Identical to NOTATION (quantum integer, d_j, w_j ≡ v_j).
- (A4): D := (Σ_j v_j⁴)^{1/2} = √((k+2)/2) · (sin(π/(k+2)))⁻¹. This is (D) (v_j⁴ = d_j²). The source states it without derivation; §3 below proves it.
- (A5): Δ(i,j,k) = √([i+j−k]![i−j+k]![−i+j+k]!/[i+j+k+1]!) for admissible triples. Identical to NOTATION Δ.
- (A6)–(A7): Racah–Wigner q-6j {i j m; k l n} = Δ(i,j,m)Δ(i,l,n)Δ(k,j,n)Δ(k,l,m) Σ_z (−1)^z [z+1]! / ([i+j+k+l−z]![i+k+m+n−z]![j+l+m+n−z]![z−i−j−m]![z−i−l−n]![z−k−j−n]![z−k−l−m]!), z over the stated range. Term-by-term the same as `SU2k.sixj` (triads (j1 j2 j3),(j1 j5 j6),(j4 j2 j6),(j4 j5 j3) ↔ (i j m),(i l n),(k j n),(k l m)). **No convention mapping is needed for the 6j itself.**
- (A8): F^{ijm}_{kln} = (−1)^{i+j+k+l} √([2m+1][2n+1]) {i j m; k l n}.
- (3.9b) tetrahedral symmetry and (3.9c) orthogonality Σ_n F^{ijm}_{kln} F^{ijp}_{kln} = δ_mp (for the F-symbols, §3.2), (3.9d) reality; (3.9f) pentagon (Biedenharn–Elliott). The 6j-level statement (O) follows from (3.9c)+(A8): the sign (−1)^{i+j+k+l} is the same in both factors, and √(d_m d_p) = d_m when m=p; using the 6j symmetry {a b x; c d f} = {c b f; a d x} (swap upper/lower in columns 1 and 3) the sum over x becomes a sum over the sixth slot, so (3.9c) is exactly (O). `scripts/check_dg_F_relations.py` (float, k=5, `results/m008_dg_F_check_k5.json`) confirms (3.9c) with F from (A8): 784 cases, 0 failures at 1e-12.
- Locator caveats (honest): (3.9e) (normalisation, source of (V)) as extracted from the PDF text reads F^{ii0}_{jjk} = v_k/(v_i v_j) δ_ijk. Evaluated with (A8) and the repository's principal-branch v_j, the moduli agree in all 56 admissible cases at k=5 but the sign differs in 16 of them (same JSON, `norm_sign_fail`), so I do **not** cite (3.9e) for the sign in (V); its modulus 1/√(d_i d_j)·√d_k is consistent. The third relation of (3.9b) (with the v_m v_n/(v_j v_l) factor) did not reproduce under my reading of the garbled PDF extraction (288 of 784 failures; the first two relations F^{ijm}_{kln}=F^{jim}_{lkn}=F^{lkm}_{jin} do reproduce, 784/784, so (S) is consistent with the source); I could not resolve whether this is my index reading or a source-side phase. The sign in (V) is therefore established, within this note, only by the exact check in §2 (2026-12-26: it is now derived for every k >= 1 in `BE-specialisation.md` section 5a).
- *Pointer added 2026-12-24 (the results above are left as recorded).* Draft PR #46 (`projector-identification.md`, §3) attributes the (3.9b)/(3.9e) mismatch to the use of the principal square root for v_j: with DG's v_j = (−1)^j √d_j both relations hold for k ≤ 6. Review PROJID-r1 (PR #51) confirms this, including the failure counts 288 of 784 and 16 of 56 at k = 5. *(2026-12-26: PR #46 is merged.)*

**Secondary (spherical-category level, open access):**
- Barrett–Westbury, "Invariants of piecewise-linear 3-manifolds", arXiv:hep-th/9311155: Proposition 5.2 (Orthogonality; the identity Σ_{e13} dim_q(e02) dim_q(e13) Z(0123)Z(−0123) …, stated for the state-sum tensors of a spherical category) and the Biedenharn–Elliott identity; the Remarks after it state that these are the quantum analogues of the classical identities "as proved in (Reshetikhin and Kirillov [1988])". Normalisation there is categorical (Z(σ) tetrahedron amplitudes), so mapping to the repo's 6j requires (A8)-type factors; I did not carry that out.
- König–Kuperberg–Reichardt, "Quantum computation with Turaev–Viro codes", arXiv:1002.2816, Eq. (59): physicality, pentagon, unitarity, tetrahedral symmetry F^{ijm}_{kℓn} = F^{jim}_{ℓkn*} = … (with √(d_m d_n/(d_j d_ℓ)) factors) and normalisation F^{jii*}_{jk1} = √(d_k/(d_i d_j)) δ_ijk; total quantum dimension D = √(Σ d_i²) (§6.3). General (non-SU(2)) fusion categories; no explicit SU(2)_k formulas; its F is in a unitary gauge and not claimed equal to the repo's sign convention.
- Turaev–Viro, Topology 31 (1992) 865–902 (doi 10.1016/0040-9383(92)90015-A, Elsevier open archive). The ScienceDirect page was reachable and returned the text, but equations were garbled by extraction, so I can give only structural locators, not equation contents: §1.1 symmetry relation (1), conditions (*) (orthogonality) and (**) (Biedenharn–Elliott); §7.1 quantum 6j-symbols (index set 0..(r−2)/2, q a primitive r-th root of unity); §7.2 verification of the conditions, including a case with an entry 0 ("closed formula" for that symbol, i.e. (V)). TV's normalisation (weights w_i and a √ choice) differs from the repo's (it does not use the Racah–Wigner normalisation unmodified), so a mapping would be needed before any citation of those equations; not done.

**Not accessed:** Kirillov–Reshetikhin 1989 (KR89) and Carter–Flath–Saito 1995 (CFS95) remain unobtainable (paywalled/book). Kauffman–Lins not open. Reshetikhin–Kirillov 1988 not checked.

**Assessment.** (S), (O), and (D) have open-access sources with matching conventions and explicit equation numbers (Dittrich–Geiller (A4), (3.9b),(3.9c) via (A8)). (V) has no open-access source I could read whose sign convention matches; its modulus agrees with (3.9e)/KKR normalisation. This is a statement of what was read; deciding whether Dittrich–Geiller (an arXiv preprint; I did not check whether it was journal-published) satisfies the "Tier 1" requirement for `cited` is the author's decision.

## 2. Exact verification (script: `scripts/verify_m008_exact.py`; results: `results/m008_exact.json`)

Field. c = q+q⁻¹ = 2cos(π/(k+2)), K_k = Q[c]/(m_k), m_k = minimal polynomial of c (FLINT `cos_minpoly(2(k+2))`), the real subfield of Q(ζ_{2(k+2)}). [n] = U_{n−1}(c/2) is an integer polynomial in c, so [n], [n]!, d_j, Δ² ∈ K_k; [n]! for n ≤ k+1 is invertible (its factors are > 0 under the embedding c = 2cos(π/(k+2)); invertibility is asserted by an xgcd with m_k, so a failure would abort). All arithmetic is exact (python-flint `fmpq_poly` modulo m_k). The identity of two elements of K_k is equality of reduced polynomials, and the embedding c ↦ 2cos(π/(k+2)) is the identity map of the real numbers in NOTATION, so exact equality in K_k is equality in ℝ.

Square roots. `SU2k.sixj` = P·T with P = ∏_{4 triads} √Δ² (positive reals) and T ∈ K_k the Racah sum. No square root is evaluated; each statement is reduced to an equivalent one in K_k:
- (S) P is invariant under the tetrahedral group (the four triads are permuted, Δ² symmetric in its triad), P>0, so (S) ⇔ T invariant. Checked on the four generators used in tests/test_qgroup.py T-002, for **all** (k+1)⁶ label 6-tuples (incl. agreement of the inadmissibility pattern, i.e. zero ⇔ zero). The four generators generate the group of order 24 acting on 6-tuples (same generating set as the frozen T-002; the check that they generate is not re-proved here).
- (O) The prefactors multiply to Δ²(abx)Δ²(cdx)·s_fg, s_fg = √(Δ²(adf)Δ²(cbf)Δ²(adg)Δ²(cbg)) independent of x. f=g: s_ff = Δ²(adf)Δ²(cbf) ∈ K_k and the claim is d_f s_ff Σ_x d_x Δ²(abx)Δ²(cdx) T_f(x)² = 1; f≠g: Σ_x d_x Δ²(abx)Δ²(cdx) T_f(x)T_g(x) = 0. All pairs (f,g), all (a,b,c,d) with the four triads admissible; unordered pairs suffice by symmetry of the sum.
- (V) Δ²(0,b,b) = 1/d_b, so the claim ⇔ Δ²(abc)·T(a,b,c,0,c,b) = (−1)^{(A+B+C)/2} (A,B,C twice-spins; NOTATION's (−1)^{a+b+c} in spin units). Checked for all admissible (A,B,C).
- (D) sin²(π/(k+2)) = (4−c²)/4, so ⇔ (4−c²)Σ_{n=0}^{k} [n+1]² = 2(k+2) in K_k.

Non-vacuity: `tests/test_m008_exact.py` (negative controls: a wrong D² and a flipped (V) sign are rejected; the exact objects, embedded in ℝ, reproduce `SU2k.sixj` to 1e-12 for k=2,3).
Reproduce: `PYTHONPATH=src python scripts/verify_m008_exact.py 18 results/m008_exact.json` (about 15 min, one core, <1 GB); fast test `pytest tests/test_m008_exact.py`. Per-k counts of checks are in the JSON.

**Scope.** This is a case-by-case exact verification (a finite computation in a number field) for each listed k, not a proof for general k. It removes floating-point error as a source of doubt for those k; it does not change the evidence class. The 6j *definition* (the q-Racah formula) is the repository's, taken as given and matched to (A6) of the source above.

## 3. Proof of (D) for all k ≥ 0
D is defined by D² := Σ_{j} d_j², the sum over the labels j = 0, ½, …, k/2 (the same as DG (A4), since v_j⁴ = d_j²). θ = π/(k+2), so sin θ ≠ 0. sin²(nθ) = (1−cos 2nθ)/2. Σ_{n=0}^{k+1} cos(2nθ) = Re Σ_{n=0}^{k+1} ω^n with ω = e^{2πi/(k+2)} ≠ 1 a (k+2)-th root of unity, so the geometric sum is (1−ω^{k+2})/(1−ω) = 0. Hence Σ_{n=0}^{k+1} sin²(nθ) = (k+2)/2; the n=0 term is 0 and d_j² = sin²((2j+1)θ)/sin²θ over 2j+1 = 1..k+1, so D² = Σ_j d_j² = (k+2)/(2 sin²θ). ∎ (This is an elementary proof. Review M-008-r1, round 1, accepted it; the evidence class is nevertheless unchanged, which is the author's decision. Since (D) is thus an identity of real numbers for every k, the exact check of (D) in §2 is a consequence of it, not independent evidence.)

## 4. Open
General-k proofs of (S), (O) (both follow from standard Uq(sl₂) representation theory / skein theory, e.g. via the spherical-category statements of Barrett–Westbury Prop. 5.2, once the gauge relating the repository's 6j to a spherical-category tetrahedron amplitude is written out) and (V) are not provided in this note. Obtaining KR89/CFS95 remains open. *(2026-12-26: general-k arguments are in the reviewed drafts listed under "Status after this note". TV92 §7.1 has been read from the PDF, pp. 888-889: its symbol (15) with `q_0 = e^{i pi/(k+2)}` is the repository's tau and (19), p. 889, is its special value with a zero entry, in its own phase normalisation.)*

## Locator re-attempt, issue #40 (2026-12-19; additive)

- Turaev-Viro 1992 (Topology 31, 865-902): re-fetched the author's PDF (https://www.math.stonybrook.edu/~oleg/math/papers/1992-TuraViro.pdf) by WebFetch; the extract is again garbled for the formulas, so still structural locators only. Confirmed from the extract (not equation contents): Section 1.1 relation (1) (tetrahedral-symmetry rearrangements of a 6-tuple), conditions (*) (orthogonality, yielding a Kronecker delta) and (**) (Biedenharn-Elliott), normalisation (***) (Lemma 1.1.A: the sum is independent of j for irreducible data); Theorem 1.3.A (triangulation independence given (*), (**), (***); proof deferred to Section 5); Section 7.1 weights w_i = (sqrt(-1))^{2i} [2i+1]^{1/2} (as extracted; compare the repo's w_j^2 = (-1)^{2j} d_j, consistent in modulus), with the Racah-Wigner-type symbol formula numbered (15), unreadable. Status: READ structurally; equation contents UNOBTAINABLE through this tool. Equations would need the PDF itself read directly (host not reachable from the shell in this session).
- KR89 (Kirillov-Reshetikhin 1989), CFS95 (Carter-Flath-Saito, Princeton MN 43; only publisher catalogue pages found, e.g. https://www.degruyterbrill.com/document/doi/10.1515/9780691234670/html), Rob95 (Roberts, Topology 34 (1995) 771-787; no free copy found): UNOBTAINABLE, re-searched 2026-12-19.

## Changes after review r1 (2026-12-24)

Review: `Math/reviews/M-008-r1.md` (branch `review-39-be-d2`, PR #49), section 3 and the reductions of section 2; verdict accept, no errors or gaps affecting correctness. No evidence class is changed.

| finding | change |
|---|---|
| Nit (i), range of k | §3 now states k ≥ 0. |
| Nit (ii) | sin θ ≠ 0 stated. |
| Nit (iii) | D² := Σ d_j² stated as the definition. |
| Nit (iv) | Closing parenthesis updated. |
| Nit (v) | §3 says that the §2 check of (D) is a consequence. |
| Review §2 (generation of the tetrahedral group, not re-proved in §2) | The review verified that the four generators give all 24 elements (`review/checks/be-d2/gens.py` on the review branch); §2 text left as recorded. |
| Review §3 (PR #46) | Dated pointer added in §1; the exact-check results are not rewritten. |

## Changes of 2026-12-26 (not reviewed)

Pointers to the reviewed drafts for (S), (O), (V) and the sign of (V); TV92 pp. 888-889 read from the PDF (superseding "equation contents UNOBTAINABLE" for those pages). No statement, check or evidence class is changed.
