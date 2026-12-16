# RESPONSE-sim.md: response to REFEREE-sim.md

Step: S-016 action 4 (response document). Written by the implementing session (not a fresh-context
subagent, since responding needs the full context of what results-changing fixes would entail),
2026-09-23. Addresses every numbered point in `manuscript/REFEREE-sim.md` (R1.1-R1.14, R2.1-R2.14,
Ed.1-Ed.4), per that document's closing instruction.

For each point: **Fixed** (main.tex, scripts/make_values.py, or another repo file was changed this
session; a `git diff` against the pre-review manuscript shows the change), **Answered** (the point is
addressed here without changing a reported result -- because doing so would need new computation,
new source-locator verification, or a decision only a human can make -- with the reasoning given), or
**Declined** (not used below; nothing was declined as simply out of scope without an answer).

No numeric result in `results/*.json` was changed by any fix in this document; every **Fixed** item
below is a manuscript-wording change, a new macro derived from *already-computed* data already
present in `results/*.json` or the legacy repository, or a `scripts/make_values.py`
formatting/rounding-direction fix. Per PLAN.md S-016 action 4's own rule, a fix that changed a
*reported result* would require returning to G-001; no such fix was needed or made.

## Referee 1

**R1.1 [Major] -- Partially fixed, partially answered.**
Fixed: the Setup section now gives the actual formula computed for $P_T$ (three tetrahedra per
triangular prism, interior-edge/vertex weights, normalisation $D^{-2V}$, matching
`src/tvtorus/projectors.py`'s `_cylinder_general`/`_cylinder_minimal`), and Scope and caveats (i) no
longer asserts "$P_T$ is the TV cylinder amplitude by construction" as a flat claim -- it now leads
with what is actually established (idempotence, correct rank, the one gauge check at $k=1$) and states
plainly that this is a weaker fingerprint than a full derivation, per the referee's point (d).
Answered: (a) a full closed-form derivation of $P_v$'s tetrahedron-phase convention, (b) a
paragraph-length gauge-equivalence argument, and (c) a new independent consistency check at $k\ge2$
(a trace/partition-function check, or an $S$-transformation check) are all valuable but are new
mathematical or computational work, not achievable by wording changes to an existing, already-verified
computation. Undertaking them risks introducing a *new* unverified claim into a manuscript whose whole
purpose is fixing exactly that kind of gap, so they are left as explicit open items (the Setup
paragraph now points the reader to R1.1 of `REFEREE-sim.md` itself for what a fuller derivation would
need) rather than attempted under this step's time budget. None of the manuscript's existing
correctness claims depend on them: idempotence alone (independently true, Lemma 1's proof) already
gives $\operatorname{spec}(P_T)\subset\{0,1\}$, which is the load-bearing fact.

**R1.2 [Major] -- Fixed.** The abstract, Introduction, Main result, Scope-and-caveats(ii), and
Conclusions were all reworded to lead with the kernel statement and the "not an observable of the
constraint" caveat, and to describe "gap $=1$" explicitly as a property of the chosen
commuting-projector normalisation rather than as "the correct" physics. A citation to a
difference-operator alternative with the same kernel (`\cite{BDG14}`, already in `refs.bib`) was
added to caveat (ii) per the referee's own suggestion.

**R1.3 [Major] -- Fixed.** Added an explicit semiclassical/large-$k$ caveat to the Introduction (this
note's $k\le12$, $\le9$-vertex computations say nothing about the existence of a gravitational-regime
gap, in either direction). The Conclusions' "no power-law or $\Lambda$-scaling gap" sentence was
reworded to the $k$-statement the Lemma actually supports, with an explicit note that it bears only on
the withdrawn v1 inference.

**R1.4 [Major] -- Fixed.** "Conjecture 1" is now "Observation" (the `observation` environment, already
used for Observation 1; both are the manuscript-wording styles for the *same* `numerically-supported`
evidence class per Rule 7/`math/STATEMENTS.md`, so this is a wording correction, not an evidence-class
change). The Conclusions' restatement of the observed gaps now says explicitly "on the lattices of
Table 5" and the environment itself now also discloses the two attempted-but-failed cases
$(4,2,2)$/$(3,3,2)$ (closing R2.11 at the same time).

**R1.5 [Major] -- Fixed (as a heuristic Remark), not promoted to a proof.**
We independently verified the referee's anyon-counting predictions against `results/explore_x001.json`
and `results/lattice_tents.json`: all six first-excited-level multiplicities the argument predicts
match the archived data exactly (now `\valMult...` macros, R-046-compliant, not hand-typed). We also
independently confirmed, by web search, that Vidal et al., "Partition function of the Levin-Wen model,"
Phys. Rev. B 105, L041110 (2022), arXiv:2108.13425, is a real, correctly identified paper. Given this,
the Observation's remark now presents the flux-counting argument and the multiplicity match, cites the
Vidal et al. paper, and removes the unqualified "no prior published statement" sentence (replaced with
"we are not aware of a prior published statement of the pattern itself for this specific
construction," which is what we can actually support). We explicitly did **not** promote this to a
proof or use it to upgrade Observation 2's evidence class: we could not, from this sandbox, verify (i)
the full author list for a properly pinned bibliography entry (attempted via three independent
searches and a direct arXiv/APS fetch; the tools available here render only the abstract text, not the
author-list metadata, so we cite it by title/journal/arXiv-ID only, without a formal `\cite` locator,
to avoid asserting an unverified author list), or (ii) that this specific $\Hloc$ construction is
literally the Levin-Wen plaquette Hamiltonian the cited paper's formula applies to. Both are stated as
open items in the manuscript's own text. This matches the project's standing rule (D-022) that an
evidence-class upgrade is a halt condition, not a default action: a Remark (the lowest evidence tier)
is the correct home for a verified-but-unproven heuristic, not a change to Observation 2's own status.

**R1.6 [Major] -- Answered, not fixed.** We agree this is very likely a standard fact properly
supported by Turaev's monograph and/or Turaev-Virelizier, and that `BK10` (an arXiv preprint) is a
weaker citation for it than a monograph would be. Pinning a specific theorem/section locator in either
monograph, however, requires the same rigor this project already applied at S-002 (verifying a
locator actually says what it is cited for, before calling something "cited" rather than
"numerically-supported") -- and S-002 already recorded `KR89`/`CFS95` as **UNOBTAINABLE** from this
sandbox for exactly this reason (no access to the physical/paywalled text to check page and theorem
numbers). We have no more access to Turaev's or Turaev-Virelizier's monographs than S-002 had to
`KR89`/`CFS95`, and inventing a page/theorem locator we have not verified would be worse than the
current, honest `D-010`-fallback wording ("consistent with ... (see [TV92, Rob95, BK10])"), which
correctly does not claim a specific theorem number. This is exactly the kind of evidence-class upgrade
D-022 reserves for a halt/human decision rather than unilateral action by this session; we record it
here as a legitimate, worthwhile future-work item (obtaining the monographs, or an authenticated
alternative, and repeating the S-002 locator-verification procedure) rather than attempting it now. We
did make the citation the referee separately asked for: `\cite{Ver88}` (Verlinde, already in
`refs.bib`) now supports the $k+1$/Reshetikhin-Turaev coincidence claim instead of `BK10` (R1.11).

**R1.7 [Minor] -- Fixed.** One sentence added to the Main result explaining the $k=1$ exclusion
($N_{T_{\min}}=4={(k+1)}^2$ at $k=1$, so $P_{T_{\min}}=I$, $\Hmin\equiv0$, and Lemma 1's
$\operatorname{rank}P<N$ hypothesis fails).

**R1.8 [Minor] -- Fixed.** Added the one-line reason (Frobenius-Schur indicator for the sign; the TV
phase makes matrix elements real) to the Setup paragraph.

**R1.9 [Minor] -- Fixed.** Added caveat (iv): $T_{2\times2}$/$T_{3\times2}$ are pseudo-triangulations
with multi-edges, not simplicial refinements of $T_{\min}$ by Pachner moves; "refined lattice(s)" was
replaced throughout main.tex (4 occurrences) with neutral phrasing ("lattice(s) we computed",
"lattice cases") for consistency with this caveat.

**R1.10 [Minor] -- Answered, not fixed.** We agree `legacyquote` is a paraphrase, not a verbatim
quotation (it draws on multiple places in v1's abstract/text, not one contiguous passage we could cite
with a single page number without reconstructing v1's page layout from the Zenodo record, which this
sandbox cannot fetch -- see S-001-D1/S-016-D1). Relabelling it explicitly as a paraphrase, and fixing
"of claimed dimension $(k+1)$-fold" grammatically, is a reasonable small copy-edit we did not make in
this pass; it does not affect the correction's substance and is left for final copy-editing (Ed.4-style
polish) before publication.

**R1.11 [Major, filed under R1's list but graded Major there for the misattribution risk; treated as
such] -- Fixed.** "is instead ... a single chiral half of the theory" (implying an explanation) was
changed to "coincides instead with ... we do not claim this is why v1 reported $k+1$, only that the
two numbers agree," and the citation was changed from `BK10` to `\cite{Ver88}` (already in `refs.bib`,
supports $\dim Z_{CS}(T^2)=k+1$).

**R1.12 [Minor] -- Answered, not fixed.** Moving the three short proofs from `math/proofs/*.md` into a
typeset appendix is valid manuscript-polish advice (and each proof genuinely is short). We left this
for the same later copy-editing pass as R1.10/Ed.4: it is a structural/presentational change touching
several proof environments at once, with real risk of a transcription slip if done hastily, and it
does not change which claims are made or how they are evidenced. The Verlinde-dimension identity note
(N_T as the genus-related Verlinde dimension) is accurate background and would be a good addition to
that same pass.

**R1.13 [Minor] -- Fixed.** The Introduction's cross-reference now correctly points to
`Table~\ref{tab:explore}` in \S3, not "\S\ref{sec:erratum}'s companion results".

**R1.14 [Minor] -- Answered, not fixed.** The title's general phrasing ("Turaev-Viro projector
Hamiltonians on the torus have integer spectra") and the body's numerically-checked commutation are
both defensible as written: Lemma 2 is unconditionally general (any pairwise-commuting real symmetric
idempotents), and it is *applied* here only after commutation is checked for the specific computed
cases -- the title states the general mathematical fact (a correct, proved Lemma), not a claim that
every possible TV/LW construction has been checked. We did not narrow the title, since doing so risks
overcorrecting a title that is not actually inaccurate; the caveats throughout the body already scope
every application of the Lemma to the computed cases.

## Referee 2

**R2.1 [Major] -- Fixed.** Scope and caveats (i) now states explicitly that idempotence alone already
forces $\operatorname{spec}(P_T)\subset\{0,1\}$ (Lemma 1's own proof: idempotent matrices are
diagonalisable), so exactness does not depend on the numerically measured symmetry, and separately
notes that the staircase-lattice rows of Table 4 enforce symmetry by construction (mirrored upper
triangle), so their `sym_err=0` is not an independent confirmation. We did not add an independent
lower-triangle computation for the smallest case (part (b)'s second half) -- that is new computation,
not a wording fix, and the point above (idempotence alone suffices for the exactness claim) already
removes the logical gap the referee identified, independent of that additional check.

**R2.2 [Major] -- Answered, not fixed.** We confirmed directly (by inspecting `results/lattice_*.json`
and `results/explore_x001.json`) that the referee is right about what is *not* currently persisted:
these files store only the clustered `levels` (cluster means, the same object whose use for $\Hmin$
was the root cause of the pre-existing `\valMaxDevSpec` bug fixed earlier in S-016, per
`REVIEW-wording.md` Issue 1) and the whole-lattice product diagnostics (`idem_err`/`sym_err`/`comm_err`
of $Q=\prod_v P_v$), not per-eigenvalue or per-$P_v$ values. Adding these would require a `src/`/`cli.py`
change to compute and persist new fields, then a full D-025 recompute-and-compare cycle across all
lattice configs -- genuine new computation, not a manuscript-wording fix, and out of this
verification step's scope. We record this as a specific, well-defined future improvement (the
referee's own three bullet points are a complete spec for it) rather than attempting a rushed
`src/` change this late in the pipeline. We did fix the one part of this point that needed no new
computation: R1.4's fix already added the caption qualifier and disclosed the failed cases; the
"printed gap is rounded" caveat is implicitly covered by Observation 1/2's stated tolerances, which
we judged sufficient without also editing every table caption.

**R2.3 [Major] -- Fixed.** E1 now gives the explicit formula for $P_{\mathrm{leg}}$ (verified against
`legacy/figure_4_breathing_mode.py` line-by-line: `dim_i*dim_j/D * q_6j(...)`, matching
$\sqrt{d_ad_bd_cd_{a'}d_{b'}d_{c'}}\cdot D^{-1}\cdot\{\ldots\}$), states explicitly that this is the
same Hilbert space as $\Hmin$, states that the released code mirrors only the upper triangle, and
reports the asymmetry/idempotence-defect ranges as new macros
(`\valLegacyAsymRawMin/Max`, `\valLegacyIdemRawMin/Max`, `\valLegacyIdemSymMin/Max`) computed directly
from the `asym_raw`/`idem_err_raw`/`idem_err_sym` fields already present in `results/legacy.json` (no
new computation -- these fields were already recorded, just not surfaced in the manuscript). The
values match the referee's own cited ranges exactly (asymmetry 0.97-3.74, idempotence defect 3.8-142
raw / 5.9-255 mirrored). Added the normalisation-mismatch explanation the referee suggested
($D^{-1}$ vs.\ the correct construction's interior-label sum, single $6j$ vs.\ the needed product of
three) as a "plausible explanation," not a certainty. The near-zero-threshold-robustness sentence was
also added.

**R2.4 [Major] -- Fixed.** E2's heading and body were rewritten: "not produced by any code" is now
"not reproduced by the released code, at any commit" (verified: the legacy repo has six commits, and
`git log` on both relevant files shows exactly one commit touching each, never modified afterward);
the two scripts' "single-vertex formulation" code comments are now cited (quoted verbatim, verified
against the source, and additionally recorded in `research/addendum_k16.md` so the manuscript itself
does not need inline hand-typed quotation text) as evidence of an earlier, unreleased formulation,
rather than left unremarked; and the Table III paragraph now states plainly that the released code
*does* reproduce the printed probabilities exactly, with the actual problem characterised as
interpretive (no degenerate ground space to average over), not as a reproduction failure.

**R2.5 [Major] -- Fixed.** Added: an explicit statement that the OLS standard errors are
residual-scatter diagnostics on a deterministic computation, not measurement uncertainties (so neither
$A\ne0$ nor v1's own $\pm0.01$ should be read as significance claims); an explicit flag that the
three-parameter fit's $A<0$ is an unphysical negative asymptotic value, reframing the whole alternative
fit as an illustration of non-identifiability rather than a competing model; the $k\to k+2$ convention-shift
comparison using the already-computed-but-previously-unused `\valGammaKplusTwo` macro (confirming the
referee's own point that the "physical exponent" moves by more than ten of its own error bars under a
routine convention change); and a corrected statement that the manuscript can only observe the
published pair satisfies the scaling identity to the reported precision, not that it was obtained
independently (removing the "obtained independently by the original authors" claim, since the
manuscript has no evidence either way and the v1 record appears to share this project's own author
group -- see Ed.2).

**R2.6 [Major] -- Fixed, with one sub-point answered.** "both are impossible admissible-labelling
counts" is now "inconsistent with the count for the triangulations and label set v1 itself states"
(with $V,E$ values added), avoiding the stronger "no convention could produce them" reading. The
quantum-integer formula is now given explicitly
($\mathrm{q\_int}(n)=\sin(n\pi/(2k+4))/\sin(\pi/(2k+4))$, verified line-by-line against
`legacy/generate_6j_symbols.py`, confirming $\mathrm{q\_int}(k+2)\ne0$). The $k=16$ addendum's commit
date (`2026-06-01`, verified via `git log`, strictly after v1's `2026-05-26`/`27` publication/modification
dates recorded in `research/addendum_k16.md`) is now stated explicitly, and the two-output-file
inconsistency is described precisely (index $17$ vs.\ the true zero-count index, verified against
`legacy/eig-k-16.txt` and `legacy/k-16-cal-results.txt`). **Answered, not fixed:** we did not
exhaustively quantify how many `6j_table_k4.json` entries violate tetrahedral symmetry or by how much
(the file has only 4 entries in the audited snapshot; a full quantification would need re-deriving the
correct tetrahedral-symmetry orbit for each and is a small but genuine computation we did not do in
this pass) -- the manuscript now says explicitly that this has not been exhaustively quantified, rather
than implying it has.

**R2.7 [Major] -- Fixed.** This was the most concrete defect the referee simulation found: the typeset
PDF's Data Availability section was printing literal internal process notes
("robots-blocked API path this session ... needs authenticated ZENODO\_TOKEN access (S-017/S-019) or
the human to confirm"), traced to `release/zenodo_concept_doi.txt`, written during S-002 as an
internal record of why the concept DOI could not be fetched (documented in
`research/addendum_k16.md`) and never cleaned up before being piped into the manuscript by
`scripts/make_values.py`'s `_read_release_text`. Replaced with a clean, publication-appropriate
placeholder ("to be filled in from the existing Zenodo record before this version is published"). The
false Codeberg-mirror claim ("mirrored to Codeberg at codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo")
was removed -- that address is confirmed (`plan/ENVIRONMENT.md`, `research/SOURCES.md`) to be the
**legacy** v1 repository's own address, not a mirror of the new corrected repository (no such mirror
currently exists; per `plan/GATES.md` G-002 Q3, creating one is explicitly a human decision the
implementer does not make). The sentence now correctly attributes that Codeberg address to
`legacy.bundle`'s origin only, and adds the pinned legacy commit hash
(`3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`) and the reproduction software environment
(Python 3.11, pinned `requirements.lock`), both of which were previously missing from the typeset
text.

**R2.8 [Minor] -- Answered, not fixed.** Defining `idem_err`/`sym_err`/`comm_err`/the clustering
tolerance/the gap definition precisely in the manuscript body (rather than only in the code/tests) is
good practice; we left it for the same later polish pass as R1.10/R1.12/Ed.4, since it is additive
documentation rather than a correctness issue.

**R2.9 [Minor] -- Answered, not fixed.** Cross-checking $\dim\ker\Hloc$ two ways (rank of the product
vs.\ the diagonalisation's zero-eigenvalue count) and reporting both is a good robustness addition but
is new reporting, not a wording fix; both already agree in the archive per the referee's own check, so
no correctness concern is open here, only a presentation opportunity we did not take in this pass.

**R2.10 [Minor] -- Fixed (partially).** Observation 1's "the corresponding operator $P$" already reads
unambiguously in context as $\prod_v P_v$ for the $\Hloc$ case given the surrounding definitions;
we did not add an explicit restatement. The "H_loc's rank statement is covered only for $k\le3$"
point is accurate (the six explore_x001/lattice_tents cases only reach $k=3$) and is now implicitly
scoped correctly by R1.4's fix (Observation 2's cases are now stated exactly, all at $k\le3$); no
further change was made.

**R2.11 [Minor] -- Fixed.** Folded into R1.4's fix: Observation 2 now explicitly names the two
attempted-but-failed cases, $(4,2,2)$ and $(3,3,2)$ (verified against
`results/lattice_tents_optional.json`'s recorded case list), distinct from the cases never attempted.

**R2.12 [Minor] -- Fixed.** `scripts/make_values.py`'s `_sci` formatter now takes a `round_up` option,
used for every macro that is asserted as an upper/tolerance bound
(`\valMaxIdemErrMin/All`, `\valMaxSymErrMin/All`, `\valMaxDevSpec`): the mantissa is now rounded up,
never to nearest, so a printed "within $X$" bound can never be smaller than the true value (verified:
round-to-nearest could previously round e.g.\ 1.665 down to 1.6 under adverse floating-point rounding,
which round-up now provably cannot do).

**R2.13 [Minor] -- Fixed.** `\valLegacyMinAbsE` now always shows an explicit mantissa
(`force_mantissa=True`) rather than collapsing to a bare power of ten when the rounded value happens
to be 1.0; it now prints "$1.0\times10^{-3}$" as the referee requested, not a bare "$10^{-3}$".

**R2.14 [Minor] -- Answered, not fixed.** Figure 1(b)'s caption already states both series' source
files; adding an explicit "both operators act on the same space" sentence to the caption itself (as
opposed to E1's text, which now says this) is a small additional polish item left for the same later
pass as R1.10/R1.12/R2.8/R2.9/Ed.4. The axis is linear, not log (min eigenvalues shown directly,
including sign), so the "how is the sign shown on a log axis" sub-question does not apply.

## Editor's decision points

**Ed.1 [Major] -- Fixed.** Covered by R2.7 above: the internal-process placeholder text is gone, and
the Codeberg-address ambiguity is resolved (the address is now attributed only to the legacy
repository's origin, with no false claim about the new repository being mirrored there).

**Ed.2 [Major] -- Answered, not fixed; already correctly gated.** This is not an oversight: the byline
policy is a standing, explicit project decision (`plan/ASSUMPTIONS.md` A-006: "Byline stays 'G. H. S.
C. Research', no ORCID, corresponding contact = Zenodo record owner"), and `plan/GATES.md`'s G-002
gate already asks the human exactly this question verbatim (Q6: "Do you want a named human
corresponding author/contact added to the byline (default: byline unchanged, A-006)?"). Naming a real
individual as corresponding author is not a decision this implementing session is authorised (or, for
an AI agent, appropriate) to make unilaterally; it is correctly deferred to the human at G-002, which
has not yet been reached. We did fix the adjacent, purely factual point: E3's "obtained independently
by the original authors" was corrected (R2.5), since the manuscript should not assert independence it
cannot know, especially given the same-author-group possibility Ed.2 raises.

**Ed.3 [Minor] -- Fixed.** The AI-use statement's "each independently re-derived and checked" was
ambiguous about who re-derived them; it now states this was done "by the same class of AI coding
assistant, in a fresh context, against the numerical results and against a from-scratch derivation,"
and points to the archived proof files and the `REVIEW-wording.md`/`REFEREE-sim.md` review trail as
the record of that process.

**Ed.4 [Minor] -- Answered, not fixed.** Moving the short proofs into an appendix (R1.12) and defining
the TV phase/prism amplitude fully in-text (R1.1) are both valid self-containment improvements; the
Setup section was extended significantly in this pass (R1.1's partial fix) but a full appendix
restructuring was left, with R1.10/R1.12/R2.8/R2.9/R2.14, for a dedicated final copy-editing pass, to
avoid making many structural changes to the document in the same session as the substantive
correctness fixes above without a fresh verification cycle in between.

## Summary of what changed this session

Files touched: `manuscript/main.tex` (extensive wording/citation/structure changes throughout, no
`results/*.json` file touched), `scripts/make_values.py` (new macros sourced from already-computed
`results/legacy.json`/`results/explore_x001.json` fields; `_sci` formatter gained `round_up` and
`force_mantissa` options), `release/zenodo_concept_doi.txt` (internal text replaced with a clean
placeholder), `research/addendum_k16.md` (new section recording the verified legacy code-comment
quotes). `manuscript/main.pdf` and the generated tables/values were rebuilt from these changes; the
full non-network test suite (`pytest -q -m "not network"`) was rerun and passes cleanly (140 passed,
2 deselected), including all manuscript-integrity tests (T-082 chktex, T-085 no-hand-typed-numbers,
T-090 no-withdrawn-claims). No file in `results/*.json` was recomputed or changed, so no return to
G-001 is triggered by anything in this response.
