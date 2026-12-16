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
| CK-17 | Zenodo metadata: title, creators, description, version "v2", license, related identifiers (isNewVersionOf 10.5281/zenodo.20395773; isSupplementedBy GitHub release) | ZEN-V, ZEN-API | manual, G-002 |
| CK-18 | arXiv endorsement available for gr-qc (if arXiv route chosen) | ARX-END | manual, G-002 |
| CK-19 | AI-use statement also present in the Zenodo description and the GitHub release notes (not only in the PDF/README) | A-007, R-025 | manual, G-002 (bundle shows both texts) |
