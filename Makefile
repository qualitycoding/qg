PY ?= .venv/bin/python
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export PATH := $(CURDIR)/.venv/bin:$(PATH)

.PHONY: venv legacy results figures values pdf test test-all test-network test-release all

# Creates .venv/ inside the repo (skipped by T-061's archive-mode file scan, R-058) and installs the
# exact reproduction pins (requirements.full.lock), then the package itself in editable mode.
venv:
	python3.11 -m venv .venv
	.venv/bin/pip install -r requirements.full.lock
	.venv/bin/pip install -e .

# Unpacks the legacy code from the bundled repository at the pinned commit (no-op when present).
legacy:
	test -d legacy || git clone -q legacy.bundle legacy; git -C legacy checkout -q 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28

# Re-runs any configs/*.json whose results/*.json is missing; skips (and prints a note for) the rest.
# All seven configs are committed with their results, so on a fresh clone this is a no-op check, not
# a recomputation -- CPU time is still recorded via tools/timed.py for any config that does run.
results:
	@for cfg in configs/*.json; do \
		base=$$(basename "$$cfg" .json); \
		out="results/$$base.json"; \
		if [ -f "$$out" ]; then \
			echo "results: skip $$out (already present)"; \
		else \
			$(PY) tools/timed.py "$$base" -- $(PY) -m tvtorus run --config "$$cfg" --out "$$out"; \
		fi; \
	done

figures:
	$(PY) scripts/make_figures.py

values:
	$(PY) scripts/make_values.py

pdf:
	cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex

# Fast + slow + figures + manuscript tests; excludes only the two tests that need internet
# (DOI resolution, pip-audit).
test:
	$(PY) -m pytest -q -m "not network and not release"

test-all:
	$(PY) -m pytest -q -m "not release"

test-network:
	$(PY) -m pytest -q -m network

test-release:
	$(PY) -m pytest -q -m release

all: results figures values pdf test
