# CORE-X91 — Exact lcm loss and a growing moving edge block

A303656 remains unresolved. This note uses the inverse congruence of CORE-X89
([#3914](https://github.com/Samsen879/a303656/pull/3914)) at targets
\(n=1+q^2\), \(6\mid q\). Every shift is even and every target here is odd,
so no residual is zero. Work on the row \(c=1\), where the residual is
\(q^2-C_d\) with \(C_d=5^d+2\), and put \(F_d=144C_d-1\).

## Full lcm compression cannot close the row

For positive odd \(b\) and \(m\ge1\), let \(L\) be the lcm of
\(F_{b+2i}\) for \(0\le i<m\), and set
\(H=\prod_{h=1}^{m-1}(25^h-1)\). The exact identities are
\[
\gcd(F_d,F_{d+2h})=\gcd(F_d,25^h-1),
\qquad \prod_{i=0}^{m-1}F_{b+2i}\mid LH .
\]
For the first, subtract \(25^h F_d\) from \(F_{d+2h}\) and use
\(\gcd(F_d,287)=1\). For the second, set \(x_i=25^i\),
\(A=144\cdot5^b\), \(B=287\). Interpolation of the constant polynomial
1 at \(-B/A\) yields
\[
\sum_i\frac1{(Ax_i+B)\prod_{j\ne i}(x_i-x_j)}
=\frac{(-A)^{m-1}}{\prod_i(Ax_i+B)}.
\]
The part of each difference denominator coprime to 5 divides \(H\).
Indeed it is \(\prod_{h=1}^{i}(25^h-1)\prod_{h=1}^{m-1-i}(25^h-1)\)
in absolute value, and the quotient is the Gaussian binomial at 25.
Its integrality follows from the recurrence
\(G_{r,s}=G_{r-1,s-1}+25^sG_{r-1,s}\), with boundary values 1.
Multiply by \(LH\) and a sufficiently large power of 5. Every \(F_d\)
is coprime to \(5A\), giving the asserted divisibility.

For the largest legal odd \(D\) in the row, take
\(m=\lfloor(D+3)/4\rfloor\) and \(b=D-2(m-1)\). Then
\[
 L>144^m5^{m(D-2m+2)}.
\]
This follows by bounding the product below by
\(144^m5^{m(D-m+1)}\) and \(H\) above by \(5^{m(m-1)}\) (weak
inequality suffices). Thus \(\log L=\Omega(D^2)\), whereas
\(q^2<5^{D+2}+2\) and \(\log q=O(D)\). In fact even the single
condition \(F_D\mid12q-1\) is impossible: \(F_D>12\sqrt{5^{D+2}+2}\)
for \(D\ge1\). This rules out full-factor inverse congruences even
without squaring their lcm. It makes no such claim for selecting only
one exact inert prime power per cell.

## A selected-prime block at the actual edge

Fix \(k\ge1\). For each \(j=0,\ldots,k-1\), use the seed
\(d_j=2k-1-2j\). Since \(F_{d_j}\equiv3\pmod4\), choose
\(p_j\equiv3\pmod4\) with odd \(e_j=v_{p_j}(F_{d_j})\).
These primes avoid 2, 3 and 5. Put
\[
 W=\operatorname{lcm}_j p_j^{e_j+1},\quad
 T=\operatorname{lcm}(2,\operatorname{ord}_{p_j^{e_j+1}}(5):0\le j<k),
 \quad K=6W.
\]
Choose the least \(d\equiv2k-1\pmod T\) with \(d\ge k^2+3\)
and \(5^d>K^2\). Take the least positive \(q\) strictly above
\(\sqrt{C_d}\) with \(6\mid q\) and \(12q\equiv1\pmod W\).
The latter conditions form one class modulo \(K\) since
\(\gcd(72,W)=1\). Then
\[
 \sqrt{C_d}<q\le\sqrt{C_d}+K<2\sqrt{C_d}<\sqrt{C_{d+1}}.
\]
Thus \(d\) is the last legal exponent in this row, even if even
exponents are admitted. Each of the last \(k\) odd exponents is legal.
For \(f=d-2j\) we have \(F_f\equiv F_{d_j}\pmod{p_j^{e_j+1}}\).
In
\[
 144(q^2-C_f)=(12q)^2-1-F_f
\]
the first two terms together vanish modulo \(p_j^{e_j+1}\), so the
exact valuation of the positive residual is \(e_j\). The top residual
is less than \(2Kq\). Repeated primes cost only the maximum requested
exponent in \(W\).

The bounds \(W\le\prod_jF_{d_j}^2=\exp(O(k^2))\) and
\(T\le2\prod_j p_j^{e_j+1}=\exp(O(k^2))\) give
\(d\le\exp(O(k^2))\), hence \(k=\Omega(\sqrt{\log\log q})\)
along the constructed targets. The certified block grows, but
\(d\ge k^2+3\) ensures it is a vanishing fraction of the odd
exponents in the row. Other legal cells remain open.

## Exact check and a coverage boundary

For \(k=1\) take \(p=19\), \(e=1\), since \(F_1=1007=19\cdot53\).
Here \(\operatorname{ord}_{361}(5)=171\): \(5^9\equiv115=1+6\cdot19\)
modulo 361, and the order modulo 19 is 9 (check the divisors 1 and 3).
The recipe gives \(d=343\) and \(q\equiv2136\pmod{2166}\).
The adjacent odd cell \(d-2\) is also legal and its residual is
1 modulo 19. The following replay checks these residues independently of
the valuation-transfer argument and checks the lcm divisibility on five
blocks.

~~~python
from math import gcd, isqrt, lcm, prod

for D in (1, 3, 9, 21, 101):
    m = (D + 3) // 4
    F = [144 * 5**d + 287 for d in range(D - 2*(m-1), D+1, 2)]
    H = prod(25**h - 1 for h in range(1, m))
    L = lcm(*F)
    assert L*H % prod(F) == 0
    assert L > 144**m * 5**(m*(D-2*m+2))
    for i, a in enumerate(F):
        for j, b in enumerate(F[:i]):
            assert gcd(a, b) == gcd(b, 25**(i-j)-1)

p, d, K = 19, 343, 2166
assert all(p % j for j in range(2, isqrt(p) + 1))
assert p % 4 == 3 and pow(5, 9, p*p) == 115
assert pow(5, 3, p) != 1 and pow(5, 9, p) == 1
C = 5**d + 2
s = isqrt(C) + 1
q = s + (2136 - s) % K
R = q*q - C
assert q % 6 == 0 and 12*q % 361 == 1
assert 0 < R < 2*K*q and q*q < 5**(d+1) + 2
assert R % 361 == 171
assert (q*q - 5**(d-2) - 2) % 19 == 1
~~~
