# Venue template

The primary venue is a Zenodo technical note (A-005), which has no template. The secondary venue, arXiv (gr-qc), accepts any pdflatex-compilable source (https://info.arxiv.org/help/submit_tex.html).
Decision A-014: use the standard LaTeX `article` class from TeX Live 2023 (unmodified, not copied here), options `11pt,a4paper`, packages available in TeX Live 2023: `amsmath, amssymb, amsthm, graphicx, hyperref, booktabs, geometry` (margins 1in). No venue class is vendored, so there is nothing to keep unmodified in this directory.
