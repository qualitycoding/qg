# Venue checklist (Zenodo technical note; arXiv gr-qc compatible)

Automated items are checked by T-086 (and T-080..T-090); manual items are checked at gate G-002.

| ID | Requirement | Source | Check |
|---|---|---|---|
| CK-01 | Abstract ≤ 1920 characters (arXiv limit) | arXiv submission form | T-086 |
| CK-02 | "Data availability" (or "Code and data availability") unnumbered section | reproducibility (A-012) | T-086 |
| CK-03 | "Use of AI tools" section describing AI assistance; no AI author | ARX-AI (C-020), A-007 | T-086 + G-002 |
| CK-04 | "Competing interests" section | good practice | T-086 |
| CK-05 | Cites the corrected record 10.5281/zenodo.20395773 | A-002 | T-086 |
| CK-06 | Explicit withdrawal of the v1 headline claim | A-001 | T-086 |
| CK-07 | A section titled "Erratum…" or "Correction…" | A-001 | T-086 |
| CK-08 | Byline "G. H. S. C. Research" | A-006 | T-086 |
| CK-09 | Text licence CC-BY-4.0 stated | A-012 | T-086 |
| CK-10 | Code licence MIT stated | A-012 | T-086 |
| CK-11 | Legacy repository URL identified | A-018 | T-086 |
| CK-12 | Statement that no novelty is claimed | NOVELTY.md, D-001 | T-086 |
| CK-13 | PDF metadata Author = byline (hyperref `pdfauthor`) | A-006 | T-086 |
| CK-14 | ≤ 20 pages including references | A-005 | T-086 |
| CK-15 | PDF built by pdflatex from sources; fonts embedded | arXiv | T-080, T-071 (figures) |
| CK-16 | All DOIs resolve | citation accuracy | T-083 (network) |
| CK-17 | Zenodo metadata: title, creators, description, version "v2", license, related identifiers (isNewVersionOf 10.5281/zenodo.20395773; references 10.5281/zenodo.20524252; isSupplementedBy the repository only after G-002 Q7=public) | ZEN-V, ZEN-API, D-115 | T-151, G-002 |
| CK-18 | arXiv endorsement available for gr-qc (if arXiv route chosen) | ARX-END | manual, G-002 |
| CK-19 | AI-use statement also present in the Zenodo description (not only in the PDF/README; no GitHub release is made) | A-007, R-025 | manual, G-002 (bundle shows both texts) |

## Additions, run v1tn-20261108T210247Z (amendment D-109; checked by T-140..T-152, T-160..T-163)

| ID | Requirement | Source | Check |
|---|---|---|---|
| CK-20 | Title states what is shown for both records; no "have integer spectra" | referee P1, A-104 | T-140 |
| CK-21 | Both corrected records cited by DOI in the abstract | A-101, A-108 | T-140 |
| CK-22 | Erratum paragraphs E5 (operator), E6 (note's numbers and statistics), E7 (further v1 gaps) present with labels | GAP_REGISTER §A–B | T-141 |
| CK-23 | Every new number comes from a generated macro (list in D-121) | Rule 9, T-085 | T-142 |
| CK-24 | Supplemental Material section with matrix-element formulas and proofs of Prop. 1, Lemmas 1–2, M-011/M-012/M-017 statements (as their evidence class allows) | referee P3, P6 | T-143 |
| CK-25 | Withdrawn technical-note phrases appear only inside `legacyquote` | Rule 9 | T-144 |
| CK-26 | M-004 wording matches its evidence class (cited theorem with locator, or "consistent with" fallback) | referee P2, D-105 | T-145 |
| CK-27 | No "Vidal et al."; any Vidal citation is a verified `refs.bib` entry | referee P5, D-113 | T-146 |
| CK-28 | Checksums of both input PDFs quoted | referee P7, C-104 | T-147 |
| CK-29 | AI-use statement covers both runs and the AI-generated referee simulation and review | A-111 | T-148 |
| CK-30 | Data availability names `results/edgeflip_k1_20.json`, `results/legacy_edgeflip.json` and the technical note's record | A-132 | T-149 |
| CK-31 | Zenodo metadata for the new version adds a related identifier to 10.5281/zenodo.20524252 (relation `isSupplementTo`/`references`, chosen at G-002); optional note version prepared | A-108, A-109 | T-151 (release), manual G-002 |
| CK-32 | DOI macros are DOIs (regex) and no placeholder text remains in the PDF | referee P11, lesson L-20261009T193607Z | T-152 (release, after G-002) |
