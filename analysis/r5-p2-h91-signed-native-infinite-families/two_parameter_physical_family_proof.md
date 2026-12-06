# An explicit unbounded two-parameter family of actual physical charts

This corollary of `mixed_zero_leading_uniform_proof.md` makes its
squareclass and physical hypotheses explicit. It concerns actual integer
chart values on the original Pell orbit, with no prescribed formula for J.

Write

    X_n+Z_n sqrt(250)=(39480499+2496966sqrt(250))^n,
    W_n=100Z_n^4+36Z_n^2+5.

## Exact quantified statement

For every even integer n>=152 and every A,B in Z, not both zero, put

    M=max(|A|,|B|),   r=A^2+10B^2,   w=100AB.

Assume the exact integer inequality M^8<=2^n. Then

    R_+(n;A,B)=rX_n+wZ_n+2-A^2

is a positive integer satisfying

    R_+ ==2 (mod10),   9R_+^2<=50W_n-16,

but there is NO rational J satisfying

    11R_+^2+(200Z_n^2+36)R_+-16=(10J)^2.             (+)

If also 12 divides n, then

    R_-(n;A,B)=(200/11)Z_n^2+rX_n+wZ_n+8-A^2

is a positive integer satisfying

    R_- ==8 (mod10),   9R_-^2<=50W_n-16,

but there is NO rational J satisfying

    11R_-^2-(200Z_n^2+36)R_--16=(10J)^2.             (-)

All parameters may depend on n. There is no fixed bound on A or B
over this quantified family. For each fixed nonzero pair (A,B), the
positive chart is excluded at every sufficiently large even index,
and the negative chart at every sufficiently large index divisible by12.
These are exclusions of candidate chart values, not new target witnesses.

In the frozen progression n=E+St, E and S are divisible by12. Hence
both conclusions apply at every frozen index for every parameter choice
satisfying M^8<=2^(E+St). In particular, any fixed pair with M^8<=2^E
is excluded for the WHOLE frozen progression, with all its physical
integer and residue conditions verified.

## The leading squareclass and the uniform theorem

For the positive chart take L=1 and e=2-A^2. Its coefficient height

    H=max(r,|w|,|e|,1) <=100M^2.

The half-coordinate leading element is exactly

    200000(500r+10w sqrt(10))
      =[10000(A+B sqrt(10))]^2 !=0.                 (1)

Since M^8<=2^n,

    H^2<=10000M^4<=10000*2^(n/2)<2^n

for n>=152. The uniform zero-leading theorem therefore excludes (+).

For the critical negative chart reflect by (200Z_n^2+36)/11.
The resulting POSITIVE-sign linear chart is

    R'_+=(11rX_n+11wZ_n+52-11A^2)/11.

Its coefficient height H' is at most 1100M^2, and its leading element
is 121 times the left side of (1), namely

    [110000(A+B sqrt(10))]^2 !=0.

Again (H')^2<=1210000*2^(n/2)<2^n for n>=152. The same uniform
theorem excludes its positive-sign equation, which is algebraically
identical to (-). This reflection retains the true denominator11;
it does not assume J is an integer or a function of the Pell point.

## Positivity and the physical budget

Let lambda=sqrt(250), and k=lambda r+w. Since

    250r^2-w^2=250(A^2-10B^2)^2>=250,

both lambda r+w and lambda r-w are positive. As lambda<16,

    k=250(A^2-10B^2)^2/(lambda r-w)>250/(17H0)>14/H0,

where H0=max(r,|w|,|2-A^2|,|8-A^2|,1)<=100M^2.
The exact Pell relation gives lambda Z_n<X_n<16Z_n, and hence
for either e=2-A^2 or e=8-A^2,

    rX_n+wZ_n+e >14Z_n/H0-H0,
    rX_n+wZ_n+e <18H0 Z_n.

Now H0^2<=2^n and Z_n>2^(26n-6), so Z_n>H0^2 and Z_n>22H0.
Thus each linear correction is positive and

    0<R_+<Z_n^2,
    0<R_-<(200/11+18H0/Z_n)Z_n^2<19Z_n^2.

These bounds imply the required budget directly: in the negative case
9*19^2 Z_n^4=3249Z_n^4<5000Z_n^4<50W_n-16; the positive case is smaller.

## Integrality and residues

Modulo10 the Pell X-coordinate satisfies X_n==(-1)^n, so X_n==1
at every even n. Since w=100AB,

    R_+ ==r+2-A^2==2 (mod10).

Modulo11 the primitive orbit has (X_12,Z_12)==(1,0), proved by
exact recurrence. Thus 12|n implies 11|Z_n. Consequently
(200/11)Z_n^2 is an integer divisible by10, and

    R_- ==r+8-A^2==8 (mod10).

This is a full-period proof for all indices in scope. A modular pass
alone is never used as evidence for a square or for a target witness.

## What is and is not excluded

The family contains genuine mixed X,Z charts whenever AB!=0, including
negative w when A and B have opposite signs. The parameter bound grows
without limit with n. It is stronger than merely checking a fixed finite
list of coefficients or setting an auxiliary Pell exponent equal to n.
The use of n=2m in the underlying proof is the exact doubling identity
of this ONE original Pell orbit.

The theorem makes no assertion for M^8>2^n or for arbitrary nonsquare
half-leading elements. It produces no tenth frozen actual norm witness
and does not change the protected nine-positive / 47-negative / e=73 data.
