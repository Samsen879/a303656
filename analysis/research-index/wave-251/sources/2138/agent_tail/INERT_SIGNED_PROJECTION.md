# Smaller signed-test error by projecting only onto inert target coordinates

Status: proved and independently audited. Root checked the complete argument,
the endpoint agent independently checked the measurable projection and the
large-prime extension, and two different sieves reproduced the identical
one-million divisor certificate. All short rational gates pass.

## 1. The exact finite test and its measurable modulus

Let q=lcm(1,...,Z), Z>=40000, and retain the frozen physical phase chooser.
The pointwise low-head bound in frozen `LOW_HEAD_PROOF.md` is

    H_q(n)>=Zeta(n):=kappa_phi(n)*(8/225)*S_A^phi(n)/C_split(Z),

where A consists of the inert primes p>=7, p<=Z. The selected phase and
kappa_phi read only n mod216 and the five inert seed targets. The survival
S_A^phi reads only those inert prime targets. Hence Zeta is measurable
modulo the divisor

    q_I=216*product_(7<=p<=Z,p=3 mod4)p,    q_I | q.  (1)

In particular it does not read any split-prime target. C_split is a
deterministic normalization, not a target variable. Prime powers beyond
those shown in (1) are not needed for this measurability statement.

Every statement below also holds when any certified deterministic upper
bound cstar>=C_split(Z) replaces C_split(Z) in Zeta and lambda. The resulting
Zeta is smaller, the pointwise lower bound and measurability persist, and
the same conditional soft-square proof applies. The final rational gate
uses such an outward rational cstar, so it need not evaluate the actual
Euler product.

For any positive q_I-measurable T>=t>0, put a=1/T and

    g=(1-Zeta/T)_+.

If Y>=0 is the actual normalized inner-label representation count, then

    1_(Y=0) <= [g-a(Y-H_q)]^2.                     (2)

Indeed at Y=0, g+aH_q>=g+aZeta>=1; away from Y=0 the right side is a
square. The conditional soft-square bound applies directly to Zeta.
This includes the adaptive choice
`T=max(t,lambda*kappa_phi*b(S_Y))`, with the existing notation and
`lambda=(8/225)/C_split(Z)`. No new moment or independence hypothesis is
introduced by this change of test.

Let J_q be the finite-prefix Gaussian profile and H_q the whole-period
one. Projection of the exact norm kernel gives

    E[nu_q | n mod q_I]=nu_(q_I),

since every pair of residues mod q_I has exactly (q/q_I)^2 lifts modulo q.
Reduction of the same finite labels and whole common exponent law gives
the identical statement for J and H. Thus, for F=ag or any q_I-measurable F,

    <F,J_q-H_q>_q=<F,J_(q_I)-H_(q_I)>_(q_I),
    |<F,J_q-H_q>|<=||F||_q*sqrt(Phi_I),
    Phi_I=||J_(q_I)-H_(q_I)||_(q_I)^2.              (3)

Only this signed mixed term is improved. The raw squared error in (2)
still uses the full-modulus error and the complete mixed-conductor tail.
The actual lattice endpoint and denominator payments also remain.

## 2. A short uniform upper bound for the inert divisor mass

Use the primitive Gaussian weights w(d)=1 for odd d, 0 for v2(d)=1,
and 4 for v2(d)>=2. Define W=sum_(d|q_I)w(d)/d. Its exact factors are

    W=(5/2)*(40/27)*product_(7<=p<=Z,p=3 mod4)(1+1/p)
     =(200/81)*C_inert(Z)*product_(7<=p<=Z,p=3 mod4)(1-p^(-2)),

where `C_inert(Z)=product_(p<=Z,p=3 mod4)(1-1/p)^(-1)` includes p=3.
The dyadic factor is 5/2, not 7/4: the primitive weight is 4, not 2.

BMOR Theorem 1.2, printed p.431/PDF p.5, gives
`|theta(x;4,3)-x/2|<x/(840 log x)` for all real x>=8*10^9. The same
partial summation as in `BMOR_SPLIT_PRODUCT_AUDIT.md` gives, for log Z>=32,

    C_inert(Z)^2 <= c_I*log Z
          *exp(1/(420 log Z)+1/(280 log(Z)^2)).

The ordinary and Gaussian Mertens constants identify

    c_I=2*exp(gamma)/(pi*product_(p=3 mod4)(1-p^(-2)))
       =exp(gamma)*(pi/4)*product_(p=1 mod4)(1-p^(-2)).

Retain only the split primes 5,13,17 and use exp(gamma)<891/500, pi<22/7.
The exact gate

    [(891/500)*(11/14)*product_(p in {5,13,17})(1-p^(-2))]
       /(1-67/860160) <4/3

proves `C_inert(Z)^2<(4/3)log Z` uniformly. This avoids a long prime
product certificate. In W retain the four inert square factors at
7,11,19,23. With the already exact
`P5=product_(p in {3,7,11,19,23})(1-p^(-2))=88473600/102932291`,

    W <(25/9)*P5*C_inert(Z),
    W^2 <(761/100)*log Z.                           (4)

The exact coefficient before the convenient ceiling 761/100 is
`(25/9)^2*P5^2*(4/3)<7.600775`.

## 3. A large short-divisor mass from a one-million sieve

Let D=10^6 and G=10^12. Enumerate precisely those d<=D which can divide
q_I: v2(d)<=3, v3(d)<=3, every other prime is 3 mod4 and occurs to the
first power. The exact integer sum is

    sum_(d allowed,d<=D) floor(G*w(d)/d) =8462460465035.

There are 177500 positive-weight terms. Thus their actual weighted
harmonic mass W_D is strictly above 8.462460465035, in particular above
423/50=8.46. The short standard-library script reproduces the sum by a
prime sieve and forbidden multiples. Root independently reproduced the
identical integer and count by a linear smallest-prime-factor recurrence.
The floor rounding is downward term by term.

This finite mass can be extended far beyond D without a larger sieve.
For every allowed d<=D and every inert prime D<p<=Z/D, the product dp
is an allowed divisor of q_I not exceeding Z. Distinct pairs give distinct
products, because p>D is the unique prime factor exceeding D. These
products are disjoint from the original d<=D. Their weights are w(d)/dp.
Consequently

    W_low:=sum_(d|q_I,d<=Z)w(d)/d
       >= W_D*(1+sum_(D<p<=Z/D,p=3 mod4)1/p).       (5)

BMOR Corollary 1.7, printed p.434/PDF p.8, states the unconditional
bound `|theta(x;4,3)-x/2|<(3/125)x/log x` for every real x>=10^6.
For U>=D, the constants cancel in partial summation, giving

    sum_(D<p<=U,p=3 mod4)1/p
      >=(1/2)log(log U/log D)-epsilon(D)-epsilon(U),
    epsilon(x)=(3/125)*(1/log x+3/(2log(x)^2)).       (6)

For every log Z>=103/2, put U=Z/D. Rational log bounds give
`13<log D<691/50` and `log U>1884/50>37`. Thus
`log U/log D>1884/691>87/32>exp(1)`, where the final bound follows
from the exponential series through degree 5 with its geometric tail.
Also `epsilon(D)+epsilon(U)<3/1000`. Therefore the prime sum in (6)
exceeds 497/1000, and (5) proves the particularly short uniform bound

    W_low> (423/50)*(1497/1000) >63/5=12.6
       for EVERY real Z with log Z>=103/2.          (7)

Only the exact D=10^6 sum is needed for this proof. Larger exploratory
sieves gave W_(10^7)>9.161280312638 and W_(10^8)>9.810751357722, but
neither value is used in (7).

## 4. The resulting actual-prefix norm

Let C=log X>=max(140,2Z), with the actual inner lengths L3>=9C/10,
L5>=3C/5. The full-modulus primitive Parseval/Young argument holds equally
on q_I. For low d<=Z use the exact cyclic error upper bound

    ||mu_(a,d)-P_(a,d)||_2^2
      <=[v_a(d)+v_a(d)^2+d/4]/L_a^2;

for all remaining d use `1/L_a+v_a(d)^2/L_a^2`. The whole weighted
high mass is at most W-W_low. Also `sum_(d<=Z)w(d)<=3Z/2`.
There is no 5-preperiod on q_I, and the exact 3-adic normalized moment is

    E[v3+v3^2]=(2/3+10/9)/(40/27)=6/5.

Keeping the outer Young factor 2 gives

    Phi_I <=(50/(9C))*(W-W_low)
                 +(325/108)*Z/C^2+(80/27)*W/C^2.    (8)

Combining (4), (7), and (8), with L=log Z, proves the explicit theorem

    Phi_I < (50/(9C))*(sqrt((761/100)L)-63/5)
                +(325/108)*Z/C^2
                +(80/27)*sqrt((761/100)L)/C^2,

for EVERY integer Z with log Z>=103/2 and EVERY real X with
log X>=max(140,2Z). All remaining conductors are paid in W-W_low;
the finite prefix is not assumed to complete any unknown period.

This estimate applies to the actual signed test by the exact identity (3).
It does not replace any real integer count by the finite sieve in Section 3.
That sieve certifies only a deterministic divisor mass in the error bound.

Primary BMOR text:
https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf .
