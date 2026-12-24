import sys, itertools, random
sys.path.insert(0,'/home/claude/review/be-d2')
import mpmath as mp
from be_check import Q
from be_check2 import gen_sample
mp.mp.dps=50
# 1. tetrahedral symmetry of own sixj: generate 24-element group as perms of 6 slots preserving the face set
base = ('A','B','C','D','E','F')
def fs(s):
    A,B,C,D,E,F=s; return frozenset(frozenset(t) for t in [(A,B,C),(A,E,F),(D,B,F),(D,E,C)])
grp=[p for p in itertools.permutations(range(6)) if fs(tuple(base[i] for i in p))==fs(base)]
print('group order', len(grp))
rng=random.Random(5)
for k in (13,17,20):
    Qk=Q(k); mx=0; n=0
    for _ in range(40):
        s=gen_sample(Qk,rng,list('ABCDEF'),[('A','B','C'),('A','E','F'),('D','B','F'),('D','E','C')])
        if not s: continue
        v=[s[c] for c in 'ABCDEF']; ref=Qk.sixj(*v)
        for p in grp:
            mx=max(mx,abs(Qk.sixj(*[v[i] for i in p])-ref)); 
        n+=1
    print('k',k,'symmetry max dev over',n,'tuples x24:',mp.nstr(mx,3))
# 2. orbit machinery of the branch
sys.path.insert(0,'<worktree of origin/issue-38-biedenharn-elliott>/src')
