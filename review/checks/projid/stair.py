"""Independent staircase T x I builder + (E1) evaluator (vectorised over interior labellings)."""
import itertools, math
import numpy as np
from qdata import Q

def build_stair(tri_list, nV, nE):
    """tri_list: [(p,q,r,e01,e12,e02)] with vertex ids per slot, edge ids.  Returns label layout and tets.
    labels: x_e: e ; y_e: nE+e ; t_v: 2nE+v ; delta_e: 2nE+nV+e.   tets: (j1..j6)=(e01,e12,e02,e23,e03,e13)."""
    X=lambda e:e; Y=lambda e:nE+e; Tt=lambda v:2*nE+v; Dl=lambda e:2*nE+nV+e
    tets=[]
    for (p,q,r,e01,e12,e02) in tri_list:
        # [0,1,2,2']
        tets.append((X(e01),X(e12),X(e02),Tt(r),Dl(e02),Dl(e12)))
        # [0,1,1',2']
        tets.append((X(e01),Tt(q),Dl(e01),Y(e12),Dl(e02),Dl(e12)))
        # [0,0',1',2']
        tets.append((Tt(p),Y(e01),Dl(e01),Y(e12),Dl(e02),Y(e02)))
    bnd=list(range(2*nE)); inter=list(range(2*nE,2*nE+nV+nE))
    return tets,bnd,inter

def basis(tri_list,nE,k):
    adm=lambda a,b,c: abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*k
    out=[]
    for x in itertools.product(range(k+1),repeat=nE):
        if all(adm(x[a],x[b],x[c]) for (_,_,_,a,b,c) in tri_list):
            out.append(x)
    return out

def amplitudes(q,tri_list,nV,nE,mode,X,Y=None,sign_t=True):
    """Return matrix A[x,y] for lists X (bottom) and Y(top).  mode in dg|principal|positive"""
    k=q.k; K=k+1
    tets,bnd,inter=build_stair(tri_list,nV,nE)
    ni=len(inter)
    grids=np.indices((K,)*ni).reshape(ni,-1)   # interior assignments
    Y=X if Y is None else Y
    A=np.zeros((len(X),len(Y)),dtype=complex)
    if mode=='dg': v=q.v_dg
    elif mode=='principal': v=q.v_pr
    # tet amplitude lookup tables
    if mode in ('positive','ctrl_nophase_signed','ctrl_phase_posweights','ctrl_phase_posweights_bsign'):
        if mode=='ctrl_nophase_signed':
            Gt=q.six.astype(complex); w_int=((-1.0)**np.arange(K)*q.d).astype(complex); w_b=np.sqrt(q.d).astype(complex)
        elif mode.startswith('ctrl_phase'):
            Gt=np.zeros((K,)*6,dtype=complex)
            for idx in itertools.product(range(K),repeat=6):
                if q.six[idx]!=0: Gt[idx]=np.exp(-1j*math.pi*sum(idx)/2)*q.six[idx]
            w_int=q.d.astype(complex); w_b=np.sqrt(q.d).astype(complex)
        else:
            Gt=q.six.astype(complex); w_int=q.d.astype(complex); w_b=np.sqrt(q.d).astype(complex)
    else:
        K6=(K,)*6
        Gt=np.zeros(K6,dtype=complex)
        for idx in itertools.product(range(K),repeat=6):
            if q.six[idx]!=0: Gt[idx]=q.G(*idx,v)
        w_int=v**2 if sign_t else q.d.astype(complex); w_b=v
    pref=q.D2**(-nV)   # D^{-2V}: 2V boundary vertices each D^-1
    ig={lab:grids[i] for i,lab in enumerate(inter)}
    wint=np.ones(grids.shape[1],dtype=complex)
    for lab in inter: wint=wint*w_int[ig[lab]]
    for a,x in enumerate(X):
        for b,y in enumerate(Y):
            bl=list(x)+list(y)
            amp=wint.copy()
            ok=True
            for tet in tets:
                idx=tuple(bl[l] if l<2*nE else ig[l] for l in tet)
                amp=amp*Gt[idx]
                if not amp.any(): ok=False;break
            if not ok: continue
            wb=np.prod([w_b[l] for l in bl])
            A[a,b]=pref*wb*amp.sum()
    return A

def tmin():
    return [(0,0,0,0,1,2),(0,0,0,1,0,2)],1,3
def lattice(Lx,Ly):
    vid=lambda x,y:(x%Lx)*Ly+(y%Ly)
    eid=lambda x,y,t:3*((x%Lx)*Ly+(y%Ly))+t
    tris=[]
    for x in range(Lx):
        for y in range(Ly):
            tris.append((vid(x,y),vid(x+1,y),vid(x+1,y+1),eid(x,y,0),eid(x+1,y,1),eid(x,y,2)))
            tris.append((vid(x,y),vid(x,y+1),vid(x+1,y+1),eid(x,y,1),eid(x,y+1,0),eid(x,y,2)))
    return tris,Lx*Ly,3*Lx*Ly
