# Sources (with verification notes)

"Opened" = full text or official page actually read during planning. Locators marked PENDING are pinned by plan step S-002.

## Tier 1 — literature
| Key | Reference | DOI / URL | Opened | Locator status |
|---|---|---|---|---|
| TV92 | V. G. Turaev, O. Y. Viro, *State sum invariants of 3-manifolds and quantum 6j-symbols*, Topology 31 (1992) 865–902 | 10.1016/0040-9383(92)90015-A | **yes**, author page: https://www.math.stonybrook.edu/~oleg/math/papers/1992-TuraViro.pdf (S-002) | **PINNED**: Theorem 1.3.A (p.869), triangulation-independence of the state sum for closed 3-manifolds under conditions (∗),(∗∗),(∗∗∗); §2.3 (p.871): the surface state space Q(F) = Coim(Θ_id_F) "is defined in terms of a triangulation of F [but] does not depend on the triangulation" — the Tier-1 basis for using a one-vertex triangulation (C-011) and for cross-checking T_min against refined lattices (T-030 vs T-033). No explicit dim Q(torus) = (k+1)² formula found in the fetched sections (§9.5 gives dim = 2^{b_1(F)} only for the r=3 special case); the (k+1)² count itself remains sourced to M-003's Verlinde-formula proof + the numerical cross-checks (T-020..T-024), not to a TV92 locator. |
| Rob95 | J. Roberts, *Skein theory and Turaev–Viro invariants*, Topology 34 (1995) 771–787 | 10.1016/0040-9383(94)00053-0 | no | UNOBTAINABLE (S-002): paywalled (ScienceDirect); no arXiv preprint or author-page copy found in this session. D-010 fallback applies. |
| BK10 | B. Balsam, A. Kirillov Jr., *Turaev–Viro invariants as an extended TQFT* | arXiv:1004.1533 | full text (arXiv) (S-002) | **PINNED (Tier 2, preprint only — no published-journal version found)**: Introduction states the general conjecture "Z_TV,C(M) = Z_RT,Z(C)(M)" for C spherical is (at time of writing) UNPROVEN in general; Theorem 7.3 proves the gluing axiom for extended surfaces (boundary circles coloured by Irr(Z(C))), partial evidence for the conjecture. For C **modular** (our case: SU(2)_k fusion category is modular) the paper states the *known* relation Z_TV,C(M) = Z_RT,C(M)·Z_RT,C(M̄) — this is the actual Tier-1(-preprint) support for C-001, not the general conjecture. Since this is a preprint (Tier 2) and doesn't itself give the (k+1)² count, M-004 stays `numerically-supported` per D-010's fallback wording ("consistent with the Turaev–Viro state-space dimension (k+1)² (see [TV92, Rob95, BK10])" as an Observation, never a cited Theorem). |
| TV10 | V. Turaev, A. Virelizier, *On two approaches to 3-dimensional TQFTs* | arXiv:1006.3501 | abstract (arXiv abstract page), 2026-12-18 | Abstract states that for a spherical fusion category C the Turaev–Viro–Barrett–Westbury state-sum invariant equals the Reshetikhin–Turaev surgery invariant of the Drinfeld centre Z(C). This supersedes BK10's "unproven in general" remark (BK10 predates it by weeks). Theorem number, hypotheses and any journal version NOT yet pinned; not used to change any evidence class. |
| LW05 | M. Levin, X.-G. Wen, *String-net condensation*, PRB 71, 045110 (2005) | 10.1103/PhysRevB.71.045110; arXiv:cond-mat/0404617 | abstract (arXiv abstract page) (S-002) | Abstract confirmed (exactly-solvable commuting-projector Hamiltonians for string-net condensates; honeycomb realization). Exact GSD-vs-genus theorem/equation number UNOBTAINABLE this session (full-text extraction via the available fetch tool truncates a paper this long before reaching the relevant section) — D-010 fallback: cite the paper generically (title/DOI, arXiv id) without a pinned equation number. |
| LLB21 | C.-H. Lin, M. Levin, F. J. Burnell, *Generalized string-net models: A thorough exposition*, PRB 103, 195155 (2021) | 10.1103/PhysRevB.103.195155; arXiv:2012.14424 | not attempted this session | UNOBTAINABLE (S-002, time-boxed): not fetched this session; arXiv id already on file for a future attempt. D-010 fallback applies; not load-bearing beyond C-002, which already has a partial LW05/KKR10 locator. |
| KKR10 | R. Koenig, G. Kuperberg, B. W. Reichardt, *Quantum computation with Turaev–Viro codes*, Ann. Phys. 325 (2010) 2707 | 10.1016/j.aop.2010.07.002; arXiv:1002.2816 | full text attempted (arXiv PDF) (S-002) | Abstract confirmed; the paper's own §7 ("The Turaev-Viro invariant and the Turaev-Viro code") and Appendix C ("alternative expressions for the Turaev-Viro invariant") are exactly on-topic for the ground-space dimension formula, but the available fetch tool truncated the PDF before those sections — exact theorem/equation number UNOBTAINABLE this session. D-010 fallback: cited generically, no pinned equation number. |
| KR89 | A. N. Kirillov, N. Yu. Reshetikhin, *Representations of U_q(sl(2)), q-orthogonal polynomials and invariants of links* (1989) | 10.1142/9789812798329_0012 | no | UNOBTAINABLE (S-002): conference-proceedings chapter, paywalled, no free copy found. D-010 fallback applies (M-008 stays numerically-supported; C-004 is independently verified numerically to 3e-15 by spike_counting_and_6j_identities.out). |
| CFS95 | J. S. Carter, D. E. Flath, M. Saito, *The Classical and Quantum 6j-Symbols*, Princeton Math. Notes 43 (1995) | ISBN 9780691027302 | no | UNOBTAINABLE (S-002): book, no free legal copy found. D-010 fallback applies. |
| Ver88 | E. Verlinde, *Fusion rules and modular transformations in 2D CFT*, NPB 300 (1988) 360–376 | 10.1016/0550-3213(88)90603-7 | no confirmed-legitimate free copy | UNOBTAINABLE via a source this session can confirm as authorized (S-002): NPB is paywalled and pre-dates arXiv (1988); a PDF was found on a third-party university mirror (tianyuan.scu.edu.cn) but its provenance could not be confirmed as an author page or authorized reproduction, so per D-010 ("never use sites that host pirated copies") it is not used as the locator source. M-003's proof (math/proofs/M-003.md, already `proved`) is unaffected — it does not depend on S-002 pinning this locator. |
| MT92 | S. Mizoguchi, T. Tada, *Three-dimensional gravity from the Turaev–Viro invariant*, PRL 68 (1992) 1795 | 10.1103/PhysRevLett.68.1795 | not attempted this session | UNOBTAINABLE (S-002, time-boxed): non-load-bearing (C-016), heuristic use only; not attempted. D-010 fallback applies. |
| BDG14 | V. Bonzom, M. Dupuis, F. Girelli, *Towards the Turaev–Viro amplitudes from a Hamiltonian constraint*, PRD 90 (2014) 104038 | 10.1103/PhysRevD.90.104038; arXiv:1403.7121 | abstract | abstract suffices (prior-art citation) |
| DG17 | B. Dittrich, M. Geiller, *Quantum gravity kinematics from extended TQFTs*, NJP 19 (2017) 013003 | 10.1088/1367-2630/aa54e2; arXiv:1604.05195 | abstract | abstract suffices |
| NP05 | K. Noui, A. Perez, *Three-dimensional loop quantum gravity: physical scalar product and spin-foam models*, CQG 22 (2005) 1739 | arXiv:gr-qc/0402110 | abstract | abstract suffices |

## Tier 1 — locators verified under issue #40 (2026-12-19)
Status words: READ (text seen; arXiv via `pdftotext`, other hosts via WebFetch, a model-mediated extract), SECOND-HAND (quoted by a source read), UNOBTAINABLE. Details in the cited notes in `Math/Proofs/`.
| Key | Reference | DOI / URL | Opened | Locator status |
|---|---|---|---|---|
| Mü2 | M. Müger, *From subfactors to categories and topology II*, J. Pure Appl. Algebra 180 (2003) 159–219 | arXiv:math/0111205; author copy https://www.math.ru.nl/~mueger/PDF/10.pdf | yes (arXiv v1 text; published version by WebFetch) | READ: Thm 1.2 (p. 160), Thm 7.10 (p. 206), Cor 7.11 (p. 207), Prop 5.18; numbering identical in arXiv v1 and the published version (M-004-sources.md). |
| Row05 | E. C. Rowell, *From quantum groups to unitary modular tensor categories*, Contemp. Math. | arXiv:math/0503226v3 | yes (text) | READ: §3.1, Thm 4.1, §4.1, §4.2, Thm 4.2 (SU(2)_k ribbon, modular, unitary; cites primary proofs, SECOND-HAND for them). |
| Beau94 | A. Beauville, *Conformal blocks, fusion rules and the Verlinde formula* | arXiv:alg-geom/9405001 | yes (text) | READ: Lemma 4.2 (sl_2 truncated Clebsch–Gordan), Prop 7.2 (fusion ring product). Lie-algebraic fusion ring, not the tensor category. |
| BK01 | B. Bakalov, A. Kirillov Jr., *Lectures on tensor categories and modular functors*, AMS 2001 | https://www.math.stonybrook.edu/~kirillov/tensor/tensor.html | chapters 3 and 7 of the preliminary version (May 2000), supplied by the author, not in the repository; pp. 67-69 rendered, rest searched | READ (preliminary version): Theorem 3.3.20, p. 67 (C^int(g, kappa) is a modular tensor category); Example 3.3.22, p. 68 (s for sl_2); Proposition 3.3.23, p. 69 (Verlinde algebra as a quotient); Exercise 3.3.24(iii), p. 69 (SU(2)_k fusion rules; an exercise, not a proved statement); Theorem 7.0.2 (stated, not proved there). Numbering of the published book not compared. |
| Tu94 | V. Turaev, *Quantum invariants of knots and 3-manifolds*, de Gruyter 1994 | — | no | UNOBTAINABLE first-hand (slides of the same title by C. Maria, June 2015, are a different work and give no locator). SECOND-HAND via Turaev–Virelizier arXiv:1006.3501: Ch. IV, Ch. III §3, §VII.3, Ch. II (3.8.d); the torus dimension is cited without a locator (M-004-sources.md). |
| Put | A. Putman, *The classification of surfaces* (lecture notes) | https://academicweb.nd.edu/~andyp/notes/ClassificationSurfacesLong.pdf | yes (WebFetch) | READ: Thm 4.12, Lemma 4.10 (torus-model.md). |
| GX | J. Gallier, D. Xu, *A Guide to the Classification Theorem for Compact Surfaces* | https://www.cis.upenn.edu/~jean/surfclass-n.pdf | yes (WebFetch) | READ: Thm 1.2, Thm 5.8, Thm 6.4 (torus-model.md). |
| Bou11 | J. Bouttier, *Enumeration of maps*, Ch. 26 of the Oxford Handbook of Random Matrix Theory | arXiv:1104.3003 | yes (text) | READ: §26.2.3, Thm 1 = eq. (26.2.1), eq. (26.2.2). |
| LZ04 | S. Lando, A. Zvonkin, *Graphs on Surfaces and Their Applications*, Springer 2004 | https://www-users.cse.umn.edu/~reiner/Classes/Math8680Fall2014Papers/LandoZvonkin.pdf | yes (partial, WebFetch) | READ (partial): §1.3.3, Thm 1.3.10. Face-permutation statement not confirmed. |
| Hat02 | A. Hatcher, *Algebraic Topology*, CUP 2002 | https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf | yes (WebFetch) | READ: §2.1 "Δ-Complexes", pp. 102–103. |
| Vid21 | J. Vidal, *Partition function of the Levin-Wen model*, PRB 105, L041110 | arXiv:2108.13425 | arXiv v2 (text) | READ arXiv v2 (reference list [30]–[46] recorded in X-001.md §10); published PRB version not read (the copy supplied on 2026-12-26 is again arXiv v2). |
| BS10 | F. J. Burnell, S. H. Simon, arXiv:1004.5586 (Ann. Phys. 325, 2550) and arXiv:1004.5147 (NJP 13, 065001) | arXiv | yes (text) | READ (X-001.md §10), physics-level. |
| HSW11 | Y. Hu, S. D. Stirling, Y.-S. Wu, *Ground state degeneracy in the Levin-Wen model for topological phases* | arXiv:1105.5771 | yes (text) | READ: Eq. (10); GSD = (k+1)^2 for SU_k(2) on the torus (X-001.md §10). |
| Rob95, KR89, CFS95 | see Tier 1 table above | — | — | UNOBTAINABLE, re-searched 2026-12-19; only catalogue pages. |
| TV92 | see Tier 1 table above | author page | yes (WebFetch) | Re-fetched 2026-12-19: equations still garbled; structural locators only (M-008-sources-and-exact-check.md). |

## Read from the PDFs on 2026-12-26 (supersedes the locator status of TV92 above and adds Masbaum-Vogel; no evidence class changed)
Only the pages listed were read for these entries; other notes record other pages read by their authors.
| Key | Reference | Source read | Pages read | What is there |
|---|---|---|---|---|
| TV92 | Turaev-Viro, Topology 31 (1992) 865-902 | copy supplied by the author, not in the repository; rendered pages | journal pp. 869-872, 888-889 | (3)-(4) and Theorem 1.3.A (stated on p. 870, not p. 869 as in the table above); (5) and Theorem 1.4.A, p. 870; Phi_W, C(F), p. 870; 2.1.A, 2.2.A, Q(F) = Coim(Phi_id), p. 871; independence of the triangulation and 2.4, p. 872; Section 7.1 data, (15), w_i, w, p. 888; Theorem 7.2 and (19), p. 889. Proofs in Section 5 not read. |
| MV94 | G. Masbaum, P. Vogel, *3-valent graphs and the Kauffman bracket*, Pacific J. Math. 164 (1994) 361-381 | publisher's PDF (msp.org); rendered pages | journal pp. 361-364 | Kauffman relations, p. 361; Wenzl recursion and vertex, p. 362; networks, p. 363; Theorems 1 and 2, p. 364. Proofs not read for this entry. |
| Mü2 | (Müger, table above) | arXiv:math/0111205v1; PDF text | arXiv pp. 2, 48-49 | Theorem 1.2, p. 2; Theorem 7.10, p. 48; Corollary 7.11, p. 49. Published version not re-read. |

## Published sources for the skein inputs, 2026-12-26 (no evidence class changed)
READ = the listed part was read; EXTRACT = only a model-mediated or bibliographic extract; NOT READ.
| Key | Reference | DOI / URL | Status | What is there / D-010 |
|---|---|---|---|---|
| DLMF | NIST Digital Library of Mathematical Functions, 17.9.14 (Sears) | https://dlmf.nist.gov/17.9.E14 | READ: DLMF version 1.2.9 (2026-12-15), page saved by the author on 2026-12-26 | Tier 1 (D-029). First equality used in `BE-specialisation.md` section 4. |
| Li91 | W. B. R. Lickorish, Pacific J. Math. 149 (1991) 337-347 | https://msp.org/pjm/1991/149-2/pjm-v149-n2-p08-p.pdf | READ pp. 337-339 (rendered) | Kauffman bracket relations; invariance under Reidemeister II, III (p. 338). |
| Li93 | W. B. R. Lickorish, *Skeins and handlebodies*, Pacific J. Math. 159 (1993) 337-349 | https://msp.org/pjm/1993/159-2/pjm-v159-n2-p06-p.pdf | READ pp. 338, 339, 346 (rendered) | Jones-Wenzl recursion; existence of f_n at a primitive 4r-th root of unity (p. 339). |
| MV94 | (table above) | msp.org | READ pp. 361-367 (rendered); pp. 379-380 (PDF text) | In addition: Theorem 3 (half-twist), pp. 364-365; fusion identity p. 367. No Hopf link value is stated there. |
| BW99 | J. Barrett, B. Westbury, *Spherical categories*, Adv. Math. 143 (1999) 357-375 | 10.1006/aima.1998.1800; arXiv:hep-th/9310164v2 | published text READ (copy supplied by the author, not in the repository): title page, Definitions 2.4, 2.5, Theorem 2.9 with proof; arXiv v2 READ, section 2 | Theorem 2.9: quotient by negligible morphisms; same number in both. Its footnote 1 says that the argument for the tensor product was given incorrectly in BW96. |
| FNWW | Freedman, Nayak, Walker, Wang, in *Topology and Physics*, Nankai Tracts in Math. 12, World Scientific 2008, pp. 19-106 | arXiv:0806.1926; https://celebratio.org/Freedman_MH/bibf/72/88/68 | arXiv READ (parts, PDF text); publication data EXTRACT; published chapter NOT READ | D-010 not met: the arXiv page shows no journal reference or DOI, so a match cannot be shown. Secondary only. |
| Chen | J. Chen, thesis | arXiv:1502.06845 | arXiv READ (Lemma 5.2.2) | No published version found; D-010 not met. Secondary only. |
| Li99 | W. B. R. Lickorish, *Simplicial moves on complexes and manifolds*, Geom. Topol. Monogr. 2 (1999) 299-320 | 10.2140/gtm.1999.2.299; https://msp.org/gtm/1999/02/gtm-1999-02-016p.pdf | READ publisher PDF text: title page, statement of Theorem 5.9 | Published form of arXiv:math/9911256. |
| BW96 | J. Barrett, B. Westbury, *Invariants of piecewise-linear 3-manifolds*, Trans. Amer. Math. Soc. 348 (1996), no. 10, 3997-4022 | 10.1090/S0002-9947-96-01660-1; arXiv:hep-th/9311155v3 | published text READ (copy supplied by the author, not in the repository): title page, Theorem 2.9 (p. 4003), Section 4 (pp. 4012-4014); arXiv text READ (Lemmas 4.8, 4.9, p. 18) | The numbering differs: the published text has no Lemmas 4.8, 4.9; the moves are in the proof of Theorem 4.6, pp. 4013-4014. Theorem 2.9 (quotient by negligible morphisms) has the statement of BW99 Theorem 2.9, but BW99 (footnote 1) corrects its proof: cite BW99. The two moves are written out in `singular-complexes.md`, so this is an attribution, not an input. |
| Al30 | J. W. Alexander, *The combinatorial theory of complexes*, Ann. of Math. (2) 31 (1930) 292-320 | https://www.jstor.org/stable/1968099; copy supplied by the author, not in the repository | READ (PDF text; pp. 293-294 rendered) | p. 294 (PL equivalence; dimension <= 2, stated only); pp. 300, 311 (internal transformations, starring); Theorem [13:2], p. 313; Theorem [15:1], pp. 319-320 (proof in outline, after Newman). |
| Rad25 | T. Rado, *Über den Begriff der Riemannschen Fläche* (Szeged, dated 10 January 1925), pp. 101-121 | copy supplied by the author, not in the repository; journal title and volume not shown on the copy | READ (rendered) | Hilfssatz 2, p. 111: a 2-manifold with a countable cover can be triangulated. Existence, not uniqueness. Not used. |
| RS82 | C. P. Rourke, B. J. Sanderson, *Introduction to Piecewise-Linear Topology*, Springer 1982 | 10.1007/978-3-642-81735-9 | front matter and contents only; chapters NOT READ | No longer needed: `singular-complexes.md` 3.1, 3.3. |
| Kau87 | L. H. Kauffman, Topology 26 (1987) (pages 395-401 as listed by MV) | — | NOT READ | Cited through Li91 and MV94. |

## Tier 1 — policies
| Key | Source | Opened |
|---|---|---|
| ZEN-V | https://support.zenodo.org/help/en-gb/1-upload-deposit/97-what-is-doi-versioning | yes |
| ZEN-API | https://developers.zenodo.org/ (Deposition actions: New version, Publish; Sandbox) | yes |
| ARX-AI | https://info.arxiv.org/help/moderation/index.html | yes |
| ARX-END | https://info.arxiv.org/help/endorsement.html | yes (general page) |

## Legacy inputs (read-only, pinned)
Repository https://codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo at commit `3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`.

| File | SHA-256 |
|---|---|
| paper.pdf (identical size to Zenodo v1 paper.pdf, 3,424,777 bytes) | d14e3e687fb0adc77c990f27e4847bd4c1dfa07a174cdbf5e78ecded35a5e743 |
| spectra_data.csv | 77fa22908cebc605685735a0133cc80f78f93f5065579fac38ed446c83c7309a |
| figure_4_breathing_mode.py | 8b1291cc651730b575ddb75b820f86a5200109be2c40a96ed928fb1f5924d19b |
| figure_5_final_scaling.py | dceb6936391f27194299119497f8b6701701c478dfe3ab125ba534f8b198e93a |
| generate_6j_symbols.py | fdc35ace3d8d3acfe68a6c3040a4cf4b841b6e117c33950763bf583550fc3fdb |
| 6j_table_k4.json | a7e12e3c45893e7065c211404f230f6a332769966fa6f1e02da880cc41a85a45 |

Note: the Zenodo `accompanying_files.tar.gz` could not be downloaded during planning (proxy 403). S-010 downloads it and records its hash.

Update 2026-10-23: the human supplied `accompanying_files.tar.gz` (sha256 34702c5c...) and an earlier 9-page print of the paper in-session; see `research/original_v1_materials/README.md`. Not verified byte-identical to the Zenodo copies. The human confirmed the code licence is MIT.

## Spikes (Tier 1 empirical, this branch)
`research/spikes/*.py` with outputs `*.out`: S-01 cylinder projector (one-vertex), S-02 naive tent (negative), S-03 staircase lattice, S-04 counting & 6j identities, S-05 legacy reproduction, S-06 TV-normalised tent (from R5 reviewer, re-run by planner), round-3 inline checks.
