# Original v1 materials supplied by the human (2026-10-23)

Supplied directly in-session because zenodo.org is unreachable from the sandbox (DEVIATIONS.md S-001-D1).
These are INPUTS under test, not results of this project.

| File | SHA-256 | What it is |
|---|---|---|
| `paper_2026-05-26_print.pdf` | d93dc9b575ba5bdcf0bea6bc8b32c708f8db92059731221cb158eabc6ae1b2cb | 9-page "Microsoft: Print To PDF" of the paper, created 2026-05-26 13:08 UTC. Figures 4 and 5 are broken-image placeholders. |
| `accompanying_files.tar.gz` | 34702c5ca4cd065c767a0e38faad7db4bf927630356e3eebd93347747b078b67 | Code/data bundle, same file names as the legacy repository (plus the two figure PNGs). |

## Comparison with the pinned legacy repository (commit 3d5890d, `legacy.bundle`)

- The pinned `paper.pdf` (sha256 d14e3e68..., 10 pages, created 2026-05-27 11:43 UTC, 3,424,777 bytes, the size
  recorded in `research/SOURCES.md` as matching Zenodo v1) is a *later* print of the same paper. Rendered pages 1-6
  are pixel-identical to this earlier print; pages 7+ differ only in that Figures 4 and 5 are embedded in the
  pinned version and missing here.
- Table I, Table II, Table III and the abstract of the earlier print equal `tests/fixtures/legacy_published.json`
  (compared by eye against the rendered pages, not programmatically).
- Tarball code files (`figure_4_breathing_mode.py`, `figure_5_final_scaling.py`, `generate_6j_symbols.py`,
  `sparse_csr_matrix_builder.py`, `spectra_data.csv`, `README.md`, `LICENSE`, `requirements.txt`) equal the pinned
  legacy files, modulo CRLF line endings in some. `LICENSE` is the MIT License, copyright 2026 ghsc-research.
- The uploaded file named `6j_table_k4.json` (1,024,000 bytes) is not JSON: it is a GNU tar archive of the same
  files, apparently mis-packaged. It is not archived here. The pinned legacy `6j_table_k4.json` (383 bytes,
  sha256 a7e12e3c...) is the real table and is what E4 refers to.
- The tarball hash above resolves the S-010 note that `accompanying_files.tar.gz` could not be downloaded.
  Whether it is byte-identical to the file on the Zenodo record is unverified.

## Link record (Rule 15; added by run v1tn-20261108T210247Z)
- source: Zenodo record 10.5281/zenodo.20395773 (files `paper.pdf`, `accompanying_files.tar.gz`); this folder holds
  the human-supplied earlier print and the tarball (md5 7d5fc30d… = the record's file, C-105)
- licence: CC BY 4.0 for the record (metadata `license.id`, read 2026-11-08); code inside the tarball MIT
- redistributable: true
- route: redistributable
