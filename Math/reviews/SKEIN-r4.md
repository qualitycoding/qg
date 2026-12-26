# Review SKEIN, round 4 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6, 2026-12-26. Item: `Math/Proofs/skein-normalisation.md` on `origin/main` at
`83ee34ee11b584aaee7cd56ad2fa450d83002fb9` (last change to the file: `a6400b7`). Scope: Section 8.8 (Corollary E', not reviewed before)
and the other edits made after round 3 (8.2, 8.6, 8.7, Section 10). Sections 2-7 and 8.2-8.5 were not re-reviewed.

## Verdict

**accept-with-fixes (minor).** Corollary E' is correct: for every k >= 1, `P_{T_min}` is a real symmetric idempotent of rank (k+1)^2. I
found no error. One elementary step is asserted and not proved (G1, supplied below); the rest is wording.

**Is issue #16 answered? Yes** (as a written proof, not a Lean formalisation of the 6j machinery), conditional on exactly these cited inputs:

1. Jones-Wenzl idempotents / Wenzl's recursion (FNWW Theorem 2.15);
2. negligible morphisms form a tensor ideal (Chen, Lemma 5.2.2);
3. Masbaum-Vogel Theorems 1 and 2 (theta and tetrahedron networks);
4. invariance of the Kauffman bracket under Reidemeister II and III;
5. the coloured Hopf link value (FNWW (3.5)).

Besides these it uses the repository's Theorem I (`projector-identification.md`, reviewed draft; for `T_min` it can be replaced by the short
computation in "Re-derivation" below) and, for the spectrum, Lean `lemma1_idempotent_gap`. No TV92, Balsam-Kirillov, Mueger, (C1), (C2),
literature 6j formula beyond item 3, or literature pentagon identity is used. Items 1-5 rest on the source readings of rounds 1-3; I did not
re-read FNWW, Chen or MV. The evidence class is the author's decision.

## Findings on the five points

1. **`T_min` and Theorem I: correct.** `lattice.minimal_torus` has U = (0,0,0; a,b,c), L = (0,0,0; b,a,c) with slot order (01, 12, 02),
   as in NOTATION.md and 8.8. Every edge is a side twice; the vertex link is one circle (so a surface); chi = 0; with signs U = +1, L = -1 the
   boundary of the fundamental 2-chain vanishes (orientable, hence the torus); c is the long edge (slot 02) of both triangles and a, b of
   neither, so (b) holds. These are all the hypotheses of Theorem I; its (a) is a consequence, and holds (degree 6).
2. **Automorphism: correct.** Checked combinatorially: (i, l) -> (2-i, 1-l) with U <-> L maps [0,1,2,2'] of one prism to [0,0',1',2'] of
   the other and back, and [0,1,1',2'] to [0,1,1',2']; the induced map on labels is x_e <-> y_e, delta_e -> delta_e, t -> t. It fails without the
   exchange of U and L, and fails if L is replaced by a second copy of (a,b,c).
3. **A = A^T, then P = P^T: correct.** Interior labels are unchanged by the automorphism, so A(x,y) and A(y,x) are equal term by term: the
   symbol `tau` is totally symmetric (Theorem A, all k), interior weights are attached to unchanged labels, the boundary factor prod v_x v_y
   is symmetric in (x,y), and face admissibility is carried along. P = G A G with G^2 = 1. P is real: d_n > 0 and the 6j are real for
   level-admissible data.
4. **Deduction through M-001: correct, with G1.** `lemma1_idempotent_gap` (`Math/Proofs/Lemma1IdempotentGap.lean`) takes
   P : Matrix (Fin N) (Fin N) R, `P.IsSymm`, `P * P = P`, `0 < P.rank`, `P.rank < N`, and gives: spectra of P and 1 - P inside {0,1}; 0 and 1
   both in the spectrum of 1 - P; dim ker(1 - P) = rank P; dim ker P = N - rank P. All hypotheses hold for k >= 2 by E' and G1. At k = 1,
   N = 4 = rank P, so P is an idempotent of full rank, i.e. the identity: H = 0 and no gap is defined, as 8.8 says.
5. **Theorem E is quoted truthfully:** A the (E1) matrix (4.1) of the staircase of `T_min`, A^2 = A and rank A = trace A = (k+1)^2 for every
   k >= 1. It is the same A as in Theorem I (8.5 matches the face triples against `staircase_complex(minimal_torus())`).

## Re-derivation of Theorem I's sign for `T_min` (all k)

Label names: x_e bottom, y_e top, t vertical, delta_e diagonal. The ratio of the term of A to the term of P is
S = i^{sum x + sum y} (-1)^{t + sum delta} i^{-(sum of all 36 tetrahedron labels)}. Over the six tetrahedra of D-003 the multiplicities are:
t 6; delta_a, delta_b 4; delta_c 6; x_a, x_b, y_a, y_b 3; x_c, y_c 2. Hence

    S = (-1)^{delta_a + delta_b + x_a + x_b + y_a + y_b} i^{-x_c - y_c}.

The faces [0,1,2'] of the two prisms are (x_a, delta_c, delta_b) and (x_b, delta_c, delta_a), so delta_a + delta_b = x_a + x_b mod 2. With y_a + y_b
= y_c mod 2 (top face) this gives S = i^{y_c - x_c}. The faces [0,1',2'] are (delta_a, delta_c, y_b) and (delta_b, delta_c, y_a), which with the former
pair give x_a = y_a, x_b = y_b, hence x_c = y_c mod 2. Therefore S = g(x) g(y) with the explicit gauge **g(x) = (-1)^{floor(x_c/2)}**, term by
term. So A = G P G, G = diag(g), with no support or connectedness argument.

## Errors

None.

## Gaps

**G1 (8.8, last paragraph).** "whenever (k+1)^2 is less than the number of admissible labellings, i.e. for k >= 2": the "i.e." is not proved,
and the number N is not given, although M-007 states the multiplicity C(k+3,3) - (k+1)^2. Fix (no Verlinde formula needed): a triple (a,b,c)
is level-admissible iff a = y+z, b = x+z, c = x+y with integers x, y, z >= 0 and x+y+z <= k, and (x,y,z) is unique. Both triangles of `T_min`
impose this one condition, so N = C(k+3,3), and N - (k+1)^2 = (k+1)k(k-1)/6 = C(k+1,3), which is positive for k >= 2 and zero at k = 1.

## Citations

| source | how read in this round | finding |
|---|---|---|
| TV92 (author's copy) | **READ** as rendered journal pp. 868, 881, 882, 884, 888, 889 | 6.1 (simple 2-skeleton; barycentric stars of simplices of positive dimension), 7.2 (irreducible; (\*), (\*\*), (\*\*\*)), (17)-(18) with Lemma 1.1.A, and 4.4.C (hypothesis: irreducible; its statement prints (\*\*), its proof uses (\*\*\*)) are as 8.6 says |
| FNWW, Chen, MV | NOT READ in this round (rounds 1-3) | inputs 1-3, 5 above |

## The other post-r3 edits

8.2 (product zero for different middle labels; T named), 8.6 (complement of X is open balls; irreducibility; (\*\*\*)), 8.7 (lattices satisfy
Theorem I's hypotheses: closed, connected, orientable, (b), since d is long in both its triangles and h, v in neither) and Section 10 are
correct.

## Nits

- **N1** (Section 0). "Theorem E (torus count; new, not reviewed; Section 8)" is out of date; round 3 reviewed it. Corollary E', the
  result that answers #16, is not mentioned in Section 0.
- **N2** (8.8). The letter G means both the diagonal gauge ("A = G P G") and the tetrahedron symbol ("G is invariant under all 24 symmetries")
  in one proof. Also say that P^2 = P uses A^2 = A of Theorem E.
- **N3** (8.7, second bullet) lists TV92 1.4.A, 2.2.A, 4.4, 5.1.A, 6.2.A; Section 10 item 4 also has 2.1.A, 4.2, 7.2. Make them agree.
- **N4** (Section 0 and Section 10 item 4). The lists of cited inputs omit Chen, Lemma 5.2.2, used for the category in Section 2.

## Independent checks

`review/checks/skein-r4/check_r4.py` (output `check_r4.out`); run with `PYTHONPATH=src` from the repository root. Own q-6j and own D-003
and (E1) sums at 50 digits; from the repository only `minimal_torus`, `admissible_basis`, and `cylinder_projector` for a last comparison.

* Exact (combinatorial): surface, orientability, (b); the automorphism, with two negative controls.
* k = 1..4 (N = 4, 10, 20, 35): max |A - G P G| = 0 with g = (-1)^{floor(x_c/2)}; |A - A^T|, |P - P^T|, |A^2 - A|, |P^2 - P| <= 1.2e-50;
  trace P = 4, 9, 16, 25; own P agrees with `cylinder_projector` to 1.6e-15.
* Negative controls (k = 2..4): no gauge, max |A - P| = 0.50 to 0.67; wrong gauge floor(x_a/2), 0.50 to 0.67; weight d(delta_c) omitted,
  idempotence error 0.125 to 0.21. At k = 1 these three controls give 0, so k = 1 does not discriminate them.
* N = C(k+3,3) enumerated for k <= 8.

## What would still be needed before the author could consider `proved`

1. Insert G1 (two sentences).
2. The author decides whether `proved` may rest on the five cited inputs above (and, unless the re-derivation here is adopted, on the draft
   Theorem I).
3. For M-007 as a statement: its frozen text says k = 2..12; "every k >= 2" is a stronger statement and needs the author's decision.
