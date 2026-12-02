# Independent audit of the BMOR split-prime product improvement

Status: primary theorem, effective range, partial-summation signs, constant
identification, and the outward rational gate independently checked.

Verdict: the following deterministic, unconditional estimate is valid:

    C_split(z)^2 < (301/500)*log z =0.602*log z
    for EVERY real z with log z>=32,

where `C_split(z)=product_(p<=z,p=1 mod4)(1-1/p)^(-1)`.
This is a normalization estimate, not an integer exception percentage.

## 1. Exact primary input and range

Bennett, Martin, O'Bryant and Rechnitzer, *Explicit bounds for primes in
arithmetic progressions*, Illinois J. Math. 62 (2018), 427--532, primary
published PDF:
https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf .

On printed page 431 (PDF page 5), Theorem 1.2 states the theta bound and
explicitly refers to constants c0(q), x0(q) in (1.10)--(1.11). At q=4,
a=1 these give

    |theta(x;4,1)-x/2| < x/(840 log x)
       for EVERY real x>=8*10^9.                    (1)

The theorem is unconditional. Its proof uses certified computations of
zeros up to finite heights; it does not assume GRH at all heights. Neither
the abstract's weaker 1/160 coefficient nor a table of unverified rounded
modulus-specific constants is being substituted for (1).

## 2. Independent partial summation and its signs

Write `E(x)=theta(x;4,1)-x/2`, `L=log x`, and
`A1(x)=sum_(p<=x,p=1 mod4)1/p`. Partial summation gives

    A1(x)=(1/2)log log x+M
            +E(x)/(xL)
            -integral_x^infinity E(t)(log t+1)/(t^2 log(t)^2)dt.   (2)

Here M is a constant. Its existence follows directly from (1): the
integrand in the error tail is absolutely integrable. In particular

    |A1(x)-(1/2)log log x-M|
      <=1/(840 L^2)
           +(1/840)*integral_L^infinity (u+1)/u^3 du
      =1/(840 L)+3/(1680 L^2).                       (3)

The endpoint term in (2) is essential, accounting for one of the three
halves in the coefficient of L^(-2).

Define the absolutely convergent high-power sum

    U_infinity=sum_(p=1 mod4)sum_(k>=2)1/(k p^k).

Then `log C_split(x)=A1(x)+U(x)`, where `U(x)<=U_infinity` and the omitted
tail `U_infinity-U(x)` is nonnegative. Thus (3) yields

    C_split(x)^2 <= C_infinity*L
          *exp(1/(420L)+1/(280L^2)),                (4)
    C_infinity=exp(2M+2U_infinity).

No positive high-prime-power tail is missing: here it has the favorable
negative sign because the limiting product constant includes all powers.

## 3. Identification and explicit ceiling for the constant

The elementary Gaussian Mertens argument already independently audited in
`../GAUSSIAN_MERTENS.md` proves, with a bounded effective error,

    product_(Gaussian prime ideals Norm<=x)(1-1/Norm)^(-1)
       ~ exp(gamma)*(pi/4)*log x.

Using exact Gaussian factorization, or simply taking the limit in that
note's identity for the product, identifies

    C_infinity=exp(gamma)*(pi/8)
                  *product_(p=3 mod4)(1-p^(-2)).

Every factor in the last product is below 1. Keeping only the primes
3,7,11,19,23 and the previously certified exp(gamma)<891/500, pi<22/7
therefore gives

    C_infinity < (891/500)*(11/28)*(88473600/102932291)
               =197074944/327511835=:c5.             (5)

For L>=32 the exponent in (4) decreases and is at most
`a0=1/(420*32)+1/(280*32^2)=67/860160`. Since
`exp(a0)<1/(1-a0)`, a single rational inequality proves

    c5/(1-a0)<301/500.                              (6)

The domain of (1) is satisfied throughout L>=32: exp(1)>5/2 and
`(5/2)^32>8*10^9`. Combining (4)--(6) proves the stated global estimate.

The new arithmetic beyond the already audited c5 is just:

```python
from fractions import Fraction as F
c5=F(197074944,327511835)
a0=F(1,420*32)+F(1,280*32**2)
assert a0==F(67,860160)
assert c5/(1-a0)<F(301,500)
assert 5**32>8*10**9*2**32
```

Every bound applies to each real z in the displayed domain. There is no
inference from checking a single enormous z, no probabilistic statement,
and no change to the common-exponent law elsewhere in the proof.
