"""Independent tent operators (own 6j in float via q6j at 30 digits -> float64) on torus_lattice; Theorem A/B/FUS checks + negative controls.
Uses from the repo ONLY: torus_lattice, admissible_basis (data structures)."""
import sys, itertools, collections
sys.path.insert(0,'.')
import numpy as np, scipy.sparse as sps
from q6j import Q, mp
from tvtorus.lattice import torus_lattice, admissible_basis

def build(T,k,mode='tv'):
    Qk=Q(k); L=range(k+1)
    d=[float(Qk.d(n)) for n in L]
    wt=[complex(Qk.w(n)) for n in L]
    D2=float(Qk.D2())
    basis=admissible_basis(T,k); idx={b:i for i,b in enumerate(basis)}; N=len(basis)
    tauc={}
    def tau(*j):
        if j not in tauc:
            v=Qk.sixj(*j)
            if v==0: tauc[j]=0j
            else:
                ph = (-1j)**(sum(j)%4) if mode!='nophase' else 1
                tauc[j]=complex(ph*v)
        return tauc[j]
    out=[]
    for v in range(T.n_vertices):
        # star data (distinct-vertex triangles)
        loc=[];inc=set()
        for (p,q,r,e1,e2,e3) in T.triangles:
            if v not in (p,q,r): continue
            pr=[((p,q),e1),((q,r),e2),((p,r),e3)]
            ev=[e for (a,b),e in pr if v in (a,b)]; el=[e for (a,b),e in pr if v not in (a,b)]
            assert len(ev)==2 and len(el)==1
            loc.append((ev[0],ev[1],el[0])); inc.update(ev)
        inc=sorted(inc)
        local={}   # key -> list of (ytuple, vector over t)
        mats=[ ([],[],[]) for _ in L]
        for i,x in enumerate(basis):
            key=(tuple(x[e] for e in inc),tuple(x[e3] for (_,_,e3) in loc))
            if key not in local:
                lst=[]
                for yv in itertools.product(L,repeat=len(inc)):
                    y=dict(zip(inc,yv))
                    # quick face prune
                    vals=[]
                    ok=False
                    for t in L:
                        term=1+0j
                        for (e1,e2,el) in loc:
                            term*=tau(t,y[e1],x[e1],x[el],x[e2],y[e2])
                            if term==0: break
                        if term!=0: ok=True
                        vals.append(term)
                    if not ok: continue
                    wf=1+0j
                    for e in inc:
                        if mode=='tv': wf*=wt[x[e]]*wt[y[e]]
                        else: wf*=(d[x[e]]*d[y[e]])**0.5
                    lst.append((yv,[vv*wf for vv in vals]))
                local[key]=lst
            for yv,vals in local[key]:
                y=list(x)
                for e,s in zip(inc,yv): y[e]=s
                j=idx.get(tuple(y))
                if j is None: continue
                for t in L:
                    if vals[t]!=0:
                        mats[t][0].append(i);mats[t][1].append(j);mats[t][2].append(vals[t])
        Lam=[]
        for t in L:
            M=sps.csr_matrix((mats[t][2],(mats[t][0],mats[t][1])),shape=(N,N))
            Lam.append(M)
        out.append(Lam)
    return N,Qk,Lam and out

def nrm(M): 
    return abs(M).max() if M.nnz else 0.0

if __name__=='__main__':
    Lx,Ly,k=map(int,sys.argv[1:4])
    T=torus_lattice(Lx,Ly)
    N,Qk,Lams=build(T,k)
    print(T.name,'k',k,'N',N,flush=True)
    d=[float(Qk.d(n)) for n in range(k+1)]; D2=float(Qk.D2())
    w2=[(-1)**n*d[n] for n in range(k+1)]
    adm=lambda a,b,c: Qk.adm(a,b,c)
    # reality, symmetry
    ri=max(nrm(M.imag) for L in Lams for M in L); sy=max(nrm(M-M.T) for L in Lams for M in L)
    print('max imag',ri,'max asym',sy)
    # Theorem A
    wa=0
    for v,L in enumerate(Lams):
        for t in range(k+1):
            for u in range(k+1):
                R=L[t]@L[u]
                for r in range(k+1):
                    if adm(t,u,r): R=R-L[r]
                wa=max(wa,nrm(R))
    print('Theorem A  max|Lt Lu - sum N Lr| =',wa)
    # negative control A: drop one r
    # Theorem B
    wb=0; pairs=0
    V=T.n_vertices
    for v in range(V):
        for w in range(v+1,V):
            for t in range(k+1):
                for u in range(k+1):
                    C=Lams[v][t]@Lams[w][u]-Lams[w][u]@Lams[v][t]
                    wb=max(wb,nrm(C))
            pairs+=1
    print('Theorem B  max per-label commutator over',pairs,'vertex pairs =',wb)
    # negative control: commutator magnitude of a tent with a wrong operator -- noncommuting pair control: Lambda^v_t with shifted-weights tent P'_w
    Ps=[sum(w2[t]*L[t] for t in range(k+1))/D2 for L in Lams]
    idem=max(nrm(P@P-P) for P in Ps); com=max(nrm(Ps[a]@Ps[b]-Ps[b]@Ps[a]) for a in range(V) for b in range(a+1,V))
    print('P idempotence',idem,'P commutator',com)
    # trace of product without forming it fully: tr = sum_i (P0 P1 ... )_ii via sparse chain (can be dense for large N)
    Pi=sps.identity(N,format='csr')
    for P in Ps: Pi=(Pi@P).tocsr()
    tr=Pi.diagonal().sum(); print('tr Pi',tr,'expected',(k+1)**2, ' idem(Pi)', (nrm(Pi@Pi-Pi) if N<6000 else 'skipped (memory)'))
    # negative controls
    # (1) wrong weights d_t instead of w_t^2 -- Remark in note says STILL a projector; verify
    Pd=[sum(d[t]*L[t] for t in range(k+1))/D2 for L in Lams]
    print('[remark] P\' (d_t weights) idem',max(nrm(P@P-P) for P in Pd),'comm',max(nrm(Pd[a]@Pd[b]-Pd[b]@Pd[a]) for a in range(V) for b in range(a+1,V)))
    # (2) wrong normalisation D^2 -> D^2*1.1
    print('[neg] wrong D2 idem',max(nrm((P/1.1)@(P/1.1)-P/1.1) for P in Ps))
    # (3) FUS violated: use w_t^2 -> |w_t^2| with extra sign flip on a single t
    Pw=[sum((w2[t] if t!=0 else -w2[t])*L[t] for t in range(k+1))/D2 for L in Lams]
    print('[neg] flipped sign of t=0 weight idem',max(nrm(P@P-P) for P in Pw))
    # (4) no-phase operator
    N2,_,Ln=build(T,k,'nophase')
    Pn=[sum(d[t]*L[t] for t in range(k+1))/D2 for L in Ln]
    print('[neg] nophase positive-weight tents idem',max(nrm(P@P-P) for P in Pn), 'max imag', max(nrm(P.imag) for P in Pn))
