"""Own check of Math/Proofs/fusion-rule-and-torus-maps.md. Imports nothing from the repository."""
from itertools import permutations


def fusion(kmax=40):
    for k in range(kmax + 1):
        r = range(k + 1)
        def N(a, b, c):
            return int((a+b+c) % 2 == 0 and a <= b+c and b <= a+c and c <= a+b and a+b+c <= 2*k)
        for a in r:
            for b in r:
                for c in r:
                    alt = (a+b+c) % 2 == 0 and abs(a-b) <= c <= min(a+b, 2*k-a-b)
                    assert N(a, b, c) == alt
                    assert len({N(*p) for p in permutations((a, b, c))}) == 1
        assert k > 0 or N(0, 0, 0) == 1
    print("Prop 1: k = 0..%d ok" % kmax)


def orbits(n, gens):
    seen, out = [False]*n, []
    for s in range(n):
        if seen[s]:
            continue
        seen[s], orb = True, [s]
        for x in orb:
            for g in gens:
                if not seen[g[x]]:
                    seen[g[x]] = True
                    orb.append(g[x])
        out.append(orb)
    return out


def counts(F, sigma):
    """sigma: list on darts 3t+i. Returns V, E, connected."""
    n = 3*F
    assert all(sigma[sigma[d]] == d != sigma[d] for d in range(n))
    rho = [3*(d//3) + (d+1) % 3 for d in range(n)]
    phi = [rho[sigma[d]] for d in range(n)]
    assert all(len(o) == 3 for o in orbits(n, [rho]))
    return len(orbits(n, [phi])), len(orbits(n, [sigma])), len(orbits(n, [rho, phi])) == 1


def lattice(Lx, Ly, mirror=False):
    sides = []  # (base, step) in side order, triangle t = 2(x*Ly+y)+u
    for x in range(Lx):
        for y in range(Ly):
            at = lambda dx, dy: ((x+dx) % Lx, (y+dy) % Ly)
            sides += [(at(0, 0), (1, 0)), (at(1, 0), (0, 1)), (at(1, 1), (-1, -1))]
            sides += [(at(0, 0), (1, 1)), (at(1, 1), (-1, 0)), (at(0, 1), (0, -1))]
    index = {s: d for d, s in enumerate(sides)}
    steps = {(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)}
    assert len(index) == len(sides) == 6*Lx*Ly and {s for _, s in sides} == steps
    sigma = [index[(((u[0]+s[0]) % Lx, (u[1]+s[1]) % Ly), (-s[0], -s[1]))] for u, s in sides]
    # phi fixes the base and permutes the steps in the stated 6-cycle
    cyc = [(1, 0), (0, -1), (-1, -1), (-1, 0), (0, 1), (1, 1)]
    for d, (u, s) in enumerate(sides):
        e = sigma[d]
        v, t = sides[3*(e//3) + (e+1) % 3]
        assert v == u and t == cyc[(cyc.index(s)+1) % 6]
    return counts(2*Lx*Ly, sigma)


def main():
    fusion()
    tmin = [3*(1 - d//3) + d % 3 for d in range(6)]
    assert counts(2, tmin) == (1, 3, True)
    print("Prop 3: (V,E,F) = (1,3,2), connected")
    for Lx in range(1, 13):
        for Ly in range(1, 13):
            assert lattice(Lx, Ly) == (Lx*Ly, 3*Lx*Ly, True)
    print("Prop 4: 1 <= Lx, Ly <= 12 ok (V,E,F) = (LxLy, 3LxLy, 2LxLy), connected, 6-cycle")
    # negative controls: the checks can fail
    other = [3, 4, 5, 0, 1, 2]
    other = [3 + (-d) % 3 if d < 3 else (-(d-3)) % 3 for d in range(6)]
    print("control, another gluing of two triangles: (V,E,conn) =", counts(2, other))
    two = tmin + [d + 6 for d in tmin]
    print("control, two copies of T_min: (V,E,conn) =", counts(4, two))


main()
