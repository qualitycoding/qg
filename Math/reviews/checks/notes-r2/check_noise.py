"""M-007 section 1: size, relative to the 6j, of the float64 terms whose numerator [z+1]! is exactly 0.
Object under test: SU2k.qfact/_tri_delta as used by SU2k.sixj."""
import itertools, math
from tvtorus.qgroup import SU2k
for k in (4,8,12,15):
    G = SU2k(k); m=k+2; L=range(k+1)
    tri=[t for t in itertools.product(L,repeat=3) if G.admissible(*t)]; ts=set(tri)
    D={t: math.sqrt(G._tri_delta(*t)) for t in tri}
    worst=0.0; n=0
    for j1,j2,j3 in tri:
        for j4,j5,j6 in itertools.product(L,repeat=3):
            tr=[(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
            if not (tr[1] in ts and tr[2] in ts and tr[3] in ts): continue
            a=[sum(t)//2 for t in tr]; b=[(j1+j2+j4+j5)//2,(j2+j3+j5+j6)//2,(j1+j3+j4+j6)//2]
            noise=0.0
            for z in range(max(a),min(b)+1):
                if z+1<m: continue
                den=1.0
                for v in a: den*=G.qfact(z-v)
                for v in b: den*=G.qfact(v-z)
                noise+=abs(G.qfact(z+1)/den); n+=1
            if noise: worst=max(worst, noise*D[tr[0]]*D[tr[1]]*D[tr[2]]*D[tr[3]])
    print(f"k={k}: {n} vanishing terms, largest float contribution to a 6j symbol {worst:.2e}")
