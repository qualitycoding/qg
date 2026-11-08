"""SP-04 part (c): exact solutions of D(V) = D_inf + c V^-alpha through v1 Table II (k=3) for several readings of V.
Usage: python research/spikes/sp04_statistics/continuum.py > research/spikes/sp04_statistics/continuum.out"""
import numpy as np
from scipy.optimize import brentq
D=np.array([0.4073,0.3960,0.3923])
for name,V in [("vertices",[1,4,6]),("edges",[3,12,18]),("basis_dim_printed",[20,1152,39304]),("basis_dim_correct",[20,5600,288000])]:
    V=np.array(V,float)
    f=lambda a:(D[0]-D[1])/(V[0]**-a-V[1]**-a)-(D[0]-D[2])/(V[0]**-a-V[2]**-a)
    grid=np.concatenate([-np.logspace(1,-4,400),np.logspace(-4,1,400)])
    vals=[f(a) for a in grid]; roots=[]
    for i in range(len(grid)-1):
        if np.sign(vals[i])!=np.sign(vals[i+1]) and np.isfinite(vals[i]) and np.isfinite(vals[i+1]) and grid[i]*grid[i+1]>0:
            a=brentq(f,grid[i],grid[i+1]); c=(D[0]-D[1])/(V[0]**-a-V[1]**-a); roots.append((round(a,6),round(D[0]-c*V[0]**-a,6)))
    print(name,"exact solutions (alpha, D_inf):",roots or "none with alpha != 0")
print("v1 states D_inf(k=3) ~ 0.388 from an 'exact three-parameter' model over three lattice sizes (p.5).")
