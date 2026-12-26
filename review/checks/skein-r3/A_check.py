"""Own (E1) matrix A of T_min from the six tetrahedra written out in D-003, compared with rho-vectors, with
repository P_{T_min} (gauge found from the data), symmetry automorphism of the staircase (exact)."""
import itertools, json
import numpy as np
from mpmath import mpf, mpc, sqrt
import tube_check as tc
from tvtorus.projectors import cylinder_projector
from tvtorus.lattice import minimal_torus, admissible_basis

# D-003: triangles U=(a,b,c), L=(b,a,c) as (e_pq, e_qr, e_pr); 6j order e01 e12 e02 e23 e03 e13
def tets():
    out = []
    for pq, qr, pr in (("a","b","c"), ("b","a","c")):
        x = lambda e: "x"+e; y = lambda e: "y"+e; d = lambda e: "d"+e
        out.append((x(pq), x(qr), x(pr), "t", d(pr), d(qr)))    # [0,1,2,2']
        out.append((x(pq), "t", d(pq), y(qr), d(pr), d(qr)))    # [0,1,1',2']
        out.append(("t", y(pq), d(pq), y(qr), d(pr), y(pr)))    # [0,0',1',2']
    return out

def automorphism():
    """(vertex i, level l) -> (2-i, 1-l), U<->L: check the six tetrahedra permute with bottom e <-> top e."""
    def canon(t):  # six edge names -> set of four faces
        a,b,i,c,d,j = t
        return tuple(sorted(tuple(sorted(f)) for f in ((a,b,i),(i,c,d),(b,c,j),(a,d,j))))
    sw = {"x":"y","y":"x","d":"d","t":"t"}
    return sorted(canon(t) for t in tets()) == sorted(canon(tuple(sw[n[0]]+n[1:] for n in t)) for t in tets())

def level(k):
    r = k+2
    from mpmath import mp, sin, pi
    qi = lambda n: sin(n*pi/r)/sin(pi/r)
    d = [float((-1)**n*qi(n+1)) for n in range(k+1)]
    D2 = sum(z*z for z in d)
    v = [1j**n*abs(d[n])**0.5 for n in range(k+1)]
    s = SU2k(k)
    TAU = np.zeros((k+1,)*6, complex)
    for j in np.ndindex(*TAU.shape):
        val = s.sixj(*j)
        if val != 0: TAU[j] = 1j**(-sum(j))*val
    lab = [tuple(map(int,z)) for z in admissible_basis(minimal_torus(), k)]
    letters = {n:l for n,l in zip(["xa","xb","xc","ya","yb","yc","t","da","db","dc"], "abcefgtuvw")}
    ops = [TAU]*6; subs = ["".join(letters[n] for n in t) for t in tets()]
    w = np.array(d, complex)
    for n in ["t","da","db","dc"]:
        ops.append(w); subs.append(letters[n])
    full = np.einsum(",".join(subs)+"->abcefg", *ops, optimize="optimal")
    A = np.array([[full[x+y]*np.prod([v[m] for m in x+y])/D2 for y in lab] for x in lab])
    P = np.asarray(cylinder_projector(minimal_torus(), k, assume_symmetric=False))
    # gauge g with A = G P G, by propagation over the support
    N = len(lab); g = np.zeros(N, complex)
    for start in range(N):
        if g[start]: continue
        g[start] = 1; st=[start]
        while st:
            i = st.pop()
            for j in range(N):
                if not g[j] and abs(P[i,j])>1e-9:
                    g[j] = A[i,j]/(P[i,j]*g[i]); st.append(j)
    out = {"k":k, "N":N, "A_minus_GPG": float(np.abs(A - np.outer(g,g)*P).max()),
           "g_is_sign": float(np.abs(g**2-1).max()), "A_sym": float(np.abs(A-A.T).max()), "A_idem": float(np.abs(A@A-A).max()),
           "rank_A": int(np.linalg.matrix_rank(A,1e-8)), "trace_A": float(np.trace(A).real), "expected": (k+1)**2}
    # rho-vectors against A
    W = tc_vectors(k, lab)
    out["A_fixes_rho_vectors"] = float(np.abs(A@W-W).max()); out["rank_vectors"] = int(np.linalg.matrix_rank(W,1e-8))
    return out

def tc_vectors(k, lab):
    """(k+1)^2 vectors L*rho^{-1}(1_ij) from tube_check."""
    cap = {}
    orig = tc.np.linalg.solve
    def solve(a,b):
        cap["Z"] = orig(a,b); return cap["Z"]
    tc.np.linalg.solve = solve
    tc.level(k)
    tc.np.linalg.solve = orig
    R = range(k+1)
    adm = lambda a,b,c: (a+b+c)%2==0 and a<=b+c and b<=a+c and c<=a+b and a+b+c<=2*k
    basis = [(x,u,a,b) for x,u,a,b in itertools.product(R,repeat=4) if adm(x,a,u) and adm(b,x,u)]
    ix = {t:n for n,t in enumerate(basis)}
    from mpmath import sin, pi
    qi = lambda n: float(sin(n*pi/(k+2))/sin(pi/(k+2)))
    D = [(-1)**n*qi(n+1) for n in R]; v = [1j**n*qi(n+1)**0.5 for n in R]
    Z = cap["Z"]
    return np.array([ Z[ix[c,b,a,a]] * v[c]*v[a]*v[b]/(D[c]*D[b]) for a,b,c in lab])

from tvtorus.qgroup import SU2k
if __name__ == "__main__":
    print("automorphism_swaps_ends", automorphism())
    for k in range(1,7): print(json.dumps(level(k)), flush=True)
