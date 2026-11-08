---
id: L-20261009T123001Z-non-ascii-vin-uncaught
title: "A VIN decoded as strict ASCII raised an exception that the CLI did not catch"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [domain:automotive, tech:python, phase:implementation, kind:verification-gap]
recorded_by: implementer
run: chat-20261009-tracer-9-gt-obd
recorded_at: 2026-10-09T12:30:01Z
---
## Trigger
A parser decodes bytes from a device with errors='strict' and the caller catches only a fixed list of domain exceptions.
## What went wrong
vehicle.py line 15 decodes the mode 09 PID 02 payload with decode('ascii', errors='strict'). A byte above 0x7F (a corrupt frame, or a non-conforming ECU) raises UnicodeDecodeError, which is a ValueError. The except clauses at cli.py lines 102-110 do not list either, so the user would see a traceback instead of a clean error and a non-zero exit code.
## Correction
Not fixed: the project artefacts are read-only in this retrospective. Recorded as an open item for the project owner.
## Prevention rule
Bytes from a device are untrusted. Either catch decoding errors at the parser boundary and raise the project's own error type, or make the CLI catch ValueError. Add a test with a non-ASCII VIN payload.
## Detection check
Run: grep -n "decode(" src/**/*.py ; each hit needs a test feeding bytes above 0x7F and an assertion on the exception type.
## Evidence
qualitycoding/tracer-diagnosticiser, branch impl/tracer-diag (tip 23cd4a0): src/tracer_diag/vehicle.py:15; src/tracer_diag/cli.py:102-110. Confirmed by reading; not run on a bike. Recorded retroactively when the addendum was adopted after the run.
