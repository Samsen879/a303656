# An explicit bound for the terminal local zero mass

## Result and scope

**Strongest independently replayed bound:** the finite calculation through
`T=10^7` in Section 7, followed by the proved infinite tail, gives

```
C_35801 < 0.000603331893148,
P(S_infinity=0) < 1/1000
```

for each fixed phase. The simpler proof below, requiring only a sieve to
35801, gives `C_35801<1/80` and terminal zero mass below `1/60`. Both are
infinite-terminal bounds; the difference is the length of the deterministic
coefficient computation. The below-1/1000 statement already follows using
the original `E[1/S_35801]<4/3` certificate and does not depend on a later
sharpening of that finite constant.

For every one of the 36 canonical phases, let `S_y` be the genuine full
squarefree local profile, with the common Haar exponent indices and the
independent uniform target coordinates described in
`LINEAR_CONDITIONAL_VARIANCE.md`. Put `Y=35801`. The deterministic tail in
the linear conditional-variance theorem satisfies

```
C_Y < 3879518003009/315764820000000
    < 1/80.
```

Combining this with the independently audited finite certificate
`E[1/S_Y]<4/3` gives the **infinite-terminal**, phase-uniform conclusion

```
P(S_infinity=0) < 1/60 = 1.666666... percent.        (Z60)
```

The first displayed rational bound is approximately 0.01228610. It and the
finite inverse-moment constant give a slightly smaller numerical bound than
1/60; the simple fraction is retained to avoid false precision. This does
not prove that the local zero mass is zero. Through R5's independently
established reduction it bounds the limiting upper no-edge probability in
the stated fixed-Q long windows. It is not a short-window, pointwise, or
all-integers representation result.

The only analytic prime estimates used below are the following two explicit
inequalities of Rosser and Schoenfeld, *Approximate formulas for some
functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94:

```
pi(2x)-pi(x) < 7x/(5 log x),                         (3.9), x>1;
product_(p<=x) p/(p-1)
 < exp(gamma) log x (1+1/(2 log^2 x)),                (3.29), x>=286.
```

Original paper: DOI `10.1215/ijm/1255631807`.
Public scan: https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf .
All other numerical comparisons below are rational arithmetic, including a
short rational verification of the harmless constants involving gamma,
log 2 and log 9. Run `python explicit_tail_verify.py`.
For the gamma verification, the elementary identity and lower bound

```
H_n-log n-gamma
 = sum_(k=n)^infinity [log(1+1/k)-1/(k+1)]
 > sum_(k=n)^infinity 1/[2(k+1)^2]
 > 1/[2(n+1)]
```

justify the upper enclosure used by the script at n=100. The logarithm is
bounded below by a finite positive atanh series, and the exponential above
by a Taylor polynomial plus a geometric remainder.

## 1. The normalization constant, with the factor 3 explicit

Write

```
D_y = delta_y^(-1),
M_5(y) = product_(5<=p<=y) p/(p-1),
r_y = D_y/M_5(y)
    = product_(5<=p<=y, p=1 mod4) p/(p+1).
```

The product starts at 5. In particular, `M_5(y)` is one third of the
all-prime product that appears in Rosser--Schoenfeld (3.29). At Y an exact
sieve and rational multiplication give

```
r_Y = 0.42134485019328034695965... < 211/500.
```

Every future split row decreases `D/M_5`, whereas an inert row leaves it
unchanged. Therefore, for every p>Y,

```
delta_(p-)^(-1) <= r_Y M_5(p)
 < (r_Y exp(gamma)/3) log p (1+1/(2 log^2 p)).       (D)
```

Using `exp(gamma)<891/500`, `log Y>10`, and `r_Y<211/500`, the coefficient
on the right is less than

```
(211/500)*(891/500)*(201/200)/3
 = 12596067/50000000 < 253/1000 =: g.
```

Thus `delta_(p-)^(-1)<g log p` for every p>Y. Using the ratio r_Y without
the explicit division by 3 would introduce an unnecessary factor 3.

## 2. Odd multiplicative orders at inert primes

At an inert prime p, the genuine unconditioned label atom obeys

```
a_p <= 1/d_p,       d_p=ord_p(9).
```

This follows by fixing the second exponent and varying the independent
Haar first exponent. Multiplying by the phase coefficient `3^c0` does not
change the number or masses of its values. Since `9=3^2` and `p=3 mod4`,
`d_p` divides `(p-1)/2` and is odd.

Fix any P>=Y and let N_d count the inert primes in `(P,2P]` whose exact order
is d. Every such prime divides `9^d-1`, so

```
N_d log P < log(9^d-1) < d log 9.
```

For any integer j>=1, the small odd orders `1,3,...,2j-1` and the remaining
orders `d>=2j+1` give, by (3.9),

```
sum_(P<p<=2P, p inert) 1/d_p
 < [j log 9 + (7/5)P/(2j+1)]/log P.                (O1)
```

Here the high-order prime count is bounded by the count of all primes; no
prime number theorem in a progression is being assumed.

Let `L=11/5>log 9`, `r=sqrt(7P/22)`, `j=floor(r)`, and `t=j+1/2`. Then
`j>=1`, `|t-r|<=1/2`, and the numerator in (O1) is at most

```
L[j+r^2/(j+1/2)]
 = L[2r-1/2+(t-r)^2/t]
 < 2Lr = (sqrt(154)/5)*sqrt(P)
 < (5/2)*sqrt(P).                                  (O2)
```

For the strict middle inequality, `t>=3/2` makes the error term at most
1/6, smaller than 1/2. This odd-order saving is material: counting all
positive orders would give a larger terminal bound.

## 3. The inert tail

For an inert prime the coefficient is

```
c_p = delta_(p-)^(-1) * p*a_p/(p-1)^2.
```

The function `u/(u-1)^2` decreases for u>1. Combining (D), (O1)--(O2), and
the following elementary bounds valid for all P>=Y,

```
log(2P)/log P < 107/100,
(P/(P-1))^2 < 10001/10000,
```

gives

```
sum_(P<p<=2P, p inert) c_p
 < g*(107/100)*(10001/10000)*(5/2)/sqrt(P).          (I1)
```

The logarithm comparison uses `log 2<7/10` and `log P>10`. Summing (I1) over
`P=2^k Y`, using `sum_(k>=0)2^(-k/2)=2+sqrt(2)<24/7` and `sqrt(Y)>189`,
proves

```
C_Y(inert)
 < (253/1000)*(107/100)*(10001/10000)*(5/2)*(24/7)/189
 = 0.01227832521541950... .                         (I)
```

## 4. The split-square tail

At a split prime p>Y, the row modulus is p^2. The same unit-axis argument
gives `a_p<=1/ord_(p^2)(9)`. If d is that order, then `9^d-1` is a positive
multiple of p^2, so `d>2 log p/log 9`. Thus

```
c_p
 <= delta_(p-)^(-1) * p^2*a_p/(p^2-1)^2
 < (g log 9/2) * p^2/(p^2-1)^2
 < (253/1000)*(11/10)*(10001/10000)/p^2.
```

The last factor follows from
`(1-1/p^2)^(-2)<(1-1/p)^(-2)<10001/10000`.

The elementary integral comparison
`sum_(n>Y)1/n^2<1/Y` bounds the sum over split primes as well. Hence

```
C_Y(split)
 < (253/1000)*(11/10)*(10001/10000)/35801
 = 0.000007774303231753... .                        (S)
```

The special nonunit issue at p=5 is confined to the already certified
finite panel; every row in this tail has 9 invertible modulo p^2.

## 5. Rational conclusion and connection to the finite certificate

Adding (I) and (S) gives exactly the rational upper bound at the start:

```
C_Y < 3879518003009/315764820000000 < 1/80.
```

The conditional-variance theorem and conditional Cauchy--Schwarz give

```
P(S_infinity=0)
 <= E[C_Y/(S_Y+C_Y)]
 <= C_Y E[1/S_Y]
 < (1/80)*(4/3)=1/60.
```

This conclusion uses both inputs: an explicit infinite analytic tail and
the genuine finite inverse-moment certificate at Y. Neither finite
all-target survival alone nor an unspecified asymptotic constant would
justify (Z60).

## 6. What a longer exact computation can improve

For any T>=Y, one may sum the deterministic coefficients `c_p` explicitly
over `Y<p<=T` and append the same analytic tail at T. It is enough to use
`a_p<=1/max(ord_(m_p)(9),ord_(m_p)(5^18))`; exact atoms can improve this
further. The finite inverse-moment certificate remains at Y, so this
extension requires no finite noncover certificate beyond Y.

For a fully rational implementation one can use the upper constant g above
throughout, or recompute the decreasing ratio r_T and obtain a smaller g_T.
The exact finite sum and its rigorous infinite remainder must both be
included; a truncated sum alone is not a terminal bound.

## 7. Independently replayed coefficient sum through ten million

For `Y<p<=T=10^7`, the computations bound the genuine deterministic
coefficient by

```
c_p <= delta_(p-)^(-1) * m_p / [(m_p-1)^2 h_p],
h_p = max(ord_(m_p)(9), ord_(m_p)(5^18)).
```

They update delta along every actual SF prime row starting at 5, and use
the value **before** the new row when charging its coefficient. No
survivor certificate at T is assumed. The exact row orders give only an
upper bound on the unconditional label atom; the calculation does not
claim to enumerate the full convolution distribution of that label.

The two independently coded checks are:

```
python explicit_native_tail.py --limit 10000000
python explicit_native_tail_independent.py --limit 10000000
```

The first uses a smallest-prime-factor sieve, direct orders of 9 and 5^18,
and positive Decimal operations at precision 60 with `ROUND_CEILING`.
The second uses a Boolean prime sieve and trial division; it computes the
orders of the original bases 3 and 5 and reduces by gcd with 2 and 18.
Minimality is checked by exact modular exponentiation. It uses a fixed
denominator `10^60` and an integer ceiling after every multiplication or
division. Decimal output is only a human-readable presentation of the
second check's exact rational inequalities.

Both checks enumerate 660776 tail rows: 330484 inert and 330292 split.
The second obtains the following rigorous enclosures:

```
sum_(35801<p<=10^7) c_p
 < 0.000011597225645782030,
r_(10^7) < 0.339970116111670661.
```

For primes beyond T, Section 1 may replace the old anchor ratio by r_T.
The same elementary constants give

```
delta_(p-)^(-1) < (3/5) r_T log p,
```

because `(891/500)*(201/200)/3=0.59697<3/5`. In Sections 3--4 replace g by
`(3/5) r_T`, use the conservative integer lower bound `sqrt(T)>=3162`,
and retain the already verified constants 107/100 and 10001/10000. The
analytic remainder is less than

```
0.000591734667501465957.
```

The exact rational sum produced by the integer check is

```
C_35801 <
445138270764039563679053199747731003486670520075818332097866584245082349
/
737800000000000000000000000000000000000000000000000000000000000000000000000
< 0.000603331893148.
```

Consequently the original finite inverse bound 4/3 alone gives

```
P(S_infinity=0) < 0.000804442525 < 1/1000.
```

If the separately sharpened finite inverse bound 6/5 is used, the same
coefficient certificate gives the additional bound
`P(S_infinity=0)<0.000723998272`. The infinite tail proof is identical.

This improvement is quantitative, not a zero-mass closure. The fixed-cutoff
tail C_35801 is a positive number; decreasing its analytic enclosure cannot
by itself turn the displayed positive upper bound into zero.

## 8. A stronger uniform gate retaining the split-prime normalization

The same proof works at every real cutoff y>=35801. Retain the exactly
defined ratio

```
r_y = product_(5<=p<=y, p=1 mod4) p/(p+1)
```

instead of replacing it by its value at 35801. Section 1 gives
`delta_(p-)^(-1)<(3/5) r_y log p` for every p>y. Repeating the two tail
bounds, now using `2+sqrt(2)<41/12`, yields

```
C_y < K r_y/sqrt(y),
K = (3/5)*(107/100)*(10001/10000)*(5/2)*(41/12)
    + (3/5)*(11/10)*(10001/10000)/189
  < 11/2.                                         (RY)
```

The coefficient 189 in the split contribution uses `sqrt(y)>189`; no
asymptotic prime theorem in an arithmetic progression is needed. This is
a computable improvement of the coarser `C_y=O(y^(-1/2))` statement.

For the claimed real-cutoff quantifier, the split integral comparison
needs one small adjustment: `sum_(integer n>y)1/n^2<1/y` is stated above
only for the integer endpoint Y. All row primes are odd, however. If n_0
is the least odd integer greater than a real y>2, then

```
sum_(p>y,p split)1/p^2
 <=sum_(j>=0)1/(n_0+2j)^2
 <=1/n_0^2+1/(2n_0)
 <1/y^2+1/(2y)<1/y.
```

Thus (RY) has exactly the same constants for every real y>=35801.

Put `t_y=r_y/sqrt(y)`. The conditional-variance argument now gives

```
on {S_infinity=0}: S_y=o(t_y) almost surely;
P(S_y<=t_y) -> P(S_infinity=0).
```

In particular, one sufficient missing uniform bound is, for any one fixed
alpha>0,

```
sup_(y>=35801) (r_y/sqrt(y))^alpha * E[S_y^(-alpha)]
 < infinity.                                      (RNM)
```

Indeed `(t_y/S_y)^alpha` tends to infinity on the zero event; a uniform
expectation bound excludes a positive-measure zero event by Fatou. This
allows growth `E[S_y^(-alpha)]=O((sqrt(y)/r_y)^alpha)` and is weaker than
requiring a bounded inverse moment or the earlier `O(y^(alpha/2))` gate.
It is still unproved uniformly for the actual full family.

The classical Mertens theorem for primes in progressions would identify
`r_y` up to a constant with `(log y)^(-1/2)`. That additional theorem is not
needed or assumed in (RY) or (RNM); the exact finite prime product suffices.
