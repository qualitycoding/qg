# Assumptions (A-###)

Source key: **H** = answered by the human at the Phase 0 intake (2026-09-21, reply "agreed" = all proposed defaults adopted); **P** = resolved by the planner under Global Rule 2.

| ID | Assumption / decision | Source |
|---|---|---|
| A-001 | Goal: turn the paper into a **corrected benchmark note**. The Λ^0.895 gap claim is withdrawn and replaced by verified results: TV torus degeneracy (k+1)², minimal-torus gap exactly 1, basis sizes from the counting formula, and a documented reproduction of the legacy errors. | H (intake 1) |
| A-002 | Zenodo: publish a **new version of record 20395773** carrying a correction notice; only after gate G-002 sign-off. | H (intake 2) |
| A-003 | The **k=16 addendum Zenodo record** is in scope. Its record ID is not known to the planner (Zenodo search is robots-blocked for the planner); S-010 locates it via the Zenodo REST API and G-001 has the human confirm it. | H (intake 3) + P |
| A-004 | Code is developed in **github.com/qualitycoding/qg**; the human mirrors to Codeberg at G-002. The implementer never pushes to Codeberg. | H (intake 4) |
| A-005 | Venue: **Zenodo technical note (primary)**, optional **arXiv gr-qc preprint (fallback/secondary)**. No journal submission is planned. | H (intake 5) |
| A-006 | Byline stays **"G. H. S. C. Research"**, no ORCID, corresponding contact = Zenodo record owner. PDF metadata `Author` field is set to the byline (not a personal name). | H (intake 6) |
| A-007 | AI-use disclosure: an explicit statement in the manuscript and README describing what AI tools did (code generation, review, drafting), per arXiv policy (C-020). No AI tool is listed as an author. | H (intake 7) |
| A-008 | Computational scope: k = 2..12 on the one-vertex torus (k=1 included only as a sanity case); refined lattices: 2×2 for k = 1..4 and 3×2 for k = 3 (N = 288000 — see D-006 for the fallback); independent basis-size check against Σ_j S_{0j}^{-F} everywhere. | H (intake 8) |
| A-009 | Compute budget: ≤ 8 CPU-hours per run, ≤ 40 CPU-hours total, on the implementer's sandbox (2 cores assumed). Double precision (IEEE 754 binary64) with mpmath 50-digit cross-checks. Reproducibility within tolerance 1e-10 (not bitwise). | H (intake 9) |
| A-010 | No proof-assistant checking. Evidence classes follow Rule 7 with `proved` / `cited` / `numerically-supported`. | H (intake 10) |
| A-011 | Exploration budget for X-001 (search for a genuinely k-dependent reportable quantity): ≤ 6 plan steps and ≤ 10 CPU-hours. | H (intake 11) |
| A-012 | Licences: code MIT, text/figures CC-BY-4.0. | H (intake 12) |
| A-013 | The plan branch `gen-20260921T161309Z-tv-spectral-gap-remediation` becomes the default branch of the empty repo `qualitycoding/qg`. The implementer works on branch `impl-tv-remediation` created from the plan branch head. | H (intake 13) + P |
| A-014 | Venue template: none exists for a Zenodo note; the manuscript uses the standard LaTeX `article` class shipped with TeX Live 2023 (revtex is not installed; C-024). `manuscript/template/README.md` records this. | P |
| A-015 | Tooling: chktex installed via `apt-get install -y chktex`; bibliography via bibtex (biber absent). | P |
| A-016 | "Hamiltonian constraint" terminology: the correction note uses "TV vertex-projector Hamiltonian H = Σ_v (1 − P_v)" and states explicitly that its non-zero eigenvalues are not physical energies (constraint semantics). No physical-units gap or Λ-scaling is reported. | P |
| A-017 | Generative-AI imagery is not used anywhere (all figures programmatic). | P (intake default) |
| A-018 | The legacy repository and paper are treated as read-only inputs, pinned by SHA-256 (see research/SOURCES.md). The implementer re-clones at commit 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28. | P |
| A-019 | Credentials (supplied by the human in the implementer's environment as env vars): `GITHUB_TOKEN_QG` (fine-grained PAT on qualitycoding/qg: contents read/write, issues read/write); `ZENODO_SANDBOX_TOKEN` (sandbox.zenodo.org, scopes `deposit:write`, `deposit:actions`; used in S-017 dry run); `ZENODO_TOKEN` (zenodo.org, same scopes; write actions **only** in S-019 after G-002; read-only authenticated GET requests are allowed in S-010 (listing the owner's depositions) and S-017 (ownership check)). Tokens are never written to files, logs or commits. `GATE_APPROVER_LOGIN`: the human's GitHub login, the only account whose gate-issue comments count (R-044); if the token belongs to that same login, only in-session responses count (R-054). Secrets are exported per command only (R-061). | P |
| A-020 | Conventions validated in spikes: q = e^{iπ/(k+2)}, [n] = sin(nπ/(k+2))/sin(π/(k+2)) everywhere. Local tent projectors use the Turaev–Viro normalisation w_j² = (−1)^{2j}[2j+1] and tetrahedron factor i^{−2Σj}·{6j}_RW (S-06, C-025; D-004). The global staircase projector uses positive d_j and plain {6j}_RW, where the signs cancel (S-01/S-03/S-07, C-011; D-003). | P |
| A-021 | Refinement of A-008 by the planner: dense diagonalisation of 2×2 at k=4 (N=42065) and any projector work on 3×2 at k=3 (N=288000) exceed the dense budget; both are required only as basis counts and are optional for spectra (D-006). The staircase construction is limited to T_min, T_{2×1} and T_{2×2} (k=1) as a cross-check. | P |
