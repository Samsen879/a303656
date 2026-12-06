# Identical exact phase panels through 0.94 log N

**Result: full ordinary phase domains and all these valuations can agree while the first genuine representation rank separates.**
This combines the proved uniform unit-only screen with the complete
zero-avoiding-prime classifier and the proved unit-circle box estimate.
It uses additional Kummer/Chebotarev and Weil inputs; the simpler main
0.5 log N theorem continues to use elementary coordinate CRT.

No large target was computed for this appendix. Its conclusion is an
asymptotic existence theorem, separate from the exact fixed-13-prime
rank-21,281 control and separate from the fixed N90 problem.

## 1. Precise statement

Use exactly the phase

    S(u,v)=3^(5+18u)+5^(200+9v), u,v>=0,

and rank its distinct actual shifts. Write I(N) for the complete ordinary
phase domain S(u,v)<N and

    P_0.94(N)={p<= (47/50)log N : p prime, p=3 mod4}.

There is an infinite sequence of pairs N_plus,N_minus tending to infinity
such that:

1. I(N_plus)=I(N_minus).
2. P_0.94(N_plus)=P_0.94(N_minus) as actual prime-column sets.
3. Every exact valuation v_p(N-S(u,v)) agrees on these common domains and
   prime columns.
4. Both targets have genuine positive two-square residuals, and their
   least phase-norm ranks are 1 and K respectively.
5. For either target and all sufficiently far terms,

       K-1 >= (1/200000)*(log N/loglog N)*sqrt(logloglog N).

All logarithms are natural. The statement is eventual; no explicit
starting threshold or efficiency of the finite searches is asserted.
It concerns general two-square norms, not primitive ones. No conclusion
about N90 rank 7 or 14 follows.

## 2. Inputs already proved and independently rechecked

### Uniform screen

[SCREENING.md](SCREENING.md) proves the finite unit-only averaging
identity, its uniform Euler moment, and the conservative bound

    r <= 300 K/sqrt(log z).

Here the screen consists of inert primes 7<=p<=z, both selected anchors
are p-units, and r is the number of earlier distinct shifts not yet
certifiably excluded by exact valuation one. The period and anchor are

    T_z=lcm_{7<=p<=z,p=3mod4} ord_p(3^18),
    t_z=T_z*ceil(exp(2z)/T_z),
    S_*=S(t_z,0), K=rank(S_*).

Then t_z~exp(2z), log K=4z+O(1), and log S_*=O(sqrt K). The proof explicitly
controls duplicate labels and the whole actual shift prefix. No fixed-z
error is relabeled as uniform.

### Complete zero-avoiding density

[The exact prime classification](https://github.com/Samsen879/a303656/pull/143) proves that the
inert primes for which no phase label is zero modulo p have natural
density

    delta=97/312

among all rational primes. At such a prime, choosing N=0 modp makes every
phase residual a unit; precision one therefore suffices.

The density is obtained through finite Kummer layers, followed by a tail
bounded by the single progression p=3 mod4, p=1 mod3^T. Thus it is natural
density, not only Dirichlet density. Partial summation rigorously gives
`theta_zero_avoiding(x)=delta*x+o(x)`. No effective Chebotarev theorem or
estimate uniform in growing field degree is assumed.

Set

    s0=1/sqrt((18log3)(9log5))
      =0.0590858044361149843424279246316180644000878455906687.

For every fixed rho>=s0, the whole exact-panel modulus can be chosen with

    log M <= (mu_infinity(rho)+o(1))*log H,
    mu_infinity(rho)=(215rho+59s0)/312.                     (1)

The [precision split](PRECISION.md) is separate from the density calculation. Small primes requiring e>=4 contribute only o(log H).

### Unit-circle box estimate

[CIRCLE_BOX.md](CIRCLE_BOX.md) proves, for moduli whose odd prime factors are all
inert and for A a unit at those primes, with A=1 mod4,

    |C_m(h,k;A)|
       <=4*2^omega(m_odd)*sqrt(m)*gcd(h,k,m)^(1/2).        (2)

The factor 4 is deliberately kept: the mod-4 example C_4(2,2;1)=-8
invalidates the smaller local constant 2. The odd-prime-power proof
reduces common frequency powers, uses Weil only at prime level, and uses
elementary stationary phase at higher powers.

For any translated T-by-T integer box, the number Z_m(A) of circle
solutions satisfies

    Z_m(A)=rho(m)*T^2/m^2 + E_m,
    rho(m)=2m*product_{p odd,p|m}(1+1/p),
    |E_m| << 2^omega(m_odd)*tau(m)
              *(sqrt(m)log^2m + T/sqrt(m)logm).            (3)

The zero Fourier frequency is removed before the divisor-weighted L1
bound. The estimate is uniform in the location of the box and in A.

## 3. Height, observed panel, and compatibility of the screen

Fix

    rho=47/50=0.94,
    D0=100000,
    X=log H=D0*K*log K/sqrt(log z).

Observe every inert prime p<=rho X. At screen primes p<=z, preserve the
unit residue modulo p^2 selected by the averaging argument and lift it
far enough to avoid every shift below H modulo p^e. At all other primes
use the zero-avoiding or ordinary unit-anchor construction underlying (1).
At 2 impose N=1 mod4.

Both anchors remain units at every observed odd prime. In this unit-only
version the common square factor is F=1; the earlier 133^2 normalization
from the explicit 3+7+19 control is not used here.

The screen overrides add only

    O(pi(z)log J(H)+theta(z))=O(z^2/logz)=o(X)

to log M, because J(H)=O(X^2) and log J(H)=O(z). Thus (1) holds unchanged.
The complete exact readings are fixed on every phase label below H, not
merely on the prefix below S_*.

## 4. Auxiliary primes and the precise exponent margin

Assign each of the r surviving earlier shifts S_i its own new inert prime
q_i in [X,2X], with q_i not dividing S_i-S_*. These primes all exceed the
observed cutoff 0.94X. The interval contains

    (1/2+o(1))*X/logX

inert primes, while

    r <= (0.003+o(1))*X/logX.

Each one difference has only O(sqrt K/logX)=o(X/logX) prime divisors in
this interval. This estimate is compared with the prime pool, not with
r, which need not have a lower bound. Greedy assignment is valid. Let
Q=product q_i. Then

    log Q <= (0.003+o(1))*X.

At rho=0.94 the independently computed constants are

    mu=0.658929687377342256654497588311748287819247381057210,
    theta=mu+0.003
         =0.661929687377342256654497588311748287819247381057210,
    2/3-theta
         =0.004736979289324410012169078354918378847419285609457 >0.

Thus

    m_minus=M Q <= H^(theta+o(1)),
    m_plus=M <= H^(mu+o(1)),

and both exponents are below 2/3. These available exponent bounds exceed
1/2, so the earlier elementary M-step argument does **not** justify a
positive point at this height. Both anchors are instead supplied by
separate box counts.

## 5. Put two distinct norm boxes in the same ordinary gap

Subdivide [H/2,H] at every phase shift in the interval. There are O(X^2)
such labels, so a label-free open gap of length g>>H/X^2 exists. Later we
also add the prime-cutoff thresholds; there are only O(1) of them.

For either anchor S in {S_0,S_*}, place a square box of positive integer
coordinates with side

    T=floor(c*sqrt(H)/X^2),

where a sufficiently small absolute c is used. Center its first coordinate
near the square root of an interior point of the gap minus S, and start
the second coordinate near 1. Increasing either coordinate by T changes
the norm by O(T sqrt H+T^2)<g. Rounding errors O(sqrt H) are negligible
compared with g. Thus **every** N=S+a^2+b^2 from this box lies in the same
gap. The two coordinate boxes may have different centers; estimate (3) is
uniform under these translations.

There is no assumption that a single box works for both anchors. Only
the resulting targets must occupy the same label-free gap.

## 6. Negative target: count, then remove every bad square lift

The panel congruence and the q_i congruences combine into

    a^2+b^2=A_minus mod m_minus,

where A_minus is a unit at every odd prime factor. At observed primes,
this uses the chosen unit anchor residue. At q_i it uses S_i-S_*!=0 modq_i.

For the points with q_i^2 | N-S_i, combine the congruences modulo
`m_minus*q_i`. Its right-hand side is again a unit. Since only the exponent
of q_i increased, its main term is exactly 1/q_i times the base main term.
Therefore the number of good points is at least

    rho(m_minus)*T^2/m_minus^2 * (1-sum_i 1/q_i)
       - |E_m_minus| - sum_i |E_(m_minus*q_i)|.             (4)

We have

    sum_i 1/q_i <= r/X = O(1/logX)=o(1).

All prefactors in the errors are H^o(1): the number of observed and
auxiliary primes is O(X/logX), their high-exponent small-prime contribution
to log tau(m) is o(X), and r,q_i,logm are each at most H^o(1). These facts
are uniform in the present growing-panel family.

The negative main term is at least H^(1-theta+o(1)); its principal error
bound is H^(theta/2+o(1)). Numerically,

    1-theta=0.338070312622657743345502411688251712180752618942790,
    theta/2=0.330964843688671128327248794155874143909623690528605,
    1-(3/2)theta=0.007105468933986615018253617532377568271128928414185>0.

The term T/sqrt(m) in (3) is also harmless: relative to the main term it
has ratio sqrt(m)/T times H^o(1), tending to zero because theta<1. For a
direct absolute bound, m contains every observed prime and therefore
m>=H^(rho/2+o(1))=H^(0.47+o(1)), which bounds this term by H^(0.265+o(1)).
The same comparisons hold at m*q_i, since q_i=H^o(1).

Thus (4) is positive for all sufficiently large z. Select one good point.
Every assigned earlier residual has exact valuation one at its q_i.
All earlier residuals already screened out retain their exact-v1 proof at
one of the screen primes because the final precision preserved mod p^2.
The selected anchor itself has its explicit positive norm identity.

## 7. Positive target: its own circle count is necessary and sufficient

For S_0, use the separate unit-circle congruence

    a^2+b^2=A_plus mod m_plus=M

in its own coordinate box placed in the same ordinary gap. No q_i bad-lift
removal is needed. Its main term is at least H^(1-mu+o(1)) and its main
error at most H^(mu/2+o(1)), with

    1-mu=0.341070312622657743345502411688251712180752618942790,
    mu/2=0.329464843688671128327248794155874143909623690528605.

Since mu<2/3, the count is positive. Select a point and obtain N_plus with
true least shift S_0. This argument explicitly avoids the invalid use of
an M-step progression when M>sqrt H.

Both targets lie in the same gap and have the same panel residue modulo
M, so their entire ordinary domains and all exact panel readings agree.
They are distinct because S_0 is a norm for N_plus and an assigned
odd-valuation failure for N_minus.

## 8. Literal prime cutoff and final lower bound

The desired columns use (47/50)log N rather than (47/50)log H. Add the
threshold points

    exp(50p/47)

to the gap partition when they lie in [H/2,H]. Their p-range has length
`(47/50)log2<1`; at most O(1) extra breakpoints occur. Thus the same gap
argument works and the two actual prime-column sets coincide.

For either target,

    log N=X+O(1),
    log X~log K~4z,
    loglog X=log z+O(1).

Hence

    K=(1/100000+o(1))*(log N/loglog N)*sqrt(logloglog N).

Subtracting one and retaining half this coefficient proves the stated
1/200000 eventual lower bound. No numerical starting point or optimal
constant is claimed.

## 9. Additional inputs and nonclaims

The full zero-avoiding density uses fixed-field Kummer theory and the
natural-density form of Chebotarev, with a separate arithmetic-progression
tail argument. The uniform moment uses the Mertens product theorem for
3 mod4. The short-box step uses the classical prime-modulus Weil bound
and elementary stationary phase for higher prime powers. All of these
inputs and their scope are documented in the cited project proof files.

No effective Chebotarev estimate, GRH, Artin primitive-root conjecture,
residual factorization assumption, or independence of arithmetic
factorizations is used. The screen's only independence is independence
of freely chosen finite CRT residues.

No new numerical large target is claimed in this appendix. The [independent rank-21,281 exact replay](https://github.com/Samsen879/a303656/pull/137) is the actual finite positive/negative control. The present result is a proved asymptotic extension with extra
standard mathematical inputs.

Run `python3 verify_constants.py` for the arithmetic exponent and exact mod-4 controls. Neither finite control claims to verify the asymptotic existence statement by extrapolation.
