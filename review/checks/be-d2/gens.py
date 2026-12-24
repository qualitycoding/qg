gens=[(1,0,2,4,3,5),(0,2,1,3,5,4),(3,4,2,0,1,5),(0,4,5,3,1,2)]  # T-002 generators as slot permutations
comp=lambda p,q: tuple(p[q[i]] for i in range(6))
G={tuple(range(6))}; fr=list(G)
while fr:
    n=[]
    for x in fr:
        for g in gens:
            y=comp(x,g)
            if y not in G: G.add(y); n.append(y)
    fr=n
print(len(G))  # 24
