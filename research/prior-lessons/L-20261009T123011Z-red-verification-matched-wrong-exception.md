---
id: L-20261009T123011Z-red-verification-matched-wrong-exception
title: "Red verification showed 171 failures and one pass because pytest.raises(RuntimeError) matched NotImplementedError"
status: active
supersedes: []
recurrence_of: L-20261009T140009Z-the-red-verification-classifier-mis-read-junit-failure-and-e
occurrences: 2
severity: Low
tags: [tech:pytest, phase:specification, kind:verification-gap]
recorded_by: implementer
run: chat-20261009-tracer-9-gt-obd
recorded_at: 2026-10-09T12:30:11Z
---
## Trigger
Frozen tests are checked against stubs to prove they fail before the implementation exists.
## What went wrong
T-O08 first failed with AttributeError because the stub lacked import json. After that, the red run reported 171 failed and 1 passed: NotImplementedError is a subclass of RuntimeError, so pytest.raises(RuntimeError) passed against the stub. The test was changed to use a custom DiskFull(Exception) class, giving 172 failed (174 after later additions).
## Correction
Switched T-O08 to a dedicated exception class and re-ran the red check; every case failed.
## Prevention rule
In red verification, treat any passing test as a defect in the test. Use dedicated exception classes in assertions about failure paths, never builtins that a stub may raise.
## Detection check
Run: pytest -q against the stubs ; the passed count must be 0.
## Evidence
qualitycoding/tracer-diagnosticiser, branch impl/tracer-diag (tip 23cd4a0): tests/ (T-O08) and the red verification output. Recorded retroactively when the addendum was adopted after the run.
