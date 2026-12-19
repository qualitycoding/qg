# M-007 premise: exact-arithmetic certificate that P_{T_min} is a symmetric idempotent of rank (k+1)²

**Status.** Computer-assisted exact certificate, one per k (range: see `results/pmin_exact_certificate.json`). This is *not* a general-k proof and has not passed adversarial proof review; the evidence class of M-007 is unchanged (see "What this does and does not establish").

**Question (issue #16).** M-007 combines M-001 (Lean-checked: for a symmetric idempotent P, spec(I − P) ⊂ {0,1}) with the premise that P = P_{T_min}, built from q-6j symbols at q = e^{iπ/(k+2)}, is a symmetric idempotent of rank (k+1)². Until now the premise was checked only in binary64 (error < 1e-10). Here it is checked *exactly*.

## 1. Setting

m = k+2, ζ = e^{iπ/m}, c = ζ + ζ⁻¹ = 2cos(π/m). K = ℚ(c) is the maximal real subfield of ℚ(ζ_{2m}), degree d = φ(2m)/2, with minimal polynomial Ψ_{2m} of 2cos(2π/2m). The code verifies Ψ_{2m} exactly: it finds the polynomial numerically, rounds the coefficients, then checks the identity x^d Ψ(x+1/x) = Φ_{2m}(x) in ℤ[x] (Φ irreducible ⇒ Ψ is the minimal polynomial of c).

Quantum integers [n] = sin(nπ/m)/sin(π/m) = U_{n−1}(c/2) ∈ ℤ[c] (recurrence [n+1] = c[n] − [n−1]); [n] ≠ 0 for 0 < n < m, so all quantum factorials needed (arguments ≤ k+1 in denominators) are invertible in K. D² = Σ_n [n+1]² is inverted exactly in K (extended gcd).

## 2. Removing the square roots

The staircase amplitude of `tvtorus.projectors._cylinder_minimal` (D-003) is

P_ij = bw_i bw_j / D² · Σ_{t,d₀,d₁,d₂} dim_t dim_{d₀} dim_{d₁} dim_{d₂} · U_i · M_ij · V_j,   bw_i = √(d_a d_b d_c),

a product of 6 q-6j symbols per summand (3 per triangle, 2 triangles). Each 6j symbol is (∏ over its four triads of √Δ²) × (a ℤ[c][1/[·]!]-valued sum over z), with Δ²(A,B,C) ∈ K. Hence the only square roots are the 24 factors √Δ² per summand and bw_i, bw_j.

`_triad_plan()` tracks the 24 triad occurrences *symbolically* (variables x₀,x₁,x₂ for the row basis element, y₀,y₁,y₂ for the column, t, d₀,d₁,d₂) and asserts (i) every symbolic triad type occurs an even number of times, so ∏√Δ² = ∏(Δ²)^{mult/2} ∈ K, and (ii) no triad type mixes x- and y-variables, which lets the amplitude factorise as (x,s)-part × (y,s)-part × (x₀,y₁)- and (x₁,y₀)-lookup tables. Both assertions pass. Therefore

P = S R S, S = diag(bw_i), R_ij ∈ K, W := S² = diag(d_a d_b d_c) ∈ K-valued (all positive in the standard embedding).

## 3. What is checked exactly (per k)

Entries of R and W are computed in K as rational polynomials in c reduced mod Ψ (python-flint `fmpq_poly`); entries (i,j) and (j,i) are computed independently (symmetry is checked, not built in). R is then scaled by its common denominator and split into d integer matrices (coefficients of 1, c, …, c^{d−1}); products use exact integer matrix multiplication (`fmpz_mat`) and exact reduction modulo Ψ. The following hold as identities in K:

1. R = Rᵀ (so P = Pᵀ; P is real in the standard embedding, so symmetric = Hermitian).
2. R W R = R.
3. tr(R W) = (k+1)².

Since P = S R S = S (RW) S⁻¹, P is similar to RW; (2) says (RW)² = RW, hence P² = S R W R S = S R S = P. For an idempotent over a field of characteristic 0, rank = trace, so rank P = tr(RW) = (k+1)² by (3). Because (1)–(3) are identities in K, they hold in every Galois-conjugate embedding too (not needed for M-001, which uses only the standard real embedding).

Controls: (a) negative control — perturbing one entry of R by 1 makes the exact check fail (recorded per k); (b) consistency — the exact R, mapped through c ↦ 2cos(π/m) and conjugated by S, agrees with the float64 `cylinder_projector` (max |difference| recorded in the results file for the k at which the float projector was recomputed); this guards against transcription errors between the exact re-implementation and the repository code; (c) `R_sha256` fingerprints each exact R.

## 4. Rigour and trust base

* Arithmetic is exact: no floating point enters (1)–(3). The floating-point comparison in (b) is a cross-check, not part of the argument.
* No modular or probabilistic shortcut is used (no random primes, no "zero mod p").
* Trusted: python-flint/FLINT (`fmpq_poly`, `fmpz_mat`, `fmpz_poly`) are correct; the exact re-implementation in `src/tvtorus/exact_pmin.py` transcribes the D-003 formula faithfully (supported by (b), not machine-proved); the symbolic factorisation of §2 (asserted by code, hand-checkable: it is a finite combinatorial identity on 6 explicit 6-tuples).
* Not trusted/needed: the repository's float64 spectra.

## 5. What this does and does not establish

Does: for each certified k, P_{T_min} (as defined by the D-003 formula) is a symmetric idempotent of rank exactly (k+1)². With M-001 this gives spec(H_min) = {0 (mult (k+1)²), 1 (mult C(k+3,3) − (k+1)²)} and gap exactly 1 for that k, with no floating-point tolerance in the premise (C(k+3,3) > (k+1)² for k ≥ 2, so both eigenvalues occur).

Does not: (i) prove it for all k (that needs the quantum-group 6j machinery in general — orthogonality/Biedenharn–Elliott-type identities for q-6j symbols, formalised or cited); (ii) show the D-003 formula is the Turaev–Viro amplitude of the staircase cylinder (M-004/M-005 content); (iii) satisfy the "adversarial proof review" requirement of the `proved` class; (iv) formalise anything in Lean.

## 6. Reproduction

```
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONPATH=src python scripts/certify_pmin_exact.py --kmax 15 --float-compare-max-k 8
PYTHONPATH=src python -m pytest -q tests/test_exact_pmin.py
```
Cost is dominated by building R (roughly ×1.9 per k; see `seconds_build_R` in the results file).
