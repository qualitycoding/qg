"""Command line: python -m tvtorus run --config CFG.json --out RESULT.json [--resume] [--max-steps N] [--mark-not-computed]
--mark-not-computed: write RESULT.json keeping completed records from RESULT.json.partial.json and adding
{computed: false, note: "not computed (budget)"} records for the remaining cases (lattice task only).
Config schema (D-009). Exit codes: 0 ok; 2 config error (message on stderr starting 'config error:');
3 resource limit; 4 interrupted by --max-steps (partial state saved to RESULT.json.partial.json)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from tvtorus.errors import ConfigError, ResourceLimitError, TVTorusError
from tvtorus.lattice import admissible_basis, count_formula, minimal_torus, torus_lattice
from tvtorus.legacy import legacy_hamiltonian, legacy_scaling_fits, legacy_table_iii
from tvtorus.projectors import cylinder_projector, hamiltonian_local, vertex_projectors
from tvtorus.provenance import _repo_root, read_result, write_result
from tvtorus.spectrum import check_projector, commutator_err, gap, levels

VALID_TASKS = ("minimal", "lattice", "legacy", "counts", "explore", "edgeflip", "legacy_edgeflip")


def _sparse_max_abs(X) -> float:
    """max|X_ij| for a scipy-sparse X without densifying (implicit zeros are handled correctly by
    scipy's own .max(), verified: an all-zero or all-negative-explicit-entries matrix returns 0.0)."""
    return float(abs(X).max()) if X.nnz else 0.0


def _fail(msg: str):
    raise ConfigError(msg)


def _is_plain_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _resolve_dir(ld: str) -> Path:
    """A relative legacy_dir is looked up from the current directory, then from the repository root."""
    p = Path(ld)
    return p if p.is_absolute() or p.exists() else _repo_root() / p


def _load_config(path: str) -> dict:
    try:
        text = Path(path).read_text()
    except OSError as exc:
        _fail(f"cannot read config file {path}: {exc}")
    try:
        cfg = json.loads(text)
    except json.JSONDecodeError as exc:
        _fail(f"invalid JSON in {path}: {exc}")
    if not isinstance(cfg, dict):
        _fail("config must be a JSON object")

    task = cfg.get("task")
    if task not in VALID_TASKS:
        _fail(f"'task' must be one of {list(VALID_TASKS)}, got {task!r}")

    if task in ("edgeflip", "legacy_edgeflip"):
        k = cfg.get("k")
        if (not isinstance(k, list) or not k or not all(_is_plain_int(x) and 1 <= x <= 40 for x in k)
                or any(b <= a for a, b in zip(k, k[1:]))):
            _fail(f"'k' must be a non-empty ascending list of distinct ints in 1..40 for task {task!r}")
        if task == "legacy_edgeflip":
            if not all(x <= 20 for x in k):
                _fail("'k' must be within 1..20 for task 'legacy_edgeflip'")
            ld = cfg.get("legacy_dir")
            if not isinstance(ld, str) or not (_resolve_dir(ld) / "calc-for-k-16.py").is_file():
                _fail("'legacy_dir' must be an existing directory containing calc-for-k-16.py")
        else:
            tkm = cfg.get("tv_k_max", 13)
            if not (_is_plain_int(tkm) and 0 <= tkm <= 20):
                _fail("'tv_k_max' must be an int in 0..20")
        allowed = {"task", "k", "legacy_dir"} if task == "legacy_edgeflip" else {"task", "k", "tv_k_max", "precision"}
        unknown = sorted(set(cfg) - allowed)
        if unknown:
            _fail(f"unknown key(s) for task {task!r}: {unknown}")
        if task == "edgeflip" and cfg.get("precision", "float64") not in ("float64", "mp50"):
            _fail("'precision' must be 'float64' or 'mp50'")

    if task in ("minimal", "legacy"):
        k = cfg.get("k")
        if not isinstance(k, list) or not k or not all(_is_plain_int(x) and x >= 1 for x in k):
            _fail(f"'k' must be a non-empty list of ints >= 1 for task {task!r}")

    if task in ("lattice", "counts", "explore"):
        cases = cfg.get("cases")
        if not isinstance(cases, list) or not cases:
            _fail(f"'cases' must be a non-empty list of [k, Lx, Ly] for task {task!r}")
        for c in cases:
            if not (isinstance(c, list) and len(c) == 3 and all(_is_plain_int(x) for x in c)):
                _fail(f"each case must be [k, Lx, Ly] (ints), got {c!r}")
            if any(x < 1 for x in c):
                _fail(f"case values must be >= 1: {c!r}")

    if task in ("lattice", "explore"):
        construction = cfg.get("construction")
        if construction not in ("cylinder", "tents"):
            _fail(f"'construction' must be 'cylinder' or 'tents' for task {task!r}")
        if construction == "tents":
            for c in cases:
                if c[1] < 2 or c[2] < 2:
                    _fail(f"construction 'tents' needs Lx >= 2 and Ly >= 2 (distinct vertices per triangle), got {c!r}")

    if task in ("minimal", "lattice", "explore"):
        mdd = cfg.get("max_dense_dim")
        sparse_only = cfg.get("sparse_only", False)
        if not (_is_plain_int(mdd) and mdd >= 0) and not (task == "lattice" and sparse_only):
            _fail(f"'max_dense_dim' (int >= 0) is required for task {task!r}")

    return cfg


def _triangulation_for(k, Lx, Ly):
    return minimal_torus() if (Lx, Ly) == (1, 1) else torus_lattice(Lx, Ly)


def _step_key(task, step):
    if task in ("minimal", "legacy"):
        return {"k": step}
    return {"k": step[0], "Lx": step[1], "Ly": step[2]}


def _record_minimal(k, max_dense_dim, tau_deg):
    T = minimal_torus()
    basis = admissible_basis(T, k)
    N = len(basis)
    P = np.asarray(cylinder_projector(T, k, basis=basis, max_dense_dim=max_dense_dim))
    eig_p = sorted(float(x) for x in np.linalg.eigvalsh(P))
    c = check_projector(P)
    H = np.eye(N) - P
    lv = levels(H, tol=tau_deg)
    g = gap(H, tau_deg=tau_deg)
    return {
        "k": k,
        "N": N,
        "eigenvalues": eig_p,
        "trace_P": float(c["trace"]),
        "idem_err": float(c["idem_err"]),
        "sym_err": float(c["sym_err"]),
        "rank": int(c["rank"]),
        "ker_dim": int(c["rank"]),
        "ker_dim_from_H": int((np.linalg.eigvalsh(H) < tau_deg).sum()),
        "levels": [[float(v), int(m)] for v, m in lv],
        "gap": g,
    }


def _record_lattice(k, Lx, Ly, construction, max_dense_dim, sparse_only, tau_deg, assume_symmetric=True):
    T = _triangulation_for(k, Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    case = {"k": k, "Lx": Lx, "Ly": Ly}

    if sparse_only:
        if construction != "tents":
            _fail("sparse_only is only supported for construction='tents'")
        Ps = vertex_projectors(T, k, basis=basis)
        # Kept fully sparse (D-006: "checks ... exactly on the sparse matrices") -- .toarray() on an
        # N~1e5 matrix would need tens of GB and blow the ulimit -v cap the optional runs are given.
        idem_err = max(_sparse_max_abs(P @ P - P) for P in Ps)
        sym_err = max(_sparse_max_abs(P - P.T) for P in Ps)
        comm_err = commutator_err(Ps)
        Q = Ps[0]
        for P in Ps[1:]:
            Q = Q @ P
        ker_dim = float(Q.diagonal().sum())
        return {
            "case": case, "construction": construction, "N": N,
            "levels": None, "ker_dim": ker_dim, "gap": None,
            "idem_err": idem_err, "sym_err": sym_err, "comm_err": comm_err,
            "trace": None, "computed": True, "note": "",
        }

    if N > max_dense_dim:
        raise ResourceLimitError(f"basis size {N} exceeds max_dense_dim={max_dense_dim}")

    if construction == "cylinder":
        P = np.asarray(cylinder_projector(T, k, basis=basis, max_dense_dim=max_dense_dim, assume_symmetric=assume_symmetric))
        c = check_projector(P)
        H = np.eye(N) - P
        comm_err = None
    else:
        Ps = [P.toarray() for P in vertex_projectors(T, k, basis=basis)]
        Q = np.eye(N)
        for P in Ps:
            Q = Q @ P
        c = check_projector(Q)
        H_loc = hamiltonian_local(T, k, basis=basis)
        H = np.asarray(H_loc.toarray() if hasattr(H_loc, "toarray") else H_loc)
        comm_err = commutator_err(Ps)

    lv = levels(H, tol=tau_deg)
    g = gap(H, tau_deg=tau_deg)
    return {
        "case": case, "construction": construction, "N": N,
        "levels": [[float(v), int(m)] for v, m in lv],
        "ker_dim": int(c["rank"]), "ker_dim_from_H": int((np.linalg.eigvalsh(H) < tau_deg).sum()), "gap": g,
        "idem_err": float(c["idem_err"]), "sym_err": float(c["sym_err"]),
        "comm_err": comm_err, "trace": float(c["trace"]),
        "computed": True, "note": "",
    }


def _record_legacy(k):
    H = np.asarray(legacy_hamiltonian(k))
    N = H.shape[0]
    ev_sym = sorted(float(x) for x in np.linalg.eigvalsh(H))
    ev_raw_full = None
    Praw = None
    try:
        from tvtorus.legacy import legacy_operator
        Praw = np.asarray(legacy_operator(k, symmetrise=False))
    except Exception:
        Praw = None
    idem_err_sym = float(np.abs(np.eye(N) - H - ((np.eye(N) - H) @ (np.eye(N) - H))).max())
    idem_err_raw = float(np.abs(Praw @ Praw - Praw).max()) if Praw is not None else None
    asym_raw = float(np.abs(Praw - Praw.T).max()) if Praw is not None else None
    return {
        "k": k,
        "eigenvalues_sym": ev_sym,
        "min_eig": ev_sym[0],
        "n_near_zero": int(sum(1 for x in ev_sym if abs(x) < 1e-8)),
        "E_kplus1": ev_sym[k + 1] if len(ev_sym) > k + 1 else None,
        "E5": ev_sym[5] if len(ev_sym) > 5 else None,
        "idem_err_sym": idem_err_sym,
        "idem_err_raw": idem_err_raw,
        "asym_raw": asym_raw,
    }


def _legacy_extra_payload():
    fixtures = _repo_root() / "tests" / "fixtures"
    published = json.loads((fixtures / "legacy_published.json").read_text())
    ks = sorted(int(kk) for kk in published["table_I_delta_num"])
    deltas = [published["table_I_delta_num"][str(kk)] for kk in ks]
    fits = legacy_scaling_fits(np.array(ks, dtype=float), np.array(deltas, dtype=float))
    t = legacy_table_iii(4)
    table_iii = [
        {"state": list(state), "p_vac": round(p_vac, 4), "p_exc": round(p_exc, 4), "sign": sign}
        for state, (p_vac, p_exc, sign) in t.items()
    ]
    json_table = json.loads((fixtures / "legacy_6j_table_k4.json").read_text())
    return {
        "table_III_k4": table_iii,
        "fits": fits,
        "json_table_check": json_table,
        "published": published,
    }


def _record_counts(k, Lx, Ly, enumerate_max):
    T = _triangulation_for(k, Lx, Ly)
    F = T.n_triangles
    formula = count_formula(F, k)
    enumerated = None
    if formula <= enumerate_max:
        enumerated = len(admissible_basis(T, k))
    return {"case": {"k": k, "Lx": Lx, "Ly": Ly}, "F": F, "formula": formula, "enumerated": enumerated}


def _record_explore(k, Lx, Ly, construction, max_dense_dim, tau_deg):
    T = _triangulation_for(k, Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    if N > max_dense_dim:
        raise ResourceLimitError(f"basis size {N} exceeds max_dense_dim={max_dense_dim}")
    Ps = [P.toarray() for P in vertex_projectors(T, k, basis=basis)]
    Q = np.eye(N)
    for P in Ps:
        Q = Q @ P
    c = check_projector(Q)
    comm_err = commutator_err(Ps)
    valid = c["idem_err"] < 1e-9 and c["sym_err"] < 1e-9 and comm_err < 1e-9
    H = hamiltonian_local(T, k, basis=basis)
    H = H.toarray() if hasattr(H, "toarray") else H
    lv = levels(H, tol=tau_deg)
    g = gap(H, tau_deg=tau_deg)
    return {
        # T-095 (frozen) asserts [r["case"] for r in records] == CASES, where CASES is a list of
        # [k, Lx, Ly] lists (configs/explore_x001.json's own "cases" shape) -- unlike the lattice/
        # counts tasks' "case" dict, the explore task's frozen test fixes this as a plain list.
        "case": [k, Lx, Ly], "N": N, "valid": bool(valid),
        "idem_err": float(c["idem_err"]), "comm_err": comm_err, "ker_dim": int(c["rank"]),
        "levels": [[float(v), int(m)] for v, m in lv], "gap": g,
    }


def _edgeflip_record(k, tv_k_max, precision):
    from tvtorus.edgeflip import flip_operators, gap_tn, hamiltonian_tn, kernel_dimension, tv_overlap

    F = [np.asarray(f) for f in flip_operators(k, precision)]
    N = F[0].shape[0]
    I = np.eye(N)
    kd = kernel_dimension(k, precision=precision)
    gp = gap_tn(k, precision=precision)
    H = 3.0 * I - F[0] - F[1] - F[2]
    rec = {
        "k": k, "N": N,
        "sym_err": max(float(np.abs(f - f.T).max()) for f in F),
        "involution_err": max(float(np.abs(f @ f - I).max()) for f in F),
        "projector_err": min(float(np.abs(f @ f - f).max()) for f in F),
        "ker_dim": kd["dim"],
        "ker_dim_from_H": int((np.linalg.eigvalsh(H) < 1e-8).sum()),
        "separation": kd["separation"],
        "largest_zero_sv": kd["largest_zero_sv"],
        "smallest_nonzero_sv": kd["smallest_nonzero_sv"],
        "gap": gp["gap"], "gap_mult": gp["multiplicity"],
        "lambda_min": gp["lambda_min"], "lambda_max": gp["lambda_max"],
    }
    if k <= tv_k_max:
        rec["tv"] = tv_overlap(k, precision=precision, gauge="legacy")
        rec["tv_dc"] = tv_overlap(k, precision=precision, gauge="dc")
    return rec


def _fingerprint(precision, tv_k_max) -> str:
    """Identifies the settings a per-k record depends on (R-REVIEW M-1): a resumed record is reused only if the
    precision and tv_k_max it was computed with equal the current ones."""
    return json.dumps({"precision": precision, "tv_k_max": tv_k_max, "tvtorus": _tvtorus_version(),
                       "src_sha256": _src_sha256()}, sort_keys=True)


def _src_sha256() -> str:
    """Hash of every src/tvtorus/*.py: a resumed record is reused only if the code that made it is unchanged (A-2)."""
    import hashlib

    h = hashlib.sha256()
    for f in sorted(Path(__file__).resolve().parent.glob("*.py")):
        h.update(f.name.encode() + b"\0" + f.read_bytes())
    return h.hexdigest()


def _tvtorus_version() -> str:
    import tvtorus

    return tvtorus.__version__


def _write_partial_line(path, rec, fingerprint):
    with open(path, "a") as f:
        f.write(json.dumps({"fingerprint": fingerprint, "record": rec}) + "\n")
        f.flush()


_EF_KEYS = {"k", "N", "sym_err", "involution_err", "projector_err", "ker_dim", "ker_dim_from_H", "separation",
            "largest_zero_sv", "smallest_nonzero_sv", "gap", "gap_mult", "lambda_min", "lambda_max"}


def _valid_record(rec, tv_k_max) -> bool:
    if not isinstance(rec, dict) or type(rec.get("k")) is not int:
        return False
    expected = set(_EF_KEYS) | ({"tv", "tv_dc"} if rec["k"] <= tv_k_max else set())
    return set(rec) == expected


def _read_partial(path, fingerprint) -> dict:
    """Records of a previous run with the same fingerprint; a truncated last line or a stale record is ignored."""
    done = {}
    for line in Path(path).read_text().splitlines():
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
            rec = entry["record"]
            if entry["fingerprint"] == fingerprint and _valid_record(rec, json.loads(fingerprint)["tv_k_max"]):
                done[rec["k"]] = rec
        except (json.JSONDecodeError, KeyError, TypeError):
            continue
    return done


def _run_edgeflip(cfg, args) -> int:
    out_path = Path(args.out)
    partial = Path(str(out_path) + ".partial.jsonl")
    precision = cfg.get("precision", "float64")
    tv_k_max = cfg.get("tv_k_max", 13)
    fp = _fingerprint(precision, tv_k_max)
    done = {}
    if args.resume and partial.exists():
        done = _read_partial(partial, fp)
    elif partial.exists():
        partial.unlink()
    for k in cfg["k"]:
        if k in done:
            continue
        rec = _edgeflip_record(k, tv_k_max, precision)
        done[k] = rec
        _write_partial_line(partial, rec, fp)
    write_result(str(out_path), {"records": [done[k] for k in cfg["k"]]}, params=cfg)
    if partial.exists():
        partial.unlink()
    return 0


def _run_legacy_edgeflip(cfg, args) -> int:
    from tvtorus.edgeflip import gap_tn, run_legacy_edgeflip

    fx = json.loads((_repo_root() / "tests" / "fixtures" / "tn_published.json").read_text())
    printed = {r["k"]: r for r in fx["table_1"]}
    records, cmp_rows = [], []
    for k in cfg["k"]:
        r = run_legacy_edgeflip(k, str(_resolve_dir(cfg["legacy_dir"])))
        ev = np.asarray(r["evals"])
        stdout = r.pop("stdout")
        r["stdout_head"] = stdout[:2000]
        records.append(r)
        if k in printed:
            z = int((ev < 1e-7).sum())
            above = ev[ev > 1e-5]
            g = float(above[0] - ev[0]) if above.size else None
            p = printed[k]
            cmp_rows.append({
                "k": k, "printed_zero_modes": p["zero_modes"], "printed_gap": p["gap"],
                "script_zero_modes_1e-7": z, "script_gap_first_above_1e-5": g,
                "reproduced": bool(z == p["zero_modes"] and g is not None and round(g, 6) == p["gap"]),
            })
    write_result(str(Path(args.out)), {"records": records, "table_1_comparison": cmp_rows}, params=cfg)
    return 0


def _compute_step(task, step, cfg):
    tau_deg = cfg.get("tau_deg", 1e-8)
    max_dense_dim = cfg.get("max_dense_dim")
    if task == "minimal":
        return _record_minimal(step, max_dense_dim, tau_deg)
    if task == "legacy":
        return _record_legacy(step)
    if task == "lattice":
        k, Lx, Ly = step
        return _record_lattice(k, Lx, Ly, cfg.get("construction"), max_dense_dim, cfg.get("sparse_only", False), tau_deg, cfg.get("assume_symmetric", True))
    if task == "counts":
        k, Lx, Ly = step
        return _record_counts(k, Lx, Ly, cfg.get("enumerate_max", 400000))
    if task == "explore":
        k, Lx, Ly = step
        return _record_explore(k, Lx, Ly, cfg.get("construction"), max_dense_dim, tau_deg)
    raise AssertionError(f"unreachable task {task!r}")


def _steps_for(task, cfg):
    return list(cfg["k"]) if task in ("minimal", "legacy") else [tuple(c) for c in cfg["cases"]]


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    parser = argparse.ArgumentParser(prog="tvtorus")
    sub = parser.add_subparsers(dest="command")
    run_p = sub.add_parser("run")
    run_p.add_argument("--config", required=True)
    run_p.add_argument("--out", required=True)
    run_p.add_argument("--resume", action="store_true")
    run_p.add_argument("--max-steps", type=int, default=None)
    run_p.add_argument("--mark-not-computed", action="store_true")

    args = parser.parse_args(argv)
    if args.command != "run":
        parser.print_usage(sys.stderr)
        return 2

    try:
        cfg = _load_config(args.config)
    except ConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return 2

    if Path(args.out).resolve() == Path(args.config).resolve():
        print("config error: --out must differ from --config", file=sys.stderr)
        return 2
    task = cfg["task"]
    if task in ("edgeflip", "legacy_edgeflip"):
        if args.max_steps is not None or args.mark_not_computed:
            print(f"config error: --max-steps and --mark-not-computed are not supported for task {task!r}", file=sys.stderr)
            return 2
        try:
            return _run_edgeflip(cfg, args) if task == "edgeflip" else _run_legacy_edgeflip(cfg, args)
        except MemoryError as exc:
            print(f"resource limit (MemoryError): {exc}", file=sys.stderr)
            return 3
        except (TVTorusError, RuntimeError, FileNotFoundError, ValueError) as exc:
            print(f"error: {type(exc).__name__}: {exc}", file=sys.stderr)
            return 1
    steps = _steps_for(task, cfg)
    out_path = Path(args.out)
    partial_path = Path(str(out_path) + ".partial.json")

    completed_records = []
    if args.resume or args.mark_not_computed:
        if partial_path.exists():
            partial = read_result(str(partial_path))
            if partial["provenance"].get("params") != cfg:
                print(f"config error: {partial_path} was produced with a different config; delete it to start afresh",
                      file=sys.stderr)
                return 2
            completed_records = partial["payload"]["records"]

    done_keys = {json.dumps(_step_key(task, _record_step_value(task, r)), sort_keys=True) for r in completed_records}

    def step_value_key(step):
        return json.dumps(_step_key(task, step), sort_keys=True)

    remaining = [s for s in steps if step_value_key(s) not in done_keys]

    if args.mark_not_computed:
        for s in remaining:
            key = _step_key(task, s)
            # Match the schema _record_lattice/_record_counts/_record_explore already use for a
            # *computed* record of this task: those nest the case under "case" (only "minimal"/
            # "legacy" use a flat top-level "k"). The not-computed marker must use the same shape,
            # or downstream readers (e.g. scripts/make_values.py, tests/test_exploration.py T-095)
            # see two incompatible record shapes in the same payload["records"] list. "explore"'s
            # frozen test fixes "case" as a plain [k, Lx, Ly] list; "lattice"/"counts" use a dict.
            if task in ("minimal", "legacy"):
                note_record = dict(key)
            elif task == "explore":
                note_record = {"case": [key["k"], key["Lx"], key["Ly"]]}
            else:
                note_record = {"case": key}
            note_record.update({"computed": False, "note": "not computed (budget)"})
            completed_records.append(note_record)
        payload = {"records": completed_records}
        write_result(str(out_path), payload, params=cfg)
        if partial_path.exists():
            partial_path.unlink()
        return 0

    new_this_run = 0
    for step in remaining:
        if args.max_steps is not None and new_this_run >= args.max_steps:
            break
        try:
            record = _compute_step(task, step, cfg)
        except ResourceLimitError as exc:
            write_result(str(partial_path), {"records": completed_records}, params=cfg)
            print(f"resource limit ({cfg.get('max_dense_dim')!r} max_dense_dim): {exc}", file=sys.stderr)
            return 3
        except MemoryError as exc:
            write_result(str(partial_path), {"records": completed_records}, params=cfg)
            print(f"resource limit (MemoryError, max_dense_dim={cfg.get('max_dense_dim')!r}): {exc}", file=sys.stderr)
            return 3
        completed_records.append(record)
        new_this_run += 1
        write_result(str(partial_path), {"records": completed_records}, params=cfg)

    still_remaining = [s for s in steps if step_value_key(s) not in
                       {json.dumps(_step_key(task, _record_step_value(task, r)), sort_keys=True) for r in completed_records}]
    if still_remaining:
        # stopped early by --max-steps
        return 4

    payload = {"records": completed_records}
    if task == "legacy":
        payload.update(_legacy_extra_payload())
    write_result(str(out_path), payload, params=cfg)
    if partial_path.exists():
        partial_path.unlink()
    return 0


def _record_step_value(task, record):
    if task in ("minimal", "legacy"):
        return record["k"]
    case = record.get("case", record)
    if isinstance(case, dict):
        return (case["k"], case["Lx"], case["Ly"])
    return tuple(case)
