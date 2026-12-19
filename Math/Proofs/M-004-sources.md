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

5. **C_k modular ⟹ Z(C_k) ≃ C_k ⊠ C̃_k.** [Mü2, Theorem 7.10] ("Let C be a modular semisimple spherical category. Then there is a canonical equivalence Z₁(C) ≃_br C ⊠ C̃"); also quoted in [TV10, Introduction] ("For modular C, the category Z(C) is braided equivalent to C ⊠ C̄"). Modularity of C_k: by [Mü2, Corollary 7.11], a semisimple spherical braided category with finitely many simples is modular iff dim ≠ 0 and Z₂ trivial, equivalently S invertible. SU(2)_k has the braiding of the quantum group at q = e^{iπ/(k+2)}; its S-matrix S_ab = √(2/(k+2)) sin((2a+1)(2b+1)π/(k+2)) over all k+1 spins is real symmetric orthogonal (NOTATION.md; frozen test T-008 in `tests/test_qgroup.py`), hence invertible. *Not read:* a source that SU(2)_k is a modular category in the sense of [Tu] (this is textbook: [Tu, Ch. XII/§ on U_q(sl_2)] is the expected locator but was not accessed, so no locator is claimed).

6. **Count.** The simple objects of C ⊠ C̃ are the pairs (a,b) of simples of C and C̃ (the Deligne product of fusion categories over ℂ: simples are the products of simples). C̃ has the same simples as C. So card Irr(Z(C_k)) = (k+1)². Steps 3–4 then give dim |T²|_{C_k} = (k+1)².

**Note on the label set.** The count uses the full SU(2)_k (spins 0, 1/2, …, k/2; k+1 simples), which is modular. The repo uses all spins (NOTATION.md, T-001 asserts `G.labels == list(range(k+1))`). Whether the integer-spin subcategory is modular was not examined; the chain applies only to the full category.

## Numerical check against the chain (committed results)

`results/minimal_k2_12.json` (provenance: commit 75eb151, env-lock matched) records for T_min, k = 2..12: rank P = ker(H_min) dimension = (k+1)² = 9, 16, 25, …, 169, with idempotency error ≤ 1.7e-15. This covers more than the k = 2..4 quoted in M-004's "current" cell (k = 5..12 come from the M-005 production run). `tests/test_m004_dimension_chain.py` reads these committed numbers and asserts equality with (k+1)² and with the squared number of simples (k+1); it is new and does not touch frozen tests.

## Gaps remaining before the chain is a "cited" proof for the author's wording

1. [Tu] (Chapter IV and the SU(2)_k modularity locator) not accessed.
2. Identification of the repo's P_T with [TV10]'s p(G,G) (step 2) and of the repo's 6j gauge with the SU(2)_k fusion category (step 1) is asserted by standard theory, not verified from a source.
3. [Mü2] theorem numbers are those of arXiv v1; the published numbering is unchecked.
4. Rob95 remains unobtainable; none of the above depends on it.

## Proposed class (for author decision, not applied)

`numerically-supported` → `cited`, with the locators: [TV10] Theorem 11.1/11.2, Lemma 11.3, Lemma 15.1, proof of Lemma 13.3 (torus count), Theorem 10.3; [Mü2] Theorem 7.10 and Corollary 7.11; plus [Tu] if the author can supply the locators in gaps 1–2. Whether TV10 (arXiv-only as far as checked) counts as Tier 1 under D-010 is also the author's call.
