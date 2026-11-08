.PHONY: venv results figures values pdf test test-all all

# Creates .venv/ inside the repo (skipped by T-061's archive-mode file scan, R-058) and installs the
# exact reproduction pins (requirements.full.lock), then the package itself in editable mode.
venv:
	python3.11 -m venv .venv
	.venv/bin/pip install -r requirements.full.lock
	.venv/bin/pip install -e .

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
			python tools/timed.py "$$base" -- python -m tvtorus run --config "$$cfg" --out "$$out"; \
		fi; \
	done

figures:
	python scripts/make_figures.py

values:
	python scripts/make_values.py

pdf:
	cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex

# Fast + slow + figures + manuscript tests; excludes only the two tests that need internet
# (DOI resolution, pip-audit).
test:
	python -m pytest -q -m "not network"

test-all:
	python -m pytest -q

all: results figures values pdf test
