# All deep powers at the fixed low-history primes, with exact lifting

This is a proved complete positive conductor-tail estimate. It applies
only to the fixed low-prime set, not to all primes. In particular the
certificate explicitly retains the base-3 Wieferich prime 11.

Let Y=35801 and

    P_low={2,3} union {p prime:7<=p<=Y, p=3 mod4}.

For every integer Z>=3^31 let q_Z=lcm(1,...,Z), e_p=v_p(q_Z), and
let m_low(d) count the primes p in P_low with v_p(d)>e_p. Let
D_low be the set where m_low(d)>0. Let rho(d) be the actual eventual whole-period
3/5 collision probability; all prime coordinates share the exponents.
Let w(d)=1,0,4 according as d is odd, 2 mod4, or 0 mod4. Then

    G_low(Z):=sum_d m_low(d)w(d)rho(d)/d
       <(67200 log Z+828000)/Z^2.                     (G)

For the actual shifted-correlation positive weights, separately,

    C_low(Z):=[4 sum_(d odd)m_low(d)rho(d)/d
                 +24 sum_(4|d)m_low(d)rho(d)/d]/pi^2
       <(360000 log Z+4500000)/(pi^2 Z^2).            (C)

These stronger marked-multiplicity bounds also imply the corresponding
union-indicator bounds by m_low(d)>=1 on D_low. Do not replace the
coefficient system in (G) by that in (C) without
an actual-correlation identity: they arise from different normalizations.

## 1. The finite lifting certificate and its infinite meaning

For each of the 1913 inert primes 7<=p<=35801, compute

    k_p=ord_p(3),  b_p=v_p(3^k_p-1),  c_p=p^b_p/k_p.

Trial-factor reduction of p-1 and modular exponentiation certify k_p;
testing modulo p^b and p^(b+1) certifies b_p exactly. The only row with
b_p>1 is (p,k_p,b_p)=(11,5,2). All other b_p equal one. This includes
every such prime; no probable-prime test or random sampling is used.

For odd p, the binomial theorem proves

    ord_(p^nu)(3)=k_p*p^max(0,nu-b_p)                (1)

for EVERY nu>=1. In detail, writing 3^k_p=1+p^b_p u with p not
dividing u, raising to p increases the valuation of the difference
from one by exactly one. Raising to an exponent coprime to p leaves
it unchanged. Every order modulo p^nu is a multiple of k_p, which
gives (1). Thus the finite certificate controls all the infinite deep
powers at these fixed primes.

The exact verifier additionally proves

    A=sum_p c_p/(1-p^-2)<12426,
    B=sum_p c_p*p^-2/(1-p^-2)^2<1/4,
    max_p p^b_p=35771.                               (2)

In particular e_p+1>b_p and p^(e_p+1)/c_p>3 throughout Z>=3^31.

## 2. Complete mixed cofactors, rather than isolated prime powers

Use the frozen convergent whole-cofactor function

    I(K)=sum_((m,6)=1)1/[m max(K,ord_m3)]
        <[(6/5)log K+8/5]/K, K>=3.

For p>=7, remove its full power p^nu and reduce the SAME collision
modulo p^nu and the coprime cofactor. This gives

    rho(p^nu m)<=min(1/ord_(p^nu)3,1/ord_m3).

Extending the positive cofactor sum, with no independence assertion,
costs I(p^nu/c_p). Hence the entire p>=7 marked-power part before
restoring 2 and 3 is at most

    B_low=sum_p sum_(nu>=e_p+1) p^-nu I(p^nu/c_p).

Put L=log Z. Since p^(e_p+1)>Z and
(e_p+1)log p<=L+log p, the two geometric sums give

    B_low <Z^-2 sum_p c_p *
      {[(6/5)(L+log p)+8/5]/(1-p^-2)
                   +(6/5)log p*p^-2/(1-p^-2)^2}.

Every p<=Y has log p<11, so (2) yields

    B_low <Z^-2 *[(6/5)L*12426+(74/5)*12426+(66/5)/4]. (3)

For Gaussian weights the 2-adic sum is 3 and the 3-adic geometric
sum is 3/2, so this contributes at most (9/2) B_low to (G). For
actual-correlation weights their product is 24, explaining the
different coefficient in (C).

## 3. The marked prime 2 and marked prime 3

For nu>=3, ord_(2^nu)3=2^(nu-2). The same whole-cofactor I therefore
gives a marked-2 contribution before the dyadic/3-adic prefactor of

    sum_(nu>e_2)2^-nu I(2^nu/4)
       <[(32/5)L+1088/75]/Z^2.                      (4)

This follows from the preceding geometric calculation with p=2,c=4
and log2<7/10. Its Gaussian prefactor is 4*(3/2)=6; its actual
correlation prefactor is 24*(3/2)=36.

For the marked prime 3, the eventual 3^c coordinate vanishes modulo
3^nu, while 5 has exact order 2*3^(nu-1). Thus
rho(3^nu)=1/(2*3^(nu-1)), and reduction of the same collision modulo
the remaining m still gives min(rho(3^nu),1/ord_m3). No new base-5
cofactor function is required. With p=3,c=3/2 and log3<11/10,

    sum_(nu>e_3)3^-nu I(2*3^nu/3)
       <[(81/40)L+16659/3200]/Z^2.                  (5)

The Gaussian 2-adic prefactor is 3; the actual-correlation 2-adic
prefactor is 16.

Combining (3)-(5) and rounding the two rational coefficients upward
proves (G) and (C). Every term having more than one marked deep prime
may be counted several times; positivity makes this a valid upper bound.

## 4. Finite-prefix warning and a useful continuation

The theorem concerns rho(d) for the eventual simultaneous law. The
literal finite rectangle has rho_mu(d)>=1/(L3 L5), so its untruncated
sum over every d cannot be declared convergent. For the true window,
first retain a smooth-divisor cutoff, pay the nonzero-gap rough terms
and the equal-label diagonal terms, and use the actual finite-prefix
Hilbert comparison on that truncated space.

In that space the reciprocal mass of marked low deep powers is also
small: under the complete smooth Euler weights, the event v_p>e_p
has mass factor p^(-e_p-1)<1/Z for odd p; the dyadic Gaussian event
has normalized factor (4/3)2^-e_2<8/(3Z). Thus its total marked mass
is bounded by (1914+8/3) times the complete weighted mass divided by Z.
This can be used in a finite-prefix comparison without paying the
entire smooth conductor mass for the low-prime deep-power remainder.

Run python -I -B verify_low_prime_lifting.py. The output is a finite
certificate for the fixed primes and rational coefficients. The
uniform-in-nu conclusion follows from (1), and the uniform-in-Z
conclusion follows from the complete cofactor and geometric sums.
