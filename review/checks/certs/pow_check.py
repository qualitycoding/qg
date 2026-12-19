"""Does `np.float64 ** 2` (used in legacy_operator's D = sqrt(sum(_q_dim(j,k)**2))) equal x*x?  pow() is not required to be
correctly rounded by IEEE-754, so it is an additional libm dependence beyond sin, not covered by results/legacy_libm_check.json."""
import sys; sys.path.insert(0,'/home/claude/wt/review-39-certs/src')
import numpy as np
from tvtorus import legacy
bad=0; n=0
for k in range(3,13):
    for j in [i/2 for i in range(k+1)]:
        d=legacy._q_dim(j,k); n+=1
        a=d**2; b=d*d
        if a!=b: bad+=1; print('DIFF',k,j,a,b)
print('checked',n,'values; pow vs mult differences:',bad, type(d).__name__)
