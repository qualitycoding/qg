# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E, run v1tn-20261108T210247Z). Changes require TEST_CHALLENGE.md.
"""T-140..T-150: the combined correction paper (manuscript/CHECKLIST.md CK-20..CK-30; OUTLINE run v1tn-20261108T210247Z).
Macro names are fixed in plan/DECISIONS.md D-121."""
import json, re, subprocess
import pytest
from conftest import ROOT, FIX, must_read

MS = ROOT / "manuscript"
pytestmark = pytest.mark.manuscript
NEW_MACROS = ["valEfKernelList", "valEfTwoKplusTwoKs", "valEfZeroKsixteen", "valEfNKsixteen", "valTVdimKsixteen",
              "valEfGapKsixteen", "valEfMaxInvolutionErr", "valEfMinSeparation", "valTNrowsReproduced", "valTNrowsTotal",
              "valTNbetaOwn", "valTNbetaOwnSE", "valTNrsqOwn", "valTNbetaRep", "valTNbetaRepSE", "valTNrsqRep",
              "valTNgammaSE", "valTNgammaOwn", "valVonePlegTraceKthree", "valVoneRatio", "valVoneRatioBound",
              "valVoneDinfCorrect", "valVoneDinfPrinted", "valVoneDinfLinear", "valVoneNegAlpha"]


def _tex():
    return must_read(MS / "main.tex")


def _flat(s):
    s = re.sub(r"(?<!\\)%.*", "", s)
    return re.sub(r"\s+", " ", s)


def test_T140_title_and_records():
    """T-140 (CK-20, CK-21, referee P1): the title no longer claims 'have integer spectra' and names the technical note;
    the abstract cites both records by DOI."""
    tex = _tex()
    title = _flat(re.search(r"\\title\{(.*?)\}\s*\\author", tex, flags=re.S).group(1))
    assert "integer spectra" not in title.lower()
    assert "technical note" in title.lower() and "(k+1)" in title.replace(" ", "")
    abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S).group(1)
    assert "10.5281/zenodo.20395773" in abstract and "10.5281/zenodo.20524252" in abstract


def test_T141_new_erratum_paragraphs():
    """T-141 (CK-22): \\paragraph{E5: ...}, E6 and E7 exist inside the Erratum section, each with a \\label{err:E5..7}."""
    tex = _tex()
    err = re.search(r"\\section\{Erratum\}(.*?)\\section\{", tex, flags=re.S)
    assert err
    for e in ("E5", "E6", "E7"):
        assert re.search(r"\\paragraph\{" + e + r":", err.group(1)), e
        assert "\\label{err:" + e + "}" in err.group(1), e


def test_T142_new_numbers_are_macros():
    """T-142 (CK-23, Rule 9): every D-121 macro is defined in generated/values.tex by make_values.py and used in main.tex."""
    gen = must_read(MS / "generated" / "values.tex")
    tex = _tex()
    for m in NEW_MACROS:
        assert re.search(r"\\newcommand\{\\" + m + r"\}", gen), m
        assert "\\" + m in tex, m


def test_T143_supplemental_material():
    """T-143 (CK-24, referee P3, P6): a Supplemental Material section exists with subsections for matrix elements
    (\\label{sm:matrix-elements}) and proofs (\\label{sm:proofs}); the matrix elements of P_T, P_v and F_x appear as
    displayed equations; at least five proof environments follow \\label{sm:proofs}."""
    tex = _tex()
    m = re.search(r"\\section\*?\{Supplemental Material\}(.*)", tex, flags=re.S)
    assert m
    sm = m.group(1)
    assert "\\label{sm:matrix-elements}" in sm and "\\label{sm:proofs}" in sm
    me = sm.split("\\label{sm:matrix-elements}", 1)[1].split("\\label{sm:proofs}", 1)[0]
    assert len(re.findall(r"\\begin\{(equation|align)\*?\}", me)) >= 3
    proofs = sm.split("\\label{sm:proofs}", 1)[1]
    assert len(re.findall(r"\\begin\{proof\}", proofs)) >= 5


def test_T144_note_claims_only_quoted():
    """T-144 (CK-25, Rule 9): the technical note's withdrawn phrases appear only inside legacyquote environments."""
    outside = re.sub(r"\\begin\{legacyquote\}.*?\\end\{legacyquote\}", "", _tex(), flags=re.S)
    flat = _flat(outside).lower()
    for phrase in ["parity-doubled", "parity doubled", "gap collapse", "existence of the gap is robust", "stiffness",
                   "1.44", "1.88", "universal continuum value", "topological vacuum manifold"]:
        assert phrase not in flat, phrase


def test_T145_m004_wording_matches_evidence_class():
    """T-145 (CK-26, referee P2, D-105): if math/EVIDENCE_LOG.md gives M-004 class 'cited', main.tex states it with a
    \\cite carrying a theorem locator (\\cite[Thm...]{...}); otherwise main.tex uses the fallback 'consistent with' wording
    and does not call it a theorem."""
    log = must_read(ROOT / "math" / "EVIDENCE_LOG.md")
    row = [l for l in log.splitlines() if l.startswith("| M-004 |")]
    assert len(row) == 1
    cls = row[0].split("|")[2].strip().lower()
    tex = _flat(_tex())
    if cls.startswith("cited"):
        assert re.search(r"\\cite\[(Thm|Theorem|Cor|Corollary|Prop)[^\]]*\]\{[^}]+\}", tex)
    else:
        assert "consistent with the Turaev" in tex


def test_T146_vidal_reference():
    """T-146 (CK-27, referee P5, D-113): no 'Vidal et al.'; if 'Vidal' appears, it is only via \\cite of a refs.bib entry
    whose note field records 'verified' and the date."""
    tex = _tex()
    assert "vidal et al" not in tex.lower()
    if "Vidal" in re.sub(r"\\cite\{[^}]*\}", "", tex):
        pytest.fail("Vidal named outside a citation")
    bib = must_read(MS / "refs.bib")
    for key in re.findall(r"@\w+\{(\w*[Vv]id\w*),", bib):
        entry = bib.split("{" + key + ",", 1)[1].split("\n@", 1)[0]
        assert re.search(r"note\s*=\s*\{[^}]*verified[^}]*20\d\d-\d\d-\d\d", entry), key


def test_T147_checksums_quoted():
    """T-147 (CK-28, referee P7): the md5 checksums of v1's paper.pdf and of the note's PDF appear verbatim."""
    inp = json.loads((FIX / "zenodo_inputs.json").read_text())
    tex = _tex()
    assert inp["v1_paper_pdf"]["md5"] in tex and inp["tn_pdf"]["md5"] in tex


def test_T148_ai_statement():
    """T-148 (CK-29, A-111): the Use of AI Tools section names Claude, says the referee simulation and the review were
    AI-generated and not peer review, and covers the technical-note analysis."""
    sec = re.search(r"\\section\*\{Use of AI Tools\}(.*?)\\section", _tex(), flags=re.S | re.I)
    assert sec
    s = _flat(sec.group(1)).lower()
    assert "claude" in s and "not peer review" in s and "technical note" in s


def test_T149_data_availability():
    """T-149 (CK-30): the availability section names both new result files and the note's record."""
    sec = re.search(r"\\section\*\{Code and Data Availability\}(.*?)\\section", _tex(), flags=re.S | re.I)
    assert sec
    s = sec.group(1)
    for x in ("edgeflip\\_k1\\_20.json", "legacy\\_edgeflip.json", "20524252"):
        assert x in s, x


def test_T150_pdf_text_clean():
    """T-150 (lesson L-20261009T193607Z): the built PDF's text has no TODO/DEBUG/FIXME/XXX/'??' markers and quotes the
    note's DOI."""
    pdf = MS / "build" / "main.pdf"
    must_read(pdf, binary=True)
    txt = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    for bad in ("TODO", "DEBUG", "FIXME", "XXX", "??"):
        assert bad not in txt, bad
    assert "20524252" in txt


def test_T154_pdf_strings_clean():
    """T-154 (R-121): the LaTeX log has no 'Token not allowed in a PDF string' warning (hyperref dropped characters)."""
    log = must_read(MS / "build" / "main.log")
    assert "Token not allowed in a PDF string" not in log


def test_T156_cited_paths_exist_in_archive():
    """T-156 (R-125; narrowed after the post-pre-mortem cold read): every path quoted in main.tex inside \\texttt{...}
    that starts with a top-level directory of this repository (results/, research/, math/, manuscript/, history/,
    tests/, src/, scripts/, tools/, configs/, release/, figures/, review/) and contains no glob character exists and is
    not export-ignored, so the deposited archive contains it. Legacy-repository file names, URLs and dates are not
    repository paths and are not checked."""
    tex = _tex()
    ign = []
    ga = ROOT / ".gitattributes"
    if ga.exists():
        ign = [l.split()[0].rstrip("/*") for l in ga.read_text().splitlines() if "export-ignore" in l]
    for raw in re.findall(r"\\texttt\{([^}]*)\}", tex):
        p = raw.replace("\\_", "_").strip()
        tops = ("results/", "research/", "math/", "manuscript/", "history/", "tests/", "src/", "scripts/", "tools/",
                "configs/", "release/", "figures/", "review/")
        if " " in p or not p.startswith(tops) or any(c in p for c in "*?[]"):
            continue
        assert (ROOT / p).exists(), p
        assert not any(p == i or p.startswith(i + "/") for i in ign), p


def test_T157_bound_macros_safe_direction():
    """T-157 (R-129, lesson L-20261009T193609Z): \\valEfMaxInvolutionErr is >= every involution_err and
    \\valEfMinSeparation is <= every separation in results/edgeflip_k1_20.json."""
    gen = must_read(MS / "generated" / "values.tex")
    def val(m):
        t = re.search(r"\\newcommand\{\\" + m + r"\}\{([^}]*)\}", gen).group(1)
        t = t.replace("\\times", "x").replace("$", "").replace(" ", "")
        mm = re.fullmatch(r"([0-9.]+)(?:x10\^\{?(-?\d+)\}?)?", t) or re.fullmatch(r"([0-9.]+)e(-?\d+)", t)
        assert mm, t
        return float(mm.group(1)) * (10 ** int(mm.group(2)) if mm.group(2) else 1)
    recs = json.loads(must_read(ROOT / "results" / "edgeflip_k1_20.json"))["payload"]["records"]
    assert val("valEfMaxInvolutionErr") >= max(r["involution_err"] for r in recs)
    assert val("valEfMinSeparation") <= min(r["separation"] for r in recs)


def test_T231_e5_commutator_macros():
    """T-231 (R-141, R-147, M-019): \\valEfMinCommFcLegacy <= min over 3 <= k <= 13 of the legacy F_c commutator;
    \\valEfMaxCommDc >= every D_c commutator and every legacy F_a, F_b commutator (k <= 13); \\valGaugeMaxResidual >=
    max_residual when the gauge check was computed; the four E5 macros are used in main.tex."""
    gen = must_read(MS / "generated" / "values.tex")
    def raw(m):
        return re.search(r"\\newcommand\{\\" + m + r"\}\{([^}]*)\}", gen).group(1)
    def num(t):
        t = t.replace("\\times", "x").replace("$", "").replace(" ", "")
        mm = re.fullmatch(r"([0-9.]+)(?:x10\^\{?(-?\d+)\}?)?", t) or re.fullmatch(r"([0-9.]+)e(-?\d+)", t)
        assert mm, t
        return float(mm.group(1)) * (10 ** int(mm.group(2)) if mm.group(2) else 1)
    recs = {r["k"]: r for r in json.loads(must_read(ROOT / "results" / "edgeflip_k1_20.json"))["payload"]["records"]}
    legacy_c = [recs[k]["tv"]["commutator_F_P"]["c"] for k in range(3, 14)]
    bounded = [recs[k]["tv_dc"]["commutator_F_P"][x] for k in range(1, 14) for x in "abc"]
    bounded += [recs[k]["tv"]["commutator_F_P"][x] for k in range(1, 14) for x in "ab"]
    assert num(raw("valEfMinCommFcLegacy")) <= min(legacy_c)
    assert num(raw("valEfMaxCommDc")) >= max(bounded)
    g = json.loads(must_read(ROOT / "results" / "gauge_t2x2_k2.json"))["payload"]
    if g.get("computed"):
        assert num(raw("valGaugeMaxResidual")) >= g["max_residual"]
    tex = _tex()
    for m in ("valEfMinCommFcLegacy", "valEfMaxCommDc", "valEfKerTVDcList", "valEfKerTVLegacyList"):
        assert "\\" + m in tex, m
