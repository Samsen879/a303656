# R8-03: exact specialization kernel on the original reciprocal H91 cofactor

## Status and scope

This note proves a specialization theorem and applies it to the literal H91
cofactor. It does **not** prove that an original frozen cofactor is a norm or a
nonnorm, and it does not produce a tenth positive. Its conclusion is a precise
limitation on inferring an arithmetic norm obstruction from the existing
horizontal function-field obstruction. The proof retains the two reciprocal
physical poles and both conjugate Pell values.

The source of the cofactor specification is
https://github.com/Samsen879/a303656/pull/3208 at head
`4cc514239eb6b380e43dfa6002b7a944dd4e380d`, with base
`21ca85cc4eb2058ea165ceedabeb60425532a54d`. The rank argument in
https://github.com/Samsen879/a303656/pull/3333 is **not** used here.
The original 9 positive identities, 47 negative gates and the offset e=73 are
external input protections, unchanged by any construction in this note.

## 1. Literal frozen objects

Let K=Q(sqrt(10)), L=K(sqrt(11)), and

    gamma = 39480499 + 12484830 sqrt(10) = (3+sqrt(10))^10.

Write gamma^n = X_n + 5 Z_n sqrt(10), so
X_n^2 - 250 Z_n^2 = 1. The actual frozen exponent is n=E+St, with the exact
E,S in `specialization_replay.py`. For the native even-content cell put

    t = t0 + T0*u,  u in Z_{≥0},
    t0 = 64631324164245514393583497656027420890866667,
    T0 = 280022543739129545452861894442299335787885807,
    C = 10079*1439*90227 = 1308623625587,
    k = 1621,
    W_n = 100 Z_n^4 + 36 Z_n^2 + 5,
    V_n = W_n/(k C^2),
    D = 10000 k C^2.

The retained native cell makes V_n a positive ordinary integer. The replay
independently checks integrality on the entire cell by a modular period, rather
than just at a finite list of u. It also retains the real quadratic cofactor
orientation V_n=9 mod 88 used in that cell.

For an indeterminate T define

    G(T)=T^8+356 T^6+49286 T^4+356 T^2+1,
    V(T)=G(T)/(D T^4).

This is the exact original source. Its two poles at T=0 and T=infinity each
have order four. At a_n=gamma^n,

    V(a_n)=V(a_n^(-1))=V_n.

There is no approximation by the larger real embedding here. Since gamma has
norm one in K, its conjugate is gamma^(-1).

Introduce the reciprocal quotient coordinate s=T+T^(-1). Direct expansion gives

    H(s)=s^4+352 s^2+48576,
    G(T)/T^4=H(T+T^(-1)),
    H(2X_n)=10000 W_n.

The last equality follows equally from X_n^2=1+250 Z_n^2. Thus the simultaneous
specialization at the two actual conjugate values is evaluation at the single
ordinary integer s_n=2X_n in the reciprocal quotient field K(s). Both original
poles remain present after pulling back to T.

## 2. The exact norm-class specialization theorem

**Theorem 1.** Let L/K be any quadratic extension in characteristic zero. Let
b belong to K, and put

    U_{K,b}={f in K(s)^*: ord_{s-b}(f)=0},
    U_{L,b}={g in L(s)^*: ord_{s-b}(g)=0},
    U^1_{K,b}={f in U_{K,b}: f(b)=1},
    U^1_{L,b}={g in U_{L,b}: g(b)=1}.

Then evaluation induces a surjective norm-class homomorphism

    sp_b: U_{K,b}/N_{L(s)/K(s)}(U_{L,b}) --> K^*/N_{L/K}(L^*),

and there is a canonical direct-product decomposition

    U_{K,b}/N(U_{L,b})
      = (K^*/N(L^*)) x (U^1_{K,b}/N(U^1_{L,b})).

Under this decomposition, the class of f is the pair

    ([f(b)], [f/f(b)]).

The second factor is precisely ker(sp_b). Furthermore

    N(L(s)^*) intersect U_{K,b} = N(U_{L,b}).

**Proof.** The prime s-b stays a single prime in L[s], with residue-field
extension L/K of degree two. If tau is the nontrivial constant-field
automorphism, then ord_{s-b}(tau(g))=ord_{s-b}(g). Therefore

    ord_{s-b}(N(g))=2 ord_{s-b}(g).

This proves the displayed intersection statement: a norm has order zero if
and only if its input has order zero. Norm and evaluation commute on units,
so sp_b is well defined; constants make it surjective.

Every unit f has a unique decomposition f=f(b)*(f/f(b)), with first factor
in K^* and second factor in U^1_{K,b}. This is an isomorphism of
multiplicative groups U_{K,b}=K^* x U^1_{K,b}, with the analogous isomorphism
over L. Norm acts componentwise, giving the claimed direct product.
In particular, if N(g)(b)=1, then N(g(b))=1 and g/g(b) belongs to U^1_{L,b}
with the same norm as g; no extra norm-one constant is lost in the kernel.
This also proves the kernel assertion. All quotient groups have exponent
two, since f^2=N(f) for f in the base field. QED.

This theorem is stronger than merely saying that a point need not extend to
a section: it identifies the exact missing component. It also proves the
valid forward statement: a rational-function norm that is defined and
nonzero at b specializes to an arithmetic field norm. The converse implication
fails because the kernel can be nonzero.

## 3. Original cofactor: the whole horizontal obstruction enters the kernel

We reprove the needed generic irreducibility instead of assuming a seventh-round
claim. Put h=sqrt(-11), M=Q(h,sqrt(10),sqrt(11)). The elements

    p=-176+40h,  q=-180+40h

have rational norms 48576 and 50000. Neither of these integers nor their
product is a rational square. If an element c of Q(h) becomes a square in
the biquadratic extension M/Q(h), its squareclass lies among
1,10,11,110: a square root is an eigenvector for both commuting involutions.
Its rational norm must consequently be a rational square. Applying this to
p, q and pq proves that their two squareclasses are independent in M.

If z=(sqrt(p)+sqrt(q))/2, then z^(-1)=(sqrt(p)-sqrt(q))/2, since p-q=4.
One recovers both radicals from z+z^(-1) and z-z^(-1), and recovers h from
z^2+z^(-2)=-178+40h. Consequently [L(z):L]=8. The monic octic G annihilates
z, so it is irreducible over L and therefore also over K. The quartic H is
irreducible over L as well: a factorization of H would pull back to a
factorization of G. Both are separable in characteristic zero.

At the K-prime G of K(T), the constant quadratic extension to L(T) is
unramified and inert because G remains irreducible over L. Norms therefore
have even G-valuation. The original V(T) has G-valuation one. This is the
inherited horizontal obstruction, now independently derived.

**Theorem 2 (literal frozen specialization, every u).** For every u≥0 in the
native cell of section 1, the rational function

    h_n(T)=V(T)/V_n=G(T)/(10000 W_n T^4)
          =H(s)/H(2X_n)

belongs to Q(T)^*, is reciprocal, has its only poles at 0 and infinity,
each of order four, and satisfies

    h_n(gamma^n)=h_n(gamma^(-n))=1.

It is nevertheless a nonnorm in L(T)/K(T), with the **same** odd G-valuation
as V(T). Its reciprocal-quotient class is a nonzero element of the kernel of
sp_{2X_n} from Theorem 1. In that exact split quotient,

    [V]=([V_n],[V/V_n]),

where the second component is proved nonzero for every actual frozen n,
independently of the unknown first component.

**Proof.** The evaluations follow from the exact identities in section 1.
W_n is positive, so the denominator is nonzero. The poles and reciprocal
symmetry are explicit. Dividing by a nonzero constant does not change any
horizontal polynomial valuation, and the G-valuation is still one. The same
argument at H gives a nonzero class in the quotient-coordinate norm group.
Evaluation is one, so Theorem 1 places it in the kernel. QED.

This proves a limitation with the original frozen quantifier. The argument
does not replace an actual exponent by a free rational parameter, nor replace
the true two conjugate values by a single approximate real value.

### The same decomposition over the true arithmetic base field

There is a sharper formulation which does not lose the primes hidden by
adjoining sqrt(10). Put F=Q(sqrt(11)). Since the exact trace s_n=2X_n is an
ordinary integer, apply Theorem 1 directly to F(s)/Q(s) at s=s_n and the
original rational function

    scriptV(s)=H(s)/D.

The quartic H remains irreducible over F. This can also be proved without
the larger field L: a root s has s^2=-176+40sqrt(-11), so F(s) contains
M=Q(sqrt(11),sqrt(-11)). Over H0=Q(sqrt(-11)), the radical has rational norm
48576, which is not a square. If it became a square in M=H0(sqrt(11)),
comparison of the two coefficients would put its H0-squareclass in {1,11},
forcing that rational norm to be a square. Hence the radical is nonsquare,
and the two successive field degrees are 2 and 2. H is therefore the
minimal polynomial of s over F. It is a simple inert horizontal divisor
for F(s)/Q(s).
For every original n the exact decomposition is now

    [scriptV]=([V_n] in Q^*/N_{F/Q}(F^*),
               [H(s)/H(2X_n)] in the specialization kernel).

The second component is nonzero for every actual n; it evaluates to one and
retains the original horizontal divisor and, on pulling back to T, both
original poles. The first component is the **true** arithmetic norm class,
not the coarser relative class after extending the base to K. By the
constructive arithmetic equivalence proved in `FACTOR_FREE_TRANSFER.md`, its
vanishing is exactly the original W_n Gaussian-norm condition. Thus the
missing mathematical datum can be stated in the correct arithmetic field
without referring to a local or relative relaxation.

The literal constant denominator also causes no hidden change of class:
D=N_{F/Q}(100C(64+15sqrt(11))). This fact is already independently checked
arithmetically in the replay. The normalization by H(2X_n) still belongs
only to the kernel proof; it is not substituted for the original target.

The scalar denominator in h_n is deliberately a normalization; it is not
the literal denominator D of the research target. Thus h_n is **not** a new
original norm witness and is **not** a counterexample to a putative claim
that V_n is always a nonnorm. It proves that the existing generic nonnorm
statement and its odd horizontal-divisor certificate do not logically decide
that putative claim. The unknown arithmetic information is exactly [V_n].

## 4. Opposite integer controls at the very same frozen values

For every n in Theorem 2, h_n and 3h_n have identical horizontal divisors and
identical two-pole orders. Their simultaneous values at the actual conjugate
Pell pair are respectively (1,1) and (3,3).

The integer 1 is a norm (N(1)=1), whereas 3 is not a norm from L/K. Indeed,
10 has a simple square root modulo 3, so K embeds in Q_3. In that completion,
11 is the nonsquare unit 2 mod 3. For x,y in Q_3, a nonzero x^2-11y^2 has
even 3-adic valuation: if v_3(x)≠v_3(y), the smaller doubled valuation wins;
if they agree, scale to primitive coordinates and use the fact that
x^2-2y^2=0 mod 3 has only the zero pair. It cannot equal 3, whose valuation
is one.

Thus the same generic horizontal support and the same actual specialization
parameters can coexist with either arithmetic norm outcome. The source has
been scaled in these controls; they are controls for an inference rule, not
claims about the fixed W_n or the count of protected positives.

## 5. Infinite-dimensional kernel with the same two poles

The failure is not a single exceptional cancellation.

**Theorem 3.** Fix any actual n from section 1. Let Q_j be pairwise disjoint
sets of four integers at least two, for instance
Q_j={4j+2,4j+3,4j+4,4j+5}. Define

    R_{j,n}(T)= product_{q in Q_j} (qT-1)(T-q)
               / (T^4 product_{q in Q_j}(2qX_n-q^2-1)).

Every R_{j,n} is reciprocal, has poles of order four precisely at 0 and
infinity, has value one at both gamma^n and gamma^(-n), and the classes of
the R_{j,n} are linearly independent over F_2 in
K(T)^*/N_{L(T)/K(T)}(L(T)^*).

**Proof.** Each factor (qT-1)(T-q)/T equals q(T+T^(-1))-q^2-1.
Its value at either Pell conjugate is 2qX_n-q^2-1. This integer is nonzero:
otherwise the integer 2X_n would equal q+1/q, which is not an integer for
q≥2. The leading and constant coefficients of the numerator are nonzero,
so both pole orders are exactly four. For any nonempty finite product of
different R_{j,n}, choose a q in one selected Q_j. The valuation at the
linear prime T-q is exactly one; all q and 1/q roots are distinct. This
prime remains inert in the constant extension, so every norm has even
valuation there. The product is not a norm. QED.

These kernel elements even have an ordinary integer scalar denominator after
the prescribed T^4 denominator. Their existence does not depend on relaxing
to arbitrary poles, losing reciprocal symmetry or moving to a nonfrozen index.

## 6. Arithmetic gate needed for a true tenth norm

The generic odd-divisor proof can transfer to an arithmetic exclusion only
after an actual arithmetic place has been supplied. A sufficient certificate
is an unramified prime of K inert in L/K at which the **literal** V_n has odd
valuation, with all denominator cancellations included. A polynomial root at
an auxiliary prime is insufficient without reachability by the original
gamma^(E+St), and a first root modulo p is insufficient to certify odd depth.

For a positive construction, a field norm with coordinates in K does not
yet produce the required integral real quadratic cofactor. The concrete input
used by the original six allocations is

    x,y in Z,
    x^2-11y^2=V_n,
    x>|y|sqrt(11),
    x=3*(-1)^y mod 11.

One must supply this equality at an exact original n and retain the actual
cell, not only a local point, a norm in L/K, or a function-field section after
changing the source. The recovery map then multiplies by C, one of
64±15sqrt(11), and one of 5, 6±sqrt(11), and performs the original positive
unit reduction. The final original Gaussian norm identity, positivity,
integrality, congruence and both height inequalities must be replayed. This
note proves none of those existence conditions for a new frozen n.

### A stronger arithmetic sufficient gate, without the base-field loss

There is also a direct sufficient condition which helps distinguish a genuine
arithmetic norm certificate from a merely relative one.

**Proposition 4.** For an actual original n with 11 not dividing W_n, if
V_n belongs to N_{Q(sqrt(11))/Q}(Q(sqrt(11))^*), then W_n is a sum of two
integer squares. In particular, a supplied rational identity
x^2-11y^2=V_n at one exact original n suffices for the existence of the
original +25 Gaussian norm. Coordinates in K=Q(sqrt(10)) do not suffice.

**Proof.** Put A_n=50 Z_n^2+9. The polynomial identity

    25 W_n=A_n^2+44

holds over the integers. Let p be any prime congruent to 3 modulo 4 dividing
W_n. Since p is neither 2 nor 5, and 11 does not divide W_n, reduction of
the identity gives (A_n/2)^2=-11 modulo p. Thus (-11/p)=1 and (11/p)=-1.
In Q_p(sqrt(11))/Q_p, every nonzero norm has even p-valuation: a primitive
solution to x^2-11y^2=0 modulo p would contradict nonsquareness of 11.
This remains true for rational x,y after clearing their common p-depth.
Consequently v_p(V_n) is even. Since k=1621 is prime and 1 modulo 4, and the content
C^2 is a square, v_p(W_n)=v_p(V_n)+2v_p(C) is even. Every Gaussian-inert
prime therefore has even valuation in the positive integer W_n. Unique
factorization in Z[i] (or the integer two-square criterion) gives W_n=a^2+b^2.
Then 5W_n=(a-2b)^2+(2a+b)^2 is the original +25 norm because
5W_n=500Z_n^4+180Z_n^2+25. QED.

The frozen progression has Z_n=0 modulo 11, so W_n=5 modulo 11; the prime
11 exception is genuinely absent. The proposition is a sufficient
existence certificate, not an algorithm that extracts enormous Gaussian
coordinates without further work. For the explicit six-allocation recovery
one still verifies its displayed orientation and exact integer input.

A useful auxiliary orientation control is V=97. It satisfies V=9 modulo 88
and 97=14^2-11*3^2, with a totally positive real quadratic factor. Nevertheless
every totally positive integral representation of 97 satisfies
x*(-1)^y=-3 modulo 11. Indeed, 97 is prime; for any integral norm-97 factor,
division by one of 14+3sqrt(11), 14-3sqrt(11) is integral, as the two
mod-97 roots show. The quotient is a totally positive unit. The least such
unit greater than one is lambda=10+3sqrt(11), since the unit Pell equation
has no solution with y=1 or 2. Hence all positive units are lambda^m.
Multiplication by lambda flips both x modulo 11 and y modulo 2, preserving
x*(-1)^y; conjugation preserves it too. The displayed factor has value -3.

This 97 control tests the chosen recovery gate on auxiliary input. It is
**not** asserted to be an attainable original V_n. In particular, it does
not weaken Proposition 4 or establish an additional independent obstruction
for the literal original family.

The subsequent independent note `FACTOR_FREE_TRANSFER.md` strengthens this
point: it proves the exact native orientation automatically for every true
totally positive integral cofactor, using only the original polynomial
identity and elementary parity. It also supplies a direct factor-free
conversion to Gaussian coordinates. Thus the direction is a check on an
actual certificate, not an additional unresolved existence condition.

## Replay

Run `python3 -I -B specialization_replay.py`. It uses only Python's standard
library. It verifies the Laurent identity, norm-squareclass arithmetic,
integrality and oriented residue of the actual entire native progression,
the literal nonnorm control at 3, and exact finite checks of the reciprocal
kernel formulas. The group-theoretic and infinite-quantifier proofs are given
above, not inferred from the finite checks.
