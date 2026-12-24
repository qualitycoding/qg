import numpy as np
rng=np.random.default_rng(1)
# (A) similarity / rank argument on random structured matrices + negative controls
N,r=12,5
Q,_=np.linalg.qr(rng.normal(size=(N,N))); P0=Q[:,:r]@Q[:,:r].T
s=rng.uniform(.5,3,N); W=np.diag(s**2); S=np.diag(s)
R=np.linalg.inv(S)@P0@np.linalg.inv(S)
P=S@R@S
print('A: R=R^T',np.allclose(R,R.T),' RWR=R',np.allclose(R@W@R,R),' tr(RW)=',round(np.trace(R@W),10),
      ' P^2=P',np.allclose(P@P,P),' rank P',np.linalg.matrix_rank(P),' RW similar to P: eig equal',
      np.allclose(sorted(np.linalg.eigvals(R@W).real),sorted(np.linalg.eigvals(P).real)))
Rb=R.copy(); Rb[0,1]+=0.3   # negative control: breaks symmetry
Pb=S@Rb@S
print('A neg: R=R^T',np.allclose(Rb,Rb.T),' RWR=R',np.allclose(Rb@W@Rb,Rb),' P=P^T',np.allclose(Pb,Pb.T))
Wbad=np.diag(s**2*rng.uniform(.9,1.1,N))  # S^2 != W: idempotence of RW does not give idempotent P=SRS
print('A neg (W != S^2): P^2=P',np.allclose(S@R@S@S@R@S,S@R@S), ' with wrong W RWR=R',np.allclose(R@Wbad@R,R))
# (B) Kato bound ||P_T-P_D||<= 2|S| ||E|| /(delta-2||E||) for non-normal T=D+E
def trial(scale):
    n=9; D=np.sort(rng.normal(size=n))*2
    Sset=[0,1,2]; delta=min(abs(D[i]-D[j]) for i in Sset for j in range(n) if j not in Sset)
    E=rng.normal(size=(n,n)); np.fill_diagonal(E,0); E*=scale*delta/np.linalg.norm(E,2)
    T=np.diag(D)+E; w,V=np.linalg.eig(T); Vi=np.linalg.inv(V)
    sel=[i for i in range(n) if abs(w[i]-D[:3].mean())<abs(w[i]-D[3:].mean())] # crude
    idx=np.argsort(w.real)[:3]
    PT=V[:,idx]@Vi[idx,:]; PD=np.diag([1,1,1]+[0]*(n-3))
    act=np.linalg.norm(PT-PD,2); eE=np.linalg.norm(E,2)
    bnd=2*3*eE/(delta-2*eE) if delta>2*eE else np.inf
    return act,bnd
for sc in (0.05,0.2,0.45,0.49):
    res=[trial(sc) for _ in range(200)]
    print(f'Kato: ||E||/delta={sc}: violations of bound {sum(a>b for a,b in res)}/200, max actual/bound {max(a/b for a,b in res):.3f}')
