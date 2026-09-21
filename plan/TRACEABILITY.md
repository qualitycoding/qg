# Traceability

## Success criteria → evidence → steps
| SC | Tests / statements | Steps |
|---|---|---|
| SC-1 | T-030, T-031, T-032; M-001, M-005, M-007 | S-006, S-009 |
| SC-2 | T-001..T-009; M-008 | S-003 |
| SC-3 | T-020..T-024; M-003 | S-004, S-009 |
| SC-4 | T-033, T-035, T-036, T-037, T-038, T-039; M-002, M-005 | S-006, S-008, S-009 |
| SC-5 | T-040..T-047; M-006, M-009 | S-005, S-009 |
| SC-6 | T-050..T-055 | S-007 |
| SC-7 | T-060, T-061, T-062 | S-006, S-016 |
| SC-8 | T-063, T-064; G-003 | S-009 |
| SC-9 | T-070..T-073; F-001, F-002 | S-013, S-014 |
| SC-10 | T-080..T-090 | S-014, S-016 |
| SC-11 | M-001..M-009 (EVIDENCE_LOG) | S-002, S-014, S-016 |
| SC-12 | GATE-G-002.md response | S-017, S-018, S-019 |
| SC-13 | T-095; X-001 | S-011, S-012 |

## Tests → requirement
| Test | Requirement / claim / statement |
|---|---|
| T-001 | SC-2; C-004, C-005 |
| T-002 | SC-2; M-008 |
| T-005 | SC-2; M-008 |
| T-003 | SC-2; C-022 |
| T-004 | SC-2; C-023 |
| T-006 | SC-2; A-009 (precision cross-check) |
| T-007 | SC-2; D-002 (invalid input) |
| T-008 | SC-2; M-003 hypotheses H1–H4 |
| T-009 | SC-2; A-020 |
| T-020, T-021 | SC-3; M-003 |
| T-022 | SC-3; C-010 |
| T-023 | SC-3; NOTATION triangulations |
| T-024 | SC-3; D-002 (invalid input) |
| T-030, T-031 | SC-1; M-004, M-005 |
| T-032 | SC-1; M-001, M-007 |
| T-033 | SC-4; M-005, C-011 |
| T-035 | SC-4; C-025, M-002 hypotheses |
| T-036 | SC-4; M-002, M-005 |
| T-037 | SC-4, SC-8; C-025 |
| T-038 | SC-4; C-012 (negative control) |
| T-039 | SC-4; M-001, M-002 edge cases |
| T-040 | SC-5; C-005 |
| T-041, T-042 | SC-5; M-006 |
| T-043 | SC-5; C-007 |
| T-044 | SC-5; C-008 |
| T-045 | SC-5; C-015 |
| T-046 | SC-5; C-007, C-008, D-005 |
| T-047 | SC-5; M-009, C-013, C-014 |
| T-050, T-052 | SC-6; D-008 |
| T-051 | SC-6; A-009 reproducibility |
| T-053 | SC-6; D-009 (configuration errors) |
| T-054 | SC-6; plan 3.4 resume |
| T-055 | SC-6; resource exhaustion |
| T-060 | SC-7; threat model (no network) |
| T-061 | SC-7; A-019 |
| T-062 | SC-7; D-011 |
| T-063, T-064 | SC-8; A-009 |
| T-070 | SC-9; figures/SPEC.md (one-command regeneration) |
| T-071 | SC-9; fonts embedded |
| T-072 | SC-9; provenance of plotted data |
| T-073 | SC-9, SC-10 |
| T-080 | SC-10; CK-15 build |
| T-081 | SC-10; clean log |
| T-082 | SC-10; chktex |
| T-083 | SC-10; CK-16 DOIs |
| T-084 | SC-10; figure refs |
| T-085 | SC-10; Rule 9 generated numbers |
| T-086 | SC-10; CK-01..CK-14 |
| T-087 | SC-10; notation lint |
| T-088 | SC-10; Rule 9 generated values |
| T-090 | SC-10; Rule 9 integrity |
| T-095 | SC-13; X-001 |

## Statements → deliverable location
| M / X | Manuscript location (OUTLINE) | Code/test evidence |
|---|---|---|
| M-001 | §3 Lemma 1 | T-032, T-039 |
| M-002 | §3 Lemma 2 | T-036, T-039 |
| M-003 | §2 Proposition 1 | T-020..T-022 |
| M-004 | §3 (cited fact + Observation) | T-030, T-031 |
| M-005 | §3 Observation 1 | T-030, T-031, T-033, T-035..T-037 |
| M-006 | §4 E1 | T-041, T-042 |
| M-007 | §3 Main result | T-032, F-001 |
| M-008 | §2 Methods (cited) | T-002..T-005 |
| M-009 | §4 E3 Lemma 3 | T-047 |
| X-001 | §3 refined lattices (per G-001) | T-095 |

## Figures → deliverable location
| F | Manuscript | Producing step | Tests |
|---|---|---|---|
| F-001 | §3 Main result, §4 E1 (`fig:F-001`) | S-013 | T-070..T-073 |
| F-002 | §3 dimension paragraph, §4 E2 (`fig:F-002`) | S-013 | T-070..T-073 |

## Manuscript claims → evidence
Every paragraph-level claim and its evidence IDs: manuscript/OUTLINE.md (table). T-085/T-088 enforce that result numbers come from code; T-090 enforces that withdrawn claims appear only inside `legacyquote`.
