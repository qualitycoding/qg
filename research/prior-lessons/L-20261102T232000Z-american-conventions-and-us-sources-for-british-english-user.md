---
id: L-20261102T232000Z-american-conventions-and-us-sources-for-british-english-user
title: "Wrote a grammar skill with American conventions and American sources; the person wanted British English and British academic references"
status: active
supersedes: []
recurrence_of: null
occurrences: 1
severity: Medium
tags: [domain:technical-writing, applies:all, phase:implementation, kind:wrong-assumption]
recorded_by: implementer
run: chat-20261102-proper-english-skill
recorded_at: 2026-11-02T23:20:00Z
---
## Trigger
Any task that produces prose, or rules about prose, for this person: documentation, skills, commit messages, replies, style guides. Signal: the person writes British spellings (for example "licence") and asks for "proper English". Nobody has said which variety, so the default is chosen silently.
## What went wrong
The first version of the `proper-english` skill silently took American English as the baseline. Its rules were backed by American sources (university writing centres, a US dictionary, US journalism and style handbooks) and none of its citations was a British academic source. It contained no British spelling rules (-ise, -yse), no single quotation marks, and gave no guidance for British punctuation. The person had to ask for British English and for academic references "like the Oxford English Dictionary", then wait for a second version. The rework also showed that rules taken from American sources can be wrong for British usage: the Oxford Advanced Learner's Dictionary records a singular or plural verb after "neither … nor" with two singular subjects (plural more informal), where the American sources had stated a single rule.
## Correction
Rewrote the skill for British English with British sources only (Oxford and Cambridge dictionaries and grammars, University of Oxford and MHRA style guides), marked every source as read, excerpt or consult, and flagged rules with no British authority as unverified. Pushed as qualitycoding/skills commit 5e43e60.
## Prevention rule
Write every piece of prose and every language rule for this person in British English (-ise/-yse, -our, -re, single quotation marks, day-month-year dates), and cite British academic or publisher sources (the Oxford English Dictionary, Oxford and Cambridge University Press works, university and learned-society style guides) instead of American ones, unless the person asks for another variety.
## Detection check
`grep -rniE "[a-z]+(ize|izing|ization|yze)\b|\bcolor|behavior|\bcenter\b|\bdefense\b" <changed prose files>` finds only quotations, identifiers and proper names; the reference list of any style or grammar document contains no purdue.edu, merriam-webster.com or chicagomanualofstyle.org entries.
## Evidence
Skill: https://github.com/qualitycoding/skills/tree/main/skills/proper-english (sources in references/sources.md). First version: commit f0163c7; British rewrite: commit 5e43e60. The person's correction: "British English please not American English. References should be academic references like Oxford English dictionary and the like, not US English." Recorded on the person's instruction.
