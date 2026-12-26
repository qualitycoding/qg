# Review STATEMENTS M-010, M-011 and the table of skein 8.5, round 1 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6. Item: branch `new-statements` at 9daa910: rows M-010, M-011 of `Math/STATEMENTS.md`, their
rows in `Math/EVIDENCE_LOG.md`, and the table in `Math/Proofs/skein-normalisation.md` 8.5. Read only. Refs #42. No class changed.
`sha256sum -c tests/FROZEN_MANIFEST.sha256` at that commit reports no failure.

## Verdicts

| item | verdict |
|---|---|
| M-010 (statement and log row) | **accept** (one optional addition) |
| M-011 (statement and log row) | **accept-with-fixes (minor)**: F1, F2 |
| table of six tetrahedra, 8.5 | **accept** |

This checks that the rows say what the cited proofs establish. The proofs were reviewed earlier and are not re-reviewed here.

## M-011

Matches `torus-rank.md` item 1: every k ≥ 1, every Δ-complex with |N| PL homeomorphic to T², independence of C (Step 1),
real symmetric idempotent (Step 2), rank (k+1)² (Steps 3, 4). No excluded k; no M-dependency (Theorem E and the identities
are proved in the skein note, not taken from M-003 or M-008). The citations cover the route (Theorem E, Theorem B, Lickorish
5.9).

**F1. The frozen statement is defined by an unfrozen draft.** Z is "the state sum (E1) of `Math/Proofs/torus-rank.md`
Section 1". That file is not in the frozen manifest, so an edit to it changes what M-011 says without any freeze check
failing. *Fix (needs the author, as `STATEMENTS.md` is frozen):* write the formula, with v_n, D² and tau, in the row or in a
frozen notation file.

**F2. A numerical fact sits inside a `proved` row.** "(A_N is not the D-003 formula P_T, which need not be a projector on a
general N.)" and, in the log, "where it can fail". The support in `torus-rank.md` Step 5 is a floating-point counterexample
(max |P² − P| = 0.250), not a proof. I did not re-run it. *Fix:* "(numerically, P_T fails to be a projector on some N; that is
not part of this statement)".

## M-010

Matches: Corollary E' (every k ≥ 1: P_{T_min} real symmetric idempotent of rank (k+1)²), M-001, and dim = C(k+3,3) from M-003.
k = 1 is rightly excluded: C(4,3) = 4 = (k+1)², so there is no eigenvalue 1 and no gap; for k ≥ 2 the difference is
(k+1)k(k−1)/6 > 0. Dependencies M-001, M-003 are right. The exact operator is claimed, not the floating-point matrices.
Optional: the M-007 log row names "Theorem I (PROJID-r3) or the explicit gauge of 8.8" for the step from A to P; the M-010 row
should name it too.

Nit (log): the earlier paragraph saying of `torus-rank.md` item 1 "has no row in the frozen `STATEMENTS.md`; none is added" is
followed by the entry adding M-011 without "supersedes".

Citation read by me: Turaev-Viro 1992, Theorem 3.2.A, p. 873: READ (rendered page); it matches the quotation in `torus-rank.md`
(S3). Masbaum-Vogel, Lickorish (all three): NOT re-read.

## Table of 8.5

By hand: I wrote the three staircase tetrahedra [0 1 2 2'], [0 1 1' 2'], [0 0' 1' 2'] of a prism and their face triples; the
generic rows are right. With (s,t,d_s,d_t) = (a,p,u,r) for U and (p,a,r,u) for L, all six rows are right. The faces of
G{a b i; c d j} are (abi), (icd), (bcj), (adj); H3 = G{a y p; x r z}, K1 = G{x z y'; a' p' r}, K2 = G{x a u; z p' r},
K3 = G{a' x u; z p' y'} each give the row's faces. The rows for M1, M2 give no G symbol; suitable ones are G{y a p; u z x} and
G{p x r; a' z u}. The TV-BE step above the table also checks: G0, H1, H2 are the three tetrahedra round ST = w, and their six
outer faces are those of M1, M2, which share (uzp).

By code (`review/checks/lean-torusmap/`):
* `table.py`: own prism, own G face rule; all rows and names agree; the repository's `staircase_complex(minimal_torus())` gives
  the same six face-triple sets under the stated renaming; control (diagonals of L swapped) matches nothing.
* `m010.py`: A assembled from the six symbols with the weights of 8.5 (6j values from `SU2k.sixj`), k = 1..6: A² = A,
  symmetric, real, trace (k+1)², entrywise |A| = |P| for the repository's `cylinder_projector`, and spec(1 − P) has
  multiplicities (k+1)², C(k+3,3) − (k+1)². All to about 1e-15. Floating point; corroboration only.
