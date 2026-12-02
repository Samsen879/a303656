# Signed deep-axis reconstruction and the block-25 correlation

## Scope

Retain the exact fixed U with tag 1694572635, the positive-R, negative-L
high-t bridge, and the 192-bit complement sector in which inventory
blocks 34 and 36 are absent from k. Write H=f[34]f[36], N=N0/H,
e=N/k, d=He, t=gk, and g=3^n with n=22610. All integers and the
ordinary-height range are inherited byte-for-byte. We use only the
already proved phase bound 1<=j=v3(L)=v3(M)<=49. The predecessor's
j>=50 scan is not run by this package.

The two original anchor witnesses of tags 1694572635 and 337744603
are rebuilt with both original heads, ordinary height, the signed
Gaussian products and their difference, all 49 exact valuations and
all 42 inert nondivisibilities. They also give positive controls
for the reconstruction algebra below using their literal t and d.

## One recoverable signed deep coordinate

Put T=13a, C=13A/g, and Gamma_e=26U-(13He)^2. The original signed
identities with T>b>0 are

    T b=13A,  L=b-T,  M=b+T,
    T^2+b^2+t^2+(13d)^2=26U.

The last equality follows from L^2+R^2=sigma using ab=A, td=S and
A+S=B. Keeping the sum of the four squares removes the cross term
in R^2, allowing the use of all 2n ternary digits of t^2.

The known allocation is {v3(T),v3(b)}={j,n-j}. Put D_j=3^(n-j).
Write D_j w for the deep member of (T,b). The low member has the
literal expression 3^j C/w. In particular w is a 3-adic unit
and any valid w divides C. Write c_e=Gamma_e/3^(2j); the exact
j-phase test on the original e implies c_e=1 mod 3. Then

    3^(2n-4j) w^4 - c_e w^2 + C^2 = 0 mod 3^(2n-2j).

Indeed t^2 is divisible by 3^2n. This derivation combines both
original square equations via the original signed axes.

The inherited signed height bounds give two exact integer intervals
for w, obtained by dividing the positive T and b intervals by D_j.
They are disjoint, since 13 a_min>b_max. Let h_j be the smallest
h with 3^h greater than twice the joint upper w bound. Exact
integer comparisons give h_j=23581+j on the entire j=1,...,49 range.
In particular h_j<=2n-4j and h_j+2j<=2n. At this recovery precision,
the quartic collapses to

    w^2 = C^2/c_e mod 3^h_j.

There are precisely two opposite unit roots. The strict height
bound and positivity leave at most one literal integer w,
and the disjoint intervals determine which axis it belongs to.
The code uses inverse-square Newton lifting with y' = y(3-c_e y^2)/2.
If c_e y^2=1 modulo 3^u, the next value is an inverse square root
modulo 3^(2u), since the linear error cancels. The computation
requires no factorization of A, k, or any above-threshold residual
block for a given actual e.

## Actual divisor correlation at mandatory f[25]

For a given literal e|N in height and candidate k=N/e retain the
mandatory block 25 from the predecessor. At any modulus dividing
k^2 the required unit axis Z, either T or b, obeys

    Z^4-Gamma_e Z^2+(13A)^2 = 0.

Here gcd(13A,k)=1. Multiplying the required trace congruence by
Z^2 gives this condition, and division by the unit Z^2 gives the
converse provided the complementary axis is 13A/Z. At p=f[25]
the previous local joint square test supplies the four distinct
axis classes +/- (M-L)/2 and +/- (M+L)/2. The axis recovered from
3-adic digits and signed ordinary height must occupy one of
those four classes for the same actual e. Thus the old elliptic
gate is transferred to a literal signed-axis correlation on
divisors. No uniform distribution of divisors is needed.

Below are two actual in-height e|N used as positive controls for
the original local square tests. Both radicands are squares over
Z_p for every p in {2,3,17,19} (all prime factors of the six genuine
orders), and also for 13 and f[25]. Their phase and recovered
axis band are shown.

    6092669545822339474723914585294268441576273833551184352433  j=1, b
    6097411582335915437246645249547551310052639384255524095617  j=2, a

Both recovered axes fail the quartic at f[25] and fail the literal
division w|C. Both original radicands are tested as exact integers
and are nonsquares. These are controls from the previously known
literal factor stock, not purported witnesses using an unextracted
residual factor. The two genuine original anchors recover their
exact deep axes when their respective literal t^2 is subtracted.

## Exact missing trace condition and a height upgrade

Suppose the recovered w divides C and reconstruct both oriented
axes: T=13a, b positive, T>b, with both in their signed height
intervals. Check the reverse quartic at precision 3^(2n-2j-2),
and check the unit-axis quartic modulo k^2. The two checks give
the trace error

    Delta = T^2+b^2+(13d)^2+t^2-26U

divisible by 3^(2n-2) and by k^2. Their product is t^2/9, since
gcd(k,3)=1.

For integer e in the actual bridge put Q(e)=sigma-R(e)^2. The
same signed-height monotonicity gives both (T-b)^2 and Q(e)
in the common interval [Q(E0),Q(E1)]. The code certifies by
integer cross-products that its width is less than t_min^2/25,
where t_min=gN/E1. The ratio has floor 38562 parts per million.
Since Delta=(T-b)^2-Q(e), this bound forces Delta=0 from the two
congruences. Then require the literal original Gaussian center
x=(3L+2R)/26, y=(3R-2L)/26 to be integral. The two original
oriented Gaussian norm identities and their signed difference
follow and are checked. The heads and 49/42 gates use the same
fixed U.

Thus for each literal e the remaining global tests are concrete:
one candidate w, w|C and the oriented signed axes, then the
correlated two congruences and original Gaussian integrality.
The six residual blocks 29,30,31,32,33,35 still have unextracted
factors. Neither a full enumeration of their e divisors nor a
claim about unfrozen U is made.
