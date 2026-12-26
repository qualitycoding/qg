import time,numpy as np
from ev import *
S0=tmin(); S1,info=split(S0,0); S2,ed=flip(S1,3); S3,ed3=flip(S2,4)
for k in (2,3):
    D=Data(k)
    t=time.time(); A0=A_prismwise(S0,D); f=facts(A0); print(k,"T_min",f,"want",(k+1)**2,round(time.time()-t,1),flush=True)
    print("   other diagonals:",max(np.abs(A_prismwise(S0,D,c)-A0).max() for c in ({0:1},{1:1,2:1})))
    if k<=3:
        t=time.time(); A3=A_prismwise(S3,D); print(k,"folded [11,1]",facts(A3),"want",(k+1)**2,round(time.time()-t,1),flush=True)
