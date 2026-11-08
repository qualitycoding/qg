---
id: L-20261009T193603Z-ambient-git-config-breaks-fetch
title: "Proxy-injected GIT_CONFIG_* and GH_TOKEN variables break fetch with a valid token; token variable lost on environment reset"
status: active
supersedes: []
recurrence_of: null
occurrences: 3
severity: Medium
tags: [tech:git, tech:github, phase:verification, kind:environment]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:03Z
---
## Trigger
'Invalid username or token' from git fetch with a token known to be valid; env shows GIT_CONFIG_COUNT/GIT_CONFIG_KEY_*/GH_TOKEN/GITHUB_TOKEN set by the sandbox.
## What went wrong
Concluded the supplied token was invalid and asked for a replacement, when the ambient credential configuration was overriding the intended credential helper. The token variable was also lost on environment resets and had to be re-supplied several times.
## Correction
Unset GIT_CONFIG_*, GH_TOKEN and GITHUB_TOKEN in the command scope and used '-c credential.helper=' with GIT_ASKPASS (tools/git_askpass.sh).
## Prevention rule
Before diagnosing a git credential failure, print the names (never values) of GIT_*, GH_* and GITHUB_* variables and run the command with them unset and an explicit askpass helper; only then conclude the token is bad.
## Detection check
env | grep -E '^(GIT_CONFIG|GH_TOKEN|GITHUB_TOKEN)' | cut -d= -f1 was run before any 'token invalid' conclusion.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. Earlier-window fetch failures; tools/git_askpass.sh.
