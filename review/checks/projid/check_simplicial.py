"""Is the staircase of torus_lattice(Lx,Ly) a genuine simplicial complex (distinct vertex sets, no repeated vertices in a simplex, edges determined by endpoints)?"""
import itertools
def stair_simplicial(Lx,Ly):
    vid=lambda x,y:(x%Lx)*Ly+(y%Ly)
    tris=[]
    for x in range(Lx):
        for y in range(Ly):
            tris.append((vid(x,y),vid(x+1,y),vid(x+1,y+1)))
            tris.append((vid(x,y),vid(x,y+1),vid(x+1,y+1)))
    tets=[]
    for (a,b,c) in tris:
        # [0,1,2,2'] [0,1,1',2'] [0,0',1',2'] ; vertex (v,level)
        tets.append(((a,0),(b,0),(c,0),(c,1)))
        tets.append(((a,0),(b,0),(b,1),(c,1)))
        tets.append(((a,0),(a,1),(b,1),(c,1)))
    nodup=all(len(set(t))==4 for t in tets)
    distinct=len({frozenset(t) for t in tets})==len(tets)
    # edge multiplicity: number of distinct edge classes must equal number of distinct vertex pairs 
    pairs=set(); 
    for t in tets:
        for p in itertools.combinations(t,2): pairs.add(frozenset(p))
    return nodup,distinct,len(pairs),len(tets)
for L in [(1,1),(2,2),(2,3),(3,2),(3,3),(3,4),(4,4),(5,5)]:
    nd,ds,npairs,nt=stair_simplicial(*L)
    Lx,Ly=L; V=Lx*Ly;E=3*V
    expected_edges=3*E+V  # 2E boundary + V vertical + E diagonals = 3E+V
    print(L,"tets have 4 distinct vertices:",nd,"tets distinct:",ds,"vertex pairs/edges:",npairs,"expected edges",expected_edges,"=> simplicial" if nd and ds and npairs==expected_edges else "=> NOT simplicial")
