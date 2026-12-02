# An elementary explicit Gaussian Mertens budget

This is a new auxiliary estimate for the N1 finite-window calculation. It uses
only the elementary disk count and the Rosser--Schoenfeld bound already used
in #2057. No prime number theorem in arithmetic progressions is invoked.

For every real z with log z >= 32, define

    C_split(z) = product_{p<=z, p=1 mod4} (1-1/p)^(-1).

Then, with P5 = product_{p in {3,7,11,19,23}} (1-p^(-2)),

    C_split(z)^2 < (e^gamma*pi/8)*P5*log(z)
                       *exp(131/(10 log z)+4/sqrt(z))
                                                               (M)

The convenient consequence C_split(z)^2 < (3/4)*log(z) holds for log z>=60;
the weaker C_split(z)^2 < (4/5)*log(z) holds for log z>=48.

The prefactor may be replaced by the exact rational

    c5 = (891/500)*(11/28)*(88473600/102932291).

The convenient 3/4 ceiling is valid throughout log z >= 60. The more
precise displayed rational/exponential expression is also available.

## 1. A two-sided logarithmic prime-ideal sum

Put a(n)=r_2(n)/4 for n>=1, A(x)=sum_{n<=x}a(n), kappa=pi/4. The disk
covering argument in #2057 gives, for x>=1,

    kappa*x - (9/8)*sqrt(x) <= A(x)
               <= kappa*x + (4/3)*sqrt(x).

Let Lambda_K(n)=Lambda(n)*(1+chi_4(n)). This is nonnegative and its summatory
function is <=2 psi(x)<(52/25)*x. Partial summation therefore gives

    sum_{d<=x} Lambda_K(d)/sqrt(d) < (104/25)*sqrt(x).

The positive convolution identity

    sum_{d<=x} Lambda_K(d) A(x/d) = sum_{n<=x} a(n)*log(n)

and partial summation on its right side imply the following for Q(x)=
sum_{d<=x}Lambda_K(d)/d. Write a=9/8 and b=4/3. Upper and lower bounds are

    Q(x)-log(x) <= -1+(104*a)/(25*kappa)
                    +(b*log(x)+2*a)/(kappa*sqrt(x)),

    Q(x)-log(x) >= -1-(104*b)/(25*kappa)
                    -(a*log(x)+2*b)/(kappa*sqrt(x)).

In the upper bound the discarded 1/x term is negative, since kappa-2a<0;
in the lower bound the discarded term is positive, since kappa+2b>0.
Use kappa>157/200. Each displayed logarithmic remainder decreases for
log x>=32. Substituting sqrt(x)>2^16 at that endpoint proves exactly

    -81/10 < Q(x)-log(x) < 5,              log x>=32.           (1)

These two scalar gates are checked with rational arithmetic in
`verify_gaussian_mertens.py`.

## 2. Identification of the Mertens constant without an effective PNT

Let T(x)=sum_{2<=n<=x}Lambda_K(n)/(n log n). Partial summation applied to
Q(x)=log x+E(x), with E bounded by (1), shows that

    T(x)=log log x+C+E(x)/log x
                      - integral_x^infinity E(t)/(t log(t)^2) dt.

The integral converges absolutely. Consequently

    T(x) <= log log x+C+131/(10 log x),     log x>=32.          (2)

To identify C, for sigma>0 use the absolutely convergent Euler expansion

    log(zeta(1+sigma)*beta(1+sigma))
       = integral_{0}^infinity exp(-sigma*u) dT(exp(u)).

Integration by parts, (2) and its analogous lower bound yield
log(1/sigma)-gamma+C+o(1) as sigma tends to zero from above: after changing
variables v=sigma*u, integral_0^infinity exp(-v) log(v) dv=-gamma, and the
bounded initial segment and O(1/u) tail contribute o(1).
On the other hand sigma*zeta(1+sigma)->1 and beta(1+sigma)->pi/4, so the
same expression is log(1/sigma)+log(pi/4)+o(1). Thus

    C=gamma+log(pi/4).                                      (3)

This use of an Abelian limit establishes a constant in an already proven
convergent expression; it does not claim an effective error from an
asymptotic formula. The effective error in (2) came from the explicit (1).

## 3. Complete prime-ideal Euler product and high powers

Let P_K(z)=product_{N(p)<=z}(1-1/N(p))^(-1) over Gaussian prime ideals.
The difference between log P_K(z) and T(z) is nonnegative and less than
4/sqrt(z). Here is a direct bound not requiring prime-ideal counts.
There are at most two Gaussian prime ideals of any given integer norm.
For n<=sqrt(z), the first omitted exponent m is >=3 and n^m>z, so the
tail for each n, counting both possible ideals, is at most 4/(3z).
There are at most sqrt(z) such n. For n>sqrt(z), sum all exponents m>=2:

    2 sum_{m>=2} 1/(m n^m) <=1/(n(n-1)).

Summing gives <=1/floor(sqrt(z))<2/sqrt(z). The total is therefore
<(4/3+2)/sqrt(z)<4/sqrt(z). This includes every high power.

For z>=23^2, factorization of rational primes gives the exact identity

    P_K(z) = 2*C_split(z)^2
                  *product_{p<=sqrt(z),p=3 mod4}(1-p^(-2))^(-1).

Retaining the five inert factors in P5 and combining (2)--(3) proves the
first part of (M). The rational upper bounds e^gamma<891/500 and pi<22/7
give c5. Every factor in exp(13.1/L+4 exp(-L/2)) decreases with L. At
L=60 its product with c5 is <3/4, and at L=48 it is <4/5, as verified by a
positive Taylor-series remainder. The unrounded expression (M) is already
valid for all L>=32.

For q_z=lcm(1,...,z), its split prime factors are exactly those in
C_split(z); this is the same deterministic normalization used by the
actual Gaussian projection in #2057.

## Scope

This is an explicit deterministic Euler-product estimate, not an exception
rate or a Boolean-correlation statement. Its role is to improve the proved
normalization in the actual-window proof. No new statistical independence
assumption is introduced.

## Independent audit appendix: elementary identification of the constant

The threshold-audit agent independently checked the convolution, partial
summation, signs of both discarded endpoint terms, and prime-ideal power
tail. The constant-identification step can be made self-contained as follows.

1. Integral comparison gives
   `1/sigma <= zeta(1+sigma) <= 1+1/sigma` for sigma>0, hence
   `sigma*zeta(1+sigma)->1`. The alternating series for the Dirichlet beta
   function has remainder at most `1/(2N+1)` uniformly for real s>=1.
   It is therefore continuous at s=1, where the arctangent series gives
   `beta(1)=pi/4`.
2. The bounded-error representation already proves
   `T(exp(u))=log(u)+C+O(1/u)` for u>=32. In its Laplace integral the
   finite initial interval contributes O(sigma), and the error tail is
   `O(sigma*integral_32^infinity exp(-sigma*u)/u du)`
   `=O(sigma*log(1/sigma))=o(1)`. Thus no Tauberian converse or effective
   prime number theorem is being assumed.
3. The identity
   `integral_0^n (1-v/n)^n log(v) dv`
   `=n/(n+1)*(log(n)-H_(n+1))`
   follows by a beta integral (or elementary integration by parts).
   Extend the integrand by zero for v>n. Its absolute value is bounded by
   `exp(-v)*abs(log(v))`, an integrable function. Dominated convergence,
   together with the definition `gamma=lim(H_n-log n)`, gives
   `integral_0^infinity exp(-v)log(v)dv=-gamma`.

An independent rational scalar replay is
`agent_threshold/verify_gaussian_mertens_independent.py`. It uses H_2048
and a rational upper bound for exp obtained from
`exp(x)<((1+x/20)/(1-x/20))^10`, rather than the root verifier's H_1000
and Taylor-tail implementation. Both validate the stated prefactor and
the 3/4 and 7/10 ceilings on their displayed domains.
