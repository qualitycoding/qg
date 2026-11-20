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
- Plot (two panels side by side, each 3.05 in wide): (a) x = k (2..12), y (log scale) = max over eigenvalues of |E − round(E)| for H_min, filled circles; horizontal dashed line at τ_num = 1e-10. (b) x = k (3..12), y = eigenvalue: for H_leg the minimum eigenvalue (open triangles) and the smallest |E| (open squares); for H_min the minimum eigenvalue (filled circles, = 0); horizontal dashed line at 0.
- Caption requirements: quote the measured maximum deviation \valMaxDevSpec (not a tolerance), state that the legacy operator has negative eigenvalues for each k = 3, …, 12 and that its smallest |E| over these k is \valLegacyMinAbsE (so it has no zero modes), name the data files, and say "numerical result".

## F-002 — Ground-space dimension vs k
- Supports: M-004/M-005 (dim = (k+1)²), erratum statement E2 (legacy claim k+1).
- Data: `results/minimal_k2_12.json`, `results/lattice_staircase.json`, `results/lattice_tents.json`.
- Plot: x = k (1..12), y = dim ker H (log scale). Line: (k+1)² ("TV prediction"). Filled circles: computed dim ker H_min (k=2..12). Filled squares: computed dim ker H_loc on lattices (from results). Dashed grey line: k+1 labelled "legacy claim". 
- Caption requirements: list which triangulations each marker comes from; state that k+1 is the Chern–Simons (Reshetikhin–Turaev) count, not the Turaev–Viro one.

## F-003 — Edge-Flip gap versus k, by parity (run v1tn-20261108T210247Z)
- Supports: M-018 (gap alternates with parity of k; multiplicity 3/2), erratum statement E6 (the note's single
  power law mixes two branches; the note's Table 1 rows k < 16 are not reproduced).
- Data: `results/edgeflip_k1_20.json` (step S-106) and `results/legacy_edgeflip.json` (step S-105); the note's
  printed Table 1 from `tests/fixtures/tn_published.json` (input under test, plotted as such).
- Plot: one panel, 6.27 in × 3.4 in, log–log axes. x = k (1..20), y = gap_TN(k). Filled circles (cividis 0.15):
  even k; filled triangles (cividis 0.75): odd k; open squares (black): the note's printed Table 1 gaps at
  k = 3, 4, 6, 12, 16, labelled "technical note, Table 1 (as printed)". No fitted line.
- Caption requirements: state that the computed values come from the note's own operator (H_TN, NOTATION),
  that only the k = 16 printed value is reproduced (\valTNrowsReproduced of \valTNrowsTotal rows), name the data
  files, and say "numerical result".

## F-004 — Kernel dimension of H_TN versus k
- Supports: M-014 (z(k) for k = 1..20; equals 2(k+1) only at k = 14, 16), M-015, erratum statement E5.
- Data: `results/edgeflip_k1_20.json`.
- Plot: one panel, 6.27 in × 3.4 in, linear x = k (1..20), log y. Filled circles: z(k). Dashed grey line:
  2(k+1) ("technical note's formula"). Solid line: (k+1)² ("Turaev–Viro torus dimension"). Open diamonds:
  dim(ker H_TN ∩ im P_min) for k ≤ 13 in the D_c convention (record `tv_dc`, M-015, M-019), labelled "in TV space
  (D_c convention)"; the legacy-convention values are not plotted (Supplemental S3 only, R-146, R-166).
- Caption requirements: state that z(k) = 2(k+1) only at k = \valEfTwoKplusTwoKs among k ≤ 20, that z(k) never
  equals (k+1)² for k ≥ 2, and that the zero modes are not all TV states; name the data file; "numerical result".
