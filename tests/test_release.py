# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E, run v1tn-20261108T210247Z). Changes require TEST_CHALLENGE.md.
"""T-151..T-152: release package checks. Run by step S-114 after the human has reserved the DOI at gate G-002
(pytest -m release); they fail by design before that (placeholders), which is why they carry the 'release' marker and
are deselected by 'make test' via -m "not network and not release" (D-122). They are never skipped inside S-114."""
import json, re
import pytest
from conftest import ROOT, must_read

pytestmark = pytest.mark.release
DOI = r"10\.5281/zenodo\.\d{6,10}"


def test_T151_zenodo_metadata():
    """T-151 (CK-17, CK-31, A-108): release/zenodo_metadata.json names version 'v2', CC-BY-4.0 for text, both related
    records (isNewVersionOf ...773 and a relation to ...252), licence cc-by-4.0, publication_type preprint and the
    creator spelling of the existing records. (The notice metadata is checked inline in S-114 action 2, R-188.)"""
    md = json.loads(must_read(ROOT / "release" / "zenodo_metadata.json"))
    m = md.get("metadata", md)
    assert m["version"] == "v2"
    assert m["license"] == "cc-by-4.0"                                         # R-165
    assert m["publication_type"] == "preprint"                                 # R-183
    rel = {(r["relation"], r["identifier"]) for r in m["related_identifiers"]}
    assert ("isNewVersionOf", "10.5281/zenodo.20395773") in rel
    assert any(i == "10.5281/zenodo.20524252" for _, i in rel)
    assert [c["name"] for c in m["creators"]] == ["G.H.S.C. Research"]   # spelling of the existing records (R-189)


def test_T152_dois_filled():
    """T-152 (CK-32, referee P11): \\valZenodoDOI and \\valZenodoConceptDOI expand to DOIs; no placeholder words."""
    vals = must_read(ROOT / "manuscript" / "generated" / "values.tex")
    for macro in ("valZenodoDOI", "valZenodoConceptDOI"):
        m = re.search(r"\\newcommand\{\\" + macro + r"\}\{([^}]*)\}", vals)
        assert m and re.fullmatch(DOI, m.group(1).strip()), (macro, m and m.group(1))
    assert not re.search(r"to be filled|not assigned|not yet published|placeholder", vals, flags=re.I)


def test_T153_deposit_text():
    """T-153 (R-121): release/deposit_title.txt equals the PDF's Title metadata and metadata.title; it contains
    "(k+1)²"; title and release/deposit_description.html contain no LaTeX ('\\', '$', '{', '}') and none of the
    withdrawn phrases ("integer spectra", "(k + 1) (not")."""
    import subprocess
    title = must_read(ROOT / "release" / "deposit_title.txt").strip()
    desc = must_read(ROOT / "release" / "deposit_description.html")
    info = subprocess.run(["pdfinfo", str(ROOT / "manuscript" / "main.pdf")], capture_output=True, text=True, check=True).stdout
    pdf_title = re.search(r"^Title:\s+(.*)$", info, flags=re.M).group(1).strip()
    md = json.loads(must_read(ROOT / "release" / "zenodo_metadata.json"))
    assert title == pdf_title == md.get("metadata", md)["title"]
    assert "(k+1)²" in title
    assert "(k+1)²" in desc and "10.5281/zenodo.20395773" in desc and "10.5281/zenodo.20524252" in desc   # R-150
    assert "Claude" in desc and "not peer review" in desc                                                 # AI-use paragraph
    for t in (title, desc):
        for bad in ("\\", "$", "{", "}", "`", "^", "_", "integer spectra", "(k + 1) (not", "(k+1)2", "(k+1)^2"):
            assert bad not in t, bad
    tex = must_read(ROOT / "manuscript" / "main.tex")
    vals = must_read(ROOT / "manuscript" / "generated" / "values.tex")
    abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S).group(1)
    for m in sorted(set(re.findall(r"\\(val[A-Za-z]+)", abstract))):          # R-160: every macro's value survives
        v = re.search(r"\\newcommand\{\\" + m + r"\}\{([^}]*)\}", vals).group(1)
        assert v.replace("$", "").strip() in desc, m


def test_T155_repository_visibility_consistent():
    """T-155 (R-123): release/repo_visibility.txt is 'public' or 'private'; if private, neither main.tex nor the Zenodo
    metadata cites github.com/qualitycoding/qg."""
    vis = must_read(ROOT / "release" / "repo_visibility.txt").strip()
    assert vis in ("public", "private")
    if vis == "private":
        assert "github.com/qualitycoding/qg" not in must_read(ROOT / "manuscript" / "main.tex")
        assert "github.com/qualitycoding/qg" not in must_read(ROOT / "release" / "zenodo_metadata.json")
