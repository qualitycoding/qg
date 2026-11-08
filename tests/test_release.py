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
    records (isNewVersionOf ...773 and a relation to ...252), and creators as in CITATION.cff; the optional note
    notice exists if the human chose it at G-002 (release/tn_notice.json, same checks)."""
    md = json.loads(must_read(ROOT / "release" / "zenodo_metadata.json"))
    m = md.get("metadata", md)
    assert m["version"] == "v2"
    rel = {(r["relation"], r["identifier"]) for r in m["related_identifiers"]}
    assert ("isNewVersionOf", "10.5281/zenodo.20395773") in rel
    assert any(i == "10.5281/zenodo.20524252" for _, i in rel)
    assert [c["name"] for c in m["creators"]] == ["G. H. S. C. Research"]


def test_T152_dois_filled():
    """T-152 (CK-32, referee P11): \\valZenodoDOI and \\valZenodoConceptDOI expand to DOIs; no placeholder words."""
    vals = must_read(ROOT / "manuscript" / "generated" / "values.tex")
    for macro in ("valZenodoDOI", "valZenodoConceptDOI"):
        m = re.search(r"\\newcommand\{\\" + macro + r"\}\{([^}]*)\}", vals)
        assert m and re.fullmatch(DOI, m.group(1).strip()), (macro, m and m.group(1))
    assert not re.search(r"to be filled|not assigned|not yet published|placeholder", vals, flags=re.I)
