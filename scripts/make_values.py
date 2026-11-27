"""Value/table generation from results/*.json (D-009 payload formats).

Usage:
  python scripts/make_values.py --gate-table   prints Markdown G-001 evidence tables to stdout (S-009); no files written.
  python scripts/make_values.py --stdout       prints manuscript/generated/values.tex content to stdout; no files written
                                                (used by T-088 to check byte-identity).
  python scripts/make_values.py                (S-014, default) writes manuscript/generated/values.tex and
                                                manuscript/generated/table_*.tex from results/*.json and release/*.txt.

D-015: only this script writes manuscript/generated/*.tex. All numbers are derived from results/*.json via
tvtorus.provenance.read_result -- never hand-typed -- so the output is reproducible from the released code
(D-025) and deterministic (same results/*.json + release/*.txt -> byte-identical output, T-088).
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tvtorus.provenance import read_result  # noqa: E402
from tvtorus.errors import ProvenanceError  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
RELEASE = ROOT / "release"
GENERATED = ROOT / "manuscript" / "generated"
TAU_NUM = 1e-10  # NOTATION.md tau_num; matches tests/conftest.py TAU_NUM
TAU_DEG = 1e-8  # NOTATION.md tau_deg (gap degeneracy threshold); matches src/tvtorus/cli.py's hard-coded 1e-8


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


def edgeflip_table() -> str:
    data, err = _try_read("edgeflip_k1_20")
    if err:
        return f"### Edge-Flip operator H_TN\n\n{err}\n"
    lines = [
        "### Edge-Flip operator H_TN of the technical note, k = 1..20 (D-120 `edgeflip`)",
        "",
        "| k | N | z(k) = dim ker | 2(k+1) | separation | gap_TN | multiplicity | dim(ker ∩ im P_min) legacy / D_c |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(data["payload"]["records"], key=lambda r: r["k"]):
        tv, dc = r.get("tv"), r.get("tv_dc")
        ov = f"{tv['dim_kernel_in_tv']} / {dc['dim_kernel_in_tv']}" if tv and dc else "—"
        lines.append(f"| {r['k']} | {r['N']} | {r['ker_dim']} | {2 * (r['k'] + 1)} | {r['separation']:.3g} | "
                     f"{r['gap']:.6f} | {r['gap_mult']} | {ov} |")
    return "\n".join(lines) + "\n"


def legacy_edgeflip_table() -> str:
    data, err = _try_read("legacy_edgeflip")
    if err:
        return f"### Legacy Edge-Flip reproduction\n\n{err}\n"
    lines = [
        "### Technical note Table 1: printed vs the published script (D-120 `legacy_edgeflip`)",
        "",
        "| k | printed zero modes | script zero modes (eig < 1e-7) | printed gap | script gap | reproduced |",
        "|---|---|---|---|---|---|",
    ]
    for r in data["payload"]["table_1_comparison"]:
        lines.append(f"| {r['k']} | {r['printed_zero_modes']} | {r['script_zero_modes_1e-7']} | {r['printed_gap']} | "
                     f"{r['script_gap_first_above_1e-5']:.6f} | {r['reproduced']} |")
    return "\n".join(lines) + "\n"


def gauge_table() -> str:
    data, err = _try_read("gauge_t2x2_k2")
    if err:
        return f"### Gauge check (staircase vs tents, T_2x2)\n\n{err}\n"
    p = data["payload"]
    k1 = p.get("k1_check", {})
    if p["computed"]:
        out = f"computed: max_residual {p['max_residual']:.3e}, components {p['components']}, agree {p['agree']}"
    else:
        out = f"not computed ({p['reason']}); extrapolated cost {p['estimate']['cpu_s']:.3g} CPU-s"
    return (f"### Gauge check (staircase vs tents, T_2x2, k = 2; D-112)\n\n{out}. "
            f"k = 1 sanity check: max residual {k1.get('max_residual', float('nan')):.2e}, components {k1.get('components')}.\n")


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
        edgeflip_table(),
        legacy_edgeflip_table(),
        gauge_table(),
    ]
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# S-014: manuscript/generated/values.tex and table_*.tex.
# ---------------------------------------------------------------------------


def _g(x: float, sig: int = 4) -> str:
    """%.{sig}g formatting, e.g. _g(0.79020045..., 4) -> '0.7902'."""
    return f"{x:.{sig}g}"


def _sci(x: float, sig: int = 2, round_up: bool = False, force_mantissa: bool = False) -> str:
    """LaTeX scientific notation, e.g. _sci(1.4082e-15) -> '1.4\\times 10^{-15}'. x=0 -> '0'.

    round_up (REFEREE-sim.md R2.12): for a value used as an upper bound ("within X" / "at most X"),
    round the mantissa UP rather than to nearest, so the printed bound is never smaller than the true
    value (round-to-nearest could otherwise round e.g. 1.665 down to 1.6, making a printed "within
    1.6e-15" claim false when the true value is 1.665e-15). When round_up is set, also never collapse
    to a bare power of ten (REFEREE-sim.md R2.13/N5): always show the mantissa explicitly, so a bound
    that happens to round near a power of ten is not misread as an exact order-of-magnitude value.

    force_mantissa: same "always show the mantissa" display behaviour as round_up, without changing
    the rounding direction (for a value like a minimum observed |E| where rounding up would misleadingly
    overstate how far from zero it is; only the bare-power notation, not the rounding, is the issue)."""
    if x == 0:
        return "0"
    sign = "-" if x < 0 else ""
    ax = abs(x)
    exp = math.floor(math.log10(ax))
    mantissa = ax / (10.0**exp)
    if round_up:
        factor = 10 ** (sig - 1)
        # tiny epsilon guards against float noise pushing an exact value up unnecessarily
        mantissa = math.ceil(mantissa * factor - 1e-9) / factor
    else:
        mantissa = round(mantissa, sig - 1)
    if mantissa >= 10:
        mantissa /= 10.0
        exp += 1
    if mantissa == 1.0 and not round_up and not force_mantissa:
        return f"{sign}10^{{{exp}}}"
    return f"{sign}{mantissa:.{sig - 1}f}\\times 10^{{{exp}}}"


_TEX_SPECIAL = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def _tex_escape(text: str) -> str:
    """Escape LaTeX-special characters so free text (release DOI files, fallback notes) is safe to
    emit as a \\newcommand body used in running text -- e.g. an unresolved DOI note containing
    underscores (ZENODO_TOKEN) must not be interpreted as a math subscript outside math mode."""
    return "".join(_TEX_SPECIAL.get(ch, ch) for ch in text)


def _read_release_text(name: str, fallback: str) -> str:
    """Read release/<name> if present (else use fallback), stripped and with any trailing sentence-ending
    period removed so the manuscript can safely append its own controlled punctuation after the macro
    (T-090/T-085-safe: this never touches the withdrawn-phrase or hand-typed-number content, only DOI notes)."""
    path = RELEASE / name
    text = path.read_text().strip() if path.exists() else ""
    text = text if text else fallback
    text = text.rstrip(".")
    return _tex_escape(text)


def _floor_sig(x: float, sig: int = 2) -> str:
    """Plain decimal of x rounded DOWN to `sig` significant figures (a lower bound that is never above x)."""
    if x <= 0:
        return "0"
    exp = math.floor(math.log10(x))
    factor = 10.0 ** (sig - 1 - exp)
    v = math.floor(x * factor) / factor
    return f"{v:.{max(0, sig - 1 - exp)}f}"


def _sci_floor(x: float, sig: int = 1) -> str:
    """LaTeX scientific notation rounded DOWN (for a printed lower bound, e.g. a minimum separation)."""
    exp = math.floor(math.log10(x))
    m = math.floor(x / 10.0**exp * 10 ** (sig - 1)) / 10 ** (sig - 1)
    return f"{m:.{sig - 1}f}\\times 10^{{{exp}}}"


def _edgeflip_macros() -> list:
    """D-121 macros for the Edge-Flip / technical-note / v1 three-point parts (S-111)."""
    import json as _json
    from tvtorus.edgeflip import ols_loglog, three_point_continuum
    from tvtorus.legacy import legacy_scaling_fits

    ef, err = _try_read("edgeflip_k1_20")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    le, err = _try_read("legacy_edgeflip")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    leg, err = _try_read("legacy")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    cnt, err = _try_read("counts")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    gg, err = _try_read("gauge_t2x2_k2")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    fx = _json.loads((ROOT / "tests" / "fixtures" / "tn_published.json").read_text())
    pub = _json.loads((ROOT / "tests" / "fixtures" / "legacy_published.json").read_text())

    ef_list = ef["payload"]["records"]
    if len({r["k"] for r in ef_list}) != len(ef_list):
        raise SystemExit("make_values.py: duplicate k in results/edgeflip_k1_20.json")
    recs = {r["k"]: r for r in ef_list}
    z = [recs[k]["ker_dim"] for k in sorted(recs)]
    two = [k for k in sorted(recs) if recs[k]["ker_dim"] == 2 * (k + 1)]
    r16 = recs[16]
    t1 = fx["table_1"]
    cmp_rows = le["payload"]["table_1_comparison"]
    ks = [r["k"] for r in t1]
    own = ols_loglog(ks, [r["gap"] for r in t1])
    rep = ols_loglog(ks, [recs[k]["gap"] for k in ks])
    fits = legacy_scaling_fits(ks, [r["gap"] for r in t1])
    finite_sep = [r["separation"] for r in recs.values() if math.isfinite(r["separation"])]
    k3 = next(r for r in leg["payload"]["records"] if r["k"] == 3)
    t2 = pub["table_II"]
    D = [r["delta_num"] for r in t2]

    def dinf(V, positive=True):
        sols = three_point_continuum(V, D)["solutions"]
        sel = [x for x in sols if (x["alpha"] > 0) == positive]
        assert len(sel) == 1, (V, sols)
        return sel[0]
    cf = {(r["case"]["Lx"], r["case"]["Ly"]): r["formula"] for r in cnt["payload"]["records"] if r["case"]["k"] == 3}
    vcorrect = [cf[(1, 1)], cf[(2, 2)], cf[(3, 2)]]
    pv = three_point_continuum([1, 4, 6], D)
    neg = [x for x in pv["solutions"] if x["alpha"] < 0]
    assert len(neg) == 1
    legacy_c = [recs[k]["tv"]["commutator_F_P"]["c"] for k in range(3, 14)]
    bounded = [recs[k]["tv_dc"]["commutator_F_P"][x] for k in range(1, 14) for x in "abc"]
    bounded += [recs[k]["tv"]["commutator_F_P"][x] for k in range(1, 14) for x in "ab"]
    g = gg["payload"]
    gauge = _sci(g["max_residual"], 1, round_up=True) if g.get("computed") else "not computed"
    return [
        ("valEfKernelList", ", ".join(str(v) for v in z)),
        ("valEfTwoKplusTwoKs", " and ".join(str(k) for k in two)),
        ("valEfZeroKsixteen", str(r16["ker_dim"])),
        ("valEfNKsixteen", str(r16["N"])),
        ("valTVdimKsixteen", str((16 + 1) ** 2)),
        ("valEfGapKsixteen", f"{r16['gap']:.6f}"),
        ("valEfMaxInvolutionErr", _sci(max(r["involution_err"] for r in recs.values()), 1, round_up=True)),
        ("valEfMinSeparation", _sci_floor(min(finite_sep), 1)),
        ("valTNrowsReproduced", str(sum(1 for r in cmp_rows if r["reproduced"]))),
        ("valTNrowsTotal", str(len(cmp_rows))),
        ("valTNbetaOwn", f"{own['beta']:.3f}"),
        ("valTNbetaOwnSE", f"{own['beta_se']:.3f}"),
        ("valTNrsqOwn", f"{own['r2']:.3f}"),
        ("valTNbetaRep", f"{rep['beta']:.3f}"),
        ("valTNbetaRepSE", f"{rep['beta_se']:.3f}"),
        ("valTNrsqRep", f"{rep['r2']:.3f}"),
        ("valTNgammaSE", f"{fits['gamma_se']:.3f}"),
        ("valTNgammaOwn", f"{fits['gamma']:.3f}"),
        ("valVonePlegTraceKthree", f"{k3['N'] - sum(k3['eigenvalues_sym']):.4f}" if 'N' in k3 else f"{len(k3['eigenvalues_sym']) - sum(k3['eigenvalues_sym']):.4f}"),
        ("valVoneRatio", f"{pv['ratio']:.4f}"),
        ("valVoneRatioBound", f"{pv['ratio_bounds'][0]:.4f}"),
        ("valVoneDinfCorrect", f"{dinf(vcorrect)['D_inf']:.4f}"),
        ("valVoneDinfPrinted", f"{dinf([r['N'] for r in t2])['D_inf']:.4f}"),
        ("valVoneDinfLinear", f"{dinf([1, 2, 3])['D_inf']:.3f}"),
        ("valVoneNegAlpha", f"{neg[0]['alpha']:.4f}"),
        ("valEfKerTVLegacyList", ", ".join(str(recs[k]["tv"]["dim_kernel_in_tv"]) for k in range(1, 14))),
        ("valEfKerTVDcList", ", ".join(str(recs[k]["tv_dc"]["dim_kernel_in_tv"]) for k in range(1, 14))),
        ("valEfMinCommFcLegacy", _floor_sig(min(legacy_c), 2)),
        ("valEfMaxCommDc", _sci(max(bounded), 1, round_up=True)),
        ("valGaugeMaxResidual", gauge),
        ("valGaugeKoneResidual", _sci(g["k1_check"]["max_residual"], 1, round_up=True)),
        ("valGaugeKoneComponents", str(g["k1_check"]["components"])),
        ("valEfMaxLegacyHDiff", _sci(max(r["H_max_abs_diff_vs_tvtorus"] for r in le["payload"]["records"]), 1, round_up=True)),
        ("valEfMinKernelResidual", _floor_sig(min(recs[k][b]["max_kernel_residual"] for k in range(2, 14) for b in ("tv", "tv_dc")), 2)),
        ("valTNprintedBeta", f"{fx['claimed_beta']:.2f}"),
        ("valTNprintedBetaErr", f"{fx['claimed_beta_err']:.2f}"),
        ("valTNprintedRsq", f"{fx['claimed_r2']:.3f}"),
        ("valTNprintedGamma", f"{fx['claimed_gamma']:.2f}"),
        ("valTNprintedGammaErr", f"{fx['claimed_gamma_err']:.2f}"),
        ("valTNprintedParent", f"{fx['claimed_parent_gamma']:.2f}"),
    ]


def table_edgeflip_tex() -> str:
    import json as _json
    data, err = _try_read("edgeflip_k1_20")
    if err:
        raise SystemExit(f"table_edgeflip: {err}")
    fx = _json.loads((ROOT / "tests" / "fixtures" / "tn_published.json").read_text())
    printed = {r["k"]: r for r in fx["table_1"]}
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015). Source: results/edgeflip_k1_20.json; printed values: tests/fixtures/tn_published.json.",
        "{\\small",
        "\\begin{tabular}{rrrrrrr}",
        "\\toprule",
        "$k$ & $N$ & $z(k)$ & $\\mathrm{gap}_{\\mathrm{TN}}(k)$ & mult. & note: zero modes & note: gap \\\\",
        "\\midrule",
    ]
    for r in sorted(data["payload"]["records"], key=lambda r: r["k"]):
        p = printed.get(r["k"])
        note = f"{p['zero_modes']} & {p['gap']:.6f}" if p else "--- & ---"
        lines.append(f"{r['k']} & {r['N']} & {r['ker_dim']} & {r['gap']:.6f} & {r['gap_mult']} & {note} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "}"]
    return "\n".join(lines) + "\n"


def compute_macros() -> list[tuple[str, str]]:
    """Return [(macro_name, latex_value), ...] sorted by macro_name (D-015 macro list).
    Every value is derived only from results/*.json (via read_result) and release/*.txt -- never hand-typed."""
    minimal, err = _try_read("minimal_k2_12")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    legacy, err = _try_read("legacy")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    counts, err = _try_read("counts")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")

    staircase, err = _try_read("lattice_staircase")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    tents, err = _try_read("lattice_tents")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")

    min_recs = minimal["payload"]["records"]
    leg_recs = legacy["payload"]["records"]
    count_recs = counts["payload"]["records"]
    fits = legacy["payload"].get("fits", {})
    tp = fits.get("three_param", {})
    published = legacy["payload"].get("published", {})
    # v1's 6j_table_k4.json as archived in results/legacy.json (E4): entries 0 and 2 are the
    # {0 0 0; 1 1 1} and {1 1 1; 1 1 1} values quoted in the erratum.
    sixj_file = legacy["payload"].get("json_table_check", {}).get("symbols", [])
    sixj_file_a = sixj_file[0]["val"] if len(sixj_file) > 2 else None
    sixj_file_b = sixj_file[2]["val"] if len(sixj_file) > 2 else None
    lattice_recs = [r for r in staircase["payload"]["records"] if r.get("computed", True)] + [
        r for r in tents["payload"]["records"] if r.get("computed", True)
    ]

    max_idem_err_min = max(r["idem_err"] for r in min_recs)
    max_sym_err_min = max(r["sym_err"] for r in min_recs)
    # REVIEW-wording.md Issue 9: Observation 1 covers T_min AND every refined lattice, so the quoted
    # error bound must be the max over all of them, not just T_min (valMaxIdemErrMin/valMaxSymErrMin,
    # kept above for the T_min-only table caption).
    max_idem_err_all = max([r["idem_err"] for r in min_recs] + [r["idem_err"] for r in lattice_recs])
    max_sym_err_all = max([r["sym_err"] for r in min_recs] + [r["sym_err"] for r in lattice_recs])
    # REVIEW-wording.md Issue 1: use the raw per-eigenvalue deviation, not the clustered "levels" means
    # (averaging within a cluster of near-equal eigenvalues cancels sign and understates the true
    # worst-case deviation from {0,1} by roughly a factor of the cluster size's sqrt).
    max_dev_spec = max(max(min(abs(e), abs(e - 1)) for e in r["eigenvalues"]) for r in min_recs)

    explore, err = _try_read("explore_x001")
    if err:
        raise SystemExit(f"make_values.py: cannot compute macros: {err}")
    explore_recs = explore["payload"]["records"]
    # REVIEW-wording.md Issue 7 (R-046): Conjecture 1's observed gap values as macros, not hand-typed.
    # Asserts the uniformity Conjecture 1 claims (gap=2 at k=1, gap=1 at k in {2,3}) rather than silently
    # printing a value that could later disagree with a re-run of explore_x001.json.
    gaps_k1 = [round(r["gap"]) for r in explore_recs if r["case"][0] == 1]
    gaps_k23 = [round(r["gap"]) for r in explore_recs if r["case"][0] in (2, 3)]
    assert gaps_k1 and set(gaps_k1) == {2}, f"Conjecture 1 k=1 gaps not uniformly 2: {gaps_k1}"
    assert gaps_k23 and set(gaps_k23) == {1}, f"Conjecture 1 k in {{2,3}} gaps not uniformly 1: {gaps_k23}"
    gap_k1 = gaps_k1[0]
    gap_k23 = gaps_k23[0]

    # REFEREE-sim.md R1.5: first-excited-level multiplicities (second entry of "levels") for the
    # anyon-counting heuristic remark, one macro per (k,Lx,Ly) case, R-046-safe (not hand-typed).
    def _mult(case):
        r = next(r for r in explore_recs if tuple(r["case"]) == case)
        return round(r["levels"][1][1])

    mult_1_22 = _mult((1, 2, 2))
    mult_1_33 = _mult((1, 3, 3))
    mult_1_32 = _mult((1, 3, 2))
    mult_2_22 = _mult((2, 2, 2))
    mult_3_22 = _mult((3, 2, 2))
    mult_2_32 = _mult((2, 3, 2))

    leg_min_eigs = [r["min_eig"] for r in leg_recs]
    legacy_min_eig_max = max(leg_min_eigs)  # least-negative min eigenvalue over k=3..12: still < 0 (M-006)
    leg_min_abs = [min(abs(e) for e in r["eigenvalues_sym"]) for r in leg_recs]
    legacy_min_abs_e = min(leg_min_abs)  # smallest |E| over k=3..12: > 0, so no zero modes (M-006)
    # REFEREE-sim.md R2.3: P_leg's own asymmetry and idempotence defect, both for the code's mirrored
    # matrix (idem_err_sym, i.e. eigenvalues_sym/asym_raw's post-mirror idempotence check the erratum
    # already cites via M-006) and for the un-mirrored raw formula (idem_err_raw), over k=3..12.
    leg_asym_raw = [r["asym_raw"] for r in leg_recs]
    leg_idem_raw = [r["idem_err_raw"] for r in leg_recs]
    leg_idem_sym = [r["idem_err_sym"] for r in leg_recs]

    r4 = next(r for r in leg_recs if r["k"] == 4)
    n_2x2_k3 = next(r["formula"] for r in count_recs if r["case"] == {"k": 3, "Lx": 2, "Ly": 2})
    n_3x2_k3 = next(r["formula"] for r in count_recs if r["case"] == {"k": 3, "Lx": 3, "Ly": 2})

    table_I_k4 = published.get("table_I_delta_num", {}).get("4")
    if table_I_k4 is None:
        table_I_k4 = published.get("table_I_delta_num", {}).get(4)

    # REVIEW-wording.md Issue 8: the actually-published fit values (payload.published), distinct from
    # this project's own re-fit of legacy Table I (payload.fits, valBetaLegacy/valGammaLegacy above).
    table_II_2x2 = next(r["N"] for r in published.get("table_II", []) if r["triangulation"] == "2x2")
    table_II_3x2 = next(r["N"] for r in published.get("table_II", []) if r["triangulation"] == "3x2")

    macros = [
        ("valTolSpec", _sci(TAU_NUM, 1)),
        ("valTolProj", _sci(TAU_NUM, 1)),
        ("valMaxIdemErrMin", _sci(max_idem_err_min, round_up=True)),
        ("valMaxSymErrMin", _sci(max_sym_err_min, round_up=True)),
        ("valMaxIdemErrAll", _sci(max_idem_err_all, round_up=True)),
        ("valMaxSymErrAll", _sci(max_sym_err_all, round_up=True)),
        ("valMaxDevSpec", _sci(max_dev_spec, round_up=True)),
        ("valLegacyAsymRawMin", _g(min(leg_asym_raw), 2)),
        ("valLegacyAsymRawMax", _g(max(leg_asym_raw), 3)),
        ("valLegacyIdemRawMin", _g(min(leg_idem_raw), 2)),
        ("valLegacyIdemRawMax", _g(max(leg_idem_raw), 4)),
        ("valLegacyIdemSymMin", _g(min(leg_idem_sym), 2)),
        ("valLegacyIdemSymMax", _g(max(leg_idem_sym), 4)),
        ("valLegacyEfiveKfour", _g(r4["E5"])),
        ("valLegacyTableIKfour", _g(table_I_k4) if table_I_k4 is not None else "(not found)"),
        ("valGammaLegacy", _g(fits.get("gamma"))),
        ("valGammaLegacySE", _g(fits.get("gamma_se"))),
        ("valBetaLegacy", _g(fits.get("beta"))),
        ("valGammaKplusTwo", _g(fits.get("gamma_kplus2"))),
        ("valLegacyThreeParamA", _g(tp.get("A"))),
        ("valLegacyThreeParamASE", _g(tp.get("A_se"))),
        ("valLegacyThreeParamB", _g(tp.get("b"))),
        ("valNtwoByTwoKthree", str(n_2x2_k3)),
        ("valNthreeByTwoKthree", str(n_3x2_k3)),
        ("valLegacyMinEigMax", _g(legacy_min_eig_max)),
        ("valLegacyMinAbsE", _sci(legacy_min_abs_e, force_mantissa=True)),
        ("valLegacySixjFileA", _g(sixj_file_a)),
        ("valLegacySixjFileB", _g(sixj_file_b)),
        ("valBetaPublished", _g(published.get("claimed_beta"))),
        ("valGammaPublished", _g(published.get("claimed_gamma"))),
        ("valGammaPublishedSE", _g(published.get("claimed_gamma_err"))),
        ("valLegacyTableIINtwoByTwo", str(table_II_2x2)),
        ("valLegacyTableIINthreeByTwo", str(table_II_3x2)),
        ("valTolNearZero", _sci(TAU_DEG, 1)),
        ("valGapKone", str(gap_k1)),
        ("valGapKtwoThree", str(gap_k23)),
        ("valMultKtwoTtwotwo", str(mult_2_22)),
        ("valMultKtwoTthreetwo", str(mult_2_32)),
        ("valMultKthreeTtwotwo", str(mult_3_22)),
        ("valMultKoneTtwotwo", str(mult_1_22)),
        ("valMultKoneTthreetwo", str(mult_1_32)),
        ("valMultKoneTthreethree", str(mult_1_33)),
        ("valZenodoDOI", _read_release_text("zenodo_doi.txt", "(version DOI not assigned: Zenodo v2 not yet published)")),
        ("valZenodoConceptDOI", _read_release_text("zenodo_concept_doi.txt", "(concept DOI unavailable)")),
    ]
    macros += _edgeflip_macros()
    return sorted(macros, key=lambda kv: kv[0])


def render_values_tex(macros: list[tuple[str, str]]) -> str:
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015).",
        "% Every value is derived from results/*.json / release/*.txt; see scripts/make_values.py.",
    ]
    for name, value in macros:
        lines.append(f"\\newcommand{{\\{name}}}{{{value}}}")
    return "\n".join(lines) + "\n"


def _esc(s) -> str:
    """Escape a value for safe use inside a LaTeX tabular cell (construction/note strings only;
    numbers are formatted separately and never pass through this)."""
    return str(s).replace("_", "\\_").replace("&", "\\&").replace("%", "\\%")


def table_minimal_tex() -> str:
    data, err = _try_read("minimal_k2_12")
    if err:
        raise SystemExit(f"table_minimal: {err}")
    recs = sorted(data["payload"]["records"], key=lambda r: r["k"])
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015). Source: results/minimal_k2_12.json.",
        "\\begin{tabular}{rrrrr}",
        "\\toprule",
        "$k$ & $N_{T_{\\min}}$ & $\\dim\\ker H_{\\min}$ & $\\max(\\mathrm{idem\\_err},\\mathrm{sym\\_err})$ & gap \\\\",
        "\\midrule",
    ]
    for r in recs:
        maxerr = max(r["idem_err"], r["sym_err"])
        gap = "$" + _g(r["gap"]) + "$" if r["gap"] is not None else "---"
        lines.append(f"{r['k']} & {r['N']} & {r['ker_dim']} & ${_sci(maxerr)}$ & {gap} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines) + "\n"


def table_lattice_tex() -> str:
    # REVIEW-wording.md Issue 5: "cylinder" rows are the single staircase projector I-P_T (Lemma 1
    # applies, gap exactly 1 whenever P_T is an exact projector); "tents" rows are H_loc = sum_v(I-P_v)
    # (Lemma 2 applies). These are different operators -- label each row with its operator explicitly
    # so a gap of 1 (cylinder) next to a gap of 2 (tents) at the same (k,Lx,Ly) is not misread as a
    # contradiction of Conjecture 1, which is about H_loc only.
    operator_label = {"cylinder": "$I-P_T$", "tents": "$H_{\\mathrm{loc}}$"}
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015). "
        "Source: results/lattice_staircase.json, results/lattice_tents.json.",
        "\\begin{tabular}{llrrrrr}",
        "\\toprule",
        "construction & operator & $(k,L_x,L_y)$ & $N$ & $\\dim\\ker$ & "
        "$\\max(\\mathrm{idem},\\mathrm{sym},\\mathrm{comm})$ & gap \\\\",
        "\\midrule",
    ]
    for name in ("lattice_staircase", "lattice_tents"):
        data, err = _try_read(name)
        if err:
            raise SystemExit(f"table_lattice: {err}")
        for r in data["payload"]["records"]:
            if not r.get("computed", True):
                continue
            c = r["case"]
            case_s = f"({c['k']},{c['Lx']},{c['Ly']})"
            errs = [e for e in (r.get("idem_err"), r.get("sym_err"), r.get("comm_err")) if e is not None]
            maxerr = _sci(max(errs)) if errs else "---"
            gap = "$" + _g(r["gap"]) + "$" if r.get("gap") is not None else "---"
            op = operator_label.get(r["construction"], _esc(r["construction"]))
            lines.append(
                f"{_esc(r['construction'])} & {op} & {case_s} & {r['N']} & {r.get('ker_dim', '---')} & ${maxerr}$ & {gap} \\\\"
            )
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines) + "\n"


def table_legacy_tex() -> str:
    data, err = _try_read("legacy")
    if err:
        raise SystemExit(f"table_legacy: {err}")
    recs = sorted(data["payload"]["records"], key=lambda r: r["k"])
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015). Source: results/legacy.json.",
        "\\begin{tabular}{rrrr}",
        "\\toprule",
        "$k$ & min eigenvalue & smallest $|E|$ & $n_{\\mathrm{near\\_zero}}$ \\\\",
        "\\midrule",
    ]
    for r in recs:
        min_abs = min(abs(e) for e in r["eigenvalues_sym"])
        lines.append(f"{r['k']} & ${_g(r['min_eig'])}$ & ${_sci(min_abs, force_mantissa=True)}$ & {r['n_near_zero']} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines) + "\n"


def table_counts_tex() -> str:
    data, err = _try_read("counts")
    if err:
        raise SystemExit(f"table_counts: {err}")
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015). Source: results/counts.json.",
        "\\begin{tabular}{rrrr}",
        "\\toprule",
        "$(k,L_x,L_y)$ & formula $\\sum_j S_{0j}^{-F}$ & enumerated & match \\\\",
        "\\midrule",
    ]
    for r in data["payload"]["records"]:
        c = r["case"]
        case_s = f"({c['k']},{c['Lx']},{c['Ly']})"
        enum = r["enumerated"]
        match = "---" if enum is None else ("yes" if enum == r["formula"] else "NO")
        enum_s = str(enum) if enum is not None else "$>$enumerate\\_max"
        lines.append(f"{case_s} & {r['formula']} & {enum_s} & {match} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines) + "\n"


def table_explore_tex() -> str:
    data, err = _try_read("explore_x001")
    if err:
        raise SystemExit(f"table_explore: {err}")
    lines = [
        "% Auto-generated by scripts/make_values.py -- DO NOT EDIT BY HAND (D-015). Source: results/explore_x001.json.",
        "\\begin{tabular}{rrrrr}",
        "\\toprule",
        "$(k,L_x,L_y)$ & $N$ & $\\dim\\ker H_{\\mathrm{loc}}$ & gap & $\\max(\\mathrm{idem},\\mathrm{comm})$ \\\\",
        "\\midrule",
    ]
    for r in data["payload"]["records"]:
        c = r["case"]
        case_s = f"({c[0]},{c[1]},{c[2]})"
        maxerr = max(e for e in (r.get("idem_err"), r.get("comm_err")) if e is not None)
        gap = "$" + str(round(r["gap"])) + "$" if r.get("gap") is not None else "---"
        lines.append(f"{case_s} & {r['N']} & {r['ker_dim']} & {gap} & ${_sci(maxerr)}$ \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# S-114: deposit text (title and description) from main.tex, converter fails closed (R-155, R-160, R-167).
# ---------------------------------------------------------------------------


def _texorpdfstring(t: str) -> str:
    """Replace every \\texorpdfstring{A}{B} by B (balanced-brace parse)."""
    key = "\\texorpdfstring"
    while key in t:
        i = t.index(key)
        j = i + len(key)
        groups = []
        for _ in range(2):
            if t[j] != "{":
                raise SystemExit("make_values.py --deposit-text: malformed \\texorpdfstring")
            depth, k = 0, j
            while True:
                depth += (t[k] == "{") - (t[k] == "}")
                k += 1
                if depth == 0:
                    break
            groups.append(t[j + 1:k - 1])
            j = k
        t = t[:i] + groups[1] + t[j:]
    return t


def _tex_to_text(fragment: str, values: dict) -> str:
    import re

    t = re.sub(r"(?<!\\)%.*", "", fragment)
    t = _texorpdfstring(t)
    t = t.replace("${(k+1)}^2$", "(k+1)\u00b2")
    t = re.sub(r"\\val([A-Za-z]+)\{\}", lambda m: values["val" + m.group(1)], t)
    t = re.sub(r"\\val([A-Za-z]+)", lambda m: values["val" + m.group(1)], t)
    t = re.sub(r"\\texttt\{([^{}]*)\}", r"\1", t)
    t = t.replace("--", "\u2013").replace("~", " ").replace("``", "\u201c").replace("''", "\u201d")
    t = t.replace("`", "\u2018").replace("'", "\u2019")
    t = t.replace("$", "")
    t = re.sub(r"\\@", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    bad = [c for c in "\\{}^_" if c in t]
    if bad:
        raise SystemExit(f"make_values.py --deposit-text: unconverted LaTeX {bad} remains in: {t[:200]!r}")
    return t


def deposit_text() -> tuple[str, str]:
    import html
    import re

    tex = (ROOT / "manuscript" / "main.tex").read_text()
    values = dict(re.findall(r"\\newcommand\{\\(val[A-Za-z]+)\}\{([^}]*)\}", (GENERATED / "values.tex").read_text()))
    title = re.search(r"\\title\{(.*?)\}\s*\\author", tex, flags=re.S).group(1)
    abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S).group(1)
    ai = re.search(r"\\section\*\{Use of AI Tools\}(.*?)\\section", tex, flags=re.S).group(1)
    title_t, abs_t, ai_t = (_tex_to_text(x, values) for x in (title, abstract, ai))
    desc = (f"<p>{html.escape(abs_t)}</p><p><strong>Use of AI tools:</strong> {html.escape(ai_t)} "
            f"Code in the archive is MIT-licensed; text and figures are CC BY 4.0.</p>")
    return title_t, desc


TABLES = {
    "table_minimal.tex": table_minimal_tex,
    "table_lattice.tex": table_lattice_tex,
    "table_legacy.tex": table_legacy_tex,
    "table_counts.tex": table_counts_tex,
    "table_explore.tex": table_explore_tex,
    "table_edgeflip.tex": table_edgeflip_tex,
}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    parser = argparse.ArgumentParser()
    parser.add_argument("--gate-table", action="store_true", help="print G-001 Markdown tables to stdout")
    parser.add_argument("--deposit-text", action="store_true", help="write release/deposit_title.txt and release/deposit_description.html")
    parser.add_argument("--stdout", action="store_true", help="print values.tex content to stdout; write no files")
    args = parser.parse_args(argv)
    if args.gate_table:
        print(gate_table())
        return 0
    if args.deposit_text:
        title, desc = deposit_text()
        RELEASE.mkdir(exist_ok=True)
        (RELEASE / "deposit_title.txt").write_text(title + "\n")
        (RELEASE / "deposit_description.html").write_text(desc + "\n")
        print(f"wrote {RELEASE / 'deposit_title.txt'} and deposit_description.html")
        return 0
    macros = compute_macros()
    values_tex = render_values_tex(macros)
    if args.stdout:
        sys.stdout.write(values_tex)
        return 0
    GENERATED.mkdir(parents=True, exist_ok=True)
    (GENERATED / "values.tex").write_text(values_tex)
    for fname, fn in TABLES.items():
        (GENERATED / fname).write_text(fn())
    print(f"wrote {GENERATED / 'values.tex'} and {len(TABLES)} table_*.tex files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
