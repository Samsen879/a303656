# A divisor-theoretic certificate for the same pushout

This optional lemma gives an independent identification of the pushout
function in `PUSHOUT_PROOF.md`. It does not remove or replace the explicit
conic construction, which remains a useful independent check. It also does
not infer global solubility from local points.

## 1. General lemma

Let k be a characteristic-zero field. Let

    C: Y^2=Q(x)

be the smooth proper curve associated to a squarefree quartic Q with
nonzero leading coefficient A. Suppose that R and G are quadratic
polynomials, G is monic and squarefree, c,d,K are nonzero elements of k,
and

    R(x)^2-c^2 Q(x)=K G(x)^2,
    Res(R,G) != 0,
    K is not a square in k.

Then F=(R+cY)/d has divisor 2D, where D is a k-rational degree-zero
divisor whose class is a nonzero member of Jac(C)[2](k).

Here "k-rational divisor" means a Galois-invariant divisor, not a divisor
whose individual support points must all be rational. No k-point on C
is assumed anywhere in the lemma.

### Finite zeros, including their exact orders

Let r1,r2 be the distinct geometric roots of G. The resultant condition
gives R(ri)!=0. The two points above ri have nonzero Y-coordinate, so x-ri
is a uniformizer at each of them. Let

    Pi=(ri,-R(ri)/c).

At Pi the factor R-cY equals 2R(ri), a unit. The norm identity and the
simple root of G show that R+cY has order exactly two at Pi. The other
point above ri is not a zero of R+cY. There are no other finite zeros,
and an affine polynomial function has no finite poles.

### The two infinity points

Over the algebraic closure there are two infinity points I+ and I-,
with local parameter t=1/x and Yt^2 tending respectively to +/-sqrt(A).
If R2 is the coefficient of x^2 in R, the leading coefficients of F
there are

    (R2+c sqrt(A))/d, (R2-c sqrt(A))/d.

Their product is K/d^2, by comparing the leading coefficient in the
norm identity. Since K!=0, both are nonzero. Thus F has a pole of order
exactly two at each infinity point. Consequently

    div(F)=2D,
    D=P1+P2-I+-I-.

Both sums in D are Galois invariant, so D is genuinely a k-rational
divisor. In particular its degree-zero class lies in Jac(C)[2](k).

### Why the class is geometrically nonzero

It is not sufficient simply to say that K is nonsquare and then work
over the algebraic closure: K becomes square there. The descent of a
principal divisor is the essential step.

Suppose D were geometrically principal. Choose a function h over a
finite Galois extension M/k with div(h)=D. Since D is k-rational, every
sigma(h)/h is a constant in M^*: a function with zero divisor on a
complete geometrically integral curve is constant. These constants form
a multiplicative Galois cocycle. Hilbert 90 supplies a constant multiple
h0 of h fixed by Galois. Thus h0 belongs to k(C)^*, and div(h0)=D.
This argument requires no k-rational point on C.

It follows that F=e h0^2 for e in k^*. Let tau be the involution
(x,Y)->(x,-Y). Taking norms from k(C) to k(x) would give

    F tau(F)=e^2 (h0 tau(h0))^2,

a square in k(x). But the left side is K G(x)^2/d^2, which is not a
square in k(x), since a constant in k that is a rational-function
square is already a square in k. This contradiction proves [D]!=0.

## 2. Application to the R7-03 quartic

Use k=H=Q(s), s^2=-11, omega=(1+s)/2. Put

    b=11+37s=-26+74omega,
    E0: y^2=x^3+b x,
    E1: y^2=x^3-4b x.

The data are

    Q(x)=2(omega-1)x^4+3x^3+3(omega-1)x^2
         +(5omega-8)x+2omega-7,
    R(x)=(63-54omega)x^2+(-98-31omega)x-13-71omega,
    c=22+14omega,
    d=1035,
    G(x)=x^2-omega x+1-omega,
    K=-115-3680omega.

Their exact checks include

    disc(G)=5omega-7, N(disc(G))=89,
    Res(R,G)=9536-1208omega != 0,
    R^2-c^2 Q=K G^2,
    R2^2-c^2*2(omega-1)=K,
    N(K)=3^3*5^3*23^3, not a rational square.

If K were a square in H its norm would be a rational square, so this
last check proves the nonsquare hypothesis. The nonsingular quartic's
invariants are I=-3b and J=0. Its Jacobian is therefore

    y^2=x^3-27Ix-27J=x^3+81b x,

which is H-isomorphic to E0 by x=9x0, y=27y0. For the standard binary
quartic invariant convention and this exact Jacobian formula, see
Fisher, *On binary quartics and the Cassels-Tate pairing*, Section 2,
equations (1)--(2):

<https://people.maths.bris.ac.uk/~jb12407/ANTS-XV/papers/ANTS-XV_fisher.pdf>

The curve E0 has a unique nonzero rational 2-torsion point T=(0,0).
Indeed the other such points would require a square root of -b in H,
whereas N(-b)=2^2*3*5*11*23 is not a rational square. The lemma therefore
identifies [D] with T under the exact H-Jacobian identification. There
is no ambiguity between two rational nonzero 2-torsion points.

This identifies F=(R+cY)/1035 as a pushout function for the kernel
point T independently of the p_i, q_i conic parametrizations. The
unramified double cover obtained by adjoining sqrt(F) has Jacobian E1:
pullback on Pic^0 is the degree-two quotient E0->E0/<T>=E1. The map of
Jacobians from the double cover to C is the dual isogeny E1->E0.

The companion squareclass eta=5+omega represents the torsor C_eta in
Sha(E0)[phi], where phi:E0->E1 is the quotient by T. Thus the standard
pushout formula pairs [C] with [C_eta] by the product of (F(P_v),eta)_v.
See Fisher, *Higher descents on an elliptic curve with a rational
2-torsion point*, Section 3, equation (5):

<https://arxiv.org/pdf/1509.03234>

Changing F by a square in H(C)^* changes no local Hilbert symbol.
Changing it by a constant in H^* changes no global product, by Hilbert
reciprocity. Thus identification of its nonzero 2-torsion divisor class
is sufficient; no unspecified scalar normalization affects the answer.

The actual ELS and Hilbert evaluation certificates in
`PUSHOUT_PROOF.md` are still required. Their product is -1, giving

    <[C],[C_eta]>_CT=1/2.

The polynomial identity alone does not prove this nonzero pairing;
in particular it does not supply local points or their symbols.

## 3. Optional rank argument without identifying the C1 projection

The smooth quartic C has the H-rational degree-two infinity divisor
I++I-. Therefore its torsor class zeta in H^1(H,E0) has 2*zeta=0.
This is the elementary period-divides-divisor-degree property: the
torsor Pic^2(C) has class 2*zeta, and the displayed divisor supplies a
rational point of Pic^2(C). It does not supply a rational point of C.
For the binary-quartic formulation, Fisher's paper cited above,
Lemma 2.1, identifies everywhere locally soluble binary quartics with
the 2-Selmer group of their specified Jacobian over a number field.

Let epsilon=[C_eta]. The genuine ELS certificates put zeta and epsilon
in Sha(E0). The nonzero pairing gives epsilon!=0. Write phi:E0->E1 and
hatphi:E1->E0, with hatphi*phi=[2]. The independent initial bounds and
known global points are

    dim Sel^phi(E0)<=2,
    dim E1(H)/phi(E0(H))>=1,
    dim Sel^hatphi(E1)<=3,
    dim E0(H)/hatphi(E1(H))>=2.

The exact sequence

    0 -> E1(H)/phi E0(H) -> Sel^phi(E0)
      -> Sha(E0)[phi] -> 0

therefore gives dim Sha(E0)[phi]<=1. Since epsilon lies in this kernel
and is nonzero, the kernel is {0,epsilon}. If phi(zeta)=0, then zeta
would be either 0 or epsilon, contradicting alternation and
<zeta,epsilon>=1/2. Hence phi(zeta)!=0. On the other hand

    hatphi(phi(zeta))=2*zeta=0.

Thus Sha(E1)[hatphi] is also nonzero. Its exact sequence and the other
initial bound show its dimension is exactly one. Both genuine
Mordell--Weil isogeny images consequently have dimensions 1 and 2;
the two-isogeny rank formula gives rank E0(H)=1.

This proof needs no rational point on C, no complete Mordell--Weil
saturation, no finiteness hypothesis for Sha, and no explicit
identification of phi(zeta) with [C1]. The original exact map C2->C1
is retained in the full certificate and supplies an additional
independent check of that identity and of the original Selmer masks.

### An optional exact 2-primary Sha corollary

The same data determine

    Sha(E0/H)[2^infinity] = <zeta,epsilon> ~= (Z/2Z)^2.

Indeed zeta and epsilon are killed by2 and are independent because
their pairing is1/2. After the rank proof the two isogeny Sha kernels
both have size2. The map

    phi: Sha(E0)[2] -> Sha(E1)[hatphi]

has kernel Sha(E0)[phi], so Sha(E0)[2] has size at most4. The two
displayed independent classes therefore exhaust it. Their pairing
matrix is [[0,1/2],[1/2,0]], which is nondegenerate. If a class a of
order4 existed, the nonzero class2a would be in Sha(E0)[2] and would
pair trivially with every b in Sha(E0)[2], since

    <2a,b>=<a,2b>=0.

That contradicts the nondegenerate matrix. Any higher 2-power order
would contain an order4 class. Thus there is no higher 2-primary
torsion. This argument makes no finiteness assumption on the whole
Sha group and makes no assertion about its odd-primary part.

## 4. What a shortened certificate must retain

One may omit the conic parametrizations from a minimum *proof* while
retaining all of the following: the exact Q and F; their I,J and norm
identity; the nonvanishing resultant and squarefree G; the nonsquare
constant K; E0's unique rational nonzero 2-torsion; C and C_eta's
genuine everywhere-local-solubility certificates; the complete Hilbert
table and outside-place proof; the initial Selmer upper bounds; and
the represented Mordell--Weil lower bounds. The original B+ bridge
also still needs the separate pole norm class, forced-H-square and
seven-adic tangent arguments. No claim about original B+ follows from
Q and F in isolation.

All extra arithmetic in this optional lemma is now checked by

    python -I -B pushout_certificate.py

The existing full conic checks remain in that verifier.
