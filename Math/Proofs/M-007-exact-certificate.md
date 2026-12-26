# M-007 premise: exact-arithmetic certificate that P_{T_min} is a symmetric idempotent of rank (k+1)²

**Status.** Computer-assisted exact certificate, one per k (range: see `results/pmin_exact_certificate.json`). This is *not* a general-k proof. The note has had three rounds of adversarial review (`Math/reviews/M-007-r1.md`, `M-007-r2.md`, `M-007-r3.md`; rounds 2 and 3: accept; the two optional round-2 nits are applied); the evidence class of M-007 is unchanged (see "What this does and does not establish"). The exact checks run for k = 2..15; the floating-point cross-check tying the exact matrix to the repository's `cylinder_projector` covers k = 2..8 only.

**Question (issue #16).** M-007 combines M-001 (Lean-checked: for a symmetric idempotent P, spec(I − P) ⊂ {0,1}) with the premise that P = P_{T_min}, built from q-6j symbols at q = e^{iπ/(k+2)}, is a symmetric idempotent of rank (k+1)². Until now the premise was checked only in binary64 (error < 1e-10). Here it is checked *exactly*.

## 1. Setting

m = k+2, ζ = e^{iπ/m}, c = ζ + ζ⁻¹ = 2cos(π/m). K = ℚ(c) is the maximal real subfield of ℚ(ζ_{2m}), degree d = φ(2m)/2, with minimal polynomial Ψ_{2m} of 2cos(2π/2m). The code verifies Ψ_{2m} exactly: it finds the polynomial numerically, rounds the coefficients, then checks the identity x^d Ψ(x+1/x) = Φ_{2m}(x) in ℤ[x] (Φ irreducible ⇒ Ψ is the minimal polynomial of c). Irreducibility of the cyclotomic polynomial Φ_n over ℚ is the classical theorem: J. S. Milne, *Fields and Galois Theory*, v5.10, Theorem 5.10, p. 66, https://www.jmilne.org/math/CourseNotes/FT.pdf (read as a model-mediated WebFetch extract, not the raw PDF).

Quantum integers [n] = sin(nπ/m)/sin(π/m) = U_{n−1}(c/2) ∈ ℤ[c] (recurrence [n+1] = c[n] − [n−1]); [n] ≠ 0 for 0 < n < m, so all quantum factorials needed (arguments ≤ k+1 in denominators) are invertible in K. The numerator factorials [z+1]! of the Racah sum can reach z+1 ≥ m; there [z+1]! = 0 exactly in K (since [m] = 0). This is harmless: only numerators vanish, the corresponding terms drop out, and no zero is inverted (`KField.inv` raises on a non-invertible element). The certified object is thus the root-of-unity specialisation of the generic-q Racah formula; the float64 code has only rounding noise in those terms, and the comparison in §3 covers this for k ≤ 8. D² = Σ_n [n+1]² is inverted exactly in K (extended gcd).

## 2. Removing the square roots

The staircase amplitude of `tvtorus.projectors._cylinder_minimal` (D-003) is

P_ij = bw_i bw_j / D² · Σ_{t,d₀,d₁,d₂} dim_t dim_{d₀} dim_{d₁} dim_{d₂} · U_i · M_ij · V_j,   bw_i = √(d_a d_b d_c),

a product of 6 q-6j symbols per summand (3 per triangle, 2 triangles). Each 6j symbol is (∏ over its four triads of √Δ²) × (a ℤ[c][1/[·]!]-valued sum over z), with Δ²(A,B,C) ∈ K. For an admissible triad Δ²(A,B,C) > 0 in the standard embedding, because every quantum integer in it has argument between 1 and k+1 < m and is therefore positive; √Δ² denotes the positive root, as in the float code. Likewise every d_n = [n+1] > 0, so S below is real, positive and invertible. Hence the only square roots are the 24 factors √Δ² per summand and bw_i, bw_j.

`_triad_plan()` tracks the 24 triad occurrences *symbolically* (variables x₀,x₁,x₂ for the row basis element, y₀,y₁,y₂ for the column, t, d₀,d₁,d₂) and asserts (i) every symbolic triad type occurs an even number of times, so ∏√Δ² = ∏(Δ²)^{mult/2} ∈ K, and (ii) no triad type mixes x- and y-variables, which lets the amplitude factorise as (x,s)-part × (y,s)-part × (x₀,y₁)- and (x₁,y₀)-lookup tables. Both assertions pass. Explicitly (twice-spin labels), there are 12 types, each occurring exactly twice among the 24 occurrences:

* x-types: (d₀,d₂,x₁), (d₀,t,x₀), (d₁,d₂,x₀), (d₁,t,x₁), (d₂,t,x₂), (x₀,x₁,x₂);
* y-types: (d₀,d₂,y₁), (d₀,t,y₀), (d₁,d₂,y₀), (d₁,t,y₁), (d₂,t,y₂), (y₀,y₁,y₂).

Therefore

P = S R S, S = diag(bw_i), R_ij ∈ K, W := S² = diag(d_a d_b d_c) ∈ K-valued (all positive in the standard embedding).

## 3. What is checked exactly (per k)

Entries of R and W are computed in K as rational polynomials in c reduced mod Ψ (python-flint `fmpq_poly`); entries (i,j) and (j,i) are computed independently (symmetry is checked, not built in). R is then scaled by its common denominator and split into d integer matrices (coefficients of 1, c, …, c^{d−1}); products use exact integer matrix multiplication (`fmpz_mat`) and exact reduction modulo Ψ. The following hold as identities in K:

1. R = Rᵀ (so P = Pᵀ; P is real in the standard embedding, so symmetric = Hermitian).
2. R W R = R.
3. tr(R W) = (k+1)².

Since P = S R S = S (RW) S⁻¹, P is similar to RW; (2) says (RW)² = RW, hence P² = S R W R S = S R S = P. For an idempotent over a field of characteristic 0, rank = trace, so rank P = tr(RW) = (k+1)² by (3) (equivalently tr P = tr(RS²) = tr(RW)). The rank statement is made for the standard real embedding, which is the one in which S is defined. Because (1)–(3) are identities in K, they hold in every Galois-conjugate embedding too (not needed for M-001, which uses only the standard real embedding).

Controls: (a) negative control — perturbing one entry of R by 1 makes the exact check fail (recorded per k); (b) consistency — the exact R, mapped through c ↦ 2cos(π/m) and mapped to S R S (a congruence), agrees with the float64 `cylinder_projector` (max |difference| recorded in the results file, at most 1.8e-15, for k = 2..8; the float projector was not recomputed for k = 9..15, where the identification of the exact R with the repository's formula rests on the same code being used for all k); this guards against transcription errors between the exact re-implementation and the repository code; (c) `R_sha256` fingerprints each exact R.

## 4. Rigour and trust base

* Arithmetic is exact: no floating point enters (1)–(3). The floating-point comparison in (b) is a cross-check, not part of the argument.
* No modular or probabilistic shortcut is used (no random primes, no "zero mod p").
* Trusted: python-flint/FLINT (`fmpq_poly`, `fmpz_mat`, `fmpz_poly`) are correct; the exact re-implementation in `src/tvtorus/exact_pmin.py` transcribes the D-003 formula faithfully (supported by (b) for k ≤ 8, not machine-proved); the symbolic factorisation of §2 (asserted by code, hand-checkable: it is a finite combinatorial identity, the 12 triad types listed in §2).
* Not trusted/needed: the repository's float64 spectra.

## 5. What this does and does not establish

Does: for each certified k (2..15), P_{T_min} (the exact re-implementation of the D-003 formula, cross-checked against the repository's float code for k = 2..8) is a symmetric idempotent of rank exactly (k+1)². With M-001 this gives spec(H_min) = {0 (mult (k+1)²), 1 (mult C(k+3,3) − (k+1)²)} and gap exactly 1 for that k, with no floating-point tolerance in the premise (C(k+3,3) > (k+1)² for k ≥ 2, so both eigenvalues occur; at k = 1, which is not among the certified k, the two numbers are both 4).

*(2026-12-26.)* For every k >= 1, `skein-normalisation.md` Corollary E' (section 8.8) states that `P_{T_min}` is a real symmetric idempotent of rank (k+1)^2. It is a reviewed draft (review SKEIN-r4: accept with minor fixes), not `proved`. It is conditional on: the Jones-Wenzl idempotents (FNWW Theorem 2.15); the tensor-ideal property of negligible morphisms (Chen, Lemma 5.2.2); Masbaum-Vogel Theorems 1 and 2; invariance of the Kauffman bracket under Reidemeister II and III; and the coloured Hopf link (FNWW (3.5)). Its sign passage from the cylinder matrix to `P_{T_min}` uses either Theorem I of `projector-identification.md` or the explicit gauge of 8.8. This note's certificates and M-007's frozen range are unaffected. The items below describe what **this certificate** does not establish.

Does not: (i) prove it for all k (that needs the quantum-group 6j machinery in general — orthogonality/Biedenharn–Elliott-type identities for q-6j symbols, formalised or cited); (ii) show the D-003 formula is the Turaev–Viro amplitude of the staircase cylinder (M-004/M-005 content); (iii) by itself change the class (reviews r1 and r2 of this note exist; whether they meet the "adversarial proof review" requirement of the `proved` class is the author's decision); (iv) formalise anything in Lean.

## 6. Reproduction

```
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONPATH=src python scripts/certify_pmin_exact.py --kmax 15 --float-compare-max-k 8
PYTHONPATH=src python -m pytest -q tests/test_exact_pmin.py
```
Cost is dominated by building R (roughly ×1.9 per k; see `seconds_build_R` in the results file).

## Changes after review r1 (2026-12-24)

Review: `Math/reviews/M-007-r1.md` (branch `review-39-certs`, PR #50). The review found no errors. No evidence class is changed.

| finding | change |
|---|---|
| Gap 1 (positivity of Δ², S) | §2: stated. |
| Gap 2 (zero numerators [z+1]! = 0) | §1: stated, with why they are harmless. |
| Gap 3 (float cross-check stops at k = 8) | Status, §3, §4, §5: range stated (scope narrowed to that extent); the float run was not extended. |
| Gap 4 (cyclotomic irreducibility uncited) | §1: Milne, Theorem 5.10 (WebFetch extract). The review's suggested locators (Lang, Washington) were not read and are not cited. |
| Gap 5 (6-tuples not listed) | §2: the 12 triad types listed (output of `_triad_plan()`); §4 reworded. |
| (c) rank remark | §3: one-line trace identity added. |
| Nit (e), k = 1 | §5: stated. |
| Nit (e), embedding | §3: stated. |

## Changes after review r2 (2026-12-24)

Review: `Math/reviews/M-007-r2.md` (accept). No evidence class is changed.

| finding | change |
|---|---|
| Nit 1 (status and section 5 (iii) on review) | Both now point to r1 and r2. |
| Nit 2 ("conjugated by S" is a congruence) | Section 3 (b) reworded. |

## Changes after review r3 (2026-12-25)

Review: `Math/reviews/M-007-r3.md` (PR #61): accept, no errors, gaps or nits. Only the status line was updated.

## Changes of 2026-12-26 (not reviewed)

Section 5: pointer to Corollary E' of `skein-normalisation.md`. No certificate and no evidence class is changed.
