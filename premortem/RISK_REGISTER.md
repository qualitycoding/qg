# Risk register (R-###; this run uses R-101+, D-108)

Severity per Global Rule 4; likelihood L/M/H. Mitigations name the plan control.

| ID | Description | Lens | Severity | Likelihood | Root cause | Traces to | Mitigation | Status |
|---|---|---|---|---|---|---|---|---|
| R-101 | Planning research reached saturation only after R5 falsified C-116; a similar list-reading error could remain in a claim not re-derived by code. | invalid research assumptions | High → Medium after mitigation | L | Patterns read off lists by eye | C-116, M-014 | Every "only/never/for all" claim computed by `pattern.py`; T-210 asserts the exact set {14, 16}; R5 third construction | mitigated |
| R-104 | M-004's citation (TV = RT(Z(C)); Müger) cannot be pinned (arXiv unreachable); a referee treats an unsupported dimension claim as a rigour gap. | rigor / publication | High → Medium | M | Egress policy | C-143, C-144, M-004, G-R02 | D-105 fallback wording (Rule 7), T-145, G-001 Q4 (human may supply locators); the dimension is also checked numerically (rank (k+1)² for k = 2..12) | mitigated |
| R-105 | Zenodo new-version permissions differ from the assumed (owner/shared edit). | operational | Medium | L | C-151 single-source | G-002 | Human performs the deposit (D-115) | accepted |
| R-106 | arXiv fallback venue policies unverified (category, endorsement, AI policy). | venue policy | Low | M | arXiv unreachable | C-152, CK-18 | Fallback only; G-002 manual checklist item | accepted |
| R-112 | Mutation testing omitted (D-123); a weak test could let a wrong implementation pass. | technical correctness | Medium | L | Budget | D-123 | Value-level tests against three independent constructions; S-ADVERSARIAL | accepted |

Further risks are added by the pre-mortem rounds (`premortem/round-N.md`).
| R-113 | The amendments made after cold-read pass 5 (the protocol's last pass: deposit title from `pdftitle`, gauge macro owner, memory pre-flight multiplier) were not verified by a further cold read. | implementer misinterpretation | High → Medium after mitigation | L | Cold-read pass limit (3.6.3) | `plan/cold-read/pass-5.md`, S-108, S-111, S-112 | Each amendment is a single explicit sentence naming file, value and rule; the pre-mortem round 1 re-reads the changed steps under the "implementer misinterpretation" lens | mitigated (to be confirmed in round 1) |
