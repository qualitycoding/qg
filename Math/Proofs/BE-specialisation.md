# The Biedenharn-Elliott identity and orthogonality for every level k, by specialisation from generic v (draft, issue #38)

**Status: DRAFT for the author's decision. Two adversarial reviews: `Math/reviews/BE-SPEC-r1.md` (accept-with-fixes, wording; commit 62905c6) and `BE-SPEC-r2.md` (PR #71; **accept**, whole note including section 5a; commit 4c6b6e5). Only optional wording points of r2 have changed since. Nothing here is marked `proved`; no evidence class, statement, manuscript or Lean file is changed.**

**What is claimed.** (BE-R) of `BE-gauge.md` (on `main`, merged from PR #47), the Biedenharn-Elliott identity for the repository's 6j (`SU2k.sixj`), holds for **every** level k >= 1 and every label tuple. (At k = 0 the only label is 0 and the identity is trivial, but `SU2k(0)` raises `ValueError`, so there is no repository 6j to speak of.) Section 5a (new) deduces the orthogonality relation for the same symbols. The proof is by hand:

* **Theorem A** (sections 1-2). The identity, with its radicals cleared, holds over Q(v) for a formal variable v. Self-contained: U_q(sl_2) coupling vectors, a few one-line coefficient computations and a telescoping two-term recursion. No Racah formula, pentagon or q-summation theorem is cited.
* **Theorem B** (sections 3-5). Setting v = exp(i pi/(k+2)) gives (BE-R). One classical theorem is cited: Sears' transformation of a terminating balanced 4phi3 (DLMF 17.9.14; Koekoek-Swarttouw (0.6.29)).

It does not use the skein-theoretic (Temperley-Lieb) route, nor any work on it.

## 0. Conventions

v is a formal variable (the q^{1/2} of the usual notation), K0 = Q(v), [n] = (v^n - v^{-n})/(v - v^{-1}), [n]! = [1][2]...[n], **1/[n]! := 0 for n < 0**. Labels are twice-spins, integers >= 0. A triple is *admissible* (here: classically) if |a-b| <= c <= a+b and a+b+c is even; *level-k admissible* if also a+b+c <= 2k. For an admissible triple

D(abc) = [(a+b-c)/2]! [(a-b+c)/2]! [(b+c-a)/2]! / [(a+b+c)/2 + 1]!   (the square of the Racah Delta).

The 6j symbol {j1 j2 j3; j4 j5 j6} has the faces (j1 j2 j3), (j1 j5 j6), (j4 j2 j6), (j4 j5 j3). Its *Racah sum* is

R{...} = sum_z (-1)^z [z+1]! / ( prod_{faces} [z - T]! prod_{i=1}^{3} [Q_i - z]! ),

T = half the sum of a face, Q1 = (j1+j2+j4+j5)/2, Q2 = (j1+j3+j4+j6)/2, Q3 = (j2+j3+j5+j6)/2 (the order of the Q_i is immaterial). R := 0 if a face is not admissible (for a triangle violation this is automatic: the numbers Q_i - T are the triangle differences, so the range of z is empty). R has all 24 tetrahedral symmetries: a symmetry of the tetrahedron permutes the four half-sums T among themselves and the three numbers Q_i among themselves, and the summand is symmetric in each of these two groups. The repository's symbol (`src/tvtorus/qgroup.py`) is sqrt(D D D D) R at v0 = exp(i pi/(k+2)), zero unless the four faces are level-k admissible.

Nine labels a, b, p, c, d, e, f, q, r. The **common faces** are (adp), (cbp), (cfq), (edq), (ear), (bfr); the **x-faces** are X = (abx), Y = (cdx), Z = (efx); the **middle face** is (qpr). S9 = a+b+p+c+d+e+f+q+r. Define for every classically admissible x (all of X, Y, Z admissible)

T(x) = (-1)^{(S9+x)/2} [x+1] D(abx) D(cdx) D(efx) R{abx; cdp} R{cdx; efq} R{efx; bar}.

**(C)**   sum_x T(x) = D(qpr) R{qpr; aed} R{qpr; bfc}   (right side := 0 if (qpr) is not admissible).

**(BE-R)**   sum_x (-1)^{(S9+x)/2} [x+1] {abx; cdp}{cdx; efq}{efx; bar} = {qpr; aed}{qpr; bfc}.

If the common faces are level-k admissible, (BE-R) is (C) read at v0 with x restricted to level-k admissible values, multiplied by the product of sqrt(D) over the six common faces (positive numbers at v0): each sqrt(D(x-face)) occurs twice on the left and sqrt(D(qpr)) twice on the right. If some common face is not level-k admissible, every term of both sides of (BE-R) contains a vanishing symbol.

## 1. Coupling vectors and the pentagon

**Modules.** For a >= 0 let V_a have the K0-basis f_0..f_a with K f_i = v^{a-2i} f_i, F f_i = f_{i+1} (f_{a+1} = 0), E f_i = [i][a-i+1] f_{i-1}. These satisfy K E K^{-1} = v^2 E, K F K^{-1} = v^{-2} F, [E,F] = (K - K^{-1})/(v - v^{-1}). Tensor products are formed with Delta(K) = K x K, Delta(E) = E x K + 1 x E, Delta(F) = F x 1 + K^{-1} x F, a coassociative algebra map (direct check from the three relations).

**Coupling vectors.** For admissible (a b e), n = (a+b-e)/2, put

Phi^{ab}_e = sum_{i+j=n} C^{ab}_e(i,j) f_i x f_j,   C^{ab}_e(i,j) = (-1)^i v^{i(a-e-1-i)} [a-i]! [b-j]! / ([i]! [j]!).

It has weight v^e, and E Phi = 0: the coefficient of f_i x f_j (i+j = n-1) in E Phi is [i+1][a-i] v^{b-2j} C(i+1,j) + [j+1][b-j] C(i,j+1), and C(i+1,j)/C(i,j+1) = - v^{2j-b} [b-j][j+1]/([a-i][i+1]). Hence i_e^{ab}: V_e -> V_a x V_b, f_m -> F^m Phi^{ab}_e, is an injective module map: the relations give E F^m Phi = [m][e-m+1] F^{m-1} Phi, and F^{e+1} Phi = 0 because it is killed by E and has negative weight (in a finite-dimensional module E^N F^N u is a non-zero multiple of u for such u, and F^N = 0 for large N). The images are independent (simple modules with distinct highest weights) and their dimensions add to (a+1)(b+1), so V_a x V_b is their direct sum.

**Recoupling coefficients.** Iterating, the highest-weight vectors of weight v^d in V_a x V_b x V_c have the two bases

L_e = (i_e^{ab} x id) Phi^{ec}_d  ((abe), (ecd) admissible),   R_g = (id x i_g^{bc}) Phi^{ag}_d  ((bcg), (agd) admissible),

and M_{ge}(abcd) is defined by L_e = sum_g M_{ge}(abcd) R_g.

**Lemma P (pentagon).** For leaves al, be, ga, de, total rho, and source tree (((al be)_p ga)_q de)_rho, target tree (al (be (ga de)_s)_t)_rho:

M_{sq}(p ga de rho) M_{tp}(al be s rho) = sum_x M_{xp}(al be ga q) M_{tq}(al x de rho) M_{sx}(be ga de t),

the left side being 0 if (p s rho) is not admissible.

*Proof.* Expand the source tree vector in the basis of target tree vectors along two paths; a relation between vectors of V_a x V_b x V_c is preserved by the module maps i and by the coupling with further factors, so each step applies to a subtree. Path one: ((p ga)_q de) = sum_s M_{sq}(p ga de rho) (p (ga de)_s), and ((al be)_p s) = sum_t M_{tp}(al be s rho) (al (be s)_t). Only one s contributes to a given target (s,t). Path two: ((al be)_p ga)_q = sum_x M_{xp}(al be ga q) (al (be ga)_x)_q; then ((al x)_q de) = sum_t M_{tq}(al x de rho) (al (x de)_t); then ((be ga)_x de)_t = sum_s M_{sx}(be ga de t) (be (ga de)_s)_t. Compare coefficients. ∎

## 2. The coefficients are Racah sums; proof of (C)

For a vertex with children x, y and parent z, n = (x+y-z)/2, put nu(xy;z) = v^{-n(y-n+1)} [x-n]! [y-n]! (never 0), and set

P_{ge}(abcd) = (-1)^{(a+b+c+d)/2} [g+1] D(agd) D(bcg) nu(ab;e) nu(ec;d) / (nu(ag;d) nu(bc;g)).

**Theorem R.** M_{ge}(abcd) = P_{ge}(abcd) R{abe; cdg} whenever (abe), (ecd), (bcg), (agd) are admissible.

*Proof,* by induction on a.

**2.1. a = 0.** Then e = b, g = d, L_b = [b]! Phi^{bc}_d and R_d = C^{0d}_d(0,0) Phi^{bc}_d = [d]! Phi^{bc}_d, so M = [b]!/[d]!. On the other side put s = (b+c+d)/2, m = (b+c-d)/2. The Racah sum of {0bb; cdd} has the single term z = s: R = (-1)^s [s+1]!/([c-m]! [m]! [b-m]!). In P, D(0dd) = 1/[d+1], D(bcd) = [m]![b-m]![c-m]!/[s+1]!, and the vertex factors are nu(0b;b) nu(bc;d) / (nu(0d;d) nu(bc;d)) = [b]!/[d]!. Hence P R = [b]!/[d]!.

**2.2. g = a+d** (for any a). Write n1 = (a+b-e)/2, m = (b+c-g)/2, I = (e+c-d)/2, x = b - n1. A vector R_{g'} = sum_k C^{ag'}_d(k, l'-k) f_k x F^{l'-k} Phi^{bc}_{g'}, l' = (a+g'-d)/2, contains f_a in the first factor only if l' = a, i.e. g' = a+d. So M is the ratio of the coefficients of f_a x f_0 x f_m in L_e and in R_g. In R_g it is C^{ag}_d(a,0) C^{bc}_g(0,m). In L_e = sum_i C^{ec}_d(i, I-i) F^i Phi^{ab}_e x f_{I-i} it comes from i = I - m = a - n1 alone, and in F^i Phi^{ab}_e the monomial f_a x f_0 arises only by applying (F x 1)^i to f_{n1} x f_0. So

M = C^{ec}_d(a-n1, m) C^{ab}_e(n1,0) / (C^{ag}_d(a,0) C^{bc}_g(0,m)) = v^E [x]! [a]! / ([n1]! [g]!),   E = ab - a n1 - 2 n1 b + 2 n1^2 + n1 d

(the signs cancel). In R{abe; cdg} one has Q1 = (b+c+g)/2, the half-sum of the face (bcg), so z = Q1 is the only term; inserting it in P R gives v^tau [x]![a]!/([g]![n1]!) with tau = -n1(b-n1+1) - I(c-I+1) + a(d+1) + m(c-m+1), and I = m + a - n1, c - 2m = a + d - b reduce tau to E.

**2.3. Elementary coefficients.** Let a >= 1, n = (a+d-g)/2 >= 1, l = (a+g-d)/2 = a - n <= a-1, n1 = (a+b-e)/2, s = (a+b+e)/2, m = (b+c-g)/2.

**(E1)**   M_{g+1,a}(a-1, 1, g, d) = v^l [n] [a-1]! / [g+1]!.
L_a = ((a-1, 1)_a g), R_{g+1} = (a-1 (1 g)_{g+1}). Here Phi^{a-1,1}_a = [a-1]! f_0 x f_0 and Phi^{1g}_{g+1} = [g]! f_0 x f_0. The monomial f_l x f_0 x f_0 does not occur in R_{g-1} (first index <= l-1), so the coefficient is C^{ag}_d(l,0)[a-1]! / (C^{a-1,g+1}_d(l,0)[g]!).

**(E2)**   M_{h,a}(a-1, 1, b, e) for h = b±1 with (a-1, h, e) admissible:
E2+ := M_{b+1,a} = v^{n1} [a-n1] [a-1]! / [b+1]!,   E2- := M_{b-1,a} = v^{n1-1} [s+1] [a-1]! / ([b+1][b-1]!).
L_e = ((a-1, 1)_a b)_e. The monomial f_{n1} x f_0 x f_0 occurs in R_{b+1} only, giving E2+ = C^{ab}_e(n1,0)[a-1]!/(C^{a-1,b+1}_e(n1,0)[b]!) (if b+1 is not admissible then a = n1 and the formula is 0, consistently). For E2- (which forces n1 >= 1) take f_{n1-1} x f_0 x f_1. Since Phi^{1b}_{b-1} = [b-1]! f_0 x f_1 - v^{-b}[b]! f_1 x f_0 and F Phi^{1b}_{b+1} = [b]! (f_1 x f_0 + v^{-1} f_0 x f_1), comparison gives
C^{ab}_e(n1-1,1)[a-1]! = E2+ C^{a-1,b+1}_e(n1-1,1) v^{-1}[b]! + E2- C^{a-1,b-1}_e(n1-1,0)[b-1]!,
and the stated value follows from [A+1][B+1] - [A][B] = [A+B+1] with A = a-n1, B = b.

**(E3)**   M_{g,h}(1, b, c, g+1) for h = b±1 (when admissible):
E3+ := M_{g,b+1} = [b]! [b-m+1] [b+c-m+2] / ([g]! [g+2]),   E3- := M_{g,b-1} = - v^{g+2-2b} [b-1]! [c-m+1] [m] / ([g]! [g+2]).
L_h = ((1 b)_h c)_{g+1}; the basis R_{g'} = (1 (bc)_{g'}) has g' = g, and g' = g+2 if m >= 1. R_g = [g]! f_0 x Phi^{bc}_g. Only R_{g+2} has a monomial with first index 1, and its coefficient on f_1 x f_0 x f_{m-1} determines M_{g+2,h}; then the coefficient of f_0 x f_0 x f_m determines M_{g,h}:

[g]! C^{bc}_g(0,m) M_{g,h} = L_h[0,0,m] - M_{g+2,h} C^{1,g+2}_{g+1}(0,1) v^{-b} C^{bc}_{g+2}(0,m-1),   M_{g+2,h} = L_h[1,0,m-1] / (C^{1,g+2}_{g+1}(1,0) C^{bc}_{g+2}(0,m-1)),

with C^{1,g+2}_{g+1}(0,1)/C^{1,g+2}_{g+1}(1,0) = -v^{g+2}/[g+2], and L_h[0,0,m] = C^{b+1,c}_{g+1}(0,m)[b]!, L_h[1,0,m-1] = C^{b+1,c}_{g+1}(1,m-1)[b]! for h = b+1; L_h[0,0,m] = 0, L_h[1,0,m-1] = -v^{-b}[b]! C^{b-1,c}_{g+1}(0,m-1) for h = b-1. E3- follows at once; E3+ by [b+1][g+2] - [c-m+1][m] = [b-m+1][b+c-m+2] (g = b+c-2m). For m = 0 the formula for E3+ still holds and h = b-1 is not admissible.

**2.4. Lemma T (two-term recursion).** Suppose the four faces (abe), (ecd), (bcg), (agd) of {abe; cdg} are admissible and n = (a+d-g)/2 >= 1. Then, with x = (b+e-a)/2, y = (b+g-c)/2, w = (c+g-b)/2, s = (a+b+e)/2:

[n][b+1] R{abe; cdg} = [x+1][y+1] R{a-1,b+1,e; c d g+1} + [s+1][w+1] R{a-1,b-1,e; c d g+1}.

*Proof.* Put sg = (b+c+g)/2, sc = (c+d+e)/2, sigma = (a+g+d)/2, q1 = (a+b+c+d)/2, q2 = (a+c+e+g)/2, q3 = (b+d+e+g)/2, and

T_z = (-1)^z [z+1]! / ([z-s+1]! [z-sigma]! [z-sg]! [z-sc]! [q1-z]! [q2-z]! [q3+1-z]!).

For b = 0 the minus symbol carries the label b-1 = -1: a face fails the triangle inequality, its sum is empty, and the symbol is 0. With the convention 1/[negative]! = 0 the z-th terms of the three sums (in the order left, plus, minus) are T_z [z-s+1][q3+1-z], T_z [z-s+1][z-sg] and T_z [q1-z][q3+1-z] (under a -> a-1, b -> b+1, g -> g+1: sg and q3 rise by 1, s, sigma, sc, q1, q2 stay; under a -> a-1, b -> b-1, g -> g+1: s and q1 drop by 1, the rest stay). Let

br(z) = [n][b+1][z-s+1][q3+1-z] - [x+1][y+1][z-s+1][z-sg] - [s+1][w+1][q1-z][q3+1-z],
h(z) = [z+2][q1-z][q2-z][q3+1-z] + [z-s+1][z-sigma][z-sg][z-sc],
G_z = (-1)^z [z+1]! / ([z-s]! [z-sigma-1]! [z-sg-1]! [z-sc-1]! [q1-z]! [q2-z]! [q3+1-z]!).

Directly from the definitions, G_z = T_z [z-s+1][z-sigma][z-sg][z-sc] and G_{z+1} = -T_z [z+2][q1-z][q2-z][q3+1-z], so T_z h(z) = G_z - G_{z+1}. G has finite support, hence sum_z T_z h(z) = 0, and it suffices that br + h = 0.

Both br and h are Laurent polynomials in t = v^z. In h the two t^{±4} coefficients cancel, because q1+q2+q3 = s+sigma+sg+sc; so br + h lies in the span of t^2, 1, t^{-2} and vanishes identically if it vanishes at three values of z with distinct t^2:

* z = s-1: br = -[s+1][w+1][q1-s+1][q3-s+2] and h = [s+1][q1-s+1][q2-s+1][q3-s+2]; q2 - s = w.
* z = q3+1: br = -[x+1][y+1][q3-s+2][q3+1-sg] and h = [q3-s+2][q3+1-sigma][q3+1-sg][q3+1-sc]; q3 - sigma = x, q3 - sc = y.
* z = q1: q1 - sg = n, q1 - sigma = m = (b+c-g)/2, q1 - sc = n1 = (a+b-e)/2, and br + h = [n][q1-s+1] ([b+1][b-n1-m+1] - [b-n1+1][b-m+1] + [m][n1]) = 0 by the elementary identity for q-integers.

(Coincident points. s-1 differs from the other two, since q1 - s = (c+d-e)/2 >= 0 and q3 - s = (d+g-a)/2 >= 0. The only possible coincidence is q1 = q3+1, that is a+c = e+g+2; it occurs, for example at (a,b,e,c,d,g) = (3,2,1,3,2,3). To cover it, take independent indeterminates al_l standing for v^{l/2}, l = a,b,c,d,e,g. Every v^m with m one of n, x, y, w, s, sigma, sg, sc, q1, q2, q3 is a Laurent monomial in them, and the three evaluations are identities in these indeterminates, since they use only linear relations among the labels. There the points t = v^{s-1}, v^{q3+1}, v^{q1} have pairwise distinct squares, so the 3x3 Vandermonde determinant is non-zero and br + h vanishes identically; then put al_l = v^{l/2}.) ∎

**2.5. Induction step** (a >= 1, n >= 1; n = 0 is 2.2). Apply Lemma P with (al, be, ga, de) = (a-1, 1, b, c), p = a, q = e, rho = d, s = g, t = g+1. All six tree faces are admissible (n >= 1 gives (a-1, g+1, d)). Hence

M_{ge}(abcd) E1 = E2+ M_{g+1,e}(a-1,b+1,c,d) E3+ + E2- M_{g+1,e}(a-1,b-1,c,d) E3-,

a term being absent if its h = b±1 is not admissible in (a-1,h,e) or (h,c,g+1). By induction M_{g+1,e}(a-1,h,c,d) = P_h R_h, where P_h, R_h are P, R at the new labels; for an absent term R_h = 0, so it may be dropped on both sides. E1 != 0. For the present terms the definitions of P, nu, D give

P_{b+1}/P = [g+2] v^{l-n1} [x+1] / ([g+1][a-n1][sg+2]),   P_{b-1}/P = -[g+2] v^{x+l+2m-c-1} / ([g+1][m]),

(P := P_{ge}(abcd), sg = b+c-m) and with (E1)-(E3), using x = b - n1 and g = b+c-2m in the v-exponents,

E2+ E3+ P_{b+1} / E1 = P [x+1][y+1] / ([n][b+1]),   E2- E3- P_{b-1} / E1 = P [s+1][w+1] / ([n][b+1]).

So M_{ge}(abcd) = P ([x+1][y+1] R_{b+1} + [s+1][w+1] R_{b-1}) / ([n][b+1]) = P R{abe; cdg} by Lemma T. ∎

**2.6. Theorem A: (C) holds over Q(v) for all labels.** If a common face is not admissible, both sides vanish. Otherwise insert Theorem R in Lemma P. The factors nu give, on each side, (product over the source-tree vertices)/(product over the target-tree vertices), times cancelling internal ones; so Lemma P holds for M^_{ge}(abcd) = (-1)^{(a+b+c+d)/2}[g+1] D(agd) D(bcg) R{abe; cdg} in place of M. Writing it out, [s+1][t+1] D(p s rho) D(ga de s) D(al t rho) D(be s t) R R stands on the left and, on the right, sum_x [x+1][s+1][t+1] D(al x q) D(be ga x) D(al t rho) D(x de t) D(be s t) D(ga de s) R R R. After cancellation:

sum_x (-1)^{eps} [x+1] D(al x q) D(be ga x) D(x de t) R{al be p; ga q x} R{al x q; de rho t} R{be ga x; de t s} = D(p s rho) R{p ga q; de rho s} R{al be p; s rho t},

eps = (al+be+ga+de+q+x+t-p-s-rho)/2. Now rename (a,b,p,c,d,e,f,q,r) := (al, q, p, ga, be, t, de, s, rho). The x-faces (al q x), (ga be x), (t de x) are X, Y, Z; the middle face (qpr) is (s p rho); the six common faces are the faces of the two trees; by the tetrahedral symmetry of R the five sums are those of (C); and (S9+x)/2 - eps = p+s+rho, which is q+p+r in the new names; this is even because the faces (adp), (cfq), (ear), (edq) have even sums. ∎

## 3. Orders at v0

Now k >= 1, h = k+2, N = k+1 = h-1, v0 = exp(i pi/h), labels in 0..k, **the common faces level-k admissible**. "ord" is the order of vanishing at v0. [n] has a simple zero if h divides n (n >= 1) and is non-zero otherwise, so ord [n]! = floor(n/h). Also [n](v0) = sin(n pi/h)/sin(pi/h), [h-j] = [j] and [h+j] = -[j] at v0; hence [j]! [N-j]! = [N]! for 0 <= j <= N.

Call an x-face *violated* at x if it is admissible but not level-k admissible, and V(x) the number of violated faces.

**Lemma O.** Let x be classically admissible (so x <= 2k).
1. ord D(x-face) = -1 if violated, 0 if not: the three numerator arguments are triangle differences (<= a label <= k), and s+1 <= 2k+1 < 2h.
2. In each of the three sums of T(x), and in the two sums on the right of (C) when (qpr) is admissible, all denominators are units: z - T <= Q_i - T and Q_i - z <= Q_i - T are bounded by triangle differences, <= k. Also z+1 <= min Q + 1 <= 2k+1 < 2h. So ord of the z-th term is 1 if z >= N and 0 otherwise.
3. Consequently, if a sum has a face with half-sum >= N = k+1 (a face violating the level), all its terms have z >= N and ord R >= 1.
4. ord T(x) >= 1 if V(x) = 1 or 2, and >= 0 if V(x) = 0 or 3. Indeed each x-face lies in two of the three sums, so for V = 1 at least two sums, and for V = 2 all three, contain a violated face: ord T >= -1+2 and >= -2+3. For V = 3, ord T >= -3+3. For V = 0 nothing has a pole. ([x+1] has ord >= 0.)
5. If V(x) = 0 then x <= k, x is a level-k label and T(x)(v0) is the level-k term. If V(x) > 0 the level-k term does not occur. (If x > k then all three faces are violated, since a+b+x >= 2x > 2k.)

So in the limit, terms with one or two violated faces vanish. It remains to treat X3 = {x : V(x) = 3}.

## 4. The reflection x -> 2N - x

**Lemma I.** X3 is invariant under x -> x' = 2N - x (N = k+1). For a face (abx) violated at x: parity is unchanged; x' <= a+b is the violation a+b+x >= 2k+2 at x; the violation at x' is x <= a+b; and x' >= |a-b| since x <= a+b <= 2k - |a-b| < 2N - |a-b|. ∎

**Regularisation.** Let delta = [h] (a simple zero). For a face violated at x put D* = lim delta D, and for a sum containing one, R* = lim R/delta. Then T(x)(v0) = (-1)^{(S9+x)/2} [x+1] prod D* prod R* (three delta's cancel three). From [h+j] = -[j]:

D*(abx) = (-1)^{sig} [u]! [v']! [w']! / ([N]! [sig]!),   u = (a+b-x)/2, v' = (a-b+x)/2, w' = (b-a+x)/2, sig = (a+b+x)/2 - N >= 0.

**Lemma D.** D*(abx') D*(abx) = (-1)^{a+b-N}. Under x -> x' the numbers u and sig are exchanged and v' -> N - w', w' -> N - v'; use [j]![N-j]! = [N]!. ∎

**Lemma RF.** Let both x-faces of the sum {abx; cdp} be violated at x, and Dbar = |D*(abx) D*(cdx)| := (-1)^{sig_X + sig_Y} D*(abx) D*(cdx). Then R*{abx'; cdp} = Dbar R*{abx; cdp}.

*Proof.* Put t1 = (a+b+x)/2, t4 = (c+d+x)/2, and by the symmetry (ab) <-> (cd) assume t1 >= t4. Put t2 = (a+d+p)/2, t3 = (c+b+p)/2, Q1 = (a+b+c+d)/2, Q2 = (a+c+x+p)/2, Q3 = (b+d+x+p)/2, and A = t1 - t4, m2 = t1 - t2, m3 = t1 - t3, M = Q1 - t1, B2 = Q2 - t1 = (c+p-b)/2, B3 = Q3 - t1 = (d+p-a)/2, all >= 0. Using [z+1]!/delta -> [N]! (-1)^{z-N} [z-N]!,

R* = (-1)^N [N]! P,   P = sum_n [sig+n]! / ([n]! [n+A]! [n+m2]! [n+m3]! [M-n]! [B2-n]! [B3-n]!),   sig = t1 - N,

where n = z - t1. Write (al)_n = prod_{j<n} [al+j] and F(al1..al4; be1..be3) = sum_n (al1)_n...(al4)_n / ([n]! (be1)_n (be2)_n (be3)_n). At v0, [sig+n]!/[sig]! = (sig+1)_n = (-1)^n (t1+2)_n, and 1/[M-n]! = (-1)^n (-M)_n / [M]!. So the four signs cancel and

P = K F(-B2, -B3, -M, t1+2; A+1, m2+1, m3+1),   K = [sig]! / ([A]! [m2]! [m3]! [M]! [B2]! [B3]!).

For x' one checks: t1' = t1 + N - x, t4' = t4 + N - x, so A' = A; B2' = B2, B3' = B3; m2' = m2 + N - x, m3' = m3 + N - x; sig' = (a+b-x)/2 =: u; M' = sig_Y := t4 - N.

**Sears.** DLMF 17.9.14 (first equality), read at https://dlmf.nist.gov/17.9#E14 (DLMF version 1.2.9 (release date 2026-12-15), page saved by the author on 2026-12-26; TeX and rendered text): for def = abc q^{1-n},
4phi3(q^{-n},a,b,c; d,e,f; q,q) = (e/a, f/a; q)_n / (e,f; q)_n a^n 4phi3(q^{-n}, a, d/b, d/c; d, a q^{1-n}/e, a q^{1-n}/f; q,q).
Second source, read as a rendered page: Koekoek and Swarttouw, arXiv:math/9602214, formula (0.6.29), printed page 18 (PDF page 20), with the same right-hand side; the condition def = abc q^{1-n} is printed after (0.6.30), which closes the same display (PDF sha256 `eb03e2b52815b63eb65d3de0865a898380f7e7ce393ac7371ba11a22f3c31a71`).
With q = v^2 and integer parameters, (v^{2al}; v^2)_n = (v^{-1} - v)^n v^{n al + n(n-1)/2} (al)_n; all powers of v cancel by the balance condition, leaving, for integers N0 >= 0 and d+e+f = a+b+c-N0+1,

F(-N0,a,b,c; d,e,f) = (e-a)_{N0} (f-a)_{N0} / ((e)_{N0} (f)_{N0}) F(-N0, a, d-b, d-c; d, a+1-N0-e, a+1-N0-f).

Take N0 = B2, a = -B3, b = -M, c = t1+2, d = A+1, e = m2+1, f = m3+1. The balance condition is A+m2+m3+B2+B3+M = t1, which follows from sum of the Q_i = sum of the t_i. The result is F = kappa F~, with F~ = F(-B2, -B3, A+1+M, A-t1-1; A+1, -B2-B3-m2, -B2-B3-m3) and kappa = (m2+1+B3)_{B2} (m3+1+B3)_{B2} / ((m2+1)_{B2} (m3+1)_{B2}).

**Parameter matching.** In integers: A+1+M = u+1 = (t1'+2) - h;  A-t1-1 = -sig_Y - h = -M' - h;  -B2-B3-m2 = m3'+1-h;  -B2-B3-m3 = m2'+1-h. So F~ is the series F' belonging to x' with two numerator and two denominator parameters shifted by h. At v0, (al±h)_n = (-1)^n (al)_n, so F~ = F' term by term: the signs give (-1)^{4n} = 1.

**No zero denominators.** A+min(B2,B3) <= t1-t4+Q3-t1 = (b+p-c)/2 <= k; m2+M = Q1-t2 <= k and similarly for m3; m2+B2+B3 = (c+x+p-a)/2 <= t3 <= k (as x <= a+b) and m3+B2+B3 = (d+x+p-b)/2 <= t2 <= k. Hence every q-integer in the denominators of F, F~ (in the summation range n <= min(B2,B3)) and in kappa is [j] with 1 <= j <= k, and Sears' identity, valid over Q(v), may be evaluated at v0.

**Conclusion.** P(x') = K' F' = K' F~ = (K'/(K kappa)) P(x), where

kappa = [m2+B2+B3]! [m2]! [m3+B2+B3]! [m3]! / ([m2+B3]! [m2+B2]! [m3+B3]! [m3+B2]!),   K'/K = [u]! [m2]! [m3]! [M]! / ([sig]! [m2']! [m3']! [sig_Y]!).

Now m2' = N - (m3+B2+B3) and m3' = N - (m2+B2+B3), so [m2']![m3+B2+B3]! = [m3']![m2+B2+B3]! = [N]!; and M = (c+d-x)/2, m2+B3 = (b+x-a)/2, m2+B2 = (c+x-d)/2, m3+B3 = (d+x-c)/2, m3+B2 = (a+x-b)/2. Therefore

K'/(K kappa) = [u]![v']![w']! [u_Y]![v'_Y]![w'_Y]! / ([N]!^2 [sig]! [sig_Y]!) = Dbar.   ∎

**Lemma Pair.** For x in X3, T(2N-x)(v0) = -T(x)(v0).

*Proof.* Write D_X = D*(abx) etc., Q_1 = (a+b+c+d)/2, Q_2 = (c+d+e+f)/2, Q_3 = (e+f+a+b)/2. By Lemma RF, R*_1(x') = (-1)^{sig_X+sig_Y} D_X D_Y R*_1(x), and sig_X+sig_Y = Q_1 + x mod 2; similarly for R*_2 (faces Y, Z) and R*_3 (faces Z, X). By Lemma D, D*_X(x') = (-1)^{a+b-N}/D_X, etc. Hence prod D*(x') prod R*(x') = (-1)^{eta} prod D*(x) prod R*(x), with eta = (a+b+c+d+e+f - 3N) + (Q_1+Q_2+Q_3 + 3x) = N + x mod 2, since Q_1+Q_2+Q_3 = a+b+c+d+e+f. Also (-1)^{(S9+x')/2} = (-1)^{(S9+x)/2} (-1)^{N-x} (S9+x is even), and [x'+1] = [2h - (x+1)] = -[x+1] at v0. The product of the three signs is -1. ∎

**Corollary.** sum_{x in X3} T(x)(v0) = 0: by Lemmas I and Pair the sum equals its own negative. (At the fixed point x = N = k+1, [x+1] = [h] = 0, in agreement.)

## 5. Theorem B: (BE-R) at level k

k >= 1, all labels in 0..k. If a common face is not level-k admissible, (BE-R) reads 0 = 0 (section 0). Otherwise evaluate (C) (Theorem A) at v0.

* Left: every T(x) is regular at v0 (Lemma O4). The sum of the limits is the sum of the level-k terms (V = 0, Lemma O5), plus zeros (V = 1, 2), plus the sum over X3, which is 0.
* Right, (qpr) level-k admissible: the level-k product.
* Right, (qpr) classically admissible with q+p+r > 2k: ord D(qpr) = -1 as in O1 and ord of each of the two sums is >= 1 (O3), so the right side tends to 0, which is its level-k value. **So the left side of the level identity vanishes; nothing further is needed for this case.**
* Right, (qpr) not classically admissible: 0 on both readings.

Hence sum over level-admissible x of T(x)(v0) = the level-k right side of (C); multiplying by the six positive sqrt(D) gives **(BE-R) for every k and every label tuple.** ∎

## 5a. Orthogonality for every k (new on 2026-12-25; reviewed in r2)

**Theorem O.** Let k >= 1 and let (adp), (cbp), (adq), (cbq) be level-k admissible. Then, for the repository's 6j,

**(O)**   sum_x [x+1][p+1] {abx; cdp}{abx; cdq} = delta_pq.

This is (O) of M-008 with (f,g) = (p,q). It follows from Theorem B by setting r = 0 in (BE-R).

**Special value.** For (abx) level-k admissible, {abx; ba0} = (-1)^{(a+b+x)/2} / sqrt([a+1][b+1]).

*Proof.* The faces are (abx), (aa0), (bb0), (bax), all level-k admissible (a, b <= k). Put s = (a+b+x)/2. The half-sums are s, a, b, s, and Q = (a+b, s, s). So z runs from max(s,a,b) = s to min(a+b, s) = s: there is one term,
R{abx; ba0} = (-1)^s [s+1]! / ([s-a]! [s-b]! [a+b-s]!) = (-1)^s / D(abx).
The square root in front is sqrt(D(abx)^2 D(aa0) D(bb0)), with D(aa0) = [a]!/[a+1]! = 1/[a+1]. All q-integers involved have argument <= k+1, so they are positive at v0 (argument k+1 gives [1]). ∎

**Proof of (O).** In (BE-R) put r = 0. The faces (ear) = (ea0) and (bfr) = (bf0) are common faces; take e = a and f = b, which makes them admissible. The common faces are then (adp), (cbp), (cbq), (adq), (aa0), (bb0): the hypotheses of the theorem. By the tetrahedral symmetry of the 6j, {cdx; abq} = {abx; cdq} (exchange upper and lower entries in the first two columns). The third factor is {abx; ba0}. In the middle face (qpr) = (qp0), and admissibility forces q = p.

*Sign.* Here S9 = 2a+2b+c+d+p+q. The sign (-1)^{(S9+x)/2} times (-1)^{(a+b+x)/2} has exponent (3a+3b+c+d+p+q)/2 + x. When the summand can be non-zero, x = a+b mod 2, so the sign does not depend on x and comes out of the sum. Thus

(-1)^{(3a+3b+c+d+p+q)/2 + a+b} / sqrt([a+1][b+1])  sum_x [x+1] {abx; cdp}{abx; cdq} = {qp0; aad}{qp0; bbc}.

*q != p.* (qp0) is not admissible, so the right side is 0, and so is the sum. This is the third case of section 5.

*q = p.* (pp0) is level-k admissible. By symmetry {pp0; aad} = {pad; ap0} (exchange upper and lower entries in the last two columns), and the special value gives (-1)^{(p+a+d)/2}/sqrt([p+1][a+1]). Likewise {pp0; bbc} = (-1)^{(p+b+c)/2}/sqrt([p+1][b+1]). The right side is therefore (-1)^{p+(a+b+c+d)/2} / ([p+1] sqrt([a+1][b+1])). The exponent on the left is (5a+5b+c+d)/2 + p, which differs from that on the right by 2a+2b. Cancelling, sum_x [x+1] {abx; cdp}^2 = 1/[p+1]. ∎

**Inadmissible tuples.** If one of (adp), (cbp), (adq), (cbq) is not level-k admissible, every term of the sum contains a vanishing symbol, so the sum is 0 whether or not p = q. The hypothesis is therefore needed for the delta_pq form, exactly as in (O) and (TV-O).

**(TV-O).** M-005 section 2 obtains (TV-O),
sum_x w_x^2 tau(a,b,x; c,d,f) tau(a,b,x; c,d,g) = delta_fg / w_f^2 (on the same admissible data),
from (O) by phase algebra valid for every k: the phases contribute i^{-2x}, i^{-(f+g)} and (-1)^{a+b+c+d} = 1, and i^{-2x} w_x^2 = i^{-2x} (-1)^x d_x = d_x, which is the weight in (O); f = g mod 2 on admissible data. So (TV-O) holds for every k >= 1 given (O).

**(V) of M-008.** By a tetrahedral symmetry (exchange of the first and third columns) {a b c; 0 c b} = {c b a; b c 0}, and the special value above, with (a,b,x) replaced by (c,b,a), is statement (V) of M-008, for every k >= 1 (review r2, N4). No statement or class of M-008 is changed here.

**What Theorem O rests on.** Theorem B, hence Theorem A and Sears' transformation. None of these uses orthogonality, so there is no circle. (O) is a classical relation (Kirillov-Reshetikhin); no novelty is claimed.

## 6. Checks

`scripts/check_be_specialisation.py OUT.json` (results: `results/be_specialisation_check.json`, 0 failures; quick version in `tests/test_be_specialisation.py`). Exact arithmetic over Z[v] with cyclotomic factorisation, orders being Phi_{2(k+2)}-adic valuations, except the line "Theorem R" which is 60-digit floating point.

| check | range | negative control (detected) |
|---|---|---|
| (C) over Q(v) | all tuples with labels <= 3 (1618, 123 with inadmissible middle face) | drop (-1)^{(S9+x)/2} |
| Lemma T | all with labels <= 8 (11693) | flip one sign |
| Theorem R against coupling vectors, v = 1.37 | labels <= 5 (1479) | drop the factors nu |
| Lemma O, Lemma I, Lemma RF, Lemma Pair, fixed point, section 5 | every tuple, k = 1..4; 600 random tuples each, k = 5..8 | wrong sign or partner in the pairing; RF without Dbar |

The test also compares sqrt(prod D) R at v0 with `SU2k.sixj` (k = 3, all admissible labels).

Section 5a: `scripts/check_be_orthogonality.py OUT.json` (results: `results/be_orthogonality_check.json`, 0 failures; same exact arithmetic). The special value over Q(v), all admissible (a,b,x) with labels <= 12 (616); (O), (TV-O) with the phases, and the sign of the reduction, every admissible (a,b,c,d,p,q) for k = 1..8. Negative controls detected: special value without its sign; [x+1] replaced by 1 (from k = 2; at k = 1 both weights equal 1); d_x in place of w_x^2 = (-1)^x d_x. The tests also check (TV-O) in float64 with `SU2k.sixj`, `tet_phase` and `edge_weight` for k <= 4.

The checks are finite and are not part of the proof.

## Open / not shown

* **Review.** Two rounds; r2 re-derived section 5a and accepted the note. Neither found an error or gap in the proofs.
* Sears' transformation is cited, not reproved; only the first equality is used. DLMF 17.9.14 was read in full (DLMF version 1.2.9 (release date 2026-12-15), page saved by the author on 2026-12-26); Koekoek-Swarttouw (0.6.29) was read as a rendered page.
* The semisimplicity facts of section 1 are standard and argued briefly.
* Theorem R and Theorem B are classical results (Kirillov-Reshetikhin, Turaev-Viro); no novelty is claimed. The point is a proof whose hypotheses and conventions can be read in one place.
* `BE-gauge.md` section 7 and M-005 still take orthogonality as cited for k >= 19. Section 5a (reviewed in r2) would supply it; dated notes to that effect were added to those two files on 2026-12-26.

## Proposed consequences (author to decide)

* The "cited statement" of `BE-gauge.md` section 5 ((BE-R) for all k) could be replaced by Theorem B, after review. With sections 2 and 4 of that note, (TV-BE) would then hold for all k without the gauge argument; its open points in section 5 would not be needed for this purpose.
* Possible edits to `BE-gauge.md`, now on `main` (not made here): a pointer from the status line, section 0 "(B)", section 5.3 and section 7 to this note.
* M-005 Theorems A, B use (S), (TV-BE), (TV-O) and (FUS). (FUS) is proved in M-005 and (S) in `BE-gauge.md` section 2; (TV-BE) would follow from Theorem B with `BE-gauge.md` sections 2 and 4, and (TV-O) from section 5a. The dependence for k >= 18 on the cited (BE-R), and for k >= 19 also on the cited orthogonality relation (D-G (3.9c)), would then be replaced by a dependence on Sears' transformation alone, as cited input from the q-series literature; the notes' own arguments would carry the rest. M-005 is not edited, and no class change is made or requested before review.

## Changes after review r1 (2026-12-25)

| finding | change |
|---|---|
| Errors, gaps | none reported |
| C1 (second source for Sears) | Section 4 gives Koekoek-Swarttouw arXiv:math/9602214 (0.6.29), read as a rendered page; "Open / not shown" adjusted. |
| N1 (coincident points) | 2.4: indeterminates for v^{l/2}; the only possible coincidence q1 = q3+1 stated with the example. |
| N2 (hypothesis of Lemma T) | Admissibility of the four faces added. |
| N3 (face sets) | Section 0: the "depends only on the set of four faces" clause is removed and the 24 symmetries are justified directly from the permutation of the T and of the Q_i. The reason suggested in the review is not used: Q_i - T_j are one triangle difference from each of the other three faces, not the three differences of face j (Q1 - T(j1 j2 j3) = (j4+j5-j3)/2). Nothing else in the note used the removed clause. |
| N4 (PR #47) | References updated; `main` merged into the branch. |
| N5 (k = 0) | Claim restricted to k >= 1, with the reason. |

New mathematics, not requested by the review: section 5a (orthogonality), since reviewed in r2.

## Changes after review r2 (2026-12-25)

Verdict accept; optional points only.

| finding | change |
|---|---|
| N1 (range in "Proposed consequences") | k >= 18 for (BE-R), k >= 19 also for orthogonality. |
| N2 (Lemma T, b = 0) | Stated in 2.4. |
| N3 ((TV-O) in one line) | Phase step written out in 5a. |
| N4 (special value also gives (V) of M-008) | Recorded in 5a, with the relabelling {c b a; b c 0} (the review prints {cba; ba0}, a slip; checked numerically for k <= 7); no statement or class of M-008 changed. |
| O1 (M-005 section 2) | Misprint corrected there: `i^{-2x} w_x^2 = d_x`. No conclusion of M-005 depends on it. |

## Changes of 2026-12-26 (not reviewed)

One sentence under "Open / not shown": `BE-gauge.md` and M-005 now point to this note. The statement in the header that no evidence class is changed still holds.

## Change of 2026-12-26: DLMF 17.9.14 read (not reviewed)

The page, supplied by the author, gives the equation ("Sears' Balanced 4phi3 Transformations", section 17.9(iii)) with the condition def = abc q^{1-n}, n a
nonnegative integer. The first equality is the one used in section 4, symbol for symbol. Both equalities also hold in exact rational arithmetic at 200
random parameter sets, 0 <= n <= 6 (a check, not part of the proof; script not committed).
