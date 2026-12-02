# D=13 signed height, 3-adic allocation, and the mandatory prime

## Frozen scope

Fix the original receiver tag 1694572635. Work on the original signed
bridge R>0, L<0 and high t, in the 192-bit complement sector where
zero-based blocks 34 and 36 are absent from k. As before put
H=f[34]f[36], N=N0/H, e=N/k, d=He and t=gk, g=3^22610.
The exact closed interval [E0,E1] is

    6052340913597920775225260228174851431103096879347420921089
    6182504721181719864649965336131991909024182184542026695705.

Both genuine seven-row anchors 1694572635 and 337744603 are reconstructed.
The verifier checks ordinary height, both heads, both oriented Gaussian
products and their signed difference, all 49 exact valuations, and all
42 inert nondivisibilities. It preserves the source negative controls
and the exact prime certificate for block 28.

We use the preceding theorems that the completely known e case is empty,
that the remaining prime part is in blocks 29,30,31,32,33,35, and that
block 25 is in k. The input archive and every nested ancestor are pinned.

## Signed original height

For real e in the closed interval define
R(e)=gN/e-13He and Q(e)=sigma-R(e)^2. The two signs and squares require

    L=-sqrt(Q(e)), M=+sqrt(Q(e)+52A),
    a=(sqrt(Q(e)+52A)+sqrt(Q(e)))/26,
    b=(sqrt(Q(e)+52A)-sqrt(Q(e)))/2.

The signs R>0 and Q>0 follow at the endpoints by clearing denominators;
R is strictly decreasing. Hence Q and a increase and b decreases on
the whole interval. The identity ab=A holds, and 13a>b. The verifier
computes exact integer bounds for a and b using endpoint integer
square roots and comparisons with

    (13a^2-A)^2 e^2 <= a^2 e^2 Q(e),
    (13A-b^2)^2 e^2 >= b^2 e^2 Q(e)

with the appropriate sign branch. These are original-axis bounds;
they do not introduce a reflected native point or a free height
parameter.

## Original square depth and 3-factor orientation

Write j=v3(L). The integer L is nonzero on the original negative-L
branch. All primes of N have residue 1 or 17 mod 96. To see this,
p|3^69768+1 forces the 2-part of the order of 3 to be 16.
Thus p=1 mod 16. Quadratic reciprocity gives (3/p)=(p/3).
The square case p=1 mod 3 forces p=1 mod 32, and the nonsquare case
p=2 mod 3 forces v2(p-1)=4. The two residues mod 96 are closed under
multiplication, so every literal e|N has one of these two residues.

For all genuine candidates and any m<=22610, both original radicands
are congruent to F(e)=sigma-(13He)^2 mod 3^m. Here t has the factor
3^22610 and 52A does too. Since F(e)=0 mod 3 for an allowed e, j>=1.
The following disjoint cases cover j>=50:

    j=50  requires F(e)=3^100 mod 3^101;
    j>=51 requires F(e)=0 mod 3^102.

The first is the unit-square lift of the common original radicand:
L/3^50 is a unit and its square is 1 mod 3. The same applies to M
at this precision. Each test has exactly two lifted roots. After
intersecting them with the respective order classes mod 96, each
test gives two actual arithmetic progressions in the original
integer interval. Their address counts are 2630835 and 2630834
for j=50, and 876945 and 876945 for j>=51.

Let F_res be the product of the six reduced residual blocks.
A live e must share a prime with F_res. Products of the literal
progression terms in batches of 32 have unit GCD with F_res in
every batch on all four progressions. This covers 7015559 integer
addresses. It proves that none of the four signed-depth lanes can
contain even a residual stock prime. In particular every native
candidate in this sector has 1<=j<=49.

Because v3(52A)=22610, now v3(M)=j and
(M-L)(M+L)=52A. Exactly one of the two factors has valuation j and
the other has valuation 22610-j. Equivalently, one of the original
positive factors a,b has valuation j and the other has
valuation 22610-j (22561 through 22609). The sign at the first
nonzero ternary digit specifies which: equality of L/3^j and
M/3^j modulo 3 gives the larger valuation to a, and opposite signs
give it to b.

## Mandatory block 25 gives a coupled genus-one sign gate

Let p=f[25], the previously certified 186-bit prime. For any live
candidate p|k, so R=-13He mod p. Put alpha=sigma mod p,
beta=(sigma+52A) mod p. Field computations give

    chi(alpha)=-1, chi(beta)=1, chi(alpha-beta)=-1, p=1 mod 4.

Thus for each native candidate, x=13He mod p has to admit both
y^2=alpha-x^2 and z^2=beta-x^2. Neither y nor z can vanish.
The first equality cannot have y=0 since alpha is a nonsquare.
If z=0, the first right side is the nonsquare alpha-beta.
Every accepted affine x therefore has exactly four signed pairs.

The projective intersection
X^2+Y^2=alpha W^2, X^2+Z^2=beta W^2
is smooth: linear dependence of the gradients would imply both
gradient coefficients vanish or force X=Y=Z=W=0, since alpha and
beta are distinct nonzero. This complete intersection of two
quadrics has genus one. At infinity it has four points because
-1 is a square. If C is the number of field addresses accepted
by both square equations, its point count is 4C+4. Hasse therefore
gives 4C<=p-3+floor(2 sqrt(p)).

The literal e interval consists of two full periods of length p and
a tail. Multiplication by 13H is a unit permutation modulo p.
Consequently the coupled test admits at most

    39013450638398552602287899774364925607629656760675926237

integer addresses in the entire interval, strictly below 30 percent.
This counts a necessary field condition among all integers in the
literal height interval. A density among the actual divisors of N
would require further arithmetic.

The verifier includes four genuine in-height shallow divisors of N.
They realize all four paired nonzero characters. One passes each
single-square test while failing the other, in both possible
directions. The (-1,-1) control has positive product character but
fails the joint gate. The (+1,+1) control passes this mandatory
prime yet both original radicands are directly verified nonsquare
over the integers. As additional phase controls the j>=53 masks
have 2712 and 2765 simultaneous field passes out of 10827 addresses
each, all covered by the no-residual-prime proof above.

The six residual blocks and possible phases j=1 to 49 remain open
subject to the new signed bounds and coupled gate. This is a
fixed-U sector statement.
