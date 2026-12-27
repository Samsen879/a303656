# CORE-X19 — Short exponent boxes for finite inert panels

Base: wave4/integration at 2d27d45db44132a52f0a7ca8d2ba286c2ae0a681. All assertions below concern the specified finite panel.

## 1. Avoid divisibility before lifting

Fix a finite set \(P\) of primes greater than 5, integers \(c_0,d\ge0\), and \(u,H\ge1\). Put \(m_p=\operatorname{ord}_p(3^u)\). If
\[
\sum_{p\in P}\lceil H/m_p\rceil < H,
\]
then for every \(n>3^{c_0+u(H-1)}+5^d\), some exponent pair \((c_0+uj,d)\), \(0\le j<H\), has a positive residual prime to every \(p\in P\). In fact the difference between \(H\) and the sum is a lower bound on the number of such pairs.

For each prime the equation \(3^{c_0}(3^u)^j=n-5^d\bmod p\) either has no solution or specifies exactly one class modulo \(m_p\). The sum bounds the union of the bad indices even when the orders have common factors. For any desired congruence on \(c\) modulo \(u\), take \(c_0\) in that class.

For \(P=(7,11,19,23,31)\), \(u=2\), the orders are \((3,5,9,11,15)\), and \(H=9\) gives a sum of 8. This preserves \(3^c+5^d\bmod 8\). The exponents are in \([c_0,c_0+16]\), compared with the common full period \(\operatorname{lcm}(8,p^2(p-1):p\in P)=391715009337960\). Eight candidates can genuinely fail: at \(n=66499827718\), \(c=2j,d=0\), the first eight positive residuals have respective exact valuation-one witnesses \(7,19,11,7,23,31,7,11\). At \(j=8\) the residual is prime to the panel. This demonstrates sharpness for this one-coordinate guarantee.

## 2. Repair locked first digits inside a shorter box

Let \(P\) be a finite set of inert primes greater than 5, and let \(L>0\) be divisible by both base orders modulo each \(p\in P\). One may include additional factors in \(L\) to preserve specified exponent classes. Fix \(c_0,d_0\ge0\), and put \(R_0=n-3^{c_0}-5^{d_0}\) and
\[
t_p=\min\{v_p(3^L-1),v_p(5^L-1)\}.
\]
Use \(v_p(0)=+\infty\). If \(v_p(R_0)<t_p\), that valuation is locked throughout \(c=c_0\bmod L,\ d=d_0\bmod L\). An odd such valuation rules out the entire grid. Assume all these locked valuations are even.

Let \(S=\{p\in P:v_p(R_0)\ge t_p\}\) and \(A=\prod_{p\in S,\ t_p\ {\rm odd}}p\). Choose an integer \(H\ge1\) with
\[
\sum_{p\in S}\lceil H/p\rceil <H.
\]
Such \(H\) exists if \(\sum_{p\in S}1/p<1\). For arbitrary \(S\) the CRT gives the alternative \(H=\prod_{p\in S}p\), with the same conclusion below. Then for some \(0\le h<H\) and \(0\le z<AH\), the pair
\[
(c,d)=(c_0+Lz,d_0+Lhz)
\]
has valuation \(t_p\) at each even-depth active prime and \(t_p+1\) at each odd-depth active prime. In particular a sufficient physical condition is
\[
n>3^{c_0+L(AH-1)}+5^{d_0+L(H-1)(AH-1)}.
\]
The theorem also applies with a smaller physical box whenever the chosen ray segment lies inside it.

**Proof.** Every grid change preserves the residual modulo \(p^{t_p}\). For an active \(p\), writing \(R(z)=n-3^{c_0+Lz}-5^{d_0+Lhz}\), the coefficient of \(-z\) in \(R(z)/p^{t_p}\bmod p\) is
\[
\alpha_p+h\beta_p,\qquad
\alpha_p=3^{c_0}(3^L-1)/p^{t_p},\quad
\beta_p=5^{d_0}(5^L-1)/p^{t_p}.
\]
Here the initial term is \(R_0/p^{t_p}\). At least one coefficient is a unit, so each \(p\) disallows at most one class of \(h\bmod p\). Choose \(h\) in the displayed range by the union bound or by CRT for the alternative \(H\).

For each odd-depth active prime, impose the unique class of \(z\bmod p\) making \(R(z)\equiv0\bmod p^{t_p+1}\). Combine these classes to get \(0\le z_0<A\) and write \(z=z_0+Ak\). For an even-depth active prime, \(A\) is a unit and exactly one class of \(k\bmod p\) is forbidden to obtain exact depth \(t_p\). At an odd-depth active prime, the step \(A\) has valuation 1. Modulo \(p^{t_p+2}\) one has
\[
R(z_0+Ak)\equiv R(z_0)-kp^{t_p+1}(A/p)(\alpha_p+h\beta_p).
\]
Indeed for \(x=3^L\) or \(5^L\), the binomial expansion gives \(x^A\equiv1+A(x-1)\bmod p^{t_p+2}\): the quadratic coefficient is divisible by \(p\), and terms of degree at least three already vanish. Raising these stepped bases to \(k\) and \(hk\) gives the displayed congruence. Thus exactly one class of \(k\bmod p\) is forbidden for exact depth \(t_p+1\). Choose \(0\le k<H\) by the same union bound or CRT. The inequality \(z<AH\) follows.

The depth includes all extra factors of \(p\) in the common step: \(t_p=v_p(L)+\min_{b\in\{3,5\}}v_p(b^{p-1}-1)\), by the binomial valuation identity for odd primes and the fact that the base orders divide \(p-1\). This accounts for simultaneous Wieferich behavior and divisibility of \(L\) by panel primes. For the example panel, \(L=3960\) yields depths \(1,2,1,1,1\). The bound \(H=6\) works for every active subset and \(A\le94829\). The odd locked case at 11 is real: with \(c_0=d_0=0\) and \(n\equiv13\bmod121\), all grid residuals have valuation 1 at 11. The first theorem can switch the starting exponent class.

Neither statement bounds the inert primes outside the panel. A positive residual that passes the panel can still fail the two-square criterion.

## Exact replay

~~~python
from math import lcm

P = (7, 11, 19, 23, 31)
orders = [next(j for j in range(1, p) if pow(9, j, p) == 1) for p in P]
assert orders == [3, 5, 9, 11, 15]
assert sum((8 + m) // m for m in orders) == 8
assert lcm(8, *(p*p*(p-1) for p in P)) == 391715009337960
L = lcm(8, *(p-1 for p in P))
assert L == 3960
for p, t in zip(P, (1, 2, 1, 1, 1)):
    assert all(pow(b, L, p**t) == 1 for b in (3, 5))
    assert any(pow(b, L, p**(t+1)) != 1 for b in (3, 5))
n = 66499827718
for j, p in enumerate((7, 19, 11, 7, 23, 31, 7, 11)):
    r = n - 1 - 3**(2*j)
    assert r > 0 and r % p == 0 and r % (p*p) != 0
r = n - 1 - 3**16
assert r > 0 and all(r % p for p in P)
~~~
