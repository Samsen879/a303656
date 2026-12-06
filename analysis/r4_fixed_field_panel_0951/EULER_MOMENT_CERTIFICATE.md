# Exact Euler-moment certificate and uniform screen coefficient12

This is an additional improvement of the finite-hierarchy growth theorem. It preserves its previous target-height parameter `C=100000`, while increasing the observed prime coefficient to0.95 at level0 or0.951 at level1. It uses no numerical prime-density conjecture and no floating integration.

## 1. The quantity certified

For real s>0, define

    F(s)=product_(p>=7,p=3 mod4) (1+p^(-s)/(p-1)),
    I=integral_0^infinity (F(s)-1) ds.

The Euler product is absolutely convergent for every s>0. Expansion into nonnegative terms and Tonelli's theorem give

    I=sum_(d>1,squarefree inert support>=7) 1/(phi(d)log d).

The exact standard-library verifier `euler_moment_fixedpoint.py` proves

    I <= 40387704093358937867790778769 /
         79228162514264337593543950336
      <51/100=0.51<13/25=0.52<0.53.

The decimal0.509764492974167929829313 is a truncated display of this rational upper bound, not a measured or estimated value of I. The complete certificate took6.46 seconds in this session. Only the runtime uses a floating point clock; every mathematical operation in the bound is an integer or Fraction operation.

The root agent separately obtained a rigorous mpmath.iv upper bound0.50976691868117817125217988790163460<0.51, using prime cutoff1024, zeta truncation64 and64 subdivisions per band. Neither implementation imports the other's evaluation function. The final two routes use the same grid, but different prime cutoffs, zeta truncations and interval arithmetic implementations; both pass the stronger0.51 gate. The root's earlier32-subdivision run gave0.512593841942... and passed only the0.52 gate. Those historical and final thresholds are not conflated.

## 2. Exact Euler identity and finite upper function

Write q=1+s, and let

    I3(q)=product_(p=3 mod4)(1-p^(-q))^(-1),
    beta(q)=sum_(j>=0)(-1)^j/(2j+1)^q,
    R(s)=product_(p>=7,p=3 mod4)
         (1+p^(-s)*(1-p^(-s))/(p*(p-1))).

Multiplying each F factor by `1-p^(-q)` proves

    F(s)=R(s)*(1-3^(-q))*I3(q).

The Euler products for zeta and beta give

    I3(q)^2=(1-2^(-q))*zeta(q)*I3(2q)/beta(q).

Thus the positive square root of the right side gives I3(q). In particular, the occurrence of **I3(2q)** is essential: replacing it by a similarly named product at q would not prove the identity.

The verifier uses B=1000 and the following finite upper/lower bounds:

    zeta(q) <= sum_(n=1)^128 n^(-q) +128^(1-q)/(q-1),
    beta(q) >= sum_(j=0)^127 (-1)^j/(2j+1)^q,
    I3(2q) <= (1001/1000)*
              product_(p<=1000,p=3 mod4)(1-p^(-2q))^(-1),
    R(s) <= (4000/3999)*
             product_(7<=p<=1000,p=3 mod4)
              (1+p^(-s)*(1-p^(-s))/(p*(p-1))).

The zeta bound is the decreasing-function integral test. The beta bound is its even alternating partial sum; it stays positive throughout the range used. For the I3 tail,

    product_(p>B)(1-p^(-2q))^(-1)
      <=product_(n>B)(1-n^(-2))^(-1)=(B+1)/B.

For the R tail, use `x(1-x)<=1/4`, `log(1+y)<=y`, and

    sum_(n>B)1/(n*(n-1))=1/B,
    exp(1/(4B)) <1/(1-1/(4B)).

Substituting these into the Euler identity gives a rigorously evaluated upper function U(s)>=F(s). Neither tail requires a real exponential evaluation.

## 3. Integral range and endpoint bounds

Set epsilon=2^-20. Each factor of F is decreasing in s; hence F is decreasing. Subdivide every dyadic interval `[2^k,2^(k+1)]`, k=-20,...,2, into64 equal parts. This gives1472 rational left endpoints a and rational widths w, covering `[epsilon,8]`. Therefore

    integral_epsilon^8(F(s)-1)ds <= sum_a w*(U(a)-1).

For0<s<=1, the same Euler identity gives a simple bound. One has

    R(s) <=exp(1/24)<24/23,
    beta(1+s)>=2/3,
    I3(2+2s)<=product_(n>=3)(1-n^-2)^(-1)=3/2,
    zeta(1+s)<=1+1/s.

Consequently `F(s)<(36/23)*sqrt(1+1/s)<3/sqrt(s)`. It follows that

    integral_0^epsilon(F(s)-1)ds <6sqrt(epsilon)=3/512.

For the far tail, the positive Dirichlet series and the fact d>=7 imply

    F(s)-1 <=7^(-(s-1))*(F(1)-1), s>=1.

Also `F(1)<=exp(sum_(n>=7)1/(n*(n-1)))=exp(1/6)<6/5`, and `log7>1`. Thus

    integral_8^infinity(F(s)-1)ds <7^-7.

The program adds the two rational endpoint bounds to the directed left sum. Its final rational numerator includes upward rounding at each addition and therefore remains an upper bound.

## 4. Directed fixed-point implementation

All intervals use the denominator `B0=2^96`; this B0 is distinct from the prime cutoff B=1000. A pair of integers `(lo,hi)` denotes the closed interval `[lo/B0,hi/B0]`. Products and divisions round their lower endpoint down and their upper endpoint up. The square root uses exact integer `isqrt`, followed by one upward adjustment if necessary.

For an integer n, factor n as `2^k*r` with1<=r<2. Then

    log n=k log2+2*sum_(j>=0) x^(2j+1)/(2j+1),
    x=(n-2^k)/(n+2^k), 0<=x<1/3.

The program keeps48 terms and bounds the omitted positive logarithm tail by

    9/[4*97*3^97] <1/B0.

The same series at x=1/3 encloses log2. All series terms are directed fixed-point intervals.

To enclose `n^(-q)`, divide qlogn by1024. In the entire integration range the resulting nonnegative argument y is at most1/16; the code asserts this at every evaluation. It encloses exp(y) using its degree28 Taylor polynomial plus a tail less than

    2*(1/16)^29 <1/B0.

It then inverts the interval and squares it10 times with directed rounding. This gives an enclosure of exp(-qlogn), with no library log, exp, power of a noninteger, or floating interval routine.

The function `x(1-x)` in each R factor is bounded from an interval `[l,h]` by `h*(1-l)`. This is a valid, possibly loose upper bound because both factors are nonnegative. The input interval is clipped above at1, which is valid since x=p^-s<=1.

An additional exact cross-check compared72 integer and half-integer powers against their algebraic inequalities, and two finite Euler products at s=1,2 against U(s). Every check passed. The mathematical certificate itself is the full directed computation and the bounds above, not these auxiliary checks.

## 5. Replace three log bounds by exact orders

In the prefix screen, put A=3^18. The expected-survivor coefficient is bounded by

    C_ord=sum_(d,squarefree inert support>=7)1/(phi(d)*ord_d(A)),

where the d=1 term is1. For d>1, `d | A^ord_d(A)-1`, so

    1/ord_d(A) <log A/log d.

At d=7,11,19 use the exact orders1,5,1 instead of this bound. Thus

    C_ord <=1+log A*I
       -sum_(p in {7,11,19})
          (log A/((p-1)*log p)-1/((p-1)*ord_p(A))).

The elementary rational bounds

    13/12<log3<11/10,
    log7<2, log11<12/5, log19<3

give a total correction greater than

    35/24+317/400+11/36=9203/3600.

Using I<13/25 and log A<99/5 therefore yields

    C_ord <1+(99/5)*(13/25)-9203/3600
           =157313/18000<9.

The script `screen_constant_rational.py` checks every displayed rational inequality and the three modular orders. The log upper bounds use finite positive exponential sums; the log3 lower bound uses two terms of its positive atanh series.

## 6. Mertens factor and resulting uniform screen

For

    a_z=product_(7<=p<=z,p=3 mod4)(1-1/p),

the fixed-progression Mertens theorem gives

    a_z*sqrt(log z) -> c,
    c=(3/2)*sqrt((pi/2)*exp(-gamma)*
                 product_(p=3 mod4)(1-p^-2)).

Here c<4/3 has an elementary rational verification. One has

    gamma>H20-log21>11/20,
    exp(11/20)>19/11,
    product_(p=3mod4)(1-p^-2)
       <=(1-1/9)(1-1/49)(1-1/121)=5120/5929.

The finite exponential partial sums check `log21<609/200` and the displayed exponential inequality. With pi<22/7,

    c^2 <(9/4)*(11/7)*(11/19)*(5120/5929)
         =11520/6517<16/9.

The classical pi bound follows, for example, from the positive integral
`integral_0^1 x^4(1-x)^4/(1+x^2)dx=22/7-pi`.

The uniform-prefix averaging inequality is

    expected survivors <= C_ord*a_z*K_raw+V.

The distinct-row analysis gives K_raw/K->1 and V*sqrt(log z)/K->0 on the anchor sequence. Since C_ord<9 and c<4/3 are strict inequalities, for all sufficiently large z there is a finite CRT choice with

    r<=12*K/sqrt(log z).

No estimate for a growing number field enters this screen. No average over targets replaces the existence statement: the finite residue choices have an average at most the displayed bound, hence at least one choice attains it.

## 7. Consequences and limitations

Take the previous height parameter `C=100000`, so the auxiliary-prime cost is at most `(12/100000+o(1))*log H`. The exact bounds with `s0<591/10000` are

| finite level | density | rho | theta upper | gap below2/3 |
|---|---:|---:|---:|---:|
|R=0|67/216|19/20|7199951/10800000|49/10800000|
|R=1|1813/5832|951/1000|64799269/97200000|731/97200000|

Both retain the eventual rank-separation coefficient1/200000. These are sufficient asymptotic parameter choices; no explicit practical starting target is obtained. The old screen300/C=3,000,000 argument remains a valid independent fallback, but the stronger screen proof removes the previous loss in the displayed rank coefficient.

The same rational checker shows that level0 cannot satisfy the displayed sufficient-cost inequality at rho=0.951 for any C: log3<11/10 and log5<17/10 imply s0>57/1000, and hence `mu_0(.951)>2/3+1/6000` before any auxiliary cost. Thus level1 is the first level that passes with this frozen precision budget. Since mu_0 is a cost upper bound, a failure of this gate does not rule out improved degree216 constructions, nonzero holes, or other precision choices.

Minimal reproduction, from this directory:

    python euler_moment_fixedpoint.py
    python screen_constant_rational.py

For the theorem using the resulting screen, see `FINITE_HIERARCHY_GROWTH.md`. The original fixed N0 and its native-window infinity question remain separate from this constructed-pair theorem.
