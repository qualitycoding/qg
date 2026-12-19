"""Independent check for AMBIENT step 4: the D-003 staircase cylinder amplitude vanishes on inadmissible labellings.

Own code path (nothing imported from tvtorus except the *combinatorial data* of the triangulations: the
triangle list (p,q,r,e_pq,e_qr,e_pr) of minimal_torus() / torus_lattice(); repo 6j / cylinder_projector are
used ONLY as comparison oracles at the end):
  * own q-numbers, q-factorials, Racah-Wigner q-6j (formula written here), validated by tetrahedral symmetry and
    q-orthogonality on all admissible entries for k<=4, plus a sign-broken negative control that must fail;
  * own enumeration of admissible labellings of each triangulation (own triad rule: parity, triangle, level),
    compared with the Verlinde count N_T = sum_x S_0x^{-F} computed here;
  * own evaluation of the D-003 amplitude on the FULL label space ({0..k}^E) with a 6j that returns 0 off-triads,
    and, as a control of the mechanism, with the bottom-triad factor deleted (must give non-vanishing rows).
Amplitude (D-003, as in projectors._cylinder_general):
  P[x,y] = bw(x) bw(y) / D^{2V} * sum_{t in L^V, d in L^E} prod_t d_t * prod_e d_{d_e}
           * prod_{triangles (p,q,r,e_pq,e_qr,e_pr)} A * B * C
  A = 6j(x_pq, x_qr, x_pr ; t_r, d_pr, d_qr)
  B = 6j(x_pq, t_q, d_pq ; y_qr, d_pr, d_qr)
  C = 6j(t_p, y_pq, d_pq ; y_qr, d_pr, y_pr)
  bw(x) = sqrt(prod_e dim(x_e)),  dim(n) = [n+1],  D^2 = sum_n dim(n)^2.
"""
import itertools, math, sys, random
import numpy as np

class Q:
    def __init__(self, k, sign_bug=False):
        self.k = k; self.th = math.pi/(k+2); self.sign_bug = sign_bug
        self.qf = [1.0]
        for m in range(1, k+3):
            self.qf.append(self.qf[-1]*self.qn(m))   # includes [k+2]=0 -> later entries 0, never used for adm triads
        self.cache = {}
    def qn(self, m): return math.sin(m*self.th)/math.sin(self.th)
    def dim(self, n): return self.qn(n+1)
    def adm(self, a, b, c):
        return a<=b+c and b<=a+c and c<=a+b and (a+b+c)%2==0 and a+b+c<=2*self.k
    def six(self, j1,j2,j3,j4,j5,j6):
        key=(j1,j2,j3,j4,j5,j6)
        if key in self.cache: return self.cache[key]
        tr=[(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
        if not all(self.adm(*t) for t in tr):
            self.cache[key]=0.0; return 0.0
        def D2(a,b,c):
            return self.qf[(a+b-c)//2]*self.qf[(a-b+c)//2]*self.qf[(-a+b+c)//2]/self.qf[(a+b+c)//2+1]
        pref=math.sqrt(math.prod(D2(*t) for t in tr))
        a=[sum(t)//2 for t in tr]
        b=[(j1+j2+j4+j5)//2,(j2+j3+j5+j6)//2,(j1+j3+j4+j6)//2]
        s=0.0
        for z in range(max(a), min(b)+1):
            den=1.0
            for ai in a: den*=self.qf[z-ai]
            for bj in b: den*=self.qf[bj-z]
            sg = 1.0 if self.sign_bug else (-1.0)**z
            s+=sg*self.qf[z+1]/den
        v=pref*s; self.cache[key]=v; return v

def validate_6j(k, sign_bug=False):
    q=Q(k, sign_bug); n=k+1; maxsym=0.0; maxorth=0.0
    # tetrahedral symmetry: column permutations and swap of upper/lower in two columns
    for js in itertools.product(range(n), repeat=6):
        v=q.six(*js)
        if v==0.0: continue
        j1,j2,j3,j4,j5,j6=js
        for w in (q.six(j2,j1,j3,j5,j4,j6), q.six(j1,j3,j2,j4,j6,j5), q.six(j4,j5,j3,j1,j2,j6), q.six(j1,j5,j6,j4,j2,j3)):
            maxsym=max(maxsym,abs(v-w))
    # orthogonality: sum_x d_x d_e {a b x; c d e}{a b x; c d e'} = delta_{ee'}
    for a,b,c,d in itertools.product(range(n), repeat=4):
        es=[e for e in range(n) if q.adm(a,d,e) and q.adm(b,c,e)]
        for e in es:
            for e2 in es:
                s=sum(q.dim(x)*q.dim(e)*q.six(a,b,x,c,d,e)*q.six(a,b,x,c,d,e2) for x in range(n) if q.adm(a,b,x) and q.adm(c,d,x))
                maxorth=max(maxorth,abs(s-(1.0 if e==e2 else 0.0)))
    return maxsym,maxorth

def admissible_labellings(T,k,q):
    out=[]
    for lab in itertools.product(range(k+1), repeat=T.n_edges):
        if all(q.adm(lab[t[3]],lab[t[4]],lab[t[5]]) for t in T.triangles): out.append(lab)
    return out

def verlinde_count(F,k):
    return sum((math.sqrt(2/(k+2))*math.sin((x+1)*math.pi/(k+2)))**(-F) for x in range(k+1))

def amplitude(T,k,q,x,y,drop_bottom=False):
    V,E=T.n_vertices,T.n_edges; L=range(k+1)
    D2=sum(q.dim(n)**2 for n in L)
    tot=0.0
    for t in itertools.product(L,repeat=V):
        wt=math.prod(q.dim(a) for a in t)
        for d in itertools.product(L,repeat=E):
            amp=1.0
            for (p,qq,r,epq,eqr,epr) in T.triangles:
                A = 1.0 if drop_bottom else q.six(x[epq],x[eqr],x[epr], t[r],d[epr],d[eqr])
                if A==0.0: amp=0.0; break
                B=q.six(x[epq],t[qq],d[epq], y[eqr],d[epr],d[eqr])
                if B==0.0: amp=0.0; break
                C=q.six(t[p],y[epq],d[epq], y[eqr],d[epr],y[epr])
                if C==0.0: amp=0.0; break
                amp*=A*B*C
            if amp!=0.0: tot+=amp*wt*math.prod(q.dim(a) for a in d)
    bw=lambda z: math.sqrt(math.prod(q.dim(a) for a in z))
    return tot*bw(x)*bw(y)/D2**V

def full_operator(T,k,q,drop_bottom=False):
    full=list(itertools.product(range(k+1),repeat=T.n_edges))
    n=len(full); P=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            P[i,j]=amplitude(T,k,q,full[i],full[j],drop_bottom)
    return full,P

if __name__=="__main__":
    sys.path.insert(0,"/home/claude/wt/review-39-x001-amb/src")
    from tvtorus.lattice import minimal_torus, torus_lattice
    from tvtorus.projectors import cylinder_projector
    from tvtorus.lattice import admissible_basis
    log=[]
    print("== 6j validation (own implementation) ==")
    for k in range(1,5):
        s,o=validate_6j(k); print(f"k={k}: max tetra-symmetry dev {s:.2e}, max orthogonality dev {o:.2e}")
        assert s<1e-9 and o<1e-9
    s,o=validate_6j(3,sign_bug=True); print(f"NEG CONTROL (sign (-1)^z removed) k=3: sym {s:.2e}, orth {o:.2e}"); assert max(s,o)>1e-3
    # compare with repo 6j (oracle)
    from tvtorus.qgroup import SU2k
    for k in (2,3,4):
        G=SU2k(k); q=Q(k); mx=0.0
        for js in itertools.product(range(k+1),repeat=6):
            mx=max(mx,abs(q.six(*js)-float(G.sixj(*js))))
        print(f"k={k}: own 6j vs repo 6j max dev {mx:.2e}"); assert mx<1e-9

    print("\n== admissible-space dimension: own enumeration vs Verlinde sum_x S_0x^-F ==")
    cases=[("T_min",minimal_torus(),(1,2,3,4)),("T_2x1",torus_lattice(2,1),(1,2)),("T_2x2",torus_lattice(2,2),(1,2))]
    for name,T,ks in cases:
        for k in ks:
            q=Q(k)
            if (k+1)**T.n_edges>3_000_000: print(name,k,"skipped (too big)"); continue
            n=len(admissible_labellings(T,k,q)); v=verlinde_count(T.n_triangles,k)
            print(f"{name} k={k}: |adm| = {n}, Verlinde = {v:.6f}, total labellings {(k+1)**T.n_edges}")
            assert abs(n-v)<1e-6*max(1,v) and n < (k+1)**T.n_edges

    print("\n== full-space amplitude: rows/cols of inadmissible labellings ==")
    for name,T,k in [("T_min",minimal_torus(),1),("T_min",minimal_torus(),2),("T_min",minimal_torus(),3),("T_2x1",torus_lattice(2,1),1)]:
        q=Q(k); full,P=full_operator(T,k,q)
        adm=np.array([all(q.adm(l[t[3]],l[t[4]],l[t[5]]) for t in T.triangles) for l in full])
        mxin=max(np.abs(P[~adm,:]).max(),np.abs(P[:,~adm]).max())
        sym=np.abs(P-P.T).max(); idem=np.abs(P@P-P).max(); rk=np.linalg.matrix_rank(P,tol=1e-8)
        B=admissible_basis(T,k); Pr=cylinder_projector(T,k,basis=B,assume_symmetric=False)
        idx={l:i for i,l in enumerate(full)}; sel=[idx[b] for b in B]
        dev=np.abs(P[np.ix_(sel,sel)]-Pr).max()
        print(f"{name} k={k}: #full={len(full)} #adm={adm.sum()} | max|P| on inadm rows/cols = {mxin:.1e} | sym {sym:.1e} idem {idem:.1e} rank {rk} (tr P={np.trace(P):.6f}) | adm block vs repo cylinder_projector dev {dev:.1e}")
        assert mxin==0.0 and dev<1e-9 and idem<1e-9
        # NEGATIVE CONTROL: delete the bottom-triad 6j factor
        full2,P2=full_operator(T,k,q,drop_bottom=True)
        mx2=np.abs(P2[~adm,:]).max()
        print(f"    NEG CONTROL (bottom-triad factor deleted): max|P| on inadm rows = {mx2:.3e}  (must be > 0)")
        assert mx2>1e-6
    print("\n== T_2x2, k=1: sampled entries of the full-space amplitude (full-space dimension 2^12=4096) ==")
    T=torus_lattice(2,2); k=1; q=Q(k); random.seed(20261219)
    full=list(itertools.product(range(2),repeat=T.n_edges))
    isadm=lambda l: all(q.adm(l[t[3]],l[t[4]],l[t[5]]) for t in T.triangles)
    A=[l for l in full if isadm(l)]; I=[l for l in full if not isadm(l)]
    print(f"admissible {len(A)} (Verlinde {verlinde_count(8,1):.1f}), inadmissible {len(I)}")
    nz_adm=0; mx=0.0; ns=0; mx2=0.0; nz2=0
    for _ in range(150):
        x=random.choice(I)
        for y in (x, random.choice(A), random.choice(I)):
            for (u,v) in ((x,y),(y,x)):
                mx=max(mx,abs(amplitude(T,k,q,u,v))); ns+=1
                r=abs(amplitude(T,k,q,u,v,drop_bottom=True)); mx2=max(mx2,r); nz2+= r>1e-9
    for _ in range(30):
        x=random.choice(A); y=random.choice(A); nz_adm+= abs(amplitude(T,k,q,x,y))>1e-12
    print(f"{ns} entries with an inadmissible row or column (incl. diagonal x=y): max |amp| = {mx:.1e}; of 30 random adm-adm entries, {nz_adm} are nonzero (positive control)")
    print(f"NEG CONTROL (bottom-triad factor deleted, same {ns} entries): max |amp| = {mx2:.3e}, {nz2} nonzero entries (must be > 0)")
    assert mx==0.0 and nz_adm>0 and nz2>0
    print("\nALL PASS")
