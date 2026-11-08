# R7 review (step 3) of K-20261108T235900Z-source-register-tv-torus-correction

Reviewer: fresh context, 2026-11-08. Register not edited. Working files in /tmp/r7w. Nothing committed.

## Rows checked: 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 19, 22, 24, 26, 42 (+ unreachable re-checks 16, 15, 18, 21, 17)

Pass 1 (rows 1, 4, 5, 8, 9, 10, 11, 26, 12, 13, 19, 22) found discrepancies in 11, so pass 2 added 2, 3, 7, 24, 42, 15-18, 21.

| Row | Verdict | Evidence |
|---|---|---|
| 1 | ok | API 200: id 20395773, conceptrecid 20395772, license.id cc-by-4.0, files paper.pdf md5 fb567c89fa133406d9a2ffccd43ea31c (3424777 B), accompanying_files.tar.gz md5 7d5fc30d22dd092cf34db9118cc77b50; one related identifier (Codeberg repo, isSupplementedBy). Licence read from metadata, not inferred. |
| 2 | ok | /versions 200: hits.total 1, [20395773]. |
| 3 | ok | search for creators.name "G.H.S.C. Research": total 2, ids 20395773 and 20524252 (no other record). |
| 4 | ok | id 20524252, version 1.0, subtype technicalnote, license cc-by-4.0, one file "note 1.pdf" md5 36c9a78f0a0d41fdb1b528a88517cbbd; related: Codeberg src/branch/main (isSupplementedBy) and 10.5281/zenodo.20395773 (isSupplementTo); concept 20524251. |
| 5 | ok | Local PDF md5 36c9a78f... equals the Zenodo checksum. PDF shows DOI 10.5281/zenodo.20524252, "June 2026", 34 zero-modes, k=16, "(c) 2026 G. H. S. C. Research", no licence statement, a Code and Data Availability section. Date 2026-06-03 matches record publication_date. |
| 7 | discrepancy | Summary "Code/data bundle identical to the legacy repository files" is wrong. Tarball md5 7d5fc30d... matches the record. Of 11 members, 5 are byte-identical (generate_6j_symbols.py, sparse_csr_matrix_builder.py, spectra_data.csv, 2 PNGs). LICENSE, README.md, requirements.txt, figure_4/5 .py differ (CRLF line endings, per research/original_v1_materials/README.md). 6j_table_k4.json in the tarball is not JSON (it is a tar archive, byte 0x89 at 8192; legacy copy is the 383-byte real table). The tarball LICENSE is MIT, so the licence cell is ok. |
| 8 | ok | Clone of legacy.bundle: 6 commits, HEAD 3d5890d (matches "all six commits"); LICENSE is "MIT License, Copyright (c) 2026 ghsc-research". |
| 9 | ok | repo API 200: archived false, default_branch main, license field null (so MIT must come from the LICENSE file, as the register says). branches/main 200: commit 3d5890d, 2026-06-01T18:11:43+02:00. |
| 10 | ok | page HTTP 200. |
| 11 | discrepancy | Licence cell says "not stated on the page as a licence: none stated". The page (HTTP 200, 50996 B) has a section "License of this text": "This text is free to be adapted and remixed under the CC-BY-SA (Attribution-ShareAlike 4.0 International) license", and says its rules were inspired by texts under CC BY-SA 4.0 and CC BY-SA 3.0. |
| 12, 13, 15, 16, 17, 18, 19, 21, 22 | ok (unreachable) | curl -m 15 on doi.org, arxiv.org, help.zenodo.org manage-versions, about.zenodo.org/terms, sandbox.zenodo.org, export.arxiv.org, api.datacite.org, developers.zenodo.org, api.crossref.org: all "CONNECT tunnel failed, response 403" (code 000/56). Rows 22 and 17 recorded in the same way. |
| 24 | ok | pypi.org/policy/terms-of-use/ -> 302 to https://policies.python.org/pypi.org/Terms-of-Use/. |
| 26 | ok | /tmp/qc-skills at b110439; LICENSE is Apache License 2.0; protocols/planning-protocol.md exists. |
| 42 | ok, with note | research/original_v1_materials/accompanying_files.tar.gz md5 7d5fc30d... equals the Zenodo record's md5, which resolves the "unverified" remark in that folder's README (a Zenodo download of the file also gave 7d5fc30d...). Row's licence text is consistent with the tarball LICENSE (MIT). |

## Discrepancies and proposed corrections

1. Row 11, "Licence or terms (read where)": replace
   `not stated on the page as a licence: none stated`
   with
   `CC-BY-SA 4.0 (the page's own section "License of this text": "free to be adapted and remixed under the CC-BY-SA (Attribution-ShareAlike 4.0 International) license"; read on the page 2026-11-08)`.
   Permitted use may become "read; adapt with attribution and ShareAlike" if the register ever quotes it. The statement's count of "26 have an unknown or no stated licence" then drops by one (recount all rows).
2. Row 7, "Content": replace `Code/data bundle identical to the legacy repository files.` with
   `Code/data bundle (md5 7d5fc30d... matches the record); five files byte-identical to the legacy repository, others equal modulo CRLF, and the member 6j_table_k4.json is a mis-packaged tar archive, not the 383-byte JSON table in the legacy repository.`
   (Check whether C-105 repeats the "identical" wording.)

## Not verifiable here
Row 6 paper.pdf text-layer/OCR remark and the "file of 2026-05-27" date were not re-checked (paper.pdf was not downloaded; the md5 and size in the record match the register). Row 3's search queries could only be partly reproduced (the creators query).
