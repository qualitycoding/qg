"""Do equal face multisets (faces as unordered triples) force equal multisets of Q_i?  Labels <= 8."""
import itertools
seen={}; n=bad=0
for a,b,c,d,e,f in itertools.product(range(9),repeat=6):
    F=[(a,b,c),(a,e,f),(d,b,f),(d,e,c)]
    if not all(abs(x-y)<=z<=x+y and (x+y+z)%2==0 for x,y,z in F): continue
    n+=1
    key=tuple(sorted(tuple(sorted(t)) for t in F))
    Q=tuple(sorted([(a+b+d+e)//2,(a+c+d+f)//2,(b+c+e+f)//2]))
    bad+= seen.setdefault(key,Q)!=Q
print("tuples",n,"face multisets",len(seen),"conflicting Q",bad)
