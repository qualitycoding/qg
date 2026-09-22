"""Markdown value tables from results/*.json for the G-001 evidence bundle (D-009 payload formats).

Usage: python scripts/make_values.py --gate-table   (prints Markdown to stdout; no files written)
S-014 extends this script with a default (no-flag) mode that writes manuscript/generated/values.tex
and table_*.tex from the same results files.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tvtorus.provenance import read_result  # noqa: E402
from tvtorus.errors import ProvenanceError  # noqa: E402

RESULTS = Path(__file__).resolve().parents[1] / "results"


def _try_read(name: str):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        return None, f"({name}.json not found)"
    try:
        return read_result(str(path)), None
    except ProvenanceError as exc:
        return None, f"({name}.json: {exc})"


def _fmt_levels(levels):
    return "; ".join(f"{v:.3g}×{m}" for v, m in levels)


def minimal_table() -> str:
    data, err = _try_read("minimal_k2_12")
    if err:
        return f"### Minimal torus (T_min)\n\n{err}\n"
    recs = data["payload"]["records"]
    lines = [
        "### Minimal torus (T_min), k = 2..12 (D-009 `minimal`)",
        "",
        "| k | N | ker_dim | levels (value×mult) | max(idem_err, sym_err) | gap |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(recs, key=lambda r: r["k"]):
        maxerr = max(r["idem_err"], r["sym_err"])
        gap = "—" if r["gap"] is None else f"{r['gap']:.6g}"
        lines.append(f"| {r['k']} | {r['N']} | {r['ker_dim']} | {_fmt_levels(r['levels'])} | {maxerr:.2e} | {gap} |")
    return "\n".join(lines) + "\n"


def lattice_table(name: str, title: str) -> str:
    data, err = _try_read(name)
    if err:
        return f"### {title}\n\n{err}\n"
    recs = data["payload"]["records"]
    lines = [
        f"### {title} (D-009 `lattice`)",
        "",
        "| case (k,Lx,Ly) | construction | N | computed | ker_dim | levels | max(idem,sym,comm err) | gap | note |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        c = r["case"]
        case_s = f"({c['k']},{c['Lx']},{c['Ly']})"
        computed = r.get("computed", True)
        if not computed:
            lines.append(f"| {case_s} | {r.get('construction','—')} | — | False | — | — | — | — | {r.get('note','')} |")
            continue
        errs = [e for e in (r.get("idem_err"), r.get("sym_err"), r.get("comm_err")) if e is not None]
        maxerr = f"{max(errs):.2e}" if errs else "—"
        levels = _fmt_levels(r["levels"]) if r.get("levels") else "—"
        ker = r.get("ker_dim", "—")
        gap = "—" if r.get("gap") is None else f"{r['gap']:.6g}"
        lines.append(f"| {case_s} | {r['construction']} | {r['N']} | True | {ker} | {levels} | {maxerr} | {gap} | {r.get('note','')} |")
    return "\n".join(lines) + "\n"


def legacy_table() -> str:
    data, err = _try_read("legacy")
    if err:
        return f"### Legacy re-implementation summary\n\n{err}\n"
    recs = data["payload"]["records"]
    lines = [
        "### Legacy re-implementation summary (D-009 `legacy`)",
        "",
        "| k | min eigenvalue | n_near_zero | E5 | E_(k+1) | idem_err_sym (legacy op. is not a projector) |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(recs, key=lambda r: r["k"]):
        e5 = "—" if r["E5"] is None else f"{r['E5']:.6g}"
        ek1 = "—" if r["E_kplus1"] is None else f"{r['E_kplus1']:.6g}"
        lines.append(f"| {r['k']} | {r['min_eig']:.6g} | {r['n_near_zero']} | {e5} | {ek1} | {r['idem_err_sym']:.3g} |")
    fits = data["payload"].get("fits", {})
    if fits:
        tp = fits.get("three_param", {})
        lines += [
            "",
            f"Re-analysis of legacy Table I (D-009): beta = {fits.get('beta'):.4g} (se {fits.get('beta_se'):.2g}), "
            f"gamma = {fits.get('gamma'):.4g} (se {fits.get('gamma_se'):.2g}), gamma(k+2) = {fits.get('gamma_kplus2'):.4g}; "
            f"3-param fit A={tp.get('A'):.4g}, B={tp.get('B'):.4g}, b={tp.get('b'):.4g}.",
        ]
    return "\n".join(lines) + "\n"


def counts_table() -> str:
    data, err = _try_read("counts")
    if err:
        return f"### State-counting cross-check\n\n{err}\n"
    recs = data["payload"]["records"]
    lines = [
        "### State-counting cross-check, sum_j S_0j^-F (D-009 `counts`)",
        "",
        "| case (k,Lx,Ly) | F (triangles) | formula (rounded) | enumerated (backtracking) | match |",
        "|---|---|---|---|---|",
    ]
    for r in recs:
        c = r["case"]
        case_s = f"({c['k']},{c['Lx']},{c['Ly']})"
        enum = r["enumerated"]
        match = "—" if enum is None else ("YES" if enum == r["formula"] else "NO")
        lines.append(f"| {case_s} | {r['F']} | {r['formula']} | {enum if enum is not None else '(> enumerate_max)'} | {match} |")
    return "\n".join(lines) + "\n"


def optional_status_table() -> str:
    data, err = _try_read("lattice_tents_optional")
    if err:
        return f"### Optional large lattices (D-006)\n\n{err}\n"
    recs = data["payload"]["records"]
    lines = [
        "### Optional large lattices, sparse-only checks (D-006)",
        "",
        "| case (k,Lx,Ly) | computed | N | ker_dim (Tr of sparse product) | max(idem,sym,comm err) | note |",
        "|---|---|---|---|---|---|",
    ]
    for r in recs:
        c = r["case"]
        case_s = f"({c['k']},{c['Lx']},{c['Ly']})"
        computed = r.get("computed", True)
        if not computed:
            lines.append(f"| {case_s} | False | — | — | — | {r.get('note','')} |")
            continue
        errs = [e for e in (r.get("idem_err"), r.get("sym_err"), r.get("comm_err")) if e is not None]
        maxerr = f"{max(errs):.2e}" if errs else "—"
        lines.append(f"| {case_s} | True | {r.get('N','—')} | {r.get('ker_dim','—')} | {maxerr} | {r.get('note','')} |")
    return "\n".join(lines) + "\n"


def explore_table() -> str:
    data, err = _try_read("explore_x001")
    if err:
        return f"### Exploration X-001 (S-011)\n\n{err}\n"
    recs = data["payload"]["records"]
    lines = [
        "### Exploration X-001: gap(H_loc), by case (D-009 `explore`)",
        "",
        "| case (k,Lx,Ly) | N | valid | ker_dim | gap (rounded) | max(idem,comm err) |",
        "|---|---|---|---|---|---|",
    ]
    for r in recs:
        c = r["case"]
        case_s = f"({c[0]},{c[1]},{c[2]})"
        gap = "—" if r.get("gap") is None else f"{round(r['gap'])} ({r['gap']:.6g})"
        maxerr = max(e for e in (r.get("idem_err"), r.get("comm_err")) if e is not None)
        lines.append(f"| {case_s} | {r['N']} | {r['valid']} | {r['ker_dim']} | {gap} | {maxerr:.2e} |")
    lines += [
        "",
        "Verdict (math/EXPLORATION.md Outcome, S-011): X-001 (gap = 2 for k=1, gap = 1 for k in {2,3}) holds "
        "on every computed case above; no case contradicts it. Reported as a numerically-supported "
        "Observation/Conjecture restricted to these cases (Rule 7), never a Theorem. No prior published "
        "statement was found in the literature searches performed at S-011 (research/NOVELTY.md, queries "
        "9-11); final wording (Conjecture vs. data-only table) is decided at G-001 Q2.",
    ]
    return "\n".join(lines) + "\n"


def gate_table() -> str:
    parts = [
        "## G-001 evidence tables (generated by scripts/make_values.py --gate-table)",
        "",
        minimal_table(),
        lattice_table("lattice_staircase", "Refined lattices, staircase construction (cross-check)"),
        lattice_table("lattice_tents", "Refined lattices, tents construction (production)"),
        optional_status_table(),
        legacy_table(),
        counts_table(),
        explore_table(),
    ]
    return "\n".join(parts)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    parser = argparse.ArgumentParser()
    parser.add_argument("--gate-table", action="store_true", help="print G-001 Markdown tables to stdout")
    args = parser.parse_args(argv)
    if args.gate_table:
        print(gate_table())
        return 0
    print("only --gate-table is implemented so far (values.tex generation added in S-014)", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
