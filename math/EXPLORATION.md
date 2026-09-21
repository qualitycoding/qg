# Exploration (2A.0) — budget: ≤ 6 plan steps, ≤ 10 CPU-hours (A-011)

## Question
Is there a well-defined, genuinely k-dependent spectral quantity of the TV vertex-projector Hamiltonian on the torus that is worth reporting in the correction note?

## Candidates
### X-001 — integer gap of H_loc
Statement (restricted to the computed cases of configs/explore_x001.json: T_{2×2}, T_{3×3}, T_{3×2}; Lx, Ly ≥ 2): gap(H_loc) = 2 if k = 1 and gap(H_loc) = 1 if k ∈ {2, 3}.
- Evidence: `numerically-supported` (C-026): k=1 on 3×3 and 2×2 → gap 2; k=2 on 2×2 → gap 1.
- Heuristic (Remark only): a single violated vertex carries a single non-trivial anyon x of Z(SU(2)_k) ≅ SU(2)_k ⊠ SU(2)_k-bar. On a closed torus a single puncture labelled x has state space of dimension Σ_y N_{x y}^{y} (sum over anyons y). For k = 1 (abelian doubled semion) this vanishes for every x ≠ 1, so excitations come in pairs (gap 2). For k ≥ 2, x = (1 ⊠ 1) has N_{x,(½⊠½)}^{(½⊠½)} = 1 > 0, so single-vertex excitations are allowed (gap 1). This argument identifies neither which x a vertex violation carries nor lattice-size effects; it is motivation only.
- Strategies: (primary) numerical survey on lattices within budget; (fallback) state only the integer-spectrum Lemma M-002 with the observed values in a table, no conjecture.
- Switching rule: if any computed case contradicts X-001, drop X-001 (no conjecture stated) and report the observed integer gaps in a table as data only.

### X-002 — k-dependence of level multiplicities (rejected)
Multiplicities of H_loc levels depend on k and lattice, but they are combinatorial consequences of anyon counting with no physical interpretation in this note. Rejected (no deliverable informed).

### X-003 — legacy-style Λ-scaling of any gap (rejected)
By M-001/M-002 all gaps are integers; no power-law scaling can exist. Rejected.

## Exit
X-001 is **converted into an implementer exploration step (S-011) followed by gate G-001**, with the Rule 8 result-pivot rule above. It can only ever be stated as a Conjecture/Observation (Rule 7), never as a theorem.
