"""Independent recount of the 24 triad occurrences, written from projectors._cylinder_minimal lines 45-55 (not from _sym_6js)."""
from collections import Counter
tri=lambda j:[(j[0],j[1],j[2]),(j[0],j[4],j[5]),(j[3],j[1],j[5]),(j[3],j[4],j[2])]
cnt=Counter()
for (e01,e12,e02) in ((0,1,2),(1,0,2)):
    D01,D12,D02=f'd{e01}',f'd{e12}',f'd{e02}'
    x01,x12,x02=f'x{e01}',f'x{e12}',f'x{e02}'
    y01,y12,y02=f'y{e01}',f'y{e12}',f'y{e02}'
    for j in [(x01,x12,x02,'t',D02,D12),('t',y01,D01,y12,D02,y02),(x01,'t',D01,y12,D02,D12)]:
        for t in tri(j): cnt[tuple(sorted(t))]+=1
print(sum(cnt.values()),'occurrences;',len(cnt),'types; all even:',all(v%2==0 for v in cnt.values()))
print('mixed x/y types:',[t for t in cnt if any(s[0]=='x' for s in t) and any(s[0]=='y' for s in t)])
for t,v in sorted(cnt.items()): print(t,v)
