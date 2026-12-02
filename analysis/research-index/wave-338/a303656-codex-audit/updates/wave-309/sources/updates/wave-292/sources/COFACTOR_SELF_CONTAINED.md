# A complete explicit proof of the cofactor constant

This note closes a provenance gap in the historical package: one earlier
file referred to a root-tail note not included in its authenticated ZIP.
The present argument does not need that missing note. It proves exactly
the whole-cofactor bound used in the new theorem, from the stated public
Rosser--Schoenfeld theorem and elementary finite arithmetic.

Let P0 be 2 times the product of all primes p<=35801 with p=3 mod4.
For real t>=35801 define

    F_P(t)=sum_{(m,P0)=1, ord_m(3)<=t} 1/m.

Then

    F_P(t)<(15/37)[(297/250)log t-1/2].                    (1)

Consequently for every real K>=35801,

    I_P(K)=sum_{(m,P0)=1} 1/[m max(K,ord_m(3))]
          <(15/37)[(297/250)log K+86/125]/K.             (2)

The convention ord_1(3)=1 is used. No multiplicativity of the collision
distribution or independence of prime coordinates is assumed.

## 1. The finite integer containing the entire cofactor set

Put h=floor(t), and let n be 6 times the odd part of L3(h), where
L3(h)=lcm_{1<=r<=h}(3^r-1). Every m counted in F_P(t) divides n. Also
every prime dividing P0 divides n: this is immediate for 2 and3; for the
remaining primes their 3-orders are at most p-1<=35800<=h.

Therefore the entire finite divisor sum is bounded by the Euler product

    F_P(t)<=prod_{p|n,p not dividing P0}(1-1/p)^(-1)
           =n/[phi(n) E_low],
    E_low=2 prod_{p<=35801,p=3 mod4}(1-1/p)^(-1)>37/5.       (3)

The last strict inequality is certified by a complete elementary sieve
and exact rational multiplication over all 1914 inert primes, including3.
This Euler product bounds the set of moduli; it is not an Euler product
formula for the original label collisions.

## 2. Elementary size of n

The exact cyclotomic LCM identity and the Mobius totient bound give

    log L3(h) <= log3 * [3h^2/pi^2+h log h+(3/2)h+1/2]
                   +(3/4)h.

For h>=1000, the error ratios decrease. Using pi>157/50, log3<11/10,
log1000<7, and log6<2, direct rational arithmetic yields

    log n < (9/25)t^2.                                      (4)

Indeed it suffices to check

    (11/10)[3/(157/50)^2+7/1000+3/2000+1/2000000]
          +3/4000+2/1000000 < 9/25.

The lower range needed for monotonicity is also elementary. Take the
largest odd r<=h, so r>=999. The odd part of 3^r-1 is (3^r-1)/2. Thus
n is at least 3(3^r-1)>3^r. As log3>1 and e<3,

    log log n > log999 > 6.

For u=log t>6, (4) and log(9/25)<-1 give

    6 < log log n < 2u-1.                                 (5)

The logarithmic constants in this paragraph are certified by rational
atanh series in the companion code.

## 3. Public totient bound with its exceptional integer covered

Rosser--Schoenfeld (1962), formulas (3.41)--(3.42), imply the universal
bound for n>=3

    n/phi(n)<e^gamma log log n+2.50637/(log log n).

Using 2.51 in place of 2.50637 safely includes the exceptional integer
in their slightly sharper 5/2 version. The elementary inequality
gamma<H_1000-log1000, together with the exact finite logarithm gate,
gives e^gamma<891/500. The function

    v -> (891/500)v+(251/100)/v

is increasing for v>=6. Apply (5), then 2u-1>11:

    n/[3 phi(n)]
      <(297/500)(2u-1)+(251/300)/(2u-1)
      <(297/250)u-297/500+251/3300
      <(297/250)u-1/2.                                    (6)

This proves the numerical Euler-product bound without any unrecorded
middle-order computation. Equations (3) and (6), with 3/E_low<15/37,
prove (1).

## 4. The infinite sum and all mixed cofactors

For every positive integer k and K>0,

    1/max(K,k)=integral_K^infinity 1_{k<=t} dt/t^2.

Tonelli applies to these nonnegative terms, even before convergence has
been shown. Summing over all (m,P0)=1 gives

    I_P(K)=integral_K^infinity F_P(t) dt/t^2.

Inserting (1) and integrating log(t)/t^2 proves convergence and (2), since
297/250-1/2=86/125. The complete mixed-cofactor set has not been truncated.

Public source: https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf,
Theorems15--16, formulas3.41--3.42. The companion standard-library code
checks all finite rational gates; the infinite steps are proved above.

## 5. The complete 1/p energy component is below 1/(2Z)

Let Z be any integer with L=log Z>=40, and let Q contain qZ. The
same complete cofactor theorem gives, for every p>Z,

    I_P(p)<r0*(a log p+b)/p,
    r0=15/37, a=297/250, b=86/125.

With lambda=Z/(Z-1), ell=9999/10000 and thetaPlus=10001/10000,

    sum_(p>Z,p not dividing Q) I_P(p)/(p-1)
      <r0*lambda*(a+b/L)*sum_(p>Z) log p/p^2.

Abel summation must retain its negative lower endpoint:

    sum_(p>Z) log p/p^2
      =-theta(Z)/Z^2+2 integral_Z^infinity theta(t)/t^3 dt
      <(2*thetaPlus-ell)/Z=(10003/10000)/Z.

The ordinary theta bounds follow from the stated BMOR q=4 theorem
throughout log Z>=40, with the prime 2 included. Since log2<7/10,
Z>2^57. Hence the coefficient of 1/Z is bounded by the exact rational

    (15/37)*(2^57/(2^57-1))
       *((297/250)+(86/125)/40)*(10003/10000)
      =29085892459222467084288/59511852218824411015625 <1/2.

Thus the complete unretained-first-prime 1/p energy contribution is
strictly below 1/(2Z). All excessive powers at retained primes are still
paid separately by the proved order-contradiction union. The main gate
continues to use the more conservative 3/Z; no scalar change is made.
This establishes that payment without citing the historical missing
root-tail file.
