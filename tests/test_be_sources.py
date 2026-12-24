"""The source-form check of BE-gauge.md (scripts/check_be_sources.py): identities hold and the three negative controls fail."""
import importlib.util
from pathlib import Path


def test_source_forms_hold_and_controls_fail():
    path = Path(__file__).resolve().parents[1] / "scripts" / "check_be_sources.py"
    spec = importlib.util.spec_from_file_location("check_be_sources", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    doc = mod.run(2)
    assert doc["all_ok"]
    for stats in doc["float_checks"]:
        controls = [v for key, v in stats["nonvacuity"].items() if key.startswith("negative_control")]
        assert len(controls) == 3
        assert min(controls) > 1e-3
