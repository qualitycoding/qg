import importlib.util
from pathlib import Path

_path = Path(__file__).resolve().parents[1] / "scripts" / "check_mv_proof.py"
_spec = importlib.util.spec_from_file_location("check_mv_proof", _path)
mv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mv)


def test_mv_section_3_algebra():
    for q in mv.QS:
        assert all(mv.run(4, q).values())
