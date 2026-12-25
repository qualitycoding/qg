# Review SINGULAR, round 3 — fresh Sonnet reviewer (issue #39)

**Item:** `Math/Proofs/singular-complexes.md`, branch `research-c2-singular` (draft PR #66), commit `6e28cf028937bd765d23a68c154452ec3f452b2c`.
Round 2 reviewed `cd46e5c` (`SINGULAR-r2.md`, PR #73, not on `main` at the time of this review). CI on `6e28cf0`: `build` and `test` succeeded.
Reviewer: Claude Sonnet 5.6, 2026-12-25.

## Verdict

**accept-with-fixes (wording).** No broken step. One sentence added for r2's N1 is false as a universal statement (E1); it is not used in any proof.

| part | verdict |
|---|---|
| Theorem B (3.1-3.4), including the n = 2 edge move | accept |
| Consequences 3.5 | accept-with-fixes (wording: E1) |
| Turaev-Viro additions (3.1 (RA), 3.6, A.2.5 and 6.4 in Section 4) | accept-with-fixes (wording: W1) |
| Theorem A, Section 2 | unchanged since r2; not re-checked |
| Collar-skeleton sketch (Section 4) | not assessed as a proof; it is labelled unreviewed and nothing rests on it |

**Is (C2) closed for the uses in `projector-identification.md`? Yes** (a reviewed draft closure; this review proposes no class change), by Theorem B, conditional on exactly:

1. **The relative Alexander theorem**, Turaev-Viro 3.2.A, as a citation. Statement and proof READ; the two theorems the proof quotes (Newman A.1.A, Alexander A.1.B) NOT READ.
   This condition can probably be replaced by citations that have been read (Lickorish; see "A possible replacement" below, which is new and not independently reviewed).
2. **Standard PL facts:** subdivisions making a PL homeomorphism simplicial (argued in 3.1), collar absorption (3.3), and, for the rank independent of the torus
   triangulation, PL equivalence of triangulated tori with Lickorish Theorem 5.9 (3.5.4).
3. **Orthogonality, tetrahedral symmetry and the 2-3 identity at the level k.** On `main`: computer-assisted for 1 <= k <= 17. All k only through cited statements with the
   open gauge step of `BE-gauge.md` section 5, or through PR #65 (open, not merged).

The uses in 3.5.5 and 3.5.6 also rest, as the note says, on Theorem I and Proposition IV of `projector-identification.md` (reviewed drafts). The value `(k+1)^2`
still needs (C1) and the M-004 chain.

## Round-2 findings

| r2 finding | status | check |
|---|---|---|
| G1 (edge move with n = 2) | resolved | Proof and weights checked by hand and numerically (below). |
| N1 (ends of N x I) | resolved, but over-stated | Identity identification stated and used consistently; the added converse claim is false in general (E1). r2's own wording had the same over-statement. |
| N2 (symmetry for all k) | resolved | |
| N3 (gauge gap for k >= 18) | resolved | k <= 17 / k <= 18 agree with `BE-gauge.md` sections 6 and 7. |
| N4 (list of edits) | resolved | The Prop. III row of the Section 7 table of `projector-identification.md` also says "(C1) and (C2)" and is not named (nit). |
| (SM) argument | resolved | |
| r2 "still needed" 2 (read Turaev-Viro) | resolved | Read by the author of the note, and again here. |

## Errors

**E1. 3.5.2: "with another combinatorial identification of an end with N the structure does not satisfy the hypothesis of Theorem B, and the statement is false."**
This fails for identifications that differ from the identity by a simplicial automorphism isotopic to it. On the 2 x 1 lattice torus, translation by one cell is such an
automorphism: it permutes the labels non-trivially, yet the cylinder operator with the upper end translated equals `A_N` (`checks/singular-r3/translation.py`: difference 0 at
k = 1 and 6e-17 at k = 2; `A^2 = A`, trace 4 and 9). The reason: isotopy extension in a collar gives a homeomorphism of `N x I` which is the identity on one end and the
translation on the other, so the hypothesis of Theorem B *is* satisfied (compare Turaev-Viro 2.4, p. 872: isotopic homeomorphisms give the same operator).
*Fix:* "This cannot be dropped: an identification not isotopic to the identity need not give `A_N`; for example, on the torus, a Dehn twist does not." The example and every use
of `A_N` in the note are unaffected.

## The n = 2 edge star move

* **Configuration.** An interior edge uw with two edge-incidences in two distinct tetrahedra, which share the two faces through uw. After the 1-4 move on one of them, uw lies in three
  distinct tetrahedra with link m, p1, p0, so 3-2 applies; the result is the four tetrahedra stated. p0 = p1, u = w and further gluings of the outer faces only specialise labels.
* **Weights.** New edges mu, mw, mp0, mp1 are interior (`v^2`), the vertex m carries `D^-2`, the destroyed edge uw was summed with `v^2`; boundary cells of the replaced ball keep
  theirs. The two edges p0p1 of the two sides are different cells in general; the check below keeps them independent.
* **Which degrees occur before the edge stars.** 1-4 on every tetrahedron replaces each incidence of an old edge e by two (degree 2d). A triangle star (1-4, then 2-3) does not change the
  degree of an old edge. Afterwards every tetrahedron contains exactly one old edge, so starring one edge does not change the degree of another. Hence each edge is starred at degree
  n = 2d >= 2, in the first and in the second barycentric subdivision. **n = 1 never occurs at an edge move**, although degree 1 occurs in `D^_i` itself, where no edge is starred.
  d = 1 is exactly the case n = 2. The note says the first part; "so n = 1 does not occur" could be added.

## (RA): Turaev-Viro Theorem 3.2.A and Appendix 1 (pp. 896-897), read as rendered pages

The statement (p. 873) is quoted exactly. The proof:

* **Reduction to one triangulation refining the other** (cone, by increasing dimension, the intersection cells not in Q): correct for two triangulations of one set, linear in one PL
  structure, coinciding on Q. **Step 3.4(3) does not need it**: `L_i` is already a subdivision of `E_i` with the same boundary. The note could say so; it removes this part of the
  proof, and the phrase "combinatorially equivalent", from the dependency.
* **Newman and Alexander.** `Y|A` is a linear triangulation of the simplex A, so A.1.A applies; A.1.B then gives moves along simplices not in the boundary of A, ending in the cone over
  `Y|dA`. A move internal to A is a move of the whole complex. Intermediate complexes stay simplicial if the n-simplices A are treated one at a time (the others are then either still
  linear or already cones).
* **Extension from the (n-1)-skeleton to the cones.** A star move at E in the skeleton extends because starring commutes with joining the cone point; a weld extends in the same way
  *provided each simplex of dA stays a subcomplex*. The inductive hypothesis as printed (moves "identical on X_{n-1} and Q") does not say this: a general weld in the polyhedron
  `X_{n-1}` could cross a face of X, and then "the cone over dA" is undefined. The construction itself supplies the missing property (all moves are interior to a simplex of X of some
  dimension, or cone extensions of such), so the induction should be run with "every intermediate triangulation refines X". This is a third implicit step, besides the two the note lists (W1).
* **What 3.4(3) needs:** two triangulations of one set, equal on the boundary subcomplex K, related by star moves and inverses along simplices not in K. 3.2.A gives exactly this,
  and the lemma on star moves in 3.2 covers every such move (vertices of E and its link may lie in K). **Yes.**

### A possible replacement for A.1.A and A.1.B (new here; for the author; not independently reviewed)

W. B. R. Lickorish, *Simplicial moves on complexes and manifolds*, arXiv:math/9911256 (Geom. Topol. Monogr. 2, 299-320), PDF text of Sections 3-4 READ in part.
Theorem 4.5 (PL homeomorphic complexes are stellar equivalent) and Theorem 3.6 (a stellar n-ball K is equivalent to `x * dK` by internal moves) give, for each simplex A of
`E_i`, internal moves taking `L_i|A` to the cone over `L_i|dA`; the proof of Lemma 4.4 then goes through relative to Q: let `beta_r` agree with `L_i` on simplices of dimension
<= r and on Q, and be coned above; `beta_r` is equivalent to `beta_{r-1}` by moves interior to the r-simplices not in Q, extended conewise; `beta_n = L_i`, and `beta_0` is the
derived subdivision of `E_i` relative to Q, obtained by star subdivisions on simplices not in Q. So `E_i ~ L_i` rel Q. This would make Appendix 1 of Turaev-Viro unnecessary.

## Comparison with Theorems 1.4.A and 2.2.A (3.6)

Read pp. 867-872 and 883. The initial data and conditions (*), (**), (***) are as described, and the weighting (5) is the Z of 3.1. I evaluated (*), (**), (***) for `tau`,
`w_n = v_n`, `w = D` in Turaev-Viro's index placement, k = 1, 2, 3: defects <= 2e-15. Theorem 1.4.A (p. 870) is Theorem B for triangulations; its proof (5.2) cites "3.2.B";
2.2.A (p. 871) and the idempotent of 2.3 are as stated. The remark that 1.4.A could replace Step 3 after Steps 1-2 is correct (apply it to `M ∪ W` with the identification
`f ∪ id`). The dual-polyhedron arguments of 3.4 and 4.4 were NOT READ. **A.2.5.A** (p. 901) is quoted correctly and says nothing about the boundary. **6.4.B, 6.4.C**
(pp. 886-887) are stated as reported.

## Wording and nits

- W1. 3.1 (RA), "two steps are left implicit": add the third (the induction must keep every simplex of X a subcomplex).
- W2. 3.1 "The level": `BE-SPEC-r2.md` reviewed PR #65 at `4c6b6e5`; its head is now `1b03731` (the review's optional points applied afterwards). Say which head was accepted.

## Citations

| source | status | used for |
|---|---|---|
| Turaev-Viro, Topology 31 (1992): pp. 867-868, 870-873, 883, 886-887, 896-897, 901 | READ (rendered pages) | (RA), 3.6, Section 4 |
| Newman 1930; Alexander 1930 (A.1.A, A.1.B) | NOT READ | inside (RA) |
| Lickorish, arXiv:math/9911256, Theorems 3.6-3.9, Lemmas 4.2, 4.4, Theorem 4.5, Definition 5.1 | READ (PDF text) | the replacement above |
| Matveev-Piergallini; Turaev-Viro Lemmas 4.4.A-C | NOT READ | only the unreviewed sketch / A.2.5 |
| Banagl-Friedman, Barrett-Westbury, BK10, Rourke-Sanderson | not re-read this round (see r1, r2) | |

## Independent checks

`Math/reviews/checks/singular-r3/`; `PYTHONPATH=<research-c2-singular>/src`, floating point, under 2 GB. From the repository only `SU2k.sixj`, `dim`, `admissible`;
the state sums are my own tensor contractions.

- `n2.py` / `n2.out`: the n = 2 move on the ball of two tetrahedra, all labellings of its six boundary edges (the two p0p1 edges independent), k = 1, 2, 3. Both
  "before = after 1-4" and "before = final" hold to 1.2e-16 (largest entry 0.25, 0.125, 0.05). Negative controls fail as they should: plain 6j (difference 0.5, 0.18, 0.10),
  no weight on the new vertex, `v` instead of `v^2` on mu, one p0p1 edge used for both sides (the last is 0.25, 0.15, 0.064).
- `translation.py` / `translation.out`: E1.
- The repository's `tests/test_singular_complexes.py` at `6e28cf0`: 14 passed. `scripts/verify_singular_complexes.py` was not re-run.

## What would still be needed before the author could consider `proved`

1. Correct E1 (one sentence); W1, W2.
2. Decide on the citation for (RA): Turaev-Viro 3.2.A as it stands (classical; A.1.A, A.1.B unread), or the Lickorish route, which would then want its own check.
3. State the k-range: k <= 17 computer-assisted on `main`; all k needs the decision on PR #65 (or the gauge step).
4. (C1) and M-004 remain for the categorical amplitude and the value `(k+1)^2`; `projector-identification.md` needs its edits (Section 7 of the note).
