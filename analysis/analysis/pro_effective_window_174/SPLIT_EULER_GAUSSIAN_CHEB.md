# An explicit split Euler budget from the elementary Gaussian lattice count

All logarithms are natural. Let `q` be any positive integer and let `y>0`
satisfy `log q<=y/2` and `L=log y>=128`. Then

    C_split(q)^2 < (15/14) L,
    C_split(q)=product_(p|q, p=1 mod4) (1-1/p)^(-1).     (A)

The only external prime input below is Rosser--Schoenfeld's explicit
`psi(x)<1.03883x<(26/25)x` for every `x>0`.

## 1. Elementary Gaussian summatory count

Let `a(n)=r2(n)/4` for positive integers, `A(x)=sum_(1<=n<=x)a(n)`,
and `kappa=pi/4`. Cover lattice points by unit squares. The union of
squares centered at points of the closed radius-`sqrt(x)` disk lies in
the disk of radius `sqrt(x)+1/sqrt(2)` and covers the disk of radius
`sqrt(x)-1/sqrt(2)` for `x>=1`. Dividing the resulting count by four and
removing the origin gives

    kappa x-(9/8)sqrt(x) <= A(x)
                         <= kappa x+(4/3)sqrt(x), x>=1. (1)

For example, `pi/(2sqrt(2))<9/8` and
`0<pi/8-1/4<1/7`, while `9/8+1/7<4/3`.

Put `chi=chi_4` and `Lambda_K(n)=Lambda(n)(1+chi(n))>=0`.
The identity `a=1*chi`, or its Euler factors, gives the exact convolution

    sum_(d<=x) Lambda_K(d) A(x/d) = sum_(n<=x)a(n) log n. (2)

Partial summation and (1) bound the right side by

    kappa x(log x-1)+kappa
       +(4/3)sqrt(x) log x+(9/4)(sqrt(x)-1).

Since `Lambda_K<=2Lambda`, the explicit psi bound gives

    sum_(d<=x) Lambda_K(d)/sqrt(d) < (104/25)sqrt(x).

Using the lower side of (1) in (2), we obtain

    sum_(d<=x) Lambda_K(d)/d
      <= log x-1+117/(25kappa)+1/x
          +[(4/3)log x+9/4]/(kappa sqrt(x))
      < log x+6,                   log x>=128.         (3)

The last scalar gate uses `kappa>3/4`. The constant part is less than
`-1+156/25=131/25`; the remaining terms are less than `19/25`.
Their monotonicity for `log x>=128` reduces this assertion to `x=e^128`,
where `e>2` gives a simple rational upper bound using `2^64` and `2^128`.

## 2. A split-prime logarithmic mass bound

For a split prime `p=1 mod4`, all powers contribute `2 log p` to
`Lambda_K(p^j)`. The prime-power terms past `x` contribute at most

    sum_p log p/[p(p-1)]
      < sum_(n>=2) n^(-3/2) < 2.

Here `log n<=(n-1)/sqrt(n)` follows by differentiation. All nonsplit
terms in (3) are nonnegative. It follows that

    sum_(p<=x,p=1 mod4) log p/(p-1) < (1/2)log x+5,
                                              log x>=128. (4)

## 3. Euler comparison at sigma=1+1/L

For primes `p<=y`, comparison of the logarithms of the Euler factors
at 1 and at `sigma=1+1/L`, followed by (4), gives

    product_(p<=y,p=1 mod4)(1-1/p)^(-2)
      <= exp(1+10/L) product_(p=1 mod4)(1-p^(-sigma))^(-2).

The full product on the right equals

    (1-2^(-sigma)) zeta(sigma) beta(sigma)
       product_(p=3 mod4)(1-p^(-2sigma)),

where `beta` is the Dirichlet beta function. Elementary bounds give

    (1-2^(-sigma)) zeta(sigma) <= (L/2)(1+1/L)^2,
    beta(sigma) <= 11/14+3/(8L),
    product_(p=3 mod4)(1-p^(-2sigma)) <= 8/9+1/(4L).

For beta, differentiate its alternating series: the positive terms
`log(2j+1)/(2j+1)^sigma` decrease for `j>=1`, `sigma>=1`, and therefore
`0<beta'(sigma)<=log3/3<3/8`. Integrate from 1, using `beta(1)=pi/4<11/14`.
For the inert product, retain only its prime-3 factor and use
`1-exp(-u)<=u`, `log3<11/10`.

For the large split prime factors `p|q`, `p>y`,

    sum log(1-1/p)^(-1)
       <= (log q)/[(y-1)log y] < 1/L.

Their squared contribution is thus less than `exp(2/L)`. Finally,
`e<87/32` and `exp(12/L)<1/(1-12/L)` yield

    C_split(q)^2/L
      < (1/2)(1+1/L)^2 (11/14+3/(8L)) (8/9+1/(4L))
           *(87/32)/(1-12/L).

Every factor on this last line decreases for `L>=128`. At `L=128` its
exact value is

    128721269055/120259084288 < 15/14.

This proves (A) without any assumption about independence of exponent
labels or a prime-number theorem in arithmetic progressions. The Gaussian
count in (1) is used only as an elementary positive convolution identity.

## 4. Sharper q_z-specific tools, with no extra large-prime factor

Let z>=40000 be an integer, q_z=lcm(1,...,z), and
`L=max(128,log z)`. Every prime factor of q_z is at most z<=exp(L), so
the large-prime payment in Section 3 is absent.

First sharpen (3) using `kappa>157/200`. Its constant part becomes

    -1+117/(25kappa) <779/157 =5-6/157.

For log x>=128, the remaining terms in (3) decrease with log x and are
less than

    2^-128+[(4/3)*128+9/4]/[(157/200)2^64] <6/157.

Thus the full Gaussian logarithmic sum is strictly below log x+5.
The split-prime powers past x cost less than 1/2, because

    sum_(p=1 mod4) log p/[p(p-1)]
      <=sum_(j>=1) (4j+1)^(-3/2)
      <integral_0^infinity (4t+1)^(-3/2) dt =1/2.

Here log n<=(n-1)/sqrt(n) is the same elementary inequality used in
Section 2. Consequently the strengthened split logarithmic mass bound is

    sum_(p<=x,p=1 mod4) log p/(p-1) <(1/2)log x+3,
                                              log x>=128. (5)

In the Euler comparison use x=exp(L), which is allowed even when log z<128.
Equations (5) and sigma=1+1/L replace exp(1+10/L) by exp(1+6/L), and there
is no extra exp(2/L) factor. Therefore

    C_split(q_z)^2/L
      <R(L):=(1/2)(1+1/L)^2 (11/14+3/(8L)) (8/9+1/(4L))
                  *(87/32)/(1-6/L).

Every factor decreases with L. At L=128,

    R(128)=3732916802595/3667902070784 <51/50.           (6)

This proves the q_z-specific bound used by the frozen final stopping gate.

An additional retained inert factor gives a slightly stronger separate
tool. The prime 7 factor in the full inert Euler product is bounded by

    1-7^(-2sigma) <=48/49+2log7/(49L)
                   <48/49+4/(49L),

since log7<2. Retaining both 3 and7 multiplies R(L) by this factor. At
L=128 its exact value is

    R(128)*(1537/1568)
      =5737493125588515/5751270446989312 <1.

All factors again decrease, proving the independently checked tool

    C_split(q_z)^2 < max(128,log z),  every integer z>=40000. (7)

The final integer stopping parameters remain certified using the weaker
51/50 bound (6); no numerical gain from (7) is silently included there.
The standard-library file global_constant/verify_split_qz_improvement.py
checks the displayed rational endpoints and the elementary exponential
gates. Equations (5)-(7) were independently derived and audited.

## Appendix. Independent five-inert-prime derivation of the frozen constant

For `q_z=lcm(1,...,z)`, take `y=max(z,e^128)` and
`L=max(log z,128)`. Every prime factor of q_z is at most y, so there is
no large-prime payment. Replace `exp(1+12/L)` by `exp(1+10/L)`.
In addition to prime3, retain inert primes7,11,19,23. Their Euler factors
are bounded above by

    48/49+4/(49L),    120/121+5/(121L),
    360/361+6/(361L), 528/529+7/(529L),

respectively. These follow from `1-e^-u<=u` and
`log7<2`, `log11<5/2`, `log19<3`, `log23<7/2`.
The resulting ratio bound consists entirely of positive decreasing
factors for L>=128. Its exact value at128 is

    19614832074554446025531520525
      /19254670206553757244610052096 <51/50.

Thus the final finite-window certificate uses

    C_split(q_z)^2 < (51/50) max(log z,128).             (B)

There is no assumption that primes in the two residue classes are
probabilistically independent. The discarded inert factors are at most
one and therefore only weaken an upper bound.
