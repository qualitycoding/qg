# Review MANUSCRIPT, round 1 - fresh Claude Sonnet 5.6 reviewer (issue #42)

Item: branch `manuscript-update` at `63480dee88628c2f4985e439da655cc7341df76f`, diff against `origin/rerun-results` (`6387f86`):
`manuscript/main.tex`, `preamble.tex`, `refs.bib`, `plan/DECISIONS.md` D-032, T-090 with `TEST_CHALLENGE.md`, `Math/EVIDENCE_LOG.md` M-005 (f).
No file under review and no evidence class is changed.

## Verdict: **accept-with-fixes**

The statements of Theorem 1 and Theorem 2 (ii), (iii) match the archived proofs. Theorem 2 (i) lacks a hypothesis (E3). Two outline steps
misdescribe the proofs (E1 is false mathematics on the page). The other fixes are scope and reporting. None changes a result.

## Errors and gaps (worst first)

### E1. Theorem 1, outline (b) is false as written

`skein-normalisation.md` 8.5: A = D^-2 L Pi R with RL = diag(Delta_a), so A is conjugate to D^-2 Pi W, not to D^-2 Pi. D^-2 Pi is not idempotent: on the block identity 1_{10} it is multiplication by 1/(Delta_1 Delta_0) = -1/[2] (-1, -0.707, -0.618 at k = 1, 2, 3; `checks/manuscript-r1`). The outline therefore contradicts its own step (c).

Replace
```latex
$T_{\min}\times[0,1]$, six tetrahedra, is $\Dtot^{-2}$ times the Casimir map of the tube algebra of the
category, up to conjugation by a diagonal matrix.
```
with
```latex
$T_{\min}\times[0,1]$, six tetrahedra, is, up to conjugation by a diagonal matrix, $\Dtot^{-2}\,\Pi W$, where
$\Pi$ is the Casimir map of the tube algebra of the category and $W$ multiplies by ${(-1)}^{2a}d_a$, $a$ the
label of one fixed edge of $T_{\min}$.
```

### E1b. outline (c), consequential

"The map" must be D^-2 Pi W (Theorem E's proof).

Replace
```latex
one for each pair of labels, and the map is the projection onto its centre.
```
with
```latex
one for each pair of labels, and $\Dtot^{-2}\,\Pi W$ fixes each block identity and maps into their span, so
it is a projection onto the centre.
```

### E2. Theorem 2, outline: the bistellar step misdescribes the proof

Theorem 5.9 is about simplicial (combinatorial) manifolds. Part (i) is about Delta-complexes and T_min is not simplicial. `torus-rank.md` S4, S5 ("not about Delta-complexes") and Step 4 pass through sd^2.

Replace
```latex
Any two triangulations of the torus are
related by bistellar moves~\cite[Thm.~5.9, p.~315]{Lic99}, which do not change the rank, so it is that of
Theorem~\ref{thm:minimal}.
```
with
```latex
The second barycentric subdivision, obtained from $N$ by 1--3 and 2--2 moves, turns $N$ and $T_{\min}$ into
triangulations; any two triangulations of the torus are related by bistellar
moves~\cite[Thm.~5.9, p.~315]{Lic99}. None of these moves changes the rank, so it is that of
Theorem~\ref{thm:minimal}.
```

### E3. Theorem 2(i): missing hypothesis on the ends

STATEMENTS M-011 and `torus-rank.md` Section 1 have it; with other identifications the operator can differ (`singular-complexes.md` 3.5.2).

Replace
```latex
$T^2$; loops and multiple edges are allowed), the Turaev--Viro state sum of $N\times[0,1]$ does not depend on the triangulation of the
interior, and is a real symmetric idempotent of rank ${(k+1)}^2$.
```
with
```latex
$T^2$; loops and multiple edges are allowed), the Turaev--Viro state sum of $N\times[0,1]$, with both ends identified with $N$ by the
identity, does not depend on the $\Delta$-complex structure chosen on $N\times[0,1]$ with these ends, and is a real symmetric idempotent
of rank ${(k+1)}^2$.
```

### E4. Abstract: missing L_x, L_y >= 2

M-005-commuting-tents needs three distinct vertices per triangle; with a side 1 there are no vertex projectors.

Replace
```latex
On lattice triangulations the vertex projectors
commute, the kernel again has dimension ${(k+1)}^2$, and the spectrum is integer.
```
with
```latex
On the $L_x\times L_y$ lattice triangulations with
$L_x,L_y\ge2$ the vertex projectors commute, the kernel again has dimension ${(k+1)}^2$, and the spectrum is integer.
```

### E5. Setup: Theorems 1 and 2 do not say what the sentence says they justify

Neither theorem mentions H_TV. `skein-normalisation.md` 8.6 identifies A_K with Phi_id only for triangulated K.

Replace
```latex
for $T_{\min}$ and the lattices $T_{L_x\times L_y}$ this is justified by Theorems~\ref{thm:minimal}
and~\ref{thm:tori}.
```
with
```latex
for the lattices with $L_x,L_y\ge3$, which are simplicial, this is Turaev and Viro's definition up to the diagonal signs of
Theorem~\ref{thm:tori}(ii); for $T_{\min}$ and the smaller lattices, which are not, the archive shows that $\operatorname{im}P_T$ has the
dimension of the state space (\texttt{Math/Proofs/skein-normalisation.md}, \S 8.6, with Theorems~\ref{thm:minimal} and~\ref{thm:tori}).
```

### E6. Conjecture 1: the evidence is misreported (understated)

The JSON holds full spectra (5, 9, 7, 10 levels) for the first four and `low_mult_*` (3 of 17) for (1,4,4).

Replace
```latex
the five larger cases $(4,2,2)$, $(2,4,2)$, $(3,3,2)$, $(2,3,3)$ and $(1,4,4)$, where the multiplicities of
the lowest levels were obtained from traces of products of the $P_v$ (\texttt{results/x001\_traces\_large.json}).
```
with
```latex
the five larger cases $(4,2,2)$, $(2,4,2)$, $(3,3,2)$, $(2,3,3)$ and $(1,4,4)$, checked in floating point from traces of
products of the $P_v$: all multiplicities in the first four, and those of $0$, $1$ and $2$ only in the last
(\texttt{results/x001\_traces\_large.json}).
```

### E7. Vidal's formula already gives the pattern for the Levin-Wen model

Read (arXiv:2108.13425v2). Eq. (10) at chi = 0, q = 1 is V(sum_j S_{0j}^{-2} - (k+1)^2), zero exactly at k = 1, and q = 2 is non-zero there: gap 2 at k = 1, gap 1 for k >= 2. It agrees with every committed trace multiplicity (`checks/manuscript-r1`). The sentence as written invites reading the pattern as new.

Replace
```latex
We are not
aware of a prior published statement of the pattern itself for this specific construction.
```
with
```latex
For the
Levin--Wen Hamiltonian the pattern is already implied by the degeneracy formula of~\cite[Eq.~(10)]{Vid22}, a physics-level counting
argument; we are not aware of a published statement or proof of it for $\Hloc$ as built here.
```

### E8. Use of AI Tools: two statements no longer true or complete

Proofs are not reproduced by code. Unreviewed: SKEIN r4/r5 wording fixes, the 8.5 table, the TORUS-RANK-r1 fixes.

Replace
```latex
the results reported are fully reproducible from
the released code and are the basis for every claim made.
```
with
```latex
the computational results are reproducible from the released
code; Theorems~\ref{thm:minimal} and~\ref{thm:tori} rest instead on the written proofs and the published theorems they cite, and some
corrections made to those proofs after review have not been reviewed again.
```

## Nits

### N1

It has multiple edges on small lattices.

Replace
```latex
The product of
all $P_v$ is the state sum of another triangulation of the cylinder, up to signs.
```
with
```latex
The product of
all $P_v$ is the state sum of another $\Delta$-complex structure on the cylinder, up to signs.
```

### N2

Theorem 1's statement has no gauge clause.

Replace
```latex
cylinder operator up to a diagonal $\pm1$ change of basis, which preserves the spectrum, is part of
Theorems~\ref{thm:minimal} and~\ref{thm:tori} for $T_{\min}$ and $T_{L_x\times L_y}$
```
with
```latex
cylinder operator up to a diagonal $\pm1$ change of basis, which preserves the spectrum, is part of the proof of
Theorem~\ref{thm:minimal} and of Theorem~\ref{thm:tori}(ii) for $T_{\min}$ and $T_{L_x\times L_y}$
```

### N3

Leftover.

Replace
```latex
TV and Levin--Wen are well-defined on such
pseudo-triangulations, and the code handles them,
```
with
```latex
Theorem~\ref{thm:tori} covers such
$\Delta$-complexes, and the code handles them,
```

### N4

`legacy_cert.py` uses only arb balls; 'exact' refers to the float64-to-ball conversion. The substance matches STATEMENTS M-006 and the certificate.

Replace
```latex
is certified for each of
these $k$ in exact and interval arithmetic
```
with
```latex
is certified for each of
these $k$ in interval (ball) arithmetic
```

### N5

Theorem 3 starts on p. 364; the formula is on p. 365.

Replace
```latex
the half-twist and the fusion identity~\cite[Thm.~3, p.~364, and p.~367]{MV94}
```
with
```latex
the half-twist and the fusion identity~\cite[Thm.~3, pp.~364--365, and p.~367]{MV94}
```

## Row M-005 (f)

Covered, for all sizes and k >= 1: `torus-rank.md` items 2, 3 (L_x, L_y >= 1 for P_T; >= 2 for the tents), Steps 5, 6; commutation and
idempotence from `M-005-commuting-tents.md` Theorems A, B (three distinct vertices per triangle, any degree). TORUS-RANK-r1 E1 (gluings
preserve corner order) is applied in the note and holds for the lattices. The row cites "(b) to (e)", which carries the M-005 note.
No change needed.

## T-090

The lookahead does what D-032 says: bare "for every k" and "for every k >= 12" are rejected. It also accepts *any* sentence with an explicit
bound, e.g. "for every k \ge 1 the gap of \Hloc equals 1" (false, and about an unproved value). A phrase ban cannot judge truth; the present
text has no such sentence. No change to the frozen test is asked. Note that "at every k" and "for each k" were never banned.

## Citations and bibliography

| source | checked | finding |
|---|---|---|
| Masbaum-Vogel | PDF text, pp. 363-367 | Theorems 1, 2 p. 364; Theorem 3 pp. 364-365; fusion identity p. 367 |
| Lickorish, PJM 149 | PDF from msp.org, p. 338 | Reidemeister II, III: correct |
| Lickorish, PJM 159 | PDF from msp.org, text search | 4r-th root of unity and idempotents at the start of the paper: consistent with pp. 338-339 |
| Lickorish, GTM 2 | PDF from msp.org | Theorem 5.9 on p. 315; pages 299-320 |
| Turaev-Viro | author's copy, PDF text | 1.4.A p. 870; 2.3 p. 871; 3.2.A p. 873; 7.1 data p. 888 |
| Vidal | arXiv PDF v2, pp. 1-3 | see E7; "arbitrary surfaces" means compact orientable, modular multiplicity-free input |
| Barrett-Westbury | not needed: the manuscript does not cite it | |

Volume, issue and page data of MV94, Lic91, Lic93, Lic99 agree with the publisher's PDFs. The DOIs were **not** checked (Crossref refused by the proxy).

## Leftovers outside the diff (list only)

- `release/zenodo_metadata.json`: old abstract ("at each computed k", "to within numerical error"), old AI statement ("basis for every claim made").
- `CITATION.cff` abstract and `README.md` opening: "shows numerically", "at each computed k = 2,...,12".
- Manuscript "Code and Data Availability" points to `.../tree/v0.1.0`; the GitHub repository has no tag or release, and `CITATION.cff` dates 0.1.0 before these proofs. DOIs are placeholders.
- `torus-rank.md` still says "Nothing here is marked proved" and (Section 13) "No adversarial review of this note"; `skein-normalisation.md`, `singular-complexes.md`, `M-005-commuting-tents.md` are headed DRAFT. A reader following the manuscript will see this.
- `results/x001_traces_large.json`, now named in the manuscript, records a `-dirty` commit.
- No "R1.1" reference remains in `manuscript/`. The named `Math/Proofs` and `results` files exist.

## Checks run

- `latexmk -pdf` on a copy of the worktree: exit 0, 12 pages, no undefined references or citations.
- `pytest -q tests/test_manuscript.py -m "not network"`: 9 passed, 1 deselected. Frozen manifest: all OK.
- `checks/manuscript-r1/check.py` (own quantum integers, no repository code): E1's eigenvalues; Vidal Eq. (10) against every committed trace multiplicity (all agree; (1,4,4) levels 0-2; (5,2,2) not computed). Output in `out.txt`.
- British English: no US spelling found in the added text. The AI statement is otherwise candid (AI wrote and reviewed; not peer review).
