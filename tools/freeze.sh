#!/usr/bin/env bash
# Regenerate tests/FROZEN_MANIFEST.sha256 (planning only; implementers must NOT run this — Immutability Rule).
set -euo pipefail
cd "$(dirname "$0")/.."
{ ls tests/*.py tests/fixtures/* | sort; echo math/STATEMENTS.md; echo math/NOTATION.md; echo figures/SPEC.md; echo manuscript/OUTLINE.md; echo manuscript/CHECKLIST.md; echo configs/explore_x001.json; echo pyproject.toml; } | xargs sha256sum > tests/FROZEN_MANIFEST.sha256
wc -l tests/FROZEN_MANIFEST.sha256
