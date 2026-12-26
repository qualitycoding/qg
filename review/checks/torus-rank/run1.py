import sys,time,numpy as np
from ev import *
S0=tmin()
# move sequence from T_min: 1-3, then flips -> degree-2 and folded-triangle (degree 1) tori
S1,info=split(S0,0)
print("S1",S1.degrees())
def spokes(S,new): return [e for e in new]
seq=[("T_min",S0,None),("split",S1,("split",S0,info,0))]
S2,ed=flip(S1,3); seq.append(("flip1",S2,("flip",S1,ed,3))); print("S2",S2.degrees())
for e in (4,5):
    try:
        S3,ed=flip(S2,e); print("S3 via",e,S3.degrees())
        if min(S3.degrees())==1: seq.append(("folded",S3,("flip",S2,ed,e))); break
    except AssertionError as ex: print("noflip",e,ex)
# a flip of an old edge on T_min (changes the isotopy position of the structure)
S4,ed=flip(S0,0); seq.append(("Tmin_flip_a",S4,("flip",S0,ed,0)))
for k in (1,2):
    D=Data(k); A={}
    for name,S,how in seq:
        t=time.time()
        A[name]=A_prismwise(S,D); f=facts(A[name])
        print(k,name,S.V,S.degrees(),"N",len(S.basis(D)),f,"want",(k+1)**2,round(time.time()-t,1),flush=True)
        if how:
            if how[0]=="split": _,P,info_,f_=how; Phi=phi_split(P,S,info_,f_,D); pname="T_min"
            else:
                _,P,ed_,e_=how; Phi=phi_flip(P,S,ed_,e_,D); pname={"flip1":"split","folded":"flip1","Tmin_flip_a":"T_min"}[name]
            Ap=A[pname]
            print("    Phi imag %.1e isom %.1e  A_K-Phi A Phi^T %.1e  A_N-Phi^T A_K Phi %.1e"%(np.abs(Phi.imag).max(),np.abs(Phi.T@Phi-np.eye(len(Ap))).max(),
                  np.abs(A[name]-Phi@Ap@Phi.T).max(),np.abs(Ap-Phi.T@A[name]@Phi).max()))
    # control: plain 6j (no phase)
    if k<=2:
        D2=Data(k); D2.tau=np.abs(D2.tau)*np.sign((D2.tau*np.array([1j**(sum(j)%4) for j in itertools.product(range(k+1),repeat=6)]).reshape((k+1,)*6)).real)
        print(k,"control plain 6j T_min",facts(A_prismwise(S0,D2)))
