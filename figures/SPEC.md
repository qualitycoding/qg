# Figure specifications (F-###)

Common to all figures:
- Generator: `python scripts/make_figures.py` (one command, regenerates all); reads only `results/*.json` via `tvtorus.provenance.read_result`.
- Output: `figures/F-00x.pdf` (vector PDF, matplotlib `pdf` backend, `pdf.fonttype = 42` so fonts embed as TrueType) and `figures/F-00x.meta.json` = `{"figure": "F-00x", "sources": [{"path": "results/<file>.json", "sha256": "<hex>"}], "script": "scripts/make_figures.py", "git_commit": "<hash>"}`.
- Size: single column of the `article` class at 11pt with `a4paper` and 1in margins → width 6.27 in; height 3.4 in.
- Fonts: matplotlib `font.family = "serif"`, `mathtext.fontset = "cm"`, 10 pt labels, 9 pt ticks/legend (manuscript body 11 pt).
- Colours: `cividis` samples at 0.15 and 0.75 for the two series; markers differ in shape as well (colour-blind safe, greyscale-safe).
- Axis labels use NOTATION symbols ($k$, $E$, $\dim\ker H$).
- No generative-AI imagery (A-017). Captions state data source file names and the evidence class of what is shown.

## F-001 — Spectra: corrected H_min vs legacy H_leg
- Supports: M-007 (main result: spectrum {0,1}, gap exactly 1) and M-006 (legacy operator not PSD, no zero modes); erratum statement E1.
- Data: `results/minimal_k2_12.json` and `results/legacy.json` (both produced in S-009).
- Plot: x = k (2..12), y = eigenvalue E. For each k draw every eigenvalue of H_min as a filled circle (series "corrected, $H_{\min}=I-P_{T_{\min}}$") and every eigenvalue of H_leg for k = 3..12 as open triangles slightly offset in x (+0.15) (series "legacy operator"). Horizontal dashed lines at E = 0 and E = 1. y-range: legacy min − 0.5 to legacy max + 0.5 (symmetric log not used).
- Caption requirements: say that corrected eigenvalues lie exactly at 0 and 1 (to within the tolerance value macro \valTolSpec), that the legacy operator has negative eigenvalues and no zero modes for every k, name the data files, and say "numerical result".

## F-002 — Ground-space dimension vs k
- Supports: M-004/M-005 (dim = (k+1)²), erratum statement E2 (legacy claim k+1).
- Data: `results/minimal_k2_12.json`, `results/lattice_staircase.json`, `results/lattice_tents.json`.
- Plot: x = k (1..12), y = dim ker H (log scale). Line: (k+1)² ("TV prediction"). Filled circles: computed dim ker H_min (k=2..12). Filled squares: computed dim ker H_loc on lattices (from results). Dashed grey line: k+1 labelled "legacy claim". 
- Caption requirements: list which triangulations each marker comes from; state that k+1 is the Chern–Simons (Reshetikhin–Turaev) count, not the Turaev–Viro one.
