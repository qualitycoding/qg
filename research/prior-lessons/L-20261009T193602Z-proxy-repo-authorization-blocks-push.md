---
id: L-20261009T193602Z-proxy-repo-authorization-blocks-push
title: "git push refused by proxy for repositories outside the session's authorized set; fresh tokens do not help"
status: active
supersedes: []
recurrence_of: L-20261009T120018Z-pat-in-chat-did-not-grant-repo-access-in-session
occurrences: 3
severity: High
tags: [tech:github, tech:git, phase:release, kind:permissions]
recorded_by: implementer
run: "tvrem-20260921T161309Z (branch impl-tv-remediation)"
recorded_at: 2026-10-09T19:36:02Z
---
## Trigger
'access denied by the git proxy: <owner>/<repo> is not in this session's authorized repository set' on git push, or 'GitHub access to this repository is not enabled for this session' from gh api.
## What went wrong
After push failures the agent repeatedly asked the human for fresh personal access tokens and re-tried with them, although the refusal is by repository authorization at the proxy and is independent of any token.
## Correction
Recognised the proxy message, stopped asking for tokens, and switched to a manual-upload workflow (zip mirroring repo paths, uploaded by the human through the GitHub web UI, verified with git fetch and tree-hash comparison).
## Prevention rule
Strengthened (this is a recurrence of the pasted-token lessons): on the first push failure, read the error text; call add_repo with access push if the tool exists, and if it does not, say so and ask the human to attach the repository; if it names the proxy or authorized repository set, do not request or retry with tokens: tell the human the repository must be attached to the session, or switch to the manual-upload workflow in K-20261009T193503Z-github-web-upload-tree-hash.
## Detection check
Count of token requests to the human after the first proxy error message in the transcript is 0.
## Evidence
Recorded retroactively (S-RETRO, 2026-10-09) from the run's history. Session transcript; DEVIATIONS.md S-001-D1; repeated 'git push' failures in S-012..S-018.
