# Exact factor-free transfer and automatic original orientation

## Scope

The following elementary constructions apply to the literal positive native
integer V_n. They do not supply a new norm representation of that integer.
They specify exactly what a supplied true arithmetic norm certificate can
produce, without factoring the target and without assuming an unaudited
class-number statement for a larger number field.

The Euclidean algorithm in Z[sqrt(11)] is certified by the 37 closed boxes in
`euclidean_11_boxes.json`, independently checked by
`arithmetic_descent_replay.py`. The Gaussian Euclidean algorithm uses nearest
integer coordinates. Thus both gcd computations below are exact constructive
algorithms. The proofs may refer to prime factorizations to establish the
gcd norm; the algorithms themselves do not compute those factorizations.

For the original constant there is no factoring requirement either:
1621=39^2+10^2=64^2-11*15^2. Thus the literal Q=1621C^2 is an explicit norm
in both quadratic rings, with its ordinary integer content retained.

## 1. Clearing rational norm denominators without factorization

Let O=Z[sqrt(11)] and let alpha belong to O, d be a positive integer, and
N(alpha)=d^2 V for a positive integer V. Compute g=gcd_O(alpha,d), and put

    a=alpha/g,   b=d/g.

These elements are integral and coprime. Since N(a)=V N(b), the element b
divides a*conjugate(a). Bezout coprimality gives b|conjugate(a), hence
conjugate(b)|a. Therefore

    c=a/conjugate(b) = alpha*conjugate(g)/(d*g)

is integral and N(c)=V. Change its sign if needed so that its real part is
positive; both embeddings are then positive because V>0.

This proves that a supplied rational Q(sqrt(11))/Q norm certificate for an
integer can be converted to an integral one using a Euclidean gcd alone.
There is no need to factor its denominator, the numerator norm, or V.

## 2. Real quadratic norm to Gaussian coordinates

Assume W is a positive odd integer prime to 11, A is an integer, and

    A^2+44=25W.

Suppose an integral real quadratic factor theta=X+Y sqrt(11) with N(theta)=W
has been supplied. Put

    d=gcd(X,Y)>0,
    u=X/d, v=Y/d, w=W/d^2.

Then gcd(u,v)=1 and u^2-11v^2=w. If w=1, the Gaussian coordinates are (d,0).
Otherwise gcd(22v,w)=1: primitivity gives gcd(v,w)=1, and w is odd and prime
to 11. Define the actual integer residue

    r=A*u*(22v)^(-1) mod w.

The two exact norm relations imply

    (A*u)^2 = -(22v)^2 mod w,

so r^2=-1 mod w. Compute

    h=gcd_{Z[i]}(w,r+i).

Its Gaussian norm is exactly w. Indeed, w is odd, so a prime divisor of w
cannot divide both r+i and r-i. The congruence r^2+1=0 mod w puts the full
required exponent at exactly one of the two conjugate Gaussian primes over
each rational prime dividing w. Taking the gcd with w retains that exponent
and no other. Therefore d*h gives integer coordinates of norm W.

This proof is valid for arbitrary prime powers in w. No squarefree or
bounded-height assumption is hidden in the construction.

## 3. Gaussian coordinates to a real quadratic norm

Under the same assumptions on A and W, suppose W=a^2+b^2. Put

    d=gcd(a,b)>0,
    u=a/d, v=b/d, w=W/d^2.

The case w=1 is immediate. Otherwise gcd(2v,w)=1. Set

    r=A*u*(2v)^(-1) mod w.

Since u^2=-v^2 mod w and A^2=-44 mod w, one has r^2=11 mod w. Compute

    delta=gcd_{Z[sqrt(11)]}(w,r+sqrt(11)).

Its absolute norm is w. The proof is the same conjugate-prime argument as
in section 2: the two factors r+sqrt(11), r-sqrt(11) cannot have a common
prime factor over any rational prime dividing w, because their difference
is 2sqrt(11) and gcd(w,22)=1. The Euclidean property makes every prime
factor principal and the gcd exact.

The norm sign is positive. Modulo 11,

    w=(A/(5d))^2 != 0.

Since -1 is a nonsquare modulo 11, an integral expression x^2-11y^2 cannot
equal -w. Hence N(delta)=w, not -w. Changing its overall sign if needed,
d*delta is a totally positive integral real quadratic factor of W.

This proves an exact constructive equivalence between the two arithmetic
norms for the original polynomial W, independently of Hasse's theorem or a
class-number assumption. The only ring input is the explicit Euclidean
certificate already verified.

The sole exceptional case excluded from these algorithms is also explicit.
If 11 divides W(Z), then A is divisible by 11 and
W/11=(A^2/11+4)/25 has residue (2/5)^2 modulo 11. Thus v_11(W)=1 and its
unit is a square. A Q_11(sqrt(11))/Q_11 norm of valuation one must instead
have a unit equal to minus a nonzero square: the unique smaller coordinate
depth is that of -11y^2. Since -1 is nonsquare modulo 11, W is not such a
norm. Its odd Gaussian-inert 11-depth also excludes a sum of two squares.
Consequently the arithmetic norm equivalence extends to every integer Z,
with both sides false on this exceptional branch. The actual native cell
has Z=0 mod 11 and stays in the unit branch.

## 4. Applying the construction to the original cofactor

On the native cell set C=10079*1439*90227, k=1621 and W=kC^2V. Given a true
rational certificate N(alpha/d)=V in Q(sqrt(11)), first use section 1 to
obtain an integral totally positive c of norm V. Then

    theta=C(64+15sqrt(11))*c

has norm W, because 64^2-11*15^2=1621. Section 2 gives an actual integer
Gaussian pair (a,b) of norm W, and multiplication by 1+2i gives the original
positive target

    (a-2b)^2+(2a+b)^2
      =5W=500Z^4+180Z^2+25.

Absolute values of the two final coordinates make them nonnegative. All
these identities retain the exact original Z, frozen exponent, k and C.

The construction has no factorization step and no need to pick one of the
six split allocations. If the original six-allocation reconstruction is used
instead, its direction condition is automatic for a true positive integral
cofactor, as proved next.

## 5. Automatic orientation: a completely elementary original-data proof

**Theorem.** Let Z be any integer and put

    A=50Z^2+9,  W=100Z^4+36Z^2+5.

For every pair of integers x,y with x>0 and x^2-11y^2=W, one has

    5x*(-1)^y = (-1)^(Z+1)*A mod 11.

No representation of W by two squares is assumed in this theorem.

**Proof.** First let Z be even, so A=1 mod 8 and W=5 mod 16. Put B=5x. The exact identity

    (B-A)(B+A)=11(25y^2+4)

shows B>A>0, so all factors discussed below are positive.

If y is odd, the norm equation modulo 16 forces y^2=1 mod 16 and 4|x:
the other odd-square class y^2=9 would give x^2=8 mod 16. Thus B-A=3 mod 4
and B+A=1 mod 4. The positive integer 25y^2+4 is a primitive sum of the
squares (5y)^2 and 2^2. No odd prime 3 mod 4 divides it: such a divisor
would divide both 5y and 2. In particular, 11 occurs in the displayed
product to exact exponent one, and all other odd primes have residue 1 mod 4.
The factor B-A=3 mod 4 must therefore contain 11. Hence B=A mod 11 and
5x*(-1)^y=-B=-A mod 11.

If y is even, write y=2h. The norm equation modulo 16 forces h odd and
x^2=1 mod 16, so x=1 or -1 mod 8. Put

    U=(B-A)/2,  J=(B+A)/2.

These are positive integers with UJ=11(25h^2+1). The integer 25h^2+1 has
exact 2-adic valuation one and has no odd prime divisor 3 mod 4, since it
is the primitive sum (5h)^2+1^2. Thus the only prime 3 mod 4 in UJ is 11,
again to exact exponent one.

If x=1 mod 8, then B=5 mod 8, giving U=2 mod 4 and J=3 mod 4. The odd
factor J must contain 11. If x=-1 mod 8, then B=3 mod 8, giving U=1 mod 4
and J=2 mod 4. The odd factor U cannot contain 11, so J again contains it.
In both cases B=-A mod 11, and (-1)^y=1. This proves the even-Z formula.

Now let Z be odd. Then A=3 mod 8 and W=13 mod 16. If y is odd, the norm
equation forces y^2=9 mod 16 and 4|x. Therefore B-A=1 mod 4 and B+A=3 mod 4.
The same primitive-sum argument places the sole 11 factor in B+A. Thus
B=-A mod 11 and 5x*(-1)^y=-B=A mod 11.

If y=2h is even, the norm equation now forces h odd and x^2=9 mod 16, so
x=3 or 5 mod 8. The same U,J satisfy UJ=11(25h^2+1). If x=3 mod 8, then
B=7 mod 8 and (U,J)=(2,1) mod 4; the odd factor J cannot contain 11, so U
contains it. If x=5 mod 8, then B=1 mod 8 and (U,J)=(3,2) mod 4; the odd
factor U must contain 11. Hence B=A mod 11 in both subcases, and since y is
even this again gives 5x*(-1)^y=A mod 11. QED.

No extra 11-unit hypothesis was used in this orientation theorem. In the
factor product, the primitive sum has no divisor 11, so its total 11-depth
is exactly one. In particular A and B cannot both be divisible by 11 when
such a norm representation exists.

For any integral element theta=x+y sqrt(11) of odd norm define

    chi(theta)=x*(-1)^y mod 11.

This is multiplicative. Indeed, odd norm means x+y=1 mod 2; for two factors,
the new imaginary-coordinate parity is the sum of the old two parities, and
the new real coordinate is their product modulo 11.

Now let c be any totally positive integral original cofactor of norm V.
The element theta=C(64+15sqrt(11))*c is totally positive of norm W. On the
native cell C=3 mod 11 and A=9 mod 11. Also

    chi(64+15sqrt(11))=-64=2 mod 11.

The theorem gives chi(theta)=-A/5=7 mod 11, while multiplicativity gives
chi(theta)=3*2*chi(c). Therefore

    chi(c)=3 mod 11,
    x_c=3*(-1)^(y_c) mod 11.

This is the exact required native orientation, now proved without a
class-number statement for a quartic field or the necessity direction of
an inherited recovery theorem. The same formula recovers the earlier
two-content orientation 4 when C=5 mod 11.

The auxiliary number 97 from the earlier audit does not contradict this
result: it was never shown to occur as an original V. Its wrong orientation
simply proves that the source identity and actual cofactor relation are
essential to the automatic-orientation theorem.

There is a genuine polynomial countercontrol for applying the even-Z sign
to every Z: at Z=5, W=63405=252^2-11*3^2=66^2+243^2 and A=1259.
The totally positive element 252-3sqrt(11) has chi=1, whereas -A/5=10
modulo 11. It satisfies the exact odd-Z sign in the general theorem.
Negating a valid positive element likewise flips chi, so the
positive sign convention must be retained. The replay checks these failures
as well as all six parity branches of the proof.

## 6. What remains a mathematical gate

The minimal positive arithmetic input can therefore be an exact original
index and a rational Q(sqrt(11))/Q norm identity for its literal V. There is
no additional independent orientation existence problem on the native cell:
after denominator removal and positive sign choice the phase is forced.

No such new input is supplied here. A relative L/K norm, local coordinates,
or a generic section obstruction still does not provide it. The algorithms
above show how a true certificate can be converted and checked; they do not
solve the missing norm equation.

The finite replay uses Z=12 and Z=1008 as explicitly nonfrozen controls. It
tests a nontrivial denominator 7 and recovers original +25 coordinates without
factoring W. None of these controls changes the protected count of nine.
