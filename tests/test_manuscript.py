# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-080..T-090: manuscript (manuscript/CHECKLIST.md, OUTLINE.md). Build dir: manuscript/build."""
import json, re, subprocess, pathlib
import pytest
from conftest import ROOT, must_read
pytestmark = pytest.mark.manuscript
MS = ROOT / "manuscript"
BUILD = MS / "build"

def _build():
    BUILD.mkdir(exist_ok=True)
    return subprocess.run(["latexmk", "-pdf", "-halt-on-error", "-interaction=nonstopmode", f"-outdir={BUILD}", "main.tex"], cwd=MS, capture_output=True, text=True, timeout=600)

def test_T080_builds():
    """T-080: latexmk build succeeds."""
    must_read(MS / "main.tex")
    r = _build()
    assert r.returncode == 0, r.stdout[-3000:]
    assert (BUILD / "main.pdf").exists()

def test_T081_log_clean():
    """T-081: no undefined references/citations, no multiply defined labels."""
    log = must_read(BUILD / "main.log")
    for pat in [r"undefined references", r"Citation .* undefined", r"Reference .* undefined", r"multiply defined"]:
        assert not re.search(pat, log), pat

def test_T082_chktex():
    """T-082: chktex with the agreed suppressions (-n1 -n8 -n24 -n36) reports zero warnings on main.tex."""
    must_read(MS / "main.tex")
    r = subprocess.run(["chktex", "-q", "-n1", "-n8", "-n24", "-n36", "main.tex"], cwd=MS, capture_output=True, text=True)
    assert r.stdout.strip() == "", r.stdout

@pytest.mark.network
def test_T083_dois_resolve():
    """T-083: every doi field in refs.bib resolves (HTTP HEAD/GET to https://doi.org/<doi> returns < 400 after redirects)."""
    import urllib.request
    bib = must_read(MS / "refs.bib")
    dois = re.findall(r"doi\s*=\s*[{\"]([^}\"]+)[}\"]", bib, flags=re.I)
    assert dois
    for d in dois:
        req = urllib.request.Request("https://doi.org/" + d, method="HEAD", headers={"User-Agent": "tvtorus-doi-check"})
        try:
            code = urllib.request.urlopen(req, timeout=30).status
        except urllib.error.HTTPError as e:
            code = e.code if e.code not in (403, 405) else 200  # publisher blocks HEAD/robots: DOI registered (doi.org answered)
        assert code < 400, d

def test_T084_figure_refs_resolve():
    """T-084: every \\includegraphics target is figures/F-xxx.pdf that exists."""
    tex = must_read(MS / "main.tex")
    targets = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", tex)
    assert targets
    for t in targets:
        m = re.search(r"F-\d{3}", t); assert m, t
        assert (ROOT / "figures" / (m.group(0) + ".pdf")).exists()

def test_T085_no_hand_typed_numbers_in_results():
    """T-085: between %BEGIN-RESULTS and %END-RESULTS, numerals appear only via \\val... macros from generated/values.tex (allowlist: integers 0-12 used as k labels/section refs)."""
    tex = must_read(MS / "main.tex")
    blocks = re.findall(r"%BEGIN-RESULTS(.*?)%END-RESULTS", tex, flags=re.S)
    assert blocks
    for b in blocks:
        b = re.sub(r"\\(ref|label|cite|eqref|includegraphics)(\[[^\]]*\])?\{[^}]*\}", "", b)
        b = re.sub(r"%.*", "", b)
        for num in re.findall(r"(?<![A-Za-z\\])\d+(?:\.\d+)?", b):
            assert re.fullmatch(r"(?:[0-9]|1[0-2])", num), f"hand-typed number {num!r} in results block"

def test_T086_checklist():
    """T-086: automated CHECKLIST items CK-01..CK-14 (see manuscript/CHECKLIST.md)."""
    tex = must_read(MS / "main.tex")
    low = tex.lower()
    m_abs = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S)
    assert m_abs, "no abstract"
    abstract = m_abs.group(1)
    assert len(" ".join(abstract.split())) <= 1920                                    # CK-01 arXiv abstract limit
    assert "\\section*{data availability}" in low or "\\section*{code and data availability}" in low  # CK-02
    assert "\\section*{use of ai tools}" in low                                        # CK-03
    assert "\\section*{competing interests}" in low                                    # CK-04
    assert "10.5281/zenodo.20395773" in tex                                             # CK-05 corrected record cited
    assert "withdraw" in low                                                           # CK-06 explicit withdrawal
    assert "\\section{erratum" in low or "\\section{correction" in low                 # CK-07
    assert "g. h. s. c. research" in low                                               # CK-08 byline (A-006)
    assert "cc-by-4.0" in low or "cc by 4.0" in low                                    # CK-09 text licence
    assert "mit" in low                                                                # CK-10 code licence mentioned
    assert "codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo" in tex                   # CK-11 legacy code identified
    assert "no novelty" in low or "not claim novelty" in low or "does not claim novelty" in low  # CK-12
    must_read(BUILD / "main.pdf", binary=True)
    pdfinfo = subprocess.run(["pdfinfo", str(BUILD / "main.pdf")], capture_output=True, text=True).stdout
    assert re.search(r"Author:\s+G\. H\. S\. C\. Research", pdfinfo)                   # CK-13 PDF metadata author
    pages = int(re.search(r"Pages:\s+(\d+)", pdfinfo).group(1)); assert pages <= 20    # CK-14 length

def test_T087_notation_lint():
    """T-087: symbols fixed in math/NOTATION.md are not redefined: no \\renewcommand, and macros \\qint,\\Dtot,\\Hmin,\\Hloc defined exactly once in preamble.tex."""
    tex = must_read(MS / "main.tex") + must_read(MS / "preamble.tex")
    assert "\\renewcommand" not in tex
    for m in ["qint", "Dtot", "Hmin", "Hloc"]:
        assert len(re.findall(r"\\newcommand\{\\" + m + r"\}", tex)) == 1, m

def test_T088_values_generated():
    """T-088: generated/values.tex is byte-identical to a fresh 'python scripts/make_values.py --stdout' and every \\val macro used in main.tex is defined there."""
    import sys
    r = subprocess.run([sys.executable, "scripts/make_values.py", "--stdout"], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr
    gen = must_read(MS / "generated" / "values.tex")
    assert r.stdout == gen
    defined = set(re.findall(r"\\newcommand\{\\(val[A-Za-z]+)\}", gen))
    used = set(re.findall(r"\\(val[A-Za-z]+)", must_read(MS / "main.tex")))
    assert used and used <= defined

def test_T090_no_withdrawn_claims_asserted():
    """T-090 (integrity): withdrawn legacy phrases occur only inside erratum quotation environments (\\begin{legacyquote}...\\end{legacyquote})."""
    tex = must_read(MS / "main.tex")
    outside = re.sub(r"\\begin\{legacyquote\}.*?\\end\{legacyquote\}", "", tex, flags=re.S)
    for phrase in ["0.895", "IR-regulated", "curvature-induced gap", "breathing mode", "topological condensate", "k+1)-fold", "(k+1)-fold"]:
        assert phrase not in outside, phrase
