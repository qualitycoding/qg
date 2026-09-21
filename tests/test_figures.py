# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-070..T-073: figures F-001, F-002 (figures/SPEC.md)."""
import hashlib, json, re, subprocess, sys
import pytest
from conftest import ROOT, must_read
FIGS = ["F-001", "F-002"]
pytestmark = pytest.mark.figures

def test_T070_regenerate_one_command():
    """T-070: 'python scripts/make_figures.py' regenerates every figure as vector PDF from committed results."""
    r = subprocess.run([sys.executable, "scripts/make_figures.py"], cwd=ROOT, capture_output=True, text=True, timeout=1800)
    assert r.returncode == 0, r.stderr
    for f in FIGS:
        pdf = ROOT / "figures" / f"{f}.pdf"
        assert pdf.exists() and pdf.read_bytes()[:5] == b"%PDF-"

def test_T071_fonts_embedded():
    """T-071: pdffonts reports every font embedded (emb column = yes)."""
    for f in FIGS:
        must_read(ROOT / "figures" / f"{f}.pdf", binary=True)
        out = subprocess.run(["pdffonts", str(ROOT / "figures" / f"{f}.pdf")], capture_output=True, text=True).stdout.splitlines()[2:]
        assert out, f"no fonts listed for {f}"
        for line in out:
            cols = line.split()
            assert cols[-5] == "yes", line  # columns: name type encoding emb sub uni objnum gen

def test_T072_data_provenance():
    """T-072: figures/F-xxx.meta.json lists source result files whose current sha256 match; each is a valid provenance result."""
    from tvtorus.provenance import read_result
    for f in FIGS:
        meta = json.loads(must_read(ROOT / "figures" / f"{f}.meta.json"))
        assert meta["figure"] == f and meta["sources"]
        for src in meta["sources"]:
            p = ROOT / src["path"]
            assert hashlib.sha256(must_read(p, binary=True)).hexdigest() == src["sha256"]
            read_result(str(p))

@pytest.mark.manuscript
def test_T073_referenced_in_manuscript():
    """T-073: each figure is included and referenced in manuscript/main.tex."""
    tex = must_read(ROOT / "manuscript" / "main.tex")
    for f in FIGS:
        assert re.search(r"\\includegraphics(\[[^\]]*\])?\{[^}]*" + f + r"(\.pdf)?\}", tex)
        lab = "fig:" + f
        assert "\\label{" + lab + "}" in tex and "\\ref{" + lab + "}" in tex
