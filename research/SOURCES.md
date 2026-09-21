# Sources (with verification notes)

"Opened" = full text or official page actually read during planning. Locators marked PENDING are pinned by plan step S-002.

## Tier 1 — literature
| Key | Reference | DOI / URL | Opened | Locator status |
|---|---|---|---|---|
| TV92 | V. G. Turaev, O. Y. Viro, *State sum invariants of 3-manifolds and quantum 6j-symbols*, Topology 31 (1992) 865–902 | 10.1016/0040-9383(92)90015-A | no | PENDING |
| Rob95 | J. Roberts, *Skein theory and Turaev–Viro invariants*, Topology 34 (1995) 771–787 | 10.1016/0040-9383(94)00053-0 | no | PENDING |
| BK10 | B. Balsam, A. Kirillov Jr., *Turaev–Viro invariants as an extended TQFT* | arXiv:1004.1533 | abstract | PENDING (Tier 2 preprint unless published version found) |
| LW05 | M. Levin, X.-G. Wen, *String-net condensation*, PRB 71, 045110 (2005) | 10.1103/PhysRevB.71.045110 | metadata | PENDING |
| LLB21 | C.-H. Lin, M. Levin, F. J. Burnell, *Generalized string-net models: A thorough exposition*, PRB 103, 195155 (2021) | 10.1103/PhysRevB.103.195155; arXiv:2012.14424 | metadata | PENDING |
| KKR10 | R. Koenig, G. Kuperberg, B. W. Reichardt, *Quantum computation with Turaev–Viro codes*, Ann. Phys. 325 (2010) 2707 | 10.1016/j.aop.2010.07.002; arXiv:1002.2816 | abstract | PENDING |
| KR89 | A. N. Kirillov, N. Yu. Reshetikhin, *Representations of U_q(sl(2)), q-orthogonal polynomials and invariants of links* (1989) | 10.1142/9789812798329_0012 | no | PENDING |
| CFS95 | J. S. Carter, D. E. Flath, M. Saito, *The Classical and Quantum 6j-Symbols*, Princeton Math. Notes 43 (1995) | ISBN 9780691027302 | no | PENDING |
| Ver88 | E. Verlinde, *Fusion rules and modular transformations in 2D CFT*, NPB 300 (1988) 360–376 | 10.1016/0550-3213(88)90603-7 | metadata | PENDING |
| MT92 | S. Mizoguchi, T. Tada, *Three-dimensional gravity from the Turaev–Viro invariant*, PRL 68 (1992) 1795 | 10.1103/PhysRevLett.68.1795 | metadata | PENDING (heuristic use only) |
| BDG14 | V. Bonzom, M. Dupuis, F. Girelli, *Towards the Turaev–Viro amplitudes from a Hamiltonian constraint*, PRD 90 (2014) 104038 | 10.1103/PhysRevD.90.104038; arXiv:1403.7121 | abstract | abstract suffices (prior-art citation) |
| DG17 | B. Dittrich, M. Geiller, *Quantum gravity kinematics from extended TQFTs*, NJP 19 (2017) 013003 | 10.1088/1367-2630/aa54e2; arXiv:1604.05195 | abstract | abstract suffices |
| NP05 | K. Noui, A. Perez, *Three-dimensional loop quantum gravity: physical scalar product and spin-foam models*, CQG 22 (2005) 1739 | arXiv:gr-qc/0402110 | abstract | abstract suffices |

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

## Spikes (Tier 1 empirical, this branch)
`research/spikes/*.py` with outputs `*.out`: S-01 cylinder projector (one-vertex), S-02 naive tent (negative), S-03 staircase lattice, S-04 counting & 6j identities, S-05 legacy reproduction, S-06 TV-normalised tent (from R5 reviewer, re-run by planner), round-3 inline checks.
