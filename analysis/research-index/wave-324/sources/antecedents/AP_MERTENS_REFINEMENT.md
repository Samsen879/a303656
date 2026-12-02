# A sharper explicit split-prime Euler bound from a public AP theorem

For every real Z with L=log Z>=32, the split-prime factor in the actual
Gaussian projection satisfies

    Csp(Z)^2 < (301/500)*log Z.                         (M2)

This is a deterministic Euler-product estimate. It is not an integer
exception estimate. It may replace the earlier elementary Gaussian
Mertens bound while all actual-window errors remain separately paid.

## Public input, including its unconditional range

Michael A. Bennett, Greg Martin, Kevin O'Bryant, Andrew Rechnitzer,
"Explicit bounds for primes in arithmetic progressions", Illinois Journal
of Mathematics 62 (2018), 427--532, Theorem 1.2 and equations (1.10)--(1.11),
printed page 431. Primary published PDF:
https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf

For q=4, a=1 or 3, and every real x>=8*10^9,

    |theta(x;4,a)-x/2| < x/(840*log x).                (1)

These are unconditional theorem statements. Their proof includes verified
finite-height computations of Dirichlet L zeros; (1) does not assume GRH.
We use the stated uniform constants, not sharper modulus-specific table
entries or a new numerical check of zeros.

## Partial summation with an explicit tail

Write E(x)=theta(x;4,1)-x/2 and
A1(x)=sum_{p<=x,p=1 mod4}1/p. The bound (1) implies convergence of the
constant M1 in A1(x)-(1/2)log log x. Exact partial summation gives

    A1(Z)-(1/2)log L-M1
      = E(Z)/(Z*L)
          - integral_Z^infinity E(t)*(log t+1)/(t^2*log(t)^2) dt.

In particular, for Z>=8*10^9,

    |A1(Z)-(1/2)log L-M1|
       < 1/(840*L)+3/(1680*L^2).                     (2)

The first contribution is 1/(840 L^2). The integral contributes exactly
1/(840 L)+1/(1680 L^2), since u=log t reduces it to
(1/840)*integral_L^infinity (u+1)/u^3 du.

Let K1=sum_{p=1 mod4}sum_{j>=2}1/(j p^j), which converges absolutely.
Since the finite higher-power sum is at most K1, (2) gives

    log Csp(Z) < (1/2)log L+(M1+K1)
                       +1/(840 L)+3/(1680 L^2).      (3)

The discarded higher-power tail has the favorable sign; no absolute
prime-power payment is necessary for this upper bound.

## Identify the constant, retaining a rigorous upper prefactor

Let Pi3=infinite product_{p=3 mod4}(1-p^-2). Then

    exp(2(M1+K1)) = (e^gamma*pi/8)*Pi3.               (4)

One elementary derivation is to multiply the ordinary Mertens product
with the Euler product for beta(1)=pi/4. At finite Z the exact identity is

    Csp(Z)^2 = (1/2)*product_{p<=Z}(1-1/p)^-1
                    *product_{p<=Z}(1-chi4(p)/p)^-1
                    *product_{p<=Z,p=3 mod4}(1-p^-2).

The factor 1/2 removes the rational prime 2. Equation (1), applied to
both reduced residue classes, proves convergence of the first-order
character prime sum by partial summation; all higher character powers
converge absolutely. Abelian convergence of the Euler series identifies
its limiting product with beta(1)=pi/4, which also follows from the
alternating arctangent series. Ordinary Mertens supplies the remaining
limit e^gamma log Z. Equivalently, (4) follows from the independently
proved constant-identification part of GAUSSIAN_MERTENS.md.

Retain only the five inert primes 3,7,11,19,23 in Pi3. With

    e^gamma<891/500, pi<22/7,
    product_{p in {3,7,11,19,23}}(1-p^-2)=88473600/102932291,

we get the exact rational upper prefactor

    c5=197074944/327511835.

Combining (3)--(4) proves the sharper explicit inequality

    Csp(Z)^2 < c5*L*exp(1/(420 L)+1/(280 L^2)).        (5)

For L>=32 put u=1/(420*32)+1/(280*32^2). The exponent in (5) is at most u.
The positive power series gives exp(u)<1/(1-u), and exact rational
arithmetic verifies c5/(1-u)<301/500. Also exp(32)>2^40>8*10^9,
using log 2<4/5. Thus all input domains hold, and (M2) follows.

## Independent scope check

The improvement is in an explicit finite normalization, not in an
asymptotic exception decimal. Its starting domain includes every
Z>=3^31 used in the complete mixed tail. It does not alter the physical
selector, introduce independent prime exponents, or use the pending joint
43/127 Jensen proposal. The public AP theorem is an additional analytic
input; a fallback proof using only the earlier elementary Gaussian
Mertens estimate is recorded separately.
