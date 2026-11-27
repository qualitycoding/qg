# GATE G-002 — External actions: Zenodo deposit(s) and any public release

Status: **waiting for the human response.** Release candidate commit `d6432cd` (branch `ccr-e10ac766-jko6y1`; the plan's `impl-…` branch name was not used, DEVIATIONS S-000-D2). Nothing external has been done: no deposit, tag, merge, push to any other host.

## Evidence bundle

**1. Built PDF.** `manuscript/main.pdf`, 16 pages (limit 20), sha256 `b109ad58459a518a793c865da4eaec11125de7da5f5cf770347cc02b1845e9a7`, md5 `c89d9973080acbbbf84f704c4f566daa`, 462138 bytes. The version DOI macros still hold placeholders; they are filled after you reserve the DOI (S-114 action 7), which changes the PDF and the archive, so the hashes of the files you upload will be recorded again then (R-140).

**2. `release/zenodo_metadata.json` (metadata)**

| field | value |
|---|---|
| title | Correction to ‘Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological constant’ and its Edge-Flip tec |
| upload_type | publication |
| publication_type | preprint |
| creators | [{"name": "G.H.S.C. Research"}] |
| version | v2 |
| language | eng |
| license | cc-by-4.0 |
| related_identifiers | [{"relation": "isNewVersionOf", "identifier": "10.5281/zenodo.20395773", "scheme": "doi"}, {"relation": "references", "identifier": "10.5281/zenodo.20524252", "scheme": "doi"}] |
| related_identifiers | isNewVersionOf 10.5281/zenodo.20395773; references 10.5281/zenodo.20524252 (isSupplementedBy a repository URL only after Q7=public) |

**3. Reproducibility archive (pre-DOI).** `dist/tvtorus-repro-v0.2.0-predoi.zip` (not tracked; rebuilt from the commit), 371 files, 10834205 bytes, sha256 `867568783cd027b03ed0cac8364590bca25beaeee4fb1c95871b0e2ce3a29a80`, md5 `6b68288e2a629f0b1b043b45ec78b490`. File list: `logs/S-114-archive-files.txt`. Excluded from the archive (export-ignore): `research/prior-lessons/`, `research/PRIOR_KNOWLEDGE.md`, `lessons/`, `knowledge/` (store texts; Q8). Self-test of the unpacked archive (`make venv && make legacy && make test`): 354 passed, exit 0 (`logs/S-114-archive-check.txt`).

**4. CI.** Release candidate `d6432cd`: run https://github.com/qualitycoding/qg/actions/runs/46041129100 — job `test` success (`make test`, PDF artifact `main-pdf` uploaded), job `network` success. The earlier run https://github.com/qualitycoding/qg/actions/runs/46032746969 had failed in `network` on frozen T-083: the DOI of reference KKR10 was registered to an unrelated paper; the `doi` field was removed (DEVIATIONS S-113-D1) because the correct DOI could not be verified from the sandbox. If you can supply the correct DOI of Koenig–Kuperberg–Reichardt, Ann. Phys. 325 (2010) 2707, it can be restored.

**5. Network tests from CI.** T-120 (live legacy head `3d5890d` on Codeberg) and T-121 (Zenodo checksums of both records) are part of the `network` job and passed on the runner, together with T-083 (all remaining DOIs) and the fourth network test; zenodo.org and codeberg.org were not reachable from the implementer's sandbox itself.

**6. `pip-audit`** (`requirements.full.lock`, strict): no known vulnerabilities (S-000, S-113 and again before this record).

**7. Optional notice files.** `release/tn_notice/notice.pdf` (one page; the version DOI placeholder is filled after the paper's DOI exists) and `release/tn_notice.json` (version v2, resource type publication/other, `isNewVersionOf` 10.5281/zenodo.20524252 and `isReferencedBy` the paper's version DOI).

**8. Deposit text** (`release/deposit_title.txt`, `release/deposit_description.html`; the AI-use paragraph is part of the description, CK-19; no GitHub release is made).

Title:

> Correction to ‘Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological constant’ and its Edge-Flip technical note: neither published operator’s kernel is the Turaev–Viro state space, whose projector has rank (k+1)² at every computed level

Description (HTML source):

```html
<p>We withdraw the headline claim of Zenodo record 10.5281/zenodo.20395773 (v1), a spectral gap growing as a fractional power of the cosmological constant, and the zero-mode count and fitted exponent of its technical note (10.5281/zenodo.20524252). The operator the v1 code computes is not a projector, has no zero modes, and has negative eigenvalues for each k = 3, …, 12. A correctly normalised Turaev–Viro projector Hamiltonian Hmin = I − P(Tmin) on the one-vertex torus has kernel dimension (k+1)² at each computed level, consistent with the Turaev–Viro state space, and its spectrum consists of 0 and 1 only. The note’s operator is instead a sum of three non-commuting involutions: among k ≤ 20 its zero-mode count equals 2(k+1) only at the levels 14 and 16, and for 2 ≤ k ≤ 13 its kernel is not contained in the Turaev–Viro space. Its Table 1 is reproduced by its published script in 1 of 5 rows, and its exponent carries no independent information. We also correct v1’s continuum interpolation, verification claims and conditioning premise, give proofs and reproducible code, and claim no novelty.</p><p><strong>Use of AI tools:</strong> An AI coding assistant (Claude, by Anthropic) was used throughout the preparation of this correction, covering both the correction of the v1 record and the analysis of its technical note: to write and test the reference implementation, to draft the mathematical proofs given in this paper, each of which was then independently re-derived and checked (by the same class of AI assistant, in a fresh context, against the numerical results and a from-scratch derivation) rather than accepted from a single derivation, to run the numerical experiments cited, and to draft this manuscript text. The referee-style reports and the code reviews produced during development were AI-generated and are not peer review. No AI tool is listed as an author; the named authors take full responsibility for the content of this note, and the results reported are reproducible from the released code and are the basis for every claim made. Code in the archive is MIT-licensed; text and figures are CC BY 4.0.</p>
```

`pdftotext` of the PDF's first page, for side-by-side comparison with the description:

```
Correction to ‘Spectral gap of the Hamiltonian constraint in
2+1D quantum gravity with positive cosmological constant’ and
its Edge-Flip technical note: neither published operator’s kernel
is the Turaev–Viro state space, whose projector has rank (k + 1)2
at every computed level
G. H. S. C. Research

Abstract
We withdraw the headline claim of Zenodo record 10.5281/zenodo.20395773 (v1), a
spectral gap growing as a fractional power of the cosmological constant, and the zero-mode
count and fitted exponent of its technical note (10.5281/zenodo.20524252). The operator
the v1 code computes is not a projector, has no zero modes, and has negative eigenvalues
for each k = 3, . . . , 12. A correctly normalised Turaev–Viro projector Hamiltonian Hmin =
2
I − PTmin on the one-vertex torus has kernel dimension (k + 1) at each computed level,
consistent with the Turaev–Viro state space, and its spectrum consists of 0 and 1 only.
The note’s operator is instead a sum of three non-commuting involutions: among k ≤ 20
its zero-mode count equals 2(k + 1) only at the levels 14 and 16, and for 2 ≤ k ≤ 13 its
kernel is not contained in the Turaev–Viro space. Its Table 1 is reproduced by its published
script in 1 of 5 rows, and its exponent carries no independent information. We also correct
v1’s continuum interpolation, verification claims and conditioning premise, give proofs and
reproducible code, and claim no novelty.

1

Introduction

Turaev–Viro (TV) state sums at level k (equivalently, the SU(2)k Levin–Wen string-net construction [7, 8]) have long been discussed as toy models of 3-dimensional Euclidean quantum
gravity with a positive cosmological constant [9], and constraint-operator or Hamiltonian formulations of TV amplitudes have been studied directly [2, 4, 10]. This heuristic connection
motivates the object studied here and elsewhere: we make no claim about a specific Λ(k)
relation, which is convention-dependent and plays no role in what follows.
This note corrects two Zenodo records. The first is 10.5281/zenodo.20395773 (v1; its
paper.pdf has MD5 checksum fb567c89fa133406d9a2ffccd43ea31c). The second is its EdgeFlip technical note, 10.5281/zenodo.20524252, which supplements v1 (its note 1.pdf has
MD5 checksum 36c9a78f0a0d41fdb1b528a88517cbbd); §4 treats it in paragraphs E5 and E6.
The first record’s v1 reported that the spectral gap of a Hamiltonian constraint built from
SU(2)k Racah–Wigner 6j data scales with the cosmological constant as ∆phys ∝ Λ0.895±0.01 ,
with an “IR-regulated”, “curvature-induced” gap exhibiting “breathing mode” behaviour and
a “topological con
```

**9. Review trail.** Simulated referee (`manuscript/REFEREE-sim-v2.md`, response `manuscript/RESPONSE-sim-v2.md`), code review (`reviews/CODE_REVIEW.md`), adversarial review (`reviews/ADVERSARIAL_REVIEW.md`); all produced by AI agents in a fresh context and not peer review. Accepted risks are listed in those files. Three frozen-test additions are requested in `TEST_CHALLENGE.md` (not blocking). Editor's item Ed.2 of the simulated review: the paper's byline is "G. H. S. C. Research" (no individual named) — please confirm that is intended.

## Questions

- Q1. Deposit the combined paper as a new version of 10.5281/zenodo.20395773 with this metadata?
- Q2. Relation to 10.5281/zenodo.20524252: keep `references` (default) or choose another relation?
- Q3. The technical note's record: (a) recommended — at least add the related identifier `isReferencedBy` <the paper's version DOI> to 10.5281/zenodo.20524252 (a metadata edit, no new version); (b) also deposit the one-page notice as its version 2 (`deposit-notice`); (c) leave it unchanged (R-191).
- Q4. Tag `v0.2.0` on commit A (S-114 action 7: the commit whose tree is the deposited archive) and open a pull request into the default branch?
- Q5. If the workflow file could not be pushed (D-124): will you add it? (It was pushed and ran; this question is moot.)
- Q6. Deposit title and description (shown verbatim above): approve or give corrections.
- Q7. Repository visibility (`release/repo_visibility.txt`): keep the GitHub link out of the paper and metadata (`archive-only`, default while private) or make the repository public first (`public`, a human action)?
- Q8. The archive excludes `research/prior-lessons/`, `research/PRIOR_KNOWLEDGE.md`, `lessons/`, `knowledge/` (store texts): keep excluded (default) or include?
- Q10. Do you control (own or hold edit/manage rights on) both Zenodo records 10.5281/zenodo.20395773 and 10.5281/zenodo.20524252? (R-225)
- Q9. The archive self-test logs `logs/S-114-archive-check.txt` and `logs/S-114-archive-check-final.txt` (S-114 actions 4b, 7): accept?

**Additional question (not in the plan): Codeberg.** You said the repository linked from the published paper will be hosted on Codeberg and that everything will be copied there once the plan is complete. The plan assumes the repository stays private on GitHub and that the paper points only to the deposited archive (no repository URL; `Q7=archive-only`, tests T-155). If the paper should link a Codeberg repository instead, give the URL (and whether it is public at deposit time) and we will (a) add it to Code and Data Availability and the metadata (`isSupplementedBy`), (b) adapt `release/repo_visibility.txt` and the T-155 expectation by a test challenge, and (c) copy the repository to Codeberg. The implementer cannot push to codeberg.org from this sandbox (blocked, and no credentials); the copy needs either your push or a token you provide through the session's credential form. Note that the CI workflow is GitHub Actions only (Codeberg uses Forgejo Actions) and that `.gitattributes` export-ignore rules affect only `git archive`, not a repository copy: the store texts under `lessons/` and `knowledge/` would be copied unless excluded.

**Allowed responses:** `deposit` / `deposit-notice` / `tag` (any combination, each explicit), optionally followed by `Q3=link|notice|none`, `Q6=approve|<corrections>`, `Q7=archive-only|public`, `Q8=exclude|include`, `Q9=accept|<text>`; or `revise: <text>`, `hold` (no external action; stop after S-RETRO, S-KNOW), `stop`.

## Response
(none yet)
