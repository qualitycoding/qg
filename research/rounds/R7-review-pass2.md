# R7 review, pass 2 (rows 6, 7, 11, 14, 23, 25, 40, 41)

Register: knowledge/K-20261108T235900Z-source-register-tv-torus-correction.md (not edited).

| Row | Verdict | Notes |
|---|---|---|
| 6 | ok | md5 fb567c89fa133406d9a2ffccd43ea31c matches; `pdftotext | wc -c` = 10 (form feeds only, 10 pages, empty text layer); pdfinfo CreationDate 2026-05-27 11:43:06 UTC (Print To PDF); Zenodo API metadata.license = {'id': 'cc-by-4.0'}, publication_date 2026-05-26. (Checkout mtime is the clone date, so the PDF's CreationDate is the evidence.) |
| 7 | ok (correction accurate) | tarball md5 7d5fc30d22dd092cf34db9118cc77b50 (also in Zenodo files list). Byte-identical to legacy: figure_4_breathing_mode.png, figure_5_final_scaling.png, generate_6j_symbols.py, sparse_csr_matrix_builder.py, spectra_data.csv (5). CRLF-only differences: LICENSE, README.md, figure_4_breathing_mode.py, figure_5_final_scaling.py, requirements.txt. 6j_table_k4.json is a "POSIX tar archive (GNU)", differs from the legacy 383-byte JSON. Matches the row text. |
| 11 | ok (correction accurate) | Raw TermsOfUse.md, section "§ 6 Sources & License of this text": "free to be adapted and remixed under the CC-BY-SA (Attribution-ShareAlike 4.0 International) license". CC-BY-SA-4.0 is right. |
| 14 | ok | `curl` to https://info.arxiv.org/help/submit_tex.html: "CONNECT tunnel failed, response 403", http_code 000. Still unreachable via proxy. |
| 23 | minor discrepancy | Lock pins match installed (numpy 2.4.4, scipy 1.17.1, mpmath 1.3.0, matplotlib 3.10.9). scipy: BSD-3 text in metadata, classifier BSD, ok. mpmath: License field "BSD", LICENSE file is the 3-clause BSD text, ok. matplotlib: own licence agreement, classifier PSF, "PSF-based" ok. numpy: License-Expression is "BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0", not plain BSD-3-Clause. Proposed: replace "numpy BSD-3-Clause" with "numpy BSD-3-Clause (wheel metadata License-Expression: BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0, bundled components)". |
| 25 | ok | pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian); dpkg: texlive-base 2023.20240207-1, latexmk 1:4.83-1, chktex 1.7.8-1, biber 2.19-2, tesseract-ocr 5.3.4-1build5. (Licence list LPPL/GPL/Apache-2.0 not checked against copyright files.) |
| 40 | ok | review/PRL_REVIEW.md exists at HEAD and at cd9d7af (blob); contains P1-P11, C1-C4, D1-D2 (all 17 ids found). LICENSE = MIT; LICENSE-text says CC BY 4.0 for manuscript/ and figures/, code MIT. Caveat: LICENSE-text scopes CC BY 4.0 to manuscript/ and figures/, so review/ text is covered by it only by extension; the row's "MIT/CC-BY-4.0" is acceptable but could say "repository default". |
| 41 | ok | `git show cd9d7af:manuscript/main.tex | grep -n 'paragraph{E'` gives E1 (l.296), E2 (330), E3 (345), E4 (379). |

## Commands
- `git clone -q legacy.bundle /tmp/r7b; md5sum paper.pdf; pdfinfo; pdftotext paper.pdf - | wc -c`
- `curl https://zenodo.org/api/records/20395773` (license, files with checksums)
- `curl https://info.arxiv.org/help/submit_tex.html` -> 403
- `curl https://codeberg.org/codeberg/org/raw/branch/main/TermsOfUse.md | grep 'License of this text'`
- `importlib.metadata` for numpy/scipy/mpmath/matplotlib; `dpkg -l`; `pdflatex --version`
- tar extract of research/original_v1_materials/accompanying_files.tar.gz, cmp against clone (with and without `tr -d '\r'`)
- `git show cd9d7af:manuscript/main.tex | grep -n 'paragraph{E'`
