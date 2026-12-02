**The raw \(+2\) problem on the entire frozen Pell-250 progression is equivalent to four explicit integral quadratic-form tests.** A voucher for any one of them recovers Gaussian coordinates by a modular inverse and a Gaussian gcd, without factoring the protected target. The equivalence is independent of the failed moving cover and of cyclotomic orders. I did not find a voucher at a protected index.

### Exact binary-form criterion

Put \(N=t+2\) and \(S=Y^2+44\) on the original progression. Then
\[
125N=S^2-1775,\qquad v_2(N)=1,\qquad \gcd(N,3\cdot5\cdot71S)=1.
\]
The integer \(N\) is a sum of two squares **if and only if** it is represented by at least one of the following forms:
\[
(a,b,c)\in\{(1,1,18),(2,1,9),(3,1,6),(4,3,5)\},\qquad
N=ax^2+bxy+cy^2.
\]
Equivalently, each form gives one square test \(4aN-71y^2=s^2\), with \(s\equiv by\pmod{2a}\).

For the forward implication, remove the maximal square from \(N\), writing \(N=d^2n\) with \(n\) squarefree. Each odd prime dividing \(n\) is \(1\bmod4\), and \(S^2\equiv25\cdot71\) shows that \(71\) is a square at that prime. Hence \(-71\) is a square there. Since \(-71\equiv1\bmod8\), CRT supplies an odd \(b_0\) with \(b_0^2\equiv-71\bmod4n\). The form
\[
\left(n,b_0,\frac{b_0^2+71}{4n}\right)
\]
represents \(N\) and has discriminant \(-71\). Choose a smallest positive value on a primitive vector, extend that vector to an integral basis, and reduce the middle coefficient by a basis shift. This gives \(|b|\le a\le c\), so \(3a^2\le71\). Enumeration gives the four forms above, up to the sign of \(b\).

For the reverse implication, divide a form voucher by \(d=\gcd(x,y)\), leaving primitive coordinates \(x_0,y_0\), and put \(w=N/(2d^2)\). The numbers \(S,y_0,a\) are units modulo \(w\). In particular, if a prime of \(w\) divided \(y_0\), the form equation would force it to divide \(x_0\). The identity
\[
(2ax_0+by_0)^2+71y_0^2=4aN/d^2
\]
therefore supplies a square root of \(-1\bmod w\):
\[
r=5(2ax_0+by_0)(S y_0)^{-1}\pmod w.
\]
A Gaussian gcd of \(w\) with \(r+i\) has norm \(w\). Multiplying by \(d(1+i)\) recovers norm \(N\). This proves sufficiency and gives exact coordinate recovery from a voucher. It does not bound the search for a voucher at the enormous frozen heights.

The off-orbit control \(Y=20001\) has the voucher
\[
2(-1721819)^2+(-1721819)(11995280)+9(11995280)^2
=1280256300828802.
\]
The recovery returns \((7750061,-34931259)\). This raw norm still fails the old moving cover at \(11\), where its valuation is two but \(2S\) is nonsquare. Thus the binary-form criterion does not inherit that chart obstruction.

The original exponent progression was unchanged. I reran its complete 47-negative verifier, and the standalone replay checks the exact \(e=73\) residue. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. The four-form equivalence applies to each literal protected N, but does not itself produce a voucher there. The displayed off-orbit certificate demonstrates exact Gaussian recovery without factoring N, not a new H91 positive.
