# A nonzero second pairing for the new H91 Prym

All statements in this note concern the exact field

    H=Q(s), s^2=-11, omega=(1+s)/2, omega^2=omega-3.

Set

    b=11+37s=-26+74omega,
    E0: y^2=x^3+b x,
    E0': y^2=x^3-4b x,
    d1=-2s=2-4omega,
    e1=(-37+s)/2=-19+omega,
    eta=(11+s)/2=5+omega.

The first torsor is

    C1: N^2=d1 U^4+e1 V^4.                         (A)

Here d1 e1=b. Its Jacobian is E0', and the usual degree-two map sends
it to E0. The companion torsor

    Ceta: N^2=eta U^4+(-32-24s)V^4                 (B)

has Jacobian y^2=x^3+16b x, identified with E0 by x=4x0,y=8y0.
Thus (A) and (B) must **not** be paired directly as torsors on a
common Jacobian. The following actual second cover of (A) has
Jacobian E0, and can be paired with (B).

## The second cover and its pushout

Take delta=omega-1. The conic beneath (A) has the exact H-point

    (X,Y,N)=(2,1,(5-3s)/2),
    N^2=d1 X^2+e1 Y^2.

Writing a=(5-3s)/2, its parametrization is

    f(T,Z)=2T^2-(5-3s)TZ-4sZ^2,
    g(T,Z)=T^2+2sZ^2,
    h(T,Z)=-a(T^2-2sZ^2)-8sTZ,

with the polynomial identity h^2=d1 f^2+e1 g^2. The second cover is

    C2: f(T,Z)=delta S^2,  g(T,Z)=delta R^2.        (C)

Its map to (A) is (U:V:N)=(S:R:h/delta). Every construction is over
H and gives morphisms of the smooth proper genus-one models.

Here are explicit parametrizations of the two conics in (C). For
f=delta S^2, use

    p1=(-1+4omega)c^2+(8+4omega)cd+16(omega-1)d^2,
    p2=3(omega-1)c^2-6d^2,
    p3=(4+2omega)c^2+(-8+14omega)cd-4(omega-1)d^2.

For g=delta R^2, use

    q1=(1+2omega)theta^2+(2-2omega)theta psi+(2-omega)psi^2,
    q2=(omega-1)theta^2-psi^2,
    q3=(1-omega)theta^2+(4-2omega)theta psi-psi^2.

The exact checks are f(p1,p2)=delta p3^2 and
g(q1,q2)=delta q3^2. Moreover

    alpha=(31-43omega)/2070,
    beta =(-41+68omega)/2070,
    gamma=(22+14omega)/2070

satisfy alpha p1+beta p2+gamma p3=d^2. Therefore the next pushout
function on C2 is

    F3=(alpha q1+beta q2+gamma S)/psi^2.             (D)

This is the conic-pushout construction in Fisher, *Higher descents on
an elliptic curve with a rational 2-torsion point*, arXiv:1509.03234,
Section 5, equations (9)--(13) and its displayed pushout formulas.
The local evaluation formula is Section 3, equation (5). The even
second pairing is Theorem 2.1(ii).

Putting x=theta/psi and S=2Y psi^2 gives the especially small model

    Y^2=Q(x)
       =2(omega-1)x^4+3x^3+3(omega-1)x^2
        +(5omega-8)x+2omega-7.                     (E)

On (E), (D) is exactly

    F3=[R(x)+(22+14omega)Y]/1035,
    R(x)=(63-54omega)x^2+(-98-31omega)x-13-71omega. (F)

No unspecified squareclass scaling is used in the certificate.
An independent Jacobian check rules out a hidden twist: the classical
binary-quartic invariants of Q are I=78-222omega=-3b and J=0.
Its standard Jacobian model y^2=x^3-27Ix-27J is therefore
y^2=x^3+81b x, which scales to E0 by x=9x0,y=27y0.

## Actual local points on C2

The polynomial discriminant is

    disc(Q)=352(12358omega-547),
    N_H/Q(disc(Q))=2^10*3^3*5^3*11^3*23^3.

Hence outside the places over 2,3,5,11,23 the smooth proper model has
good reduction. A smooth genus-one curve over a finite field has a
point; its smooth lift supplies a local point. At the complex place
local solubility is automatic.

The following table gives actual Hensel certificates at split bad
places. The first two columns specify omega modulo p^k, and x,Y are
residues in that embedding. In every row both derivatives 2omega-1
and 2Y are units. Thus the residue solutions lift to genuine local
points, not merely finite congruence survivors.

| p^k | omega | x | Y |
|---:|---:|---:|---:|
| 3^6=729 | 228 | 1 | 260 |
| 3^6=729 | 502 | 0 | 248 |
| 5^4=625 | 217 | 2 | 272 |
| 5^4=625 | 409 | 0 | 294 |
| 23^3=12167 | 1468 | 0 | 4357 |
| 23^3=12167 | 10700 | 0 | 3305 |

At the inert dyadic place take x=1+2omega. Then
Q(x)=553-168omega is 1 modulo 8. The approximate root Y0=1 satisfies
the strict Hensel inequality v(F)>=3>2v(F')=2, so a genuine root
exists (the conclusion does not specify Y modulo 8). The pushout is nonzero there:
the polynomial G below is nonzero at that x, so neither factor of
the pushout norm identity vanishes.

At the ramified prime pi=s over 11, omega reduces to 6. Take x=0.
Then Q(0)=s-6 reduces to 5, with simple roots Y=+/-4 in F_11.
These lift by ordinary Hensel. Thus C2 is everywhere locally soluble.
The displayed points are admissible for the pushout evaluation: the
six split-place numerators have explicitly determined finite valuation,
the 11-adic numerators are units, and the dyadic numerator is nonzero
by G(1+2omega)=-4+4omega. All are affine, so no denominator pole occurs.
At the other places a local point can be chosen away from the finite
zero and pole divisor of F3; the all-point parity argument below then
computes its symbol independently of that choice.

## All local Hilbert symbols

Pair C2 with eta=5+omega. The companion torsor (B) must separately
be certified everywhere locally soluble; that is part of the
independent minimal-model Selmer certificate, not an assumption that
finite residue passing proves solubility.

For the six split places above, the exact valuations and leading
units of F3, calculated from the certified precision, are as follows.
Uniformizers in this table are the rational p in each split embedding.

| p | omega residue above | v_p(F3), leading unit | v_p(eta), leading unit | Hilbert symbol |
|---:|---:|---:|---:|---:|
| 3 | 228 mod 729 | (-2,2) | (0,2) | +1 |
| 3 | 502 mod 729 | (2,1) | (1,1) | +1 |
| 5 | 217 mod 625 | (0,3) | (0,2) | +1 |
| 5 | 409 mod 625 | (0,1) | (0,4) | +1 |
| 23 | 1468 mod 12167 | (0,12) | (0,1) | +1 |
| 23 | 10700 mod 12167 | (0,15) | (0,10) | +1 |

For odd residue characteristic, these use the ordinary quadratic
Hilbert-symbol formula for a=pi^r u,b=pi^t v:

    (a,b)=(-1)^{rt(q-1)/2} * chi(u)^t * chi(v)^r.

At 2, eta=omega^2+8 is already a local square, again by strict
Hensel at the unit omega. Hence its Hilbert symbol is +1.

At 11, eta=s(1-omega), so v_s(eta)=1. The two choices Y=+/-4 at
x=0 make F3 reduce respectively to 7 and 6 in F_11. Both are
nonsquares, and F3 is a unit. Consequently (F3,eta)_s=-1 for either
choice of norm-root sign.

To exclude all other places explicitly, put

    C=22+14omega,
    G(x)=x^2-omega x+1-omega,
    K=-115-3680omega.

The exact identity and resultant are

    (R+C Y)(R-C Y)=K G(x)^2,
    Res(R,G)=9536-1208omega,
    N(K)=3^3*5^3*23^3,
    N(C)=2^2*3*5*23,
    N(Res(R,G))=2^6*3^2*5^2*11*23^2.

At a place outside the stated bad set, all displayed constants and
1035 are units. If one numerator factor has positive valuation,
the other cannot: simultaneous reduction to zero would imply
Y=R=G=0 and contradict the unit resultant. Therefore its valuation
is even by the product identity. In the homogeneous infinity chart,
G has leading coefficient 1, so simultaneous vanishing is likewise
impossible. The denominator psi^2 contributes an even valuation.
Since eta is also a unit, the Hilbert symbol is +1 at every such
place. The complex Hilbert symbol is +1.

It follows rigorously that

    product_v (F3(P_v),eta)_v = -1,
    <[C2],[Ceta]>_CT = 1/2,
    Theta_2([C1],eta)=1 in F_2.                    (G)

The last notation uses Fisher's orientation, or its transpose if
the two initial isogeny groups are named in the reverse order.
Both arguments of the Cassels--Tate pairing in (G) have Jacobian E0.

## Consequence after the independent initial Selmer bounds

Suppose the independent initial 2-isogeny calculation certifies
dimensions at most 3 and 2 on the two sides, with actually represented
Mordell--Weil subspaces of dimensions 2 and 1 respectively. The first
alternating pairing on either side has a radical containing that
represented subspace. Its possible nontrivial quotient has dimension
at most one, so the first pairing is identically zero. Therefore the
second-stage images equal the first-stage groups.

The nonzero entry (G) then has rank one on the remaining one-dimensional
quotients. Its two kernels have dimensions at most 2 and 1. The genuine
Mordell--Weil images are contained in those kernels and already attain
the bounds. Since each curve has exactly one rational nonidentity
2-torsion point, the 2-isogeny rank formula gives rank E0(H)=1.
This implication does not assume finiteness of the Tate--Shafarevich group.

The exact generator matching can also be checked without a rank program.
Use the independent squareclass basis

    (-1, 2, baromega, pi=1+omega, s, rho=4+omega).

The five nonunit generators lie at distinct prime ideals; -1 is a
nonsquare unit. In the bitmask convention starting with the unit bit,
b has mask62, and x(R)=-pi*barpi^2 has mask9. Thus the known
represented subgroup on E0 has masks {0,9,55,62}. The T1 class
d1=-2s has mask19 and its coset is {19,26,36,45}. In particular
d2=5-2s=baromega*rho has mask36 and differs from d1 by the known
class of P. The companion torsion class [-4b] has mask63, whereas
eta=s*baromega has mask20; the companion Selmer subgroup generated
by them has masks {0,20,43,63}. The respective 8/4 upper bounds,
the actual points, C2's ELS projection to C1, and Ceta's separate
ELS certificate therefore prove the bounds are attained. The entry
(G) pairs precisely the two remaining generators.

No rational point on C1 or C2 has been assumed. Only the two separate
conics used to construct p and q have the displayed H-points. Their
intersection C2 is certified everywhere locally soluble, which is
the condition needed for a Selmer lift and the pairing; its rational
solubility is the question the nonzero pairing obstructs.

## Independent direct Sha-kernel check

Write phi:E0->E0' for the degree-two isogeny, and put
zeta=[C2], eta_class=[Ceta], both in Sha(E0). The exact covering
maps give phi(zeta)=[C1] and phi(eta_class)=0. The nonzero pairing
proves eta_class!=0, and the companion 2-isogeny Selmer
bound minus its known represented subgroup gives
dim_F2 Sha(E0)[phi]<=1. Hence this kernel is generated by [Ceta].
If C1 had an H-point, the explicit covering map C2->C1 would give
phi([C2])=0. Thus [C2] would lie in that one-dimensional kernel,
and alternation would force <[C2],[Ceta]>=0, a contradiction.
Therefore C1 and Ceta are both globally insoluble. Their classes
are exactly the two unknown initial Selmer cosets described above,
so the genuine descent images have sizes4 and2, giving rank1.
This argument reaches the same conclusion without relying on a
choice of names for the two transposed Theta_2 groups.

The bridge from this rank-one statement to the original H91 B+ square
test requires the separate reduction-disk / tangent certificate and
the original frozen-cofactor maps. Neither is replaced by a local
point on (A), (B), or (E).

## Replay

    python -I -B pushout_certificate.py

The file independently checks all polynomial identities, the two
conic parametrizations, the exact pushout normalization, discriminant
and resultant support, every displayed finite-precision point and
the Hilbert-symbol table. The all-place and Hensel arguments above
explain why those finite checks constitute a global pairing certificate.
