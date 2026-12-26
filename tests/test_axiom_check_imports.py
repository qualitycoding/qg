"""Every module under Math/Proofs must be imported by Math/AxiomCheck.lean, or its axioms are not checked."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_axiom_check_imports_every_proof_module():
    text = (ROOT / "Math" / "AxiomCheck.lean").read_text(encoding="utf-8")
    imported = set(re.findall(r"^import Math\.Proofs\.([\w.]+)$", text, flags=re.M))
    base = ROOT / "Math" / "Proofs"
    present = {".".join(p.relative_to(base).with_suffix("").parts) for p in base.rglob("*.lean")}
    assert present
    assert imported == present
