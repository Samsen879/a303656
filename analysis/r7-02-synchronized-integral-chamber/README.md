# R7-02 synchronized integral restrictions

This is a candidate publication bundle for the original D=13 receiver
1694572635. Its baseline is main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The three fixed input files are inherited Q6c evidence, published separately in
[PR #2691](https://github.com/Samsen879/a303656/pull/2691) at
34e9a45740dab59c18303239e30d568f2b555aa5. The upstream R7-02 archive has SHA-256
d165db3a1449c8cb004e291588f171a4cd290e95fd4ae90c8a4d4b531e49e6b1. The compact
reference extracts are documented in PROVENANCE.md.

Run once from this directory with Python 3.10 or later and no external
packages.

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py | cmp receipt.json -

The replay reconstructs the two original seven-row anchors in the scope described below. It uses the rational tangent formula to check
the five original 2P numerator and denominator hashes recorded by the
upstream x-only computation. It also checks finite torsion and small-prime
saturation, both L and t endpoints, both stock orientations F/G, and the
original two squares on three true divisor controls. It does not run the
former fourteen-command suite, a stock scan, new coset searches, 4P height
observations, or quadratic Chabauty.

## Statements

Set B=3^92378, g=3^22610, A=(B-g)/2, S=(B+g)/2,
alpha=52A, beta=26(U-B), gamma=beta+52S, with the full pinned U.
Write C for the affine curve with coordinates (L,T,M,V) and equations
T^2=beta-x, M^2=x+alpha, V^2=gamma-x, where x=L^2. Write C(Z) for the
entire affine integer envelope. An original bridge axis has additional
physical, stock, quotient, orientation and phase restrictions.

1. For each of the five actual quotient maps phi_i separately, the set
   of Q in C(Z) with phi_i(Q) in Gamma_i=Z P_i+E_i(Q)_tors consists
   exactly of the sixteen independent sign variants of the original
   anchor (L*,T*,M*,V*). The claim remains true if Gamma_i is replaced
   by its saturation at all primes at most 31. Every variant has
   x=L*^2>L0^2, so none belongs to the original negative-L bridge.
2. Write D* for the quintic below and J for its Jacobian. In the real
   chamber X in (-alpha,0), Y>0, 0<X^2/(4(X+alpha))<beta, the integer
   points Q with [Q-infinity] in Lambda=Z D_-+Z D_++J(Q)_tors consist
   exactly of Q_-. The chamber theorem applies directly to D*(Z)
   without assuming a lift to C(Q). It is unchanged by saturation at
   primes at most 31. The equivalent condition on the same Q is the
   simultaneous membership (q2(Q),q4(Q)) in Gamma_2 x Gamma_4.
3. The anchor Q_- lies strictly below the original closed X interval.
   Independently, the original rounded t window gives an exact tighter
   necessary X interval for any genuine lift. The receipt records both
   intervals and the bit lengths and SHA-256 digests of the counts removed at each side.
Use replay.py --exact-counts for the full hexadecimal counts. Neither
   interval gives a stock or integer-square verdict at an arbitrary X.

Both known generators of J are independent. If rank J(Q)=2, they
give a rational basis. The saturation statement leaves possible index
primes at least 37 on their rational span and supplies no rank upper
bound. The bridge exclusion remains scoped to the indicated groups.
Full bridge emptiness, ranks, complete saturation, and QC coverage
remain open. One sufficient future condition for global emptiness on
this bridge is rank one and full saturation for any single Gamma_i.

## Five quotients and the finite height entry

Use shifted cubics E_i: y^2=z(z-a)(z+b) in the following order.

| i | a | b | z |
|---|---|---|---|
| 1 | alpha | beta | -x |
| 2 | gamma-beta | beta | x-beta |
| 3 | alpha | gamma | -x |
| 4 | gamma-beta | alpha+beta | x-beta |
| 5 | alpha(gamma-beta) | beta(alpha+gamma) | alpha beta(gamma-x)/x |

The first four ordinates are LTM, LTV, LMV, MTV. The fifth is
alpha beta gamma LTMV/x^2. The program verifies these at the anchor,
including the true fifth denominator. On C(Q), x=0 is impossible
because alpha has 5-adic valuation one and x=beta is impossible
because gamma-beta has 13-adic valuation one. The real square equations
give 0<x<beta. The first four elliptic Kummer triples
([z],[z-a],[z+b]) are ([-1],[-1],[1]). The fifth triple is
([alpha beta],[alpha gamma],[beta gamma]). In particular every
rational image has the anchor's class.

For clarity the split-cubic Kummer calculation uses rational
squareclasses. At a root e_i the zero factor is replaced by
(e_i-e_j)(e_i-e_k). The chord relation gives a homomorphism of groups
because the product of the three chord-intersection differences at
each e_i is a square. The exceptional root cases follow from the
translation formula z(P+T_e)=e+(e-e_j)(e-e_k)/(z(P)-e), and vertical
chords and infinity give the neutral relation. The kernel is 2E(Q).
Indeed for trivial class choose r_i^2=z-e_i with product -y. Put
s=sum r_i and t=sum_{i<j} r_i r_j. Then (z+t,-y-s t) doubles to (z,y).
The pair sums r_i+r_j are nonzero, their triple product is y+s t,
and the tangent slope at the half is -s. These formulas also cover
a finite two-torsion point in the kernel by taking its zero root
difference's square root to be zero.

The verified good-reduction pairs give full elliptic rational torsion
of order four with no order-four point. The reduction primes in a pair
do not divide the other reduction order, so prime-to-reduction torsion
injection also covers the exceptional primary parts. For each curve
every P_i+T, T in E_i[2](Q), has a negative or a certified nonsquare
root difference. For i<=4 the first differences are -r^2, -s^2, t^2.
Translating by a gives negative z, translating by 0 gives
z+b=b(s/r)^2, and translating by -b gives z=b(s/t)^2. The class b is
nonsquare at 47 or 11. In the fifth model the anchor z>a and
the z-a class is nonsquare at 11. The translate by a has nonsquare z
at 11 and the other two translates have negative z. This rules out
all odd coefficients in an identity 2R=nP_i+T. When n is even,
subtract (n/2)P_i and use the absence of rational four-torsion.
Thus Gamma_i is 2-saturated. Equal Kummer class and membership in
Gamma_i now force an odd coefficient and zero torsion offset.
Each of the fifty odd saturation cells is verified by multiplying
P_i at a good reduction by #E_i(F_p)/ell and obtaining a nonzero point.
The finite exponent kills every ell-divisible point, and elliptic
rational torsion of order four can be absorbed into an ell-multiple.

For independent auditing of the height bound put c=max(a,b), m=min(a,b)
and H_c(u:v)=max(|u|,c|v|) on a primitive pair. The duplication polynomials
are F=(u^2+abv^2)^2, G=4uv(u-av)(u+bv). Their gcd divides
a^2 b^2 (a+b)^2. Here is the needed valuation argument, valid also at 2.
Prime divisors of v cannot divide F. The projective cases v=0 or
u in {0,av,-bv} give the divisibility by direct substitution.
Otherwise set z=u/v at a prime with v a unit and let A_p=v_p(a),
B_p=v_p(b). If v_p(z^2+ab)<=A_p+B_p the numerator suffices.
In the cancellation case 2v_p(z)=A_p+B_p. If A_p<B_p, then
B_p>=A_p+2 and v_p(G)=v_p(4)+2A_p+B_p<=4A_p+2B_p.
The opposite inequality A_p>B_p is symmetric. When A_p=B_p=r, scale
a,b,z by p^r. Write k=v_p(a0+b0), h=v_p(z0-a0), j=v_p(z0+b0).
If h!=j then k=min(h,j) and
z0^2+a0b0=z0(z0+b0)-b0(z0-a0) has valuation k, so v_p(F)=4r+2k.
If h=j, then k>=h and for p=2 the difference of the two leading
odd units gives k>=h+1. This gives v_p(G)<=6r+2k in each case.

Elementary bounds give (m/c)^2 H_c^4<=F and
max(F,c|G|)<=16 H_c^4. Summing the resulting geometric height errors
under duplication gives, in the canonical x-height convention,
h_c-log(c^4(a+b)^2)/3<=hhat_x<=h_c+log(16)/3.
If b2 is the ordinary projective bit length of 2P_i, put
ell_i=3(b2-1)-bits(c^4(a+b)^2). Then
hhat_x(P_i)>ell_i log(2)/12. This is strictly positive in every case,
so all five anchors are non-torsion. The independent replay forms
the tangent over Q, cancels the verified ordinate squared using the
cubic equation, and reduces the resulting rational projective pair.

For a point on C(Z), H_c<=c for i<=4, and H_c<=alpha beta gamma
for i=5, using its integral representative
(alpha beta(gamma-x):x). The program checks c_5=a_5 and
c_5 beta<alpha beta gamma. If the cap is D and u_i=3 bits(D)+4,
then hhat_x(image)<u_i log(2)/3. The standard quadratic canonical-height
law and 9ell_i>4u_i exclude every odd |n|>=3.
Thus the only images in the specified groups are +/-P_i.
Each displayed z_i determines x uniquely. The remaining squares then
force the sixteen signs. Conversely each of the sixteen maps to
+/-P_i for every i. This proves Statement 1.

## Genus two and the synchronized subgroup

The monic quintic is
D*: Y^2=(X+alpha)q_beta(X)q_gamma(X), with q_r(X)=X^2-4r(X+alpha).
The original integral map uses W=M+L, X=2LW, Y=4W^3 T V.
Then X+alpha=W^2 and q_beta/q_gamma evaluate to -4W^2 T^2 and
-4W^2 V^2, respectively. On the signed branch, L<0<T and M,V>0.
For any nonsingular point in the physical chamber the two elliptic
point maps q2,q4 have common unshifted coordinate x=X^2/(4(X+alpha))
and ordinates XY/[8(X+alpha)^2] and (X+2alpha)Y/[8(X+alpha)^2].
Substitution on the source yields P2 and P4 at the original anchor.
Changing L to -L produces Q_+ and the images (-P2,P4).
Both point maps take infinity to O. The two pullback-pushforward
relations follow from the degree-two quotient involutions eta and
iota eta, where iota acts as -1 on J and
eta(X,Y)=(-alpha X/(X+alpha),alpha^3Y/(X+alpha)^3).
Their sum is [2], so the simultaneous pushforward Phi has kernel killed
by two. Independence of D_-,D_+ follows from independence of their
two free columns (1,1) and (-1,1).

At the actual good primes 23 and 127, direct counts over F_p and
F_(p^2) give |J(F_p)|=512 and 19536. Torsion injection and the two
cross-prime tests bound rational torsion by 16 and make it 2-primary.
All five finite branches split at 127, so 16 two-torsion points
occupy the full 2-Sylow and rule out rational order four. At 11 the
two quadratics are irreducible, giving irreducible degrees 1,2,2 over
Q and hence rational 2-torsion of order four. Its generators T_B and
T_beta are the rational branch divisor and the beta-branch pair, both
pushing to zero on both elliptic curves. Thus the rational kernel
of Phi is exactly J(Q)_tors.

To certify 2-saturation, use branch-function squarecharacters at 79
and 127. Since div(X-e)=2(e,0)-2 infinity, evaluation is a homomorphism
on divisor classes (via Weil reciprocity), and a double vanishes in
all characters. For a branch evaluating at itself use F'(e), where
F is the quintic. At the other branches use their difference. The
replay evaluates the four columns D_-,D_+,T_B,T_beta independently.
The two residue matrices have one-dimensional kernels generated by
T_B+T_beta and D_-+D_++T_beta, with zero intersection. An equality
2R in Lambda therefore has both coefficients even and zero torsion
offset. Subtract the half of its two free terms and absorb the
remaining rational two-torsion. For odd ell, the images of Lambda
have index 32 in Gamma_2 x Gamma_4, consisting of the same-parity free
coefficient pairs with zero torsion offset. The previously verified
ell-saturation of both elliptic groups and coprimality with 32 let
us subtract a Lambda representative from any point with ell R in
Lambda, leaving rational torsion. Iteration gives the finite-prime
saturation claim.

The same index description proves the exact simultaneous interface
Phi^(-1)(Gamma_2 x Gamma_4)=Lambda. In one direction it is immediate.
In the other, twice any pair in the product belongs to Phi(Lambda).
Thus 2R belongs to Lambda after absorbing ker(Phi), and Jacobian
2-saturation gives R in Lambda. This is a preimage statement about
J(Q), independent of any rank upper bound.

For an integral D* point in the stated chamber and class in Lambda,
the two images are (m-n)P2 and (m+n)P4, without torsion offsets.
Their shifted coordinate z=x-beta is negative and finite.
The split-cubic doubling identity implies z cannot be a nonzero
root difference of a double, so both coefficients are odd. The
rational coordinate z has an integer representative
(X^2-4beta(X+alpha) : 4(X+alpha)), whose denominator is less than
4alpha and whose numerator is bounded in magnitude by c times
that denominator. Therefore D=4alpha c is a uniform cap.
The strict gaps 9ell_i-4u_i are 3857048 and 3856901. Both coefficients
have absolute value one. The actual signs of the ordinates on the
chamber are negative for q2 and positive for q4, forcing (P2,P4).
The common x is L*^2, the negative X is unique and Y>0 gives Q_-.
The converse follows by exact reconstruction. This proves Statement 2.

## The original physical endpoints

The archived negative-L interval is inclusive. Along the signed
source curve T=sqrt(beta-L^2), V=sqrt(beta-L^2+52S), and t=(V+T)/2
strictly increases with L. The closed integer t cut uses the ceiling at
L0 and the floor at L1. It is equivalent to the L cut for exact
signed lifts with integer t. On projections the rounding can impose
a tighter real condition.

For x=u/v>0, the negative quintic coordinate is
X=(2u-sqrt(4u(u+alpha v)))/v. It is strictly decreasing in x.
Apply the ceiling at L0^2 and the floor at L1^2. Then consider
x(t)=beta-(t-13S/t)^2 at the two rounded integer t endpoints and
apply the same directional rounding to get the tighter necessary
interval. Both bounds are checked against their adjacent integers
using the polynomial inequality v X^2 versus 4u(X+alpha).
The excluded Q_- is already below the L-derived lower endpoint.
The three true S-axis controls retain ek=N, the actual f34/f36 stock,
positive T, exact ternary depth and both t endpoints. Their two original
radicands are both nonsquares. The interval tightening is a count of
integer X addresses alone. For a true lift one must additionally recover
W=sqrt(X+alpha), divide X by 2W, recover T and V in the correct signs,
retain the original 26/2 and mod-13 direction checks, and verify the
stock choice, exact phase, and actual N/e. The historical deeper-phase
inventory is separate from this replay and remains limited to the
phases it explicitly covers.
