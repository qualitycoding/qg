import sys, itertools
sys.path.insert(0,'<worktree of origin/issue-38-biedenharn-elliott>/src')
from tvtorus.exact_be import PERMS, image, tuples_six_faces, orbit_representatives
names=['ab','ac','bc','ad','bd','cd','ae','be','ce']
# independent: each of 12 point permutations sigma; derive slot permutation myself
def lab(u,v): return ''.join(sorted((u,v)))
def fs6(six):
    A,B,C,D,E,F=six; return frozenset(frozenset(t) for t in [(A,B,C),(A,E,F),(D,B,F),(D,E,C)])
LHS=[('ab','ac','bc','cd','bd','ad'),('ab','ac','bc','ce','be','ae')]
RHS=[('ab','ad','bd','r','be','ae'),('bc','bd','cd','r','ce','be'),('ac','ad','cd','r','ce','ae')]
def ren(sigma, name):
    return name if name=='r' else lab(sigma[name[0]],sigma[name[1]])
mine=[]
for abc in itertools.permutations('abc'):
    for de in ('de','ed'):
        sg=dict(zip('abc',abc)); sg['d'],sg['e']=de
        # invariance of face-set multisets under renaming
        l0=sorted(sorted(map(sorted,fs6(t))) for t in LHS)
        l1=sorted(sorted(map(sorted,fs6(tuple(ren(sg,x) for x in t)))) for t in LHS)
        r0=sorted(sorted(map(sorted,fs6(t))) for t in RHS)
        r1=sorted(sorted(map(sorted,fs6(tuple(ren(sg,x) for x in t)))) for t in RHS)
        assert l0==l1 and r0==r1, sg
        # label permutation: slot name -> slot name' ; y[ren(name)] = x[name]
        mine.append(tuple(names.index(ren(sg,n)) for n in names))
print('12 renamings preserve LHS and RHS factor multisets: OK')
print('my perms == their PERMS (as sets):', set(mine)==set(PERMS))
# orbit sizes count
for k in (2,3,4,5):
    full=sum(1 for _ in tuples_six_faces(k)); reps=list(orbit_representatives(k))
    # recompute orbits with my perms
    seen=set(); cnt=0
    for x in tuples_six_faces(k):
        if x in seen: continue
        orb={tuple(y) for y in [tuple(x[names.index(n)] if False else 0 for n in names)]}
        orb=set()
        for p in mine:
            y=[0]*9
            for i in range(9): y[p[i]]=x[i]
            orb.add(tuple(y))
        assert all(o in set([x])|orb for o in orb)
        seen|=orb; cnt+=1
    print(k,'full',full,'their reps',len(reps),'sum sizes',sum(s for _,s in reps),'my orbit count',cnt)
