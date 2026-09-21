"""Command line: python -m tvtorus run --config CFG.json --out RESULT.json [--resume] [--max-steps N] [--mark-not-computed]
--mark-not-computed: write RESULT.json keeping completed records from RESULT.json.partial.json and adding
{computed: false, note: "not computed (budget)"} records for the remaining cases (lattice task only).
Config schema (D-009). Exit codes: 0 ok; 2 config error (message on stderr starting 'config error:');
3 resource limit; 4 interrupted by --max-steps (partial state saved to RESULT.json.partial.json)."""
from __future__ import annotations

def main(argv=None) -> int:
    raise NotImplementedError("S-007")
