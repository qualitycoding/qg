"""Sanity control for r3_check.index_form: with the raw pentagon itself (renamed letters) as the target, the search does find solutions."""
import itertools
T = lambda s: s.split(",")
PAIR = [T("12,23,13,35,15,25"), T("13,34,14,45,15,35")]
SUM = [T("23,34,24,45,25,35"), T("12,24,14,45,15,25"), T("12,23,13,34,14,24")]
DL = [["v" + x for x in t] for t in SUM]
DR = [["v" + x for x in t] for t in PAIR]
n = 0
for sig in itertools.permutations(range(6)):
    for ps in itertools.permutations(range(3)):
        for pp in itertools.permutations(range(2)):
            m = {}
            ok = all(m.setdefault(src[s], tgt[sig[s]]) == tgt[sig[s]]
                     for src, tgt in [(DL[i], SUM[ps[i]]) for i in range(3)] + [(DR[i], PAIR[pp[i]]) for i in range(2)]
                     for s in range(6))
            n += ok and len(set(m.values())) == len(m) == 10
print("sanity solutions", n)
