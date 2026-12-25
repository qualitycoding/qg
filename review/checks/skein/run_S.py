from tl import *
for k in range(1,26):
    r=k+2; p,z=prime_root(4*r)
    T=TL(Fp(p),z); F=T.F
    th=lambda l: F.mul(F.n((-1)**l), F.pw(T.A,l*l+2*l))
    def S(m,n):
        t=0
        for l in range(abs(m-n),min(m+n,2*k-m-n)+1,2): t=F.add(t,F.mul(th(l),T.Delta(l)))
        return F.mul(t,F.inv(F.mul(th(m),th(n))))
    M=[[S(m,n) for n in range(k+1)] for m in range(k+1)]
    D2=sum(T.Delta(n)**2 for n in range(k+1))%p
    for m in range(k+1):
        for n in range(k+1):
            assert M[m][n]==F.mul(F.n((-1)**(m+n)),T.qi((m+1)*(n+1)))
            assert sum(M[m][l]*M[l][n] for l in range(k+1))%p==(D2 if m==n else 0)
print('Hopf link (via fusion+twist) = (-1)^{m+n}[(m+1)(n+1)] and S^2=D^2 I, k<=25: ok')
