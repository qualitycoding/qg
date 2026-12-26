# M-004 — source chain for dim 𝓗_TV(T²) = (k+1)² (evidence record; no class change)

Statement M-004 (frozen, `Math/STATEMENTS.md`): dim 𝓗_TV(T²) = (k+1)² for SU(2)_k with label set L_k (all spins).
Current class: `numerically-supported`. This file records a chain of cited results and what was and was not read.
It does **not** change the class (author decision); see "Proposed class" at the end.

## What was actually read (this session)

| Source | Version / URL | Status |
|---|---|---|
| V. Turaev, A. Virelizier, *On two approaches to 3-dimensional TQFTs* [TV10] | arXiv:1006.3501v5 (24 Jun 2013), https://arxiv.org/pdf/1006.3501 | Full text read (abstract, §9.4, §10, §11, §13.4 (proof of Lemma 13.3), §15). No journal reference found on the arXiv page; none claimed here. |
| M. Müger, *From subfactors to categories and topology II* [Mü2] | arXiv:math/0111205v1 (v1 numbering; the J. Pure Appl. Algebra 180 (2003) 159–219 numbering was NOT checked) | Theorem 1.2, Theorem 7.10, Corollary 7.11 read. |
| B. Balsam, A. Kirillov Jr., *Turaev–Viro invariants as an extended TQFT* [BK10] | arXiv:1004.1533v3 | Introduction read: modular case Z_TV,C = Z_RT,C · Z_RT,C̄ attributed to [Tur1994]; general case stated there as a conjecture, since proved in [TV10]. |
| V. Turaev, *Quantum invariants of knots and 3-manifolds* [Tu] (de Gruyter 1994) | — | NOT accessed. Used only via [TV10]'s own citations ("By [Tu], dim τ_Z(C)(S¹×S¹) = card J"; "[Tu, Chapter IV]"). |
| Rob95, Müger's reference [53] for modularity of Z(C), a text establishing that the SU(2)_k fusion category is a modular (ribbon) category | — | NOT accessed. |

## Chain

Let C = C_k be the spherical fusion category with simple objects L_k (twice-spin labels 0..k), i.e. k+1 simples, over ℂ.

1. **Hypotheses of [TV10] hold for C_k.** [TV10, Theorem 11.1] needs: spherical fusion category over an algebraically closed field with dim C ≠ 0. Here dim C = Σ_j d_j² = D² = (k+2)/(2 sin²(π/(k+2))) > 0 (Math/NOTATION.md; verified numerically by frozen test T-003). Spherical structure with d_j = [2j+1] > 0 (unitary). *Not independently proved here:* that the repo's TV 6j data (with the i^{-2Σe} phase and w_j² = (−1)^{2j} d_j) is a gauge of this fusion category. This is the standard TV92 construction, but it is an identification, not something checked from a source this session.

2. **TV state space = |Σ|_C of [TV10].** [TV10, §9.4]: for a skeleton G of Σ the cylinder Σ×[0,1] gives p(G,G), "a projector onto a direct summand |G;Σ| of |G;Σ|°", and |Σ| ≅ |G;Σ| for every skeleton G (projective-limit statement). This is exactly the structure used in the repo: 𝓗_TV(T²) = im P_T, P_T the cylinder projector on a triangulation (Math/NOTATION.md). *Caveat:* [TV10] uses the Barrett–Westbury / skeleton formalism; the identification of the repo's edge-labelled, 6j-weighted cylinder amplitude P_T with p(G,G) (G = 2-skeleton of the triangulation or of its dual) is the standard one ([TV10] §5–6 say the two state sums on a triangulation are equal) but was not checked entry by entry; the numerics (below) test it.

3. **|Σ|_C and the Drinfeld centre.** [TV10, Lemma 11.3] (proved in §14–§15): for C as in step 1, dim |Σ|_C = dim τ_Z(C)(Σ) for every closed connected oriented surface Σ; "Only the case Σ = S¹×S¹ of this lemma is needed for the proof of Theorems 11.1". [TV10, Lemma 15.1] gives |Σ|_C ≅ Hom_Z(C)(1, (coend)^{⊗g}) for dim C invertible. [TV10, Theorem 11.2]: the TQFTs |·|_C and τ_Z(C) are isomorphic.

4. **Torus count for an RT TQFT.** [TV10, proof of Lemma 13.3]: "By [Tu], dim τ_Z(C)(S¹×S¹) = card J", J a representative set of simple objects of Z(C) (Z(C) is modular and anomaly-free by [TV10, Theorem 10.3] = [Mü2, Theorem 1.2, Proposition 5.18]; [Mü2] Thm 1.2 as read: dim Z₁(C) = (dim C)², modular). Hence dim |T²|_C = card Irr(Z(C)). The same value follows from [TV10, §15] displayed formula for τ_Z(C)(Σ) with g = 1: ⊕_i Hom(1, i*⊗i).

5. **C_k modular ⟹ Z(C_k) ≃ C_k ⊠ C̃_k.** [Mü2, Theorem 7.10] ("Let C be a modular semisimple spherical category. Then there is a canonical equivalence Z₁(C) ≃_br C ⊠ C̃"); also quoted in [TV10, Introduction] ("For modular C, the category Z(C) is braided equivalent to C ⊠ C̄"). Modularity of C_k: by [Mü2, Corollary 7.11], a semisimple spherical braided category with finitely many simples is modular iff dim ≠ 0 and Z₂ trivial, equivalently S invertible. SU(2)_k has the braiding of the quantum group at q = e^{iπ/(k+2)}; its S-matrix S_ab = √(2/(k+2)) sin((2a+1)(2b+1)π/(k+2)) over all k+1 spins is real symmetric orthogonal (NOTATION.md; frozen test T-008 in `tests/test_qgroup.py`), hence invertible. *Not read (status updated 2026-12-19, see the final section: substitute locator in Rowell, no textbook locator):* a source that SU(2)_k is a modular category in the sense of [Tu] (this is textbook: [Tu, Ch. XII/§ on U_q(sl_2)] is the expected locator but was not accessed, so no locator is claimed).

6. **Count.** The simple objects of C ⊠ C̃ are the pairs (a,b) of simples of C and C̃ (the Deligne product of fusion categories over ℂ: simples are the products of simples). C̃ has the same simples as C. So card Irr(Z(C_k)) = (k+1)². Steps 3–4 then give dim |T²|_{C_k} = (k+1)².

**Note on the label set.** The count uses the full SU(2)_k (spins 0, 1/2, …, k/2; k+1 simples), which is modular. The repo uses all spins (NOTATION.md, T-001 asserts `G.labels == list(range(k+1))`). Whether the integer-spin subcategory is modular was not examined; the chain applies only to the full category.

## Numerical check against the chain (committed results)

`results/minimal_k2_12.json` (provenance: commit 75eb151, env-lock matched) records for T_min, k = 2..12: rank P = ker(H_min) dimension = (k+1)² = 9, 16, 25, …, 169, with idempotency error ≤ 1.7e-15. This covers more than the k = 2..4 quoted in M-004's "current" cell (k = 5..12 come from the M-005 production run). `tests/test_m004_dimension_chain.py` reads these committed numbers and asserts equality with (k+1)² and with the squared number of simples (k+1); it is new and does not touch frozen tests.

## Gaps remaining before the chain is a "cited" proof for the author's wording

1. [Tu] (Chapter IV and the SU(2)_k modularity locator) not accessed.
2. Identification of the repo's P_T with [TV10]'s p(G,G) (step 2) and of the repo's 6j gauge with the SU(2)_k fusion category (step 1) is asserted by standard theory, not verified from a source.
3. [Mü2] theorem numbers are those of arXiv v1; the published numbering was checked on 2026-12-19 and agrees (see the final section).
4. Rob95 remains unobtainable; none of the above depends on it.

## Proposed class (for author decision, not applied)

`numerically-supported` → `cited`, with the locators: [TV10] Theorem 11.1/11.2, Lemma 11.3, Lemma 15.1, proof of Lemma 13.3 (torus count), Theorem 10.3; [Mü2] Theorem 7.10 and Corollary 7.11; plus [Tu] if the author can supply the locators in gaps 1–2. Whether TV10 (arXiv-only as far as checked) counts as Tier 1 under D-010 is also the author's call.

## Locator verification, issue #40 (2026-12-19; additive; no evidence-class or content change)

Statuses: READ (text seen; arXiv via `pdftotext`, other hosts via WebFetch = model-mediated extract), SECOND-HAND (quoted by a source I read), UNOBTAINABLE.

- **[Mü2] published numbering: READ (WebFetch extract of the author's copy of the published paper, https://www.math.ru.nl/~mueger/PDF/10.pdf, header "Journal of Pure and Applied Algebra 180 (2003) 159-219", PII S0022-4049(02)00248-7).** In the published version Theorem 1.2 (p. 160, continuing on p. 161), Theorem 7.10 (p. 206, proof continues on p. 207), Corollary 7.11 (p. 207) and Proposition 5.18 (Section 5.3) carry the same numbers as in arXiv:math/0111205v1 (which I also read directly from the PDF text: Theorem 1.2 on arXiv p. 2, Theorem 7.10 on arXiv p. 47: "Let C be a modular semisimple spherical category. Then there is a canonical equivalence Z_1(C) ~br C (x) C~"; Corollary 7.11 "(of proof)": C modular iff dim C != 0 and Z_2(C) trivial). The printed page numbers come from running headers in the extract and should be eyeballed once against the PDF. Gap 3 above is therefore closed as to numbering.
- **SU(2)_k modular, spherical (step 5 "Not read")**: no single source proving it with a theorem number was obtained from [Tu] or Bakalov-Kirillov (see below). Substitute, READ: Rowell, arXiv:math/0503226v3 (Contemp. Math.): Section 3.1 (the semisimple quotient C(g, l, q) is "a semisimple Hermitian ribbon Ab-category" with finitely many simples), Theorem 4.1 (Bruguieres modularity criterion), Section 4.1 (invertibility of S for types A and C at q = e^{pi i/l} "was shown in [TW1]", Turaev-Wenzl, Int. J. Math. 4 (1993) 323-358), Section 4.2 (type A_r: modular for q = e^{z pi i/l} iff gcd(z, (r+1)l) = 1; for A_1, z = 1, any l: modular), Theorem 4.2 (Wenzl/Xu: unitary for q = e^{pi i/l}). With l = k+2 this is the category C_k (ribbon + unitary gives spherical with d_j > 0). Caveat: Rowell's survey states results and cites; the primary proofs are [TW1], [Br] (Bruguieres, Math. Ann. 316 (2000) 215-236) and Wenzl/Xu, none read.
- **Rowell-Stong-Wang**, arXiv:0712.1377 (READ, text): defines modular tensor categories and lists SU(2)_2 etc. among unitary rank <= 4 examples (Section 1 / Table 3); it does not prove modularity of SU(2)_k for general k, so it is not a locator for step 5.
- **[Tu] Turaev, Quantum invariants of knots and 3-manifolds (de Gruyter 1994): UNOBTAINABLE first-hand. SECOND-HAND locators, quoted by Turaev-Virelizier arXiv:1006.3501 (READ, text):** the step "By [Tu], dim tau_{Z(C)}(S^1 x S^1) = card J" in the proof of Lemma 13.3 (the passage that invokes Lemma 11.3 to get dim A = dim tau_{Z(C)}(S^1 x S^1); cited with no chapter or theorem number: a whole-book citation, so no locator exists even second-hand); [Tu] Chapter IV for the extension of the TQFT to a graph TQFT; [Tu] Section VII.3 for passing from a "pseudo-TQFT" to a TQFT; [Tu] Chapter III, Section 3 for the criterion that two TQFTs are isomorphic when one is non-degenerate; [Tu] Chapter II, Formula (3.8.d); "Delta_+ Delta_- = dim(B)" "see [Tu]". Gap 1 therefore stays open for the torus formula (no chapter given by anyone I read).

## Update (2026-12-26; no class change; not reviewed)

* **Gap 2, gauge part.** `skein-normalisation.md` Theorem A (reviewed draft; cites Masbaum-Vogel and Wenzl) identifies the repository's tetrahedron symbol `tau` with the normalised tetrahedron network of the Temperley-Lieb category C, whose quantum dimensions are signed. Step 1 above uses the unitary spherical structure, `d_j > 0`; that C with its structure twisted by parity is that category is cited, not shown (same note, section 8).
* **Gap 2, operator part.** For triangulated tori the (E1) operator is literally `Phi_{id_F}` of Turaev-Viro 1992 (pp. 870-872 and 888, read; `projector-identification.md`, update of 2026-12-26). The comparison with [TV10]'s `p(G,G)` of step 2 is still not checked from a source.
* **Gap 1 and step 4 (Turaev's book, unread).** `skein-normalisation.md` Section 8 obtains `dim Q(T^2) = (k+1)^2` for Turaev-Viro's state space without the book, Mueger or [TV10] (reviewed draft; its inputs are listed in 8.7 there). This is a second route; it does not supply the missing locator of the [TV10] chain.
* **Correction of a page locator.** In arXiv:math/0111205v1 as downloaded on 2026-12-26, Theorem 7.10 is on p. 48 (printed number), not p. 47 as stated above; Corollary 7.11 is on p. 49 and Theorem 1.2 on p. 2 (PDF text read). The published version was not re-read: its host is not reachable from this session.
* **SU(2)_k modular (step 5).** Lead only, not a source until the published book is read (D-031): Bakalov-Kirillov, preliminary version (May 2000), Theorem 3.3.20, p. 67, with Example 3.3.22, p. 68 for sl_2 (read). See `SU2k-fusion-identification.md`, last section. Turaev's book remains unread.
