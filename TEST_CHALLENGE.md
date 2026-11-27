# Test challenge (requests for additions; no frozen test is edited)

Item: addition (S-ADVERSARIAL A-1)
Evidence: reviews/ADVERSARIAL_REVIEW.md A-1: `--resume` of the `minimal`/`lattice`/`legacy`/`counts`/`explore` tasks reused a partial file made with another config or task and exited 0. Fixed in `src/tvtorus/cli.py`.
Proposed fix: a test that runs a task with `--max-steps 1`, changes `tau_deg` (or the task) in the config and expects exit 2 with `config error:` on `--resume`.

Item: addition (S-ADVERSARIAL A-2)
Evidence: reviews/ADVERSARIAL_REVIEW.md A-2: the edgeflip resume fingerprint did not cover the source code and records were not validated. Fixed.
Proposed fix: a test that writes a partial line with a stale fingerprint, a fake record and a truncated final line, and expects `--resume` to recompute every k.

Item: addition (S-ADVERSARIAL A-3)
Evidence: reviews/ADVERSARIAL_REVIEW.md A-3: `three_point_continuum([1e-300, 1, 1e300], …)`, `([1, 1+1e-15, 1+2e-15], …)` and overflowing D raised the wrong exception or returned a wrong ratio. Fixed.
Proposed fix: parametrised test expecting `ValueError` (near-equal V, overflowing D) and ratio 0.5 for the extreme-V case.
