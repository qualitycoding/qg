"""M-006 r2: own libm checks (sin at every argument used; x**2; sum order)."""
import numpy as np, mpmath as mp
from fractions import Fraction
from tvtorus import legacy
mp.mp.prec=300
args=set(); orig=np.sin
def rec(x):
    args.add(float(x)); return orig(x)
np.sin=rec
for k in range(3,13):
    legacy.legacy_operator(k,True); legacy.legacy_operator(k,False)
np.sin=orig
bad=[a for a in args if float(mp.sin(mp.mpf(a)))!=float(orig(a))]
print("sin args",len(args),"not correctly rounded",len(bad))
d=[(k,legacy._q_dim(i/2,k)) for k in range(3,13) for i in range(k+1)]
print("squares",len(d),"x**2 != rounded exact square:",sum(1 for _,x in d if float(x**2)!=float(Fraction(float(x))**2)), "type", type(d[0][1]).__name__, type(d[0][1]**2).__name__)
