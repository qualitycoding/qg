# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E, run v1tn-20261108T210247Z). Changes require TEST_CHALLENGE.md.
"""T-160..T-163: figures F-003, F-004 (figures/SPEC.md); the same checks as T-070..T-073 for the new figures."""
import hashlib, json, re, subprocess, sys
import pytest
from conftest import ROOT, must_read
FIGS = {"F-003": {"results/edgeflip_k1_20.json", "results/legacy_edgeflip.json"}, "F-004": {"results/edgeflip_k1_20.json"}}
pytestmark = pytest.mark.figures


def test_T160_regenerate_one_command():
    """T-160: 'python scripts/make_figures.py' regenerates F-003 and F-004 (and F-001, F-002) as vector PDFs."""
    r = subprocess.run([sys.executable, "scripts/make_figures.py"], cwd=ROOT, capture_output=True, text=True, timeout=1800)
    assert r.returncode == 0, r.stderr
    for f in list(FIGS) + ["F-001", "F-002"]:
        pdf = ROOT / "figures" / f"{f}.pdf"
        assert pdf.exists() and pdf.read_bytes()[:5] == b"%PDF-" and pdf.stat().st_size > 2000


def test_T161_fonts_embedded():
    """T-161: pdffonts lists at least one font and every font is embedded."""
    for f in FIGS:
        must_read(ROOT / "figures" / f"{f}.pdf", binary=True)
        out = subprocess.run(["pdffonts", str(ROOT / "figures" / f"{f}.pdf")], capture_output=True, text=True).stdout.splitlines()[2:]
        assert out, f"no fonts listed for {f}"
        for line in out:
            assert line.split()[-5] == "yes", line


def test_T162_data_provenance():
    """T-162: F-00x.meta.json names exactly the specified source files, with sha256 equal to the committed files."""
    from tvtorus.provenance import read_result
    for f, srcs in FIGS.items():
        meta = json.loads(must_read(ROOT / "figures" / f"{f}.meta.json"))
        assert meta["figure"] == f and meta["script"] == "scripts/make_figures.py"
        assert {s["path"] for s in meta["sources"]} == srcs
        for s in meta["sources"]:
            assert hashlib.sha256((ROOT / s["path"]).read_bytes()).hexdigest() == s["sha256"]
            read_result(str(ROOT / s["path"]))


def test_T163_referenced_in_manuscript():
    """T-163: main.tex includes each figure file and references its label fig:F-00x."""
    tex = must_read(ROOT / "manuscript" / "main.tex")
    for f in FIGS:
        assert re.search(r"\\includegraphics(\[[^\]]*\])?\{[^}]*" + f, tex), f
        assert "\\label{fig:" + f + "}" in tex and "\\ref{fig:" + f + "}" in tex
