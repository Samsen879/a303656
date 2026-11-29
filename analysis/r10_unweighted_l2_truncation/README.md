# Uniform L² truncation for actual two-square indicators

Let (A,B) be (3,5) or (7,13), L=log X, and X<n<=2X. Define b(u) as the actual two-square indicator for u>=0 and zero for u<0. Count each nonnegative exponent pair in T(n)=sum b(n-A^c-B^d), including coincident label values. For u>0 with b(u)=1 let m(u)=prod_{p=3 mod 4}p^{v_p(u)/2}. Define b_H(u)=b(u)1_{m(u)<=H}, keep b_H(0)=1, and use the same labels to obtain T_H. Let P_Q be actual conditional expectation on residues mod Q under the uniform distribution on this integer interval.

Fix 0<delta<1/2. For all sufficiently large X and all H>=1, Q>=1 simultaneously,
```
||(I-P_Q)(T-T_H)||_2² <= ||T-T_H||_2² <= E(T²-T_H²)
                        <= C L³ (eta(H) + L X^(-delta)),
eta(H) = sum_{m>H, all p|m inert} gamma(m)/m²,
gamma(m) = prod_{p|m, p=3 mod 4}(1+2/p).
```
Here norms are normalized by X, and C can depend on A,B,delta only. In particular H may tend to infinity arbitrarily slowly, Q is unrestricted, and the normalized error tends to zero. This is not a claim of variance monotonicity, cancellation along a growing residue chain, or asymptotics for real two-point correlations.

## Proof

1. **Uniform affine upper bound.** Let m>=1, h!=0. At each inert prime p not dividing mh the roots of r and m²r+h are disjoint mod p, with unit linear coefficients. To test that both have even p-adic valuation, exclude the residues of exact valuation 2j-1 modulo p^{2j}, for each j>=1. All excluded levels at a prime are disjoint. The allowed density at level 2j is theta_p(2j)=(p-1+2p^{-2j})/(p+1), and odd levels have the same value as the preceding even levels. Apply the prime-power Selberg upper sieve in [Nowak, Lemma 1](https://emis.de/ft/23138): its denominator V(Y) for all inert primes has nonnegative multiplicative coefficients with local increments theta_p(2j)^(-1)-theta_p(2j-2)^(-1) at p^{2j}. The total local mass is (p+1)/(p-1). Its Dirichlet series at s>0 is asymptotic to 1/(pi s) as s decreases to zero: divide by prod_{p inert}(1-p^{-1-2s})^{-2}; the residual factors are 1+O(p^{-2}) uniformly near zero and at zero equal 1-p^{-2}. The Euler identity
```
prod_{p inert}(1-p^{-z})^{-2}
 = zeta(z)(1-2^{-z})/L(z,chi_4) * prod_{p inert}(1-p^{-2z})^{-1}
```
with z=1+2s, L(1,chi_4)=pi/4 gives the constant. The nonnegative Tauberian statement [Nowak, Lemma 2](https://emis.de/ft/23138) in these variables is: if sum a_d d^{-s} ~ A/s, then sum_{d<=Y}a_d ~ A log Y. Thus V(Y) ~ log Y/pi. Deleting the p dividing mh multiplies its upper comparison by at most prod_{p|mh, inert}(p+1)/(p-1), by convolution with omitted nonnegative local coefficients. This is O(gamma(m)gamma(h)) because the ratio to prod(1+2/p) is a convergent Euler product. Consequently the sieve at Y=sqrt(Z)/log Z bounds sum_{1<=r<=Z} b(r)b(m²r+h) by C gamma(m)gamma(h) Z/log Z, for a threshold on Z independent of m,h. If m²r+h=0, count its at most one endpoint separately; it also satisfies the sieve as zero falls in no finite odd-valuation exclusion.

2. **Label-shift average.** Truncate both exponents at the last powers <=2X. There are O(L²) labels and comparable lengths on both axes. For two unequal label values s,t expand gamma(s-t)=sum_{d|s-t}2^{omega(d)}/d over squarefree inert d. The finite primes dividing A can be removed at a fixed multiplicative cost. For (d,A)=1, fixing three exponents restricts the fourth to at most one residue class mod ord_d(A). The average is bounded by a constant times
```
sum_d 2^{omega(d)}/(d ord_d(A)) + L^{-1} sum_{d<=4X}2^{omega(d)}/d.
```
For the first sum, the terms with ord_d(A)<=T are supported on primes dividing prod_{j<=T}(A^j-1). Its logarithm is O_A(T²), so these weighted terms without the order denominator sum to O_A(log²(2T)). Indeed split the product at a constant multiple of T², apply the elementary Mertens upper bound to the small primes, and bound the sum of reciprocals of the remaining prime divisors by their count divided by the split point. Dyadic summation gives convergence. For the second sum use Rankin at epsilon=1/log(4X) and
```
prod_{p inert}(1+2p^{-1-epsilon})
 <= prod_{p inert}(1-p^{-1-epsilon})^{-2}
 = O(zeta(1+epsilon)).
```
The last bound follows from the Euler identity above; it is a constant-factor comparison, not a termwise upper bound by zeta. This proves average O(1) with coincident label values excluded.

3. **Sum the lost pairs.** Since indicators are nonnegative, the difference T²-T_H² is bounded by twice the count of ordered pairs where one positive residual is lost. Write that residual as m²r for its canonical m>H. For unequal shifts and m<=X^delta use Step 1 with Z=2X/m², log Z comparable to L, and Step 2; the total count is O(X L³ eta(H)). For m>X^delta ignore arithmetic and count positive multiples, at most sum 2X/m² = O(X^{1-delta}) per pair, giving O(L^4 X^{1-delta}). For equal label values there are O(L³) pairs (fix three exponents); sum losses for small m using the one-point Landau upper bound for b(r), O(X L^(5/2) eta(H)), and the same crude multiples bound for large m. Zero residuals are never lost. If paired with a lost positive residual, the zero restricts to one n per pair and contributes at most O(L^4) in total, absorbed in the stated error. Divide by X. The first two inequalities now follow by orthogonal projection and 0<=T_H<=T. Finally eta(H)->0 by absolute convergence from the inert Euler product, or gamma(m)=O_epsilon(m^epsilon).

## Actual countercontrols
Run `python3 verify.py`. It independently enumerates the real two-square indicators and their exact residue-fibre variances for both base pairs. It shows that V_Q(T_H) can be larger than V_Q(T) despite T_H<=T; the theorem only bounds the norm of their difference. It also checks the unrestricted-Q boundary with actual residue fibres of size one.
