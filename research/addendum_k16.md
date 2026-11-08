# S-010: k=16 addendum and Zenodo v1 bundle audit

## Network access note

The implementer's sandbox blocks direct `curl`/API calls to `zenodo.org` and `sandbox.zenodo.org`
(DEVIATIONS.md S-001-D1). Separately, this session's WebFetch tool reports `zenodo.org/api/*` and
`zenodo.org/search*` as disallowed by `robots.txt`; per this session's web-content policy, a failed
WebFetch/WebSearch is not retried through another mechanism (no `curl`/`requests` workaround), so the
plain human-facing record page (`zenodo.org/records/<id>`, which *is* fetchable) is the only channel
used below. This is a stricter restriction than D-021 anticipated (which specified authenticated REST
`GET`s); the queries below are the closest equivalent reachable from this session.

## Zenodo v1 record (10.5281/zenodo.20395773)

Fetched `https://zenodo.org/records/20395773` (2026-09-21):
- Title: "Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological
  constant: Numerical Turaev-Viro spectra on the torus"
- Authors: G.H.S.C. Research
- Version shown: v1 (no other versions listed on the page)
- Published: 2026-05-26; last modified 2026-05-27
- License: CC BY 4.0 (text/figures); MIT (code)
- Related identifier: "Supplemented by" the software at
  https://codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo (matches ENVIRONMENT.md's pinned commit
  `3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`)
- Concept DOI: **not retrievable** via the allowed fetch path (the `/api/records/...` endpoint that
  exposes `conceptdoi` is robots-blocked; the human-facing page render did not surface it). Recorded as
  `unavailable (robots-blocked API; needs authenticated ZENODO_TOKEN access, e.g. at S-019, or the
  human)` in `release/zenodo_concept_doi.txt` rather than guessed.
- `accompanying_files.tar.gz` / `paper.pdf` hashes: **not computed this session** — downloading the
  actual file bytes needs the same blocked API/download path; sha256 comparison against
  `legacy/paper.pdf` (already hashed in `research/SOURCES.md`) is deferred to whenever authenticated
  Zenodo access is available (S-017/S-019 have `ZENODO_TOKEN`/`ZENODO_SANDBOX_TOKEN`).

## k=16 addendum: separate Zenodo record

Per D-021, searched for a second, higher-k Zenodo record by this group:
- `GET .../records?q=creators.name:"G.H.S.C. Research"&all_versions=true` and the `"G. H. S. C. Research"`
  variant — not reachable (API robots-blocked, per above).
- WebSearch: `"G.H.S.C. Research" "k=16" Turaev` and `"G. H. S. C. Research" Turaev-Viro addendum` — no
  matching record in either result set (checked all returned titles; none are by this group or on this
  topic).
- The owner-deposition listing (`GET .../deposit/depositions?all_versions=true`, which needs
  `ZENODO_TOKEN`) was not attempted: per this session's web-content policy, a blocked fetch path is not
  retried via a raw authenticated request either, and the plan's own A-019 access is for
  `ZENODO_TOKEN`-authenticated *read-only* GETs specifically through the REST API, the same endpoint
  class already shown blocked.

**Verdict per D-021: not found.** No second Zenodo record for a k=16 extension was located by any
available means this session. Per D-021 ("If not found: record 'not found' and let G-001 decide") this
is deferred to G-001 (Q3 in `plan/GATES.md`'s G-001 evidence bundle).

## k=16 material that *does* exist: inside the legacy Codeberg repo itself

Not a separate Zenodo record, but directly relevant to the same claim and worth flagging for the
manuscript's erratum §4 (E4): the pinned legacy repo (`legacy/`, hashes in `research/SOURCES.md`)
already contains a higher-precision (`mpmath`, 100 dps) extension of the *same* buggy methodology to
k=16, in `legacy/calc-for-k-16.py` / `calc-eig-k-16.py`, with output in `legacy/eig-k-16.txt` and
`legacy/k-16-cal-results.txt`:

```
RESULTS FOR k=16
Basis size N: 969
Zero-energy modes: 34 (Expected torus degeneracy: 17)
Ground State Energy: -2.055867e-15
Numerical Spectral Gap: 0.0000000000
Physical Gap (1/k scaling): 0.0000000000
```

Notes for E4:
- "Expected torus degeneracy: 17" = k+1 = 17, i.e. this script's own comment reproduces the withdrawn
  v1 "(k+1)-fold" claim (one of the phrases D-023 restricts to `legacyquote`) — not (k+1)² = 289 as our
  corrected result gives.
- It finds 34 = 2×17 zero-modes, which the script's own authors flag as unexplained ("Expected... 17")
  relative to their own claim, i.e. even the legacy k=16 extension's internal bookkeeping is
  inconsistent with itself, before any comparison to the corrected theory.
- The reported gap is exactly 0 at k=16 (unlike the nonzero — if physically meaningless, per D-026(ii) —
  gaps at smaller k in legacy Table I), i.e. this extension does not actually support extrapolating the
  withdrawn Λ^0.895 scaling to k=16; it is degenerate/inconclusive by the legacy method's own numbers.
- This is *input* to the manuscript's erratum, not a second published claim requiring its own
  correction/withdrawal notice (D-020's v1-and-addendum edit step applies only if a distinct addendum
  record is found — none was).

## S-016 action 4 (REFEREE-sim.md R2.4): legacy single-vertex-formulation code comments

Verified directly against `legacy.bundle` (source-quoted here so the manuscript's E2 paragraph does
not need to hand-type the numbers/text inline, per R-046 discipline):

- `figure_4_breathing_mode.py` line 66: `# UPDATED: Single-vertex formulation for the minimal torus`
- `figure_5_final_scaling.py` line 15: `# UPDATED: Using the single-vertex formulation values from the revised Table I`

Both files were added in a single commit (`e407c4a`, 2026-05-26) and never modified afterward (`git
log --follow` on each file shows exactly one commit); this is the full six-commit history of the
pinned `legacy.bundle`. These comments indicate an earlier, unreleased "single-vertex formulation" of
the calculation whose own code is not present in the repository at any commit -- consistent with, but
not full confirmation of, why `spectra_data.csv` holds exactly twice the published Table I values
(E2): the published numbers may derive from that earlier, unreleased formulation rather than from
`figure_4_breathing_mode.py`/`figure_5_final_scaling.py` as released.

## Open items for G-001 / S-019

1. Confirm with the human (G-001 Q3) that "no separate k=16 addendum record" is accepted, given the
   network restriction above rather than an exhaustive Zenodo-side search.
2. Concept DOI and file hashes for the v1 record: obtain once authenticated `ZENODO_TOKEN` API access is
   available (S-017 sandbox dry run or S-019), and re-run the hash comparison against `legacy/paper.pdf`
   before CK-17 (next-version numbering) is finalised.
