import sys,math,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
from stair import *
def analyse(name,tris,nV,nE,k,modes=('dg','principal','ctrl_nophase_signed','ctrl_phase_posweights')):
    q=Q(k); B=basis(tris,nE,k); N=len(B)
    P=amplitudes(q,tris,nV,nE,'positive',B).real
    res={}
    for m in modes:
        A=amplitudes(q,tris,nV,nE,m,B)
        # moduli
        sup=(np.abs(P)>1e-12)|(np.abs(A)>1e-12)
        modd=np.abs(np.abs(A)-np.abs(P)).max()
        ratio=np.zeros_like(P); mk=np.abs(P)>1e-12
        ratio[mk]=(A[mk]/P[mk]).real
        imag=np.abs(A.imag).max()
        pm=(np.abs(ratio[mk])-1).__abs__().max() if mk.any() else 0
        # find g,h: ratio = g(x)h(y) on support -> BFS
        g=np.zeros(N); h=np.zeros(N)
        Pm=np.abs(P)>1e-12
        okgh=True
        # bipartite BFS over rows/cols
        seenr=set(); seenc=set()
        for r0 in range(N):
            if r0 in seenr: continue
            g[r0]=1; seenr.add(r0); stack=[('r',r0)]
            while stack:
                t,i=stack.pop()
                if t=='r':
                    for j in np.nonzero(Pm[i])[0]:
                        val=ratio[i,j]/g[i]
                        if j in seenc:
                            if abs(h[j]-val)>1e-8: okgh=False
                        else: h[j]=val; seenc.add(j); stack.append(('c',j))
                else:
                    for r in np.nonzero(Pm[:,i])[0]:
                        val=ratio[r,i]/h[i]
                        if r in seenr:
                            if abs(g[r]-val)>1e-8: okgh=False
                        else: g[r]=val; seenr.add(r); stack.append(('r',r))
        # h==g up to per-component constant? test A == Gp P Gp  for some Gp: use g with component constant fixed by diagonal if possible
        # test via sign graph: A[x,y]*P[x,y] sign = g(x)g(y)?
        # Check A_ij*P_ij*P_ji*A_ji>0 and balance: use A = g P h; A idempotent? 
        idemA=np.abs(A@A-A).max(); idemP=np.abs(P@P-P).max()
        symA=np.abs(A-A.T).max()
        # g==h test: is there a +-1 diagonal Gp with A=Gp P Gp ?  solve per component: g(x)h(y) with h=c*g' ...
        # simple test: A symmetric  <=> h=g up to per-component consts (given P symmetric)
        # is there +-1 diagonal Gp with A = Gp P Gp ?  per support component, g from BFS, h=c*g
        comps_ok=True
        Gp=np.where(np.abs(g)>0,g,1.0)
        cmax=np.abs(A-(Gp[:,None]*P*Gp[None,:])).max() if okgh else float('nan')
        res[m]=dict(gg=cmax,modulus=modd,imag=imag,okgh=okgh,idemA=idemA,idemP=idemP,symA=symA,traceA=np.trace(A).real,traceP=np.trace(P).real,supp_diff=int(((np.abs(P)>1e-12)!=(np.abs(A)>1e-12)).sum()),ratio_vals=sorted(set(np.round(ratio[mk],6))))
    print(f"{name} k={k} N={N} P: idem={idemP:.1e} trace={np.trace(P):.9f} (k+1)^2={(k+1)**2}")
    for m,r in res.items():
        print(f"   {m:9s}: max||A|-|P||={r['modulus']:.1e} suppdiff={r['supp_diff']} maxImag={r['imag']:.1e} ratio values={r['ratio_vals'][:6]} g,h consistent={r['okgh']} max|A-gPg|={r['gg']:.1e} A idem={r['idemA']:.1e} A sym={r['symA']:.1e} trA={r['traceA']:.9f}")
    return B,P
if __name__=='__main__':
    t=tmin()
    for k in (1,2,3,4): analyse('T_min',*t,k)
    t=lattice(2,2)
    analyse('T_2x2',*t,1)
