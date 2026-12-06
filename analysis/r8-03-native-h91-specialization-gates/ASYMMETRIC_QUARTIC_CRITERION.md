# Exact all-parameter norm criterion for the asymmetric (3,1) family

## Scope and fixed objects

This is a new function-field threshold for every pair of nonzero rational
parameters a,b. It is not an exclusion of all such pairs, not a finite
denominator scan, and not an original frozen integer norm certificate.
It does not use the closed original B+ rank or pairing argument.

Retain

    K=Q(sqrt(10)),   L=K(sqrt(11)),
    G(T)=T^8+356T^6+49286T^4+356T^2+1,
    Phi(T)=G(T)/(D T^4),   D=10000*1621*C^2.

Here C is the original native content. The explicit constant
100C(64+15sqrt(11)) has L/K norm D. Fix one root z of G, and put

    E0=K(z),  F=E0(sqrt(11)),  u=z^2,
    B0=Q(u),  H={1,10,u,10u} in B0^*/B0^{*2}.

The preceding independent radical proof gives irreducibility of G over L.
Consequently [E0:K]=[F:L]=8, E0 intersect L=K, and [F:E0]=2.
Also u has degree four over Q, with minimal polynomial

    M(X)=X^4+356X^3+49286X^2+356X+1.

Since E0=Q(u)(z,sqrt(10)) and [E0:Q]=16, E0/B0 is biquadratic of degree
four. Its squareclass kernel is exactly H. In particular the classes 10 and
u are independent. The class 11 is outside H, since sqrt(11) is not in E0.
Thus the four classes in 11H, and the additional class u, are five distinct
classes in B0^*/B0^{*2}.

For a,b in Q^*, define

    h(U)=aU^3+b/U,
    f(U)=U^4-(z/a)U+b/a in E0[U],
    R(X)=X^3-4(b/a)X-u/a^2 in B0[X].

## 1. No missing repeated or zero fibre

The polynomial f is separable for every such a,b. Indeed a repeated root v
would satisfy z/a=4v^3 and b/a=3v^4, whence

    27 z^4=256 a b^3 in Q.

This is impossible: z^4 in Q would put z in an extension of degree at most
four over Q, whereas G is its irreducible polynomial of degree eight.
The same argument applies to the discriminant of R:

    Disc(R)=256(b/a)^3-27u^2/a^4,

which cannot vanish. All three resolvent roots are distinct. Its constant
term is nonzero, so none is zero. The fibres over different roots of G are
disjoint, since z=h(v) is recovered from a nonzero root v of f; b is nonzero,
so v=0 is never a fibre point.

Set

    P(U)=U^8 G(aU^3+b/U).

It is squarefree, has degree 32, leading coefficient a^8 and constant b^8.
Moreover

    Phi(h(U))=P(U)/(D U^4(aU^4+b)^4).

P is coprime to U and aU^4+b. At a zero of aU^4+b one has G(h)=G(0)=1;
at U=0 the nonzero constant b^8 rules out cancellation. The entire
denominator is a norm from L(U), including the exact constant D. The factor
a^8 is the norm of a^4. Thus the question is exactly whether the monic
polynomial P/a^8 is a norm.

The pullback has all preimages of the two source poles: U=0 has order four,
infinity has order twelve, and each of the four simple zeros of aU^4+b has
order four. No pole is omitted in the norm reduction.

## 2. Polynomial norm transfer across the actual root field

**Theorem 1.** The following are equivalent:

1. Phi(h(U)) is a norm from L(U)/K(U).
2. f(U) is a norm from F(U)/E0(U).
3. There is a monic quadratic g(U) in F[U] with f=N_{F/E0}(g).

**Proof.** A monic squarefree polynomial over a field is a norm under a
quadratic constant extension exactly when every one of its irreducible
factors splits over the constant extension. An inert factor would have odd
valuation one, impossible for a norm. If every factor splits, choose one
monic factor in each conjugate pair and multiply: its norm is the given
monic polynomial. This also shows that allowing a rational function as
norm input creates no extra polynomial cases. In degree four the selected
polynomial has degree two, proving 2 iff 3.

To compare f and P, take a root v of an irreducible factor q of f over E0.
The identity z=h(v) puts E0 inside K(v); indeed E0(v)=K(v). Therefore

    [K(v):K]=8 [E0(v):E0].

The norm N_{E0/K}(q) is consequently the irreducible minimal polynomial
of v over K. This gives a one-to-one correspondence between the factors of
f over E0 and those of P/a^8 over K. Different q cannot coalesce under this
map, because z is recovered uniquely as h(v).

The corresponding K-factor splits over L precisely when L is contained in
K(v), because L/K is quadratic. The E0-factor splits over F precisely when
F=E0 L is contained in E0(v)=K(v). These are the same condition. This proves
1 iff 2, using section 1 to remove only genuine norm denominators. QED.

There is also an explicit positive construction. If f=N_{F/E0}(g), then

    J(U)=N_{F/L}(g(U))

is monic of degree 16 and N_{L/K}(J)=N_{E0/K}(f)=P/a^8. Thus a^4 J divided
by

    100C(64+15sqrt(11))*U^2*(aU^4+b)^2

has L(U)/K(U) norm exactly Phi(h(U)). No undetermined leading scalar remains.

## 3. Exact resolvent squareclass condition

**Theorem 2.** The conditions of Theorem 1 are equivalent to

    exists r in E0: R(r)=0 and r/11 in E0^{*2}.

The squareclass condition cannot be replaced by mere existence of a cubic
root.

**Proof.** Write a monic quadratic g=U^2+cU+d. Its norm has U^3 coefficient
Tr(c), so c=sqrt(11)*v with v in E0. Its U^2 coefficient is zero precisely
when Tr(d)=11v^2, hence d=11v^2/2+sqrt(11)*w. The linear coefficient is
-22vw and must equal -z/a. Thus v is nonzero and

    w=z/(22av).

The constant coefficient is

    N(d)=121v^4/4-z^2/(44a^2v^2).

Equating it to b/a and setting r=11v^2 gives exactly R(r)=0. Conversely,
such an r and a square root v of r/11 define

    g(U)=U^2+sqrt(11)*v U
          +11v^2/2+z*sqrt(11)/(22av),

whose norm is f by the same coefficient calculation. None of the displayed
denominators vanishes, by section 1. QED.

This yields the weighted relation

    b=(121a/4)*theta^2-z^2/(44a*theta),  theta=v^2 in E0^*.

It has weights (2,1). The variable lives in the actual degree-16 field E0;
the imaginary quadratic support argument from a different reciprocal family
does not apply merely by reusing its notation.

## 4. Reduction entirely to the quartic field B0

For x in B0^*, write [x] in H to mean that x/delta is a square in B0 for
at least one delta in {1,10,u,10u}. This is equivalent to x being a square
in E0. The squareclass assertion follows by the two commuting eigensigns of
a square root under Gal(E0/B0).

**Theorem 3 (exact five-class criterion, every rational a,b).** The
equivalent conditions above hold if and only if there is a root q of R in
B0 which satisfies at least one of the following two alternatives.

**A.** The squareclass [q] belongs to

    11H={11,110,11u,110u}.

**B.** There exists a nonzero t in B0 with q=u t^2, and, on writing
c=1/(at), both nonzero elements

    A_+=(-q+2c)/11,
    A_-=(-q-2c)/11

have their squareclasses in H.

In particular a generic norm forces R to have a B0-root lying in one of the
five distinct squareclasses

    {11,110,11u,110u,u}.

The fifth class alone is necessary but not sufficient: both A-sign tests
in alternative B must be retained.

**Proof of necessity.** Let r be the root from Theorem 2. Since E0/B0 has
degree four, a cubic irreducible over B0 cannot acquire a root in E0.
Thus R has a root in B0. More specifically, if r itself belongs to B0,
the squareclass-kernel statement gives alternative A with q=r.

Otherwise B1=B0(r) is a quadratic subfield of E0. Its conjugate r' is a
second root of R, and the third root q=-r-r' belongs to B0. Write
E0=B1(sqrt(epsilon)) with epsilon in B0^*, choosing a complementary
biquadratic generator. Since r/11 is square in E0, quadratic eigensigns
give

    r/11=epsilon^j w^2,  j in {0,1},  w in B1.

Taking the B1/B0 norm shows

    rr'=121 epsilon^(2j) N(w)^2 in B0^{*2}.

This step is essential: merely writing a product of two square roots in
E0 would not establish that it was a square in B0.

The product of the three cubic roots is u/a^2. Hence q=u t^2 for a nonzero
t in B0, and rr'=c^2 with c=1/(at). Choose v in E0 with v^2=r/11 and put
v'=c/(11v), so (v')^2=r'/11. Then

    (v+v')^2=(-q+2c)/11=A_+,
    (v-v')^2=(-q-2c)/11=A_-.

Both elements are squares in E0 and therefore have B0-squareclasses in H.
They are nonzero: a zero would give q^2=4c^2 and make the two remaining
cubic roots equal, contrary to section 1. This proves alternative B.

**Proof of sufficiency.** Alternative A gives r=q with r/11 square in E0,
so Theorem 2 applies. For alternative B, choose s_+,s_- in E0 with
s_+^2=A_+ and s_-^2=A_-, and set

    v=(s_++s_-)/2,  v'=(s_+-s_-)/2.

These are nonzero, and

    11(v^2+(v')^2)=-q,
    11^2 v^2(v')^2=c^2.

Consequently r=11v^2 and r'=11(v')^2 are the roots of
X^2+qX+c^2. Because R(q)=0 and q=u t^2 imply

    c^2=u/(a^2 q)=q^2-4b/a,

that quadratic is the other factor of R. Thus r is a root of R and r/11
is square in E0. Theorem 2 again applies. Changing the sign of t merely
interchanges A_+ and A_- and does not change the condition. QED.

This is a finite algebraic test for each specified pair a,b: factor one cubic
over the fixed quartic field, then test finitely many exact square identities
in that same field. It is not a proof that all pairs fail, nor a reduction to
a bounded-denominator search. No Mordell-Weil rank calculation is used.

## 5. Exact certificate schema

All B0 elements can be recorded as four rational coordinates in the basis
1,u,u^2,u^3, reduced using M(u)=0. A positive route-A certificate supplies
q,t,delta with R(q)=0 and q=11*delta*t^2, delta in H. Lifting the recorded
square root of delta to one of 1,sqrt(10),z,zsqrt(10) gives v explicitly.

A positive route-B certificate supplies q,t,delta_+,delta_-,s_+,s_- in B0
with

    R(q)=0, q=u t^2,
    (-q+2/(at))/11=delta_+ s_+^2,
    (-q-2/(at))/11=delta_- s_-^2,

where delta_+,delta_- belong to H. Lift the two square roots to E0 and use
Theorem 3 to produce v, then the explicit g and its field norm in Theorem 1.
Each identity is a finite rational arithmetic equality in a fixed field.

Failure to find these data is not an exclusion certificate. A negative
certificate must prove that the cubic has no B0-root or that every B0-root
fails its exact five-class and two-sign tests. A finite search for q, t or
their denominators does not meet this quantifier.

## 6. Actual source finite-place controls

At the original 37-adic embedding take z=17 mod 37, sqrt(10)=11 and
sqrt(11)=14. These are simple roots of the actual defining polynomials.
For the genuine coefficient class a=9,b=31 mod 37, the monic quartic is

    U^4-6U+24,

and its resolvent is

    R(r)=r^3-22r+1=(r+2)(r^2-2r+19) mod 37.

The quadratic discriminant is 2, a nonsquare modulo 37. Thus the only
residue root is r=-2=35, and r/11=20 is a nonsquare. The cubic has a simple
local root, yet the correct 11-square gate fails. Since the monic cubic
forces every prospective global root to be integral at this embedding, and
its nonzero constant forces a unit root, this nonsquare unit cannot be
repaired by a denominator. This is consistent with the independently
certified irreducibility of the actual quartic in that coefficient class.

As a positive **residue-algebra control only**, keep the same actual z and a
but take b=26 and v=2 modulo 37. Then r=7, r/11=4, and

    U^4-6U+7=(U^2+28U+34)(U^2+9U+10) mod 37.

The two quadratic factors are conjugate under the split sqrt(11) algebra.
This checks the precise signs and coefficients in the norm formula; it is
not a global norm, an integer cofactor, or a new original positive.

## 7. Relation to the frozen point problem

The theorem concerns a rational-function norm under the asymmetric map h.
At a valid K-valued specialization, a successful generic norm would yield
an L/K arithmetic norm. It would still require descent to the true
Q(sqrt(11))/Q norm before it could by itself certify an original tenth norm.

Conversely, a true norm at a single actual frozen value does not supply q,
t or either generic certificate above. The specialization kernel proved in
`SPECIALIZATION_THEOREM.md` explains the missing converse. In the rho family
which passes through every actual frozen value, a negative generic result
therefore cannot be read as a pointwise integer exclusion.

The exact remaining function-field gate is now explicit: a B0 resolvent root
in the five stated classes, with both fifth-class sign tests where required.
No such new global rational a,b certificate or all-a,b exclusion is supplied
by this note.
