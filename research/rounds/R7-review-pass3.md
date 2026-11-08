# R7 review, pass 3 (fresh reviewer)

Register: `knowledge/K-20261108T235900Z-source-register-tv-torus-correction.md` (run gen-20261108T210247Z-v1-tn-gap-correction).
Scope: rows 23, 27, 30, 31, 33, 40. The register was not edited and nothing was committed.

## Row 23 (PyPI packages): ok

Command output (`importlib.metadata`, run with the project venv):

```
numpy BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0
scipy Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers. ... (BSD 3-clause text; classifier "License :: OSI Approved :: BSD License")
mpmath BSD (classifier "License :: OSI Approved :: BSD License"); dist-info/LICENSE is BSD 3-clause (clauses a, b, c)
matplotlib License agreement for matplotlib versions 1.3.0 and later (classifier "License :: OSI Approved :: Python Software Foundation License")
```

Comparison with the licence cell:
- numpy: `License-Expression` is `BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0`, matching the cell.
- scipy: BSD-3-Clause text, matching the cell.
- mpmath: the METADATA field says only "BSD". The installed LICENSE file has the three BSD clauses, so BSD-3-Clause is correct.
- matplotlib: PSF-based licence, matching the cell.

## Row 40 (review/PRL_REVIEW.md): ok

Command output (`head -5`):

```
==> /home/user/qg/LICENSE <==
MIT License

Copyright (c) 2026 G. H. S. C. Research

Permission is hereby granted, free of charge, to any person obtaining a copy

==> /home/user/qg/LICENSE-text <==
Text and figures of the manuscript in manuscript/ and figures/ are © 2026 G. H. S. C. Research and licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/legalcode. Code is licensed under the MIT License (see LICENSE).
```

The cell says MIT from the repository LICENSE, and that the CC-BY-4.0 text in LICENSE-text covers only manuscript/ and figures/, so review/ falls under the MIT default. Both files support this.

## Row 27 and row 30 (search-engine rows): ok

- Row 27: Licence is `n/a (search results)`, permitted use is `read only`.
- Row 30: Licence is `n/a (search results)`, permitted use is `read only`.

## Row 31 (Martelli, arXiv math/0405250): ok

Command: `curl -sS -m 15 -o /dev/null -w '%{http_code}' https://arxiv.org/pdf/math/0405250`

```
curl: (56) CONNECT tunnel failed, response 403
000 exit=56
```

The proxy refused the tunnel (403), so the source is unreachable. This is consistent with the cell's `unknown (arXiv unreachable)` and `snippet only`.

## Row 33 (Carter, Flath, Saito, 6j-symbols): ok

The row reads Outcome `unreachable`, and Content says "Recoupling theory reference listed in refs.bib; not opened in this run." This matches the requirement that the content cell says the source was not opened. I did not re-run a network check for this row. The verdict is based on the register text.

## Discrepancies

None. No corrections proposed.
