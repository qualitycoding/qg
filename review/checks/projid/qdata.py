"""Independent q-data: own quantum integers, own Racah-Wigner q-6j (DG (A5)-(A7)), own v_j branches.
Twice-spin labels n=2j in 0..k.  Nothing imported from tvtorus."""
import math, itertools
import numpy as np

class Q:
    def __init__(self, k):
        self.k = k
        th = math.pi/(k+2)
        self.qi = [math.sin(n*th)/math.sin(th) for n in range(4*k+16)]
        self.fact = [1.0]
        for n in range(1, 4*k+16):
            self.fact.append(self.fact[-1]*self.qi[n])
        self.d = np.array([self.qi[n+1] for n in range(k+1)])
        self.D2 = float(np.sum(self.d**2))
        self.D = math.sqrt(self.D2)
        # v_j: DG branch  v_j = (-1)^j sqrt(d_j) = exp(i pi n/2) sqrt(d)
        self.v_dg = np.array([np.exp(1j*math.pi*n/2)*math.sqrt(self.d[n]) for n in range(k+1)])
        # principal root of v^2=(-1)^n d_n
        self.v_pr = np.array([np.sqrt(complex((-1)**n*self.d[n])) for n in range(k+1)])
        self.six = self._table()

    def adm(self, a, b, c):
        return abs(a-b) <= c <= a+b and (a+b+c) % 2 == 0 and a+b+c <= 2*self.k

    def _delta(self, a, b, c):  # Delta(i,j,k) with twice-spins
        f = self.fact
        return math.sqrt(f[(a+b-c)//2]*f[(a-b+c)//2]*f[(-a+b+c)//2]/f[(a+b+c)//2+1])

    def sixj_raw(self, i, j, m, kk, l, n):
        tri = [(i, j, m), (i, l, n), (kk, j, n), (kk, l, m)]
        if not all(self.adm(*t) for t in tri):
            return 0.0
        pref = 1.0
        for t in tri:
            pref *= self._delta(*t)
        f = self.fact
        zlo = max(sum(t)//2 for t in tri)
        zhi = min((i+j+kk+l)//2, (i+kk+m+n)//2, (j+l+m+n)//2)
        s = 0.0
        for z in range(zlo, zhi+1):
            den = 1.0
            for t in tri:
                den *= f[z - sum(t)//2]
            den *= f[(i+j+kk+l)//2 - z]*f[(i+kk+m+n)//2 - z]*f[(j+l+m+n)//2 - z]
            s += (-1)**z * f[z+1]/den
        return pref*s

    def _table(self):
        K = self.k+1
        T = np.zeros((K,)*6)
        for idx in itertools.product(range(K), repeat=6):
            T[idx] = self.sixj_raw(*idx)
        return T

    # DG (A8): F^{ijm}_{kln} = (-1)^{i+j+k+l} sqrt(d_m d_n) {ijm;kln}
    def F(self, i, j, m, kk, l, n):
        s = self.six[i, j, m, kk, l, n]
        if s == 0: return 0.0
        ph = np.exp(1j*math.pi*(i+j+kk+l)/2)   # (-1)^{i+j+k+l}, spins = n/2
        return ph*math.sqrt(self.d[m]*self.d[n])*s

    def G(self, i, j, m, kk, l, n, v):
        return self.F(i, j, m, kk, l, n)/(v[m]*v[n])
