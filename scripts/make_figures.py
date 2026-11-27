"""S-013: generate figures/F-001.pdf, figures/F-002.pdf and their .meta.json from results/*.json,
per figures/SPEC.md. One command: `python scripts/make_figures.py`. Reads only results/*.json via
tvtorus.provenance.read_result; does NOT call git (must work in an unpacked reproducibility archive with
no .git directory) -- git_commit for each figure's meta.json is taken from its source results' own
recorded provenance instead.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"

sys.path.insert(0, str(ROOT / "src"))
from tvtorus.provenance import read_result  # noqa: E402

PAGE_W_IN = 6.27
PAGE_H_IN = 3.4

plt.rcParams.update(
    {
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "font.family": "serif",
        "mathtext.fontset": "cm",
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
    }
)

CMAP = plt.get_cmap("cividis")
COLOR_1 = CMAP(0.15)
COLOR_2 = CMAP(0.75)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load(name: str):
    path = RESULTS / f"{name}.json"
    data = read_result(str(path))
    return data, path


def _write_meta(figure: str, sources: list[tuple[str, Path]], inputs: list[Path] | None = None) -> None:
    commits = set()
    src_entries = []
    for name, path in sources:
        d = read_result(str(path))
        commits.add(d["provenance"]["git_commit"])
        src_entries.append({"path": f"results/{name}.json", "sha256": _sha256(path)})
    assert len(commits) == 1, f"{figure}: source results were produced at different git commits: {commits}"
    meta = {
        "figure": figure,
        "sources": src_entries,
        "script": "scripts/make_figures.py",
        "git_commit": commits.pop(),
    }
    if inputs:
        meta["inputs"] = [{"path": str(p.relative_to(ROOT)), "sha256": _sha256(p)} for p in inputs]
    (FIGURES / f"{figure}.meta.json").write_text(json.dumps(meta, indent=1) + "\n")


def make_f001() -> None:
    """F-001: corrected H_min spectrum (integrality) vs legacy H_leg (no zero modes)."""
    minimal, minimal_path = _load("minimal_k2_12")
    legacy, legacy_path = _load("legacy")

    min_recs = sorted(minimal["payload"]["records"], key=lambda r: r["k"])
    leg_recs = sorted(legacy["payload"]["records"], key=lambda r: r["k"])

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(PAGE_W_IN, PAGE_H_IN))

    # Panel (a): max_i |E_i - round(E_i)| for H_min's spectrum, vs k. Uses the raw per-eigenvalue
    # deviation (not the clustered "levels" means, which average out sign and understate the true
    # worst case -- REVIEW-wording.md Issue 1 / same fix as make_values.py's valMaxDevSpec).
    ks_a = [r["k"] for r in min_recs]
    dev_a = [max(min(abs(e), abs(e - 1)) for e in r["eigenvalues"]) for r in min_recs]
    axL.semilogy(ks_a, dev_a, marker="o", linestyle="-", color=COLOR_1, markerfacecolor=COLOR_1,
                 markeredgecolor=COLOR_1, label=r"$\max_i|E_i-\mathrm{round}(E_i)|$")
    axL.axhline(1e-10, linestyle="--", color="0.4", linewidth=1, label=r"$\tau_{\mathrm{num}}=10^{-10}$")
    axL.set_xlabel(r"$k$")
    axL.set_ylabel(r"$\max_i|E_i-\mathrm{round}(E_i)|$")
    axL.set_xticks(ks_a)
    axL.legend(loc="best", frameon=False)
    axL.set_title("(a) $H_{\\min}$ integrality", fontsize=10)

    # Panel (b): H_leg min eigenvalue (open triangles) and smallest |E| (open squares); H_min min
    # eigenvalue (filled circles, = 0), vs k = 3..12.
    ks_b = [r["k"] for r in leg_recs]
    leg_min_eig = [r["min_eig"] for r in leg_recs]
    leg_min_abs = [min(abs(e) for e in r["eigenvalues_sym"]) for r in leg_recs]
    min_min_eig = [0.0 for r in leg_recs]  # H_min's minimum eigenvalue is exactly 0 by construction (M-001/M-007)

    axR.plot(ks_b, leg_min_eig, marker="^", linestyle="None", markerfacecolor="none",
             markeredgecolor=COLOR_2, label=r"$H_{\mathrm{leg}}$ min eigenvalue")
    axR.plot(ks_b, leg_min_abs, marker="s", linestyle="None", markerfacecolor="none",
             markeredgecolor=COLOR_2, label=r"$H_{\mathrm{leg}}$ smallest $|E|$")
    axR.plot(ks_b, min_min_eig, marker="o", linestyle="None", markerfacecolor=COLOR_1,
             markeredgecolor=COLOR_1, label=r"$H_{\min}$ min eigenvalue")
    axR.axhline(0.0, linestyle="--", color="0.4", linewidth=1)
    axR.set_xlabel(r"$k$")
    axR.set_ylabel(r"$E$")
    axR.set_xticks(ks_b)
    axR.legend(loc="best", frameon=False, fontsize=7.5)
    axR.set_title("(b) legacy vs. corrected", fontsize=10)

    fig.tight_layout()
    fig.savefig(FIGURES / "F-001.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)

    _write_meta("F-001", [("minimal_k2_12", minimal_path), ("legacy", legacy_path)])


def make_f002() -> None:
    """F-002: ground-space dimension dim ker H vs k, TV prediction (k+1)^2 vs legacy claim k+1."""
    minimal, minimal_path = _load("minimal_k2_12")
    staircase, staircase_path = _load("lattice_staircase")
    tents, tents_path = _load("lattice_tents")

    min_recs = sorted(minimal["payload"]["records"], key=lambda r: r["k"])
    stair_recs = [r for r in staircase["payload"]["records"] if r.get("computed", True)]
    tent_recs = [r for r in tents["payload"]["records"] if r.get("computed", True)]

    fig, ax = plt.subplots(1, 1, figsize=(PAGE_W_IN, PAGE_H_IN))

    k_line = list(range(1, 13))
    ax.semilogy(k_line, [(k + 1) ** 2 for k in k_line], linestyle="-", color="0.5", linewidth=1.2,
                label=r"TV prediction $(k+1)^2$", zorder=1)
    ax.semilogy(k_line, [k + 1 for k in k_line], linestyle="--", color="0.6", linewidth=1.2,
                label="legacy claim $k+1$", zorder=1)

    ax.semilogy([r["k"] for r in min_recs], [r["ker_dim"] for r in min_recs], marker="o",
                linestyle="None", markerfacecolor=COLOR_1, markeredgecolor=COLOR_1,
                label=r"$\dim\ker H_{\min}$ ($T_{\min}$)", zorder=2)

    lattice_ker = [(r["case"]["k"], r["ker_dim"]) for r in stair_recs] + \
                  [(r["case"]["k"], r["ker_dim"]) for r in tent_recs]
    lattice_ker = sorted(set(lattice_ker))
    ax.semilogy([k for k, _ in lattice_ker], [d for _, d in lattice_ker], marker="s",
                linestyle="None", markerfacecolor=COLOR_2, markeredgecolor=COLOR_2,
                label=r"$\dim\ker H_{\mathrm{loc}}$ (lattices)", zorder=2)

    ax.set_xlabel(r"$k$")
    ax.set_ylabel(r"$\dim\ker H$")
    ax.set_xticks(k_line)
    ax.legend(loc="best", frameon=False, fontsize=8)

    fig.tight_layout()
    fig.savefig(FIGURES / "F-002.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)

    _write_meta("F-002", [("minimal_k2_12", minimal_path), ("lattice_staircase", staircase_path),
                           ("lattice_tents", tents_path)])


def make_f003() -> None:
    """F-003: gap_TN(k) by parity of k, with the technical note's printed Table 1 (input under test)."""
    ef, ef_path = _load("edgeflip_k1_20")
    le, le_path = _load("legacy_edgeflip")
    fixture = ROOT / "tests" / "fixtures" / "tn_published.json"
    printed = json.loads(fixture.read_text())["table_1"]
    recs = sorted(ef["payload"]["records"], key=lambda r: r["k"])
    fig, ax = plt.subplots(1, 1, figsize=(PAGE_W_IN, PAGE_H_IN))
    even = [r for r in recs if r["k"] % 2 == 0]
    odd = [r for r in recs if r["k"] % 2 == 1]
    ax.loglog([r["k"] for r in even], [r["gap"] for r in even], marker="o", linestyle="None",
              markerfacecolor=COLOR_1, markeredgecolor=COLOR_1, label=r"$\mathrm{gap}_{\mathrm{TN}}(k)$, even $k$")
    ax.loglog([r["k"] for r in odd], [r["gap"] for r in odd], marker="^", linestyle="None",
              markerfacecolor=COLOR_2, markeredgecolor=COLOR_2, label=r"$\mathrm{gap}_{\mathrm{TN}}(k)$, odd $k$")
    ax.loglog([r["k"] for r in printed], [r["gap"] for r in printed], marker="s", linestyle="None",
              markerfacecolor="none", markeredgecolor="black", label="technical note, Table 1 (as printed)")
    ax.set_xlabel(r"$k$")
    ax.set_ylabel(r"$\mathrm{gap}_{\mathrm{TN}}(k)$")
    ax.set_xticks([1, 2, 3, 4, 6, 8, 12, 16, 20])
    ax.set_xticklabels(["1", "2", "3", "4", "6", "8", "12", "16", "20"])
    ax.minorticks_off()
    ax.legend(loc="best", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "F-003.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    _write_meta("F-003", [("edgeflip_k1_20", ef_path), ("legacy_edgeflip", le_path)], inputs=[fixture])


def make_f004() -> None:
    """F-004: kernel dimension z(k) of H_TN vs k, with 2(k+1), (k+1)^2 and the in-TV dimension (D_c convention)."""
    ef, ef_path = _load("edgeflip_k1_20")
    recs = sorted(ef["payload"]["records"], key=lambda r: r["k"])
    ks = list(range(1, 21))
    fig, ax = plt.subplots(1, 1, figsize=(PAGE_W_IN, PAGE_H_IN))
    ax.semilogy(ks, [(k + 1) ** 2 for k in ks], linestyle="-", color="0.5", linewidth=1.2,
                label=r"formula $(k+1)^2$ (TV projector rank, $k \leq 13$)", zorder=1)
    ax.semilogy(ks, [2 * (k + 1) for k in ks], linestyle="--", color="0.6", linewidth=1.2,
                label=r"technical note's formula $2(k+1)$", zorder=1)
    ax.semilogy([r["k"] for r in recs], [r["ker_dim"] for r in recs], marker="o", linestyle="None",
                markerfacecolor=COLOR_1, markeredgecolor=COLOR_1, label=r"$z(k)=\dim\ker H_{\mathrm{TN}}$", zorder=2)
    tv = [r for r in recs if "tv_dc" in r]
    ax.semilogy([r["k"] for r in tv], [r["tv_dc"]["dim_kernel_in_tv"] for r in tv], marker="D",
                linestyle="None", markerfacecolor="none", markeredgecolor=COLOR_2,
                label=r"in TV space ($D_c$ convention)", zorder=2)
    ax.set_xlabel(r"$k$")
    ax.set_ylabel(r"$\dim\ker$")
    ax.set_xticks(ks)
    ax.legend(loc="best", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "F-004.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    _write_meta("F-004", [("edgeflip_k1_20", ef_path)])


def main() -> int:
    FIGURES.mkdir(parents=True, exist_ok=True)
    make_f001()
    make_f002()
    make_f003()
    make_f004()
    print("wrote figures/F-001.pdf .. F-004.pdf (+ .meta.json)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
