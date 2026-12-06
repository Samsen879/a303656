# Finite exact-order correction gives uniform screen7

This is a further finite strengthening of the independently closed screen12 proof. The screen12/C100000 and screen300/C3000000 conclusions remain valid fallbacks. No parameter of the computation below grows with the target height.

## Claim and finite input

Set A=3^18 and let d range over squarefree positive integers whose prime factors are all at least7 and congruent to3 modulo4. The uniform prefix-screen coefficient is

    C_ord=sum_d 1/(phi(d)*ord_d(A)),

where the d=1 term is1. Let T be the fixed finite subset with1<d<=1,000,000. Exact computation proves

    sum_(d in T) (log A/(phi(d)*log d)-1/(phi(d)*ord_d(A)))
       > 475474428673534826426033195424 /
          79228162514264337593543950336
       >6.

The strict first inequality follows from logA>39/2 and directed lower bounds; the final rational is the sum of those lower bounds. T contains83,905 integers, of which39,321 are prime. This correction already includes d=7,11,19: their earlier three-prime correction must not be subtracted again.

The earlier exact Euler-moment certificate gives

    I=sum_(d>1)1/(phi(d)*log d)
      <=40387704093358937867790778769 /
        79228162514264337593543950336
      <51/100.

An independent mpmath.iv implementation with prime cutoff1024 and zeta truncation64 gives the separate upper bound0.509766918681...<0.51. Its final grid also has64 subdivisions per dyadic band; the independence comes from the different interval implementation, finite products and truncations, not from claiming different final grids.

For every d>1, `d | A^ord_d(A)-1` implies `1/ord_d(A)<log A/log d`. Apply this bound outside T and retain the exact order inside T. Therefore

    C_ord <=1+log A*I
             -sum_(d in T)(log A/(phi(d)*log d)-1/(phi(d)*ord_d(A)))
           <1+(99/5)*(51/100)-6
            =2549/500<21/4.

The already proved fixed-progression Mertens constant is c<4/3. Consequently

    C_ord*c <2549/375<7.

The strict margin absorbs K_raw/K->1 and the vanishing V error exactly as in the screen12 proof. Thus for all sufficiently large z a CRT screen choice exists with

    r<=7*K/sqrt(log z).

## Exact membership and order certificate

The standard-library consumer is `screen_order_correction.py`. It loops over each integer n=2,...,1,000,000 once. An Eratosthenes smallest-prime-factor sieve supplies p=spf(n), m=n/p. The integer is admitted exactly when p>=7, p=3 modulo4, m is already admitted, and p does not divide m. By induction this is precisely the required squarefree set, with no duplicates.

At a prime p, the order computation starts from p-1, whose validity is Fermat's theorem. It factors p-1 exactly and removes a prime factor q whenever `3^(18*order/q)=1 modp`. At the end it explicitly checks

    3^(18*order)=1 modp,
    3^(18*order/q)!=1 modp for every prime q dividing order.

These conditions certify the exact minimal order, not merely an exponent. For a composite squarefree n, CRT gives

    ord_n(A)=lcm(ord_m(A),ord_p(A)),
    phi(n)=phi(m)*(p-1).

All orders, exponents, factorizations and lcm operations use exact integers.

An actual negative control is p=7. Here A=1 modulo7 and the true order is1. The false candidate6 passes `A^6=1`, but fails the minimality test because `A^(6/2)=1`. Substituting6 for1 would overstate the correction by `1/6-1/36=5/36`, in the unsafe direction. The consumer checks this control explicitly. Likewise, repeating a correction term would be unsafe; enumerating each integer once prevents that error.

## Directed logarithms and subtraction direction

Let B0=2^96. The `log_interval(n)` routine proved in `EULER_MOMENT_CERTIFICATE.md` supplies an integer h with `log n<=h/B0`. It applies to arbitrary positive n through a power-of-two decomposition and48 positive atanh terms; no noninteger power or floating logarithm is called.

For each admitted d, the consumer uses the integer lower bound

    floor(39*B0^2/(2*phi(d)*h))
      -ceil(B0/(phi(d)*ord_d(A))).

Dividing this by B0 gives a lower bound for the correction term, since logA>39/2. The direction of the second rounding is essential: it is an upper bound for the subtracted exact-order contribution. Every term and the complete sum are exact integers. The finite run took2.91 seconds in this session; its clock does not enter the arithmetic.

Completeness of T is independently checked by the sieve induction and the exact count. For the mathematical lower bound, any verified finite subset would suffice, since every omitted log/order correction is positive. No estimate of the unenumerated order distribution is used.

The independent reference `order_correction_reference.py` uses a different enumeration and order algorithm: increasing-prime DFS generates the squarefree products, a complete sorted divisor list gives ord_p(3), and division by gcd(ord_p(3),18) gives ord_p(A). Its logarithms use mpmath.iv rather than the directed-integer helper. It independently found the same83,905 terms and39,321 primes, with correction interval

    [6.001331011405569514107305934576745736379,
     6.001331011405569514107305934577153997416],

which also lies strictly above6. Its full run took3.15 seconds. The recursive membership, divisor completeness, order formula and interval subtraction directions were separately audited; the reference imports none of the main consumer's sieve, order or logarithm code.

## Growth parameters

The finite-hierarchy theorem now permits the fixed height parameter C=60000 at both displayed cutoffs. With s0<591/10000, the sufficient exponent bound is

    theta<(1-delta_R)*rho+(1/2-delta_R)*(591/10000)+7/60000.

Exact fraction arithmetic gives:

| rho | R | delta_R | theta upper | gap below2/3 |
|---|---:|---:|---:|---:|
|19/20|0|67/216|1439983/2160000|17/2160000|
|951/1000|1|1813/5832|12959789/19440000|211/19440000|

Both give the eventual separation

    K_j-1 >=(1/120000)*(log N_j/loglog N_j)*sqrt(logloglog N_j).

The cutoffs are unchanged from the screen12 result; the displayed rank coefficient is stronger. The theorem remains asymptotic, with no numerical starting N and no implication for the original N0 rank7/14 cases or its native-window infinity problem.

## Reproduction

From this directory, run:

    python euler_moment_fixedpoint.py
    python screen_order_correction.py

The first command proves the moment bound from finite directed arithmetic. The second proves the fixed order correction and the rational growth margins. The weaker three-prime correction remains reproducible with `screen_constant_rational.py`.
