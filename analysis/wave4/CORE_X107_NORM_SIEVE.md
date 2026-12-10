# CORE-X107 — Simultaneous norm obstruction for moving powers near the target height

A303656 remains unresolved. For \(X<n\le 2X\), use the same three shifts as [X101](https://github.com/Samsen879/a303656/pull/3929) and [X104](https://github.com/Samsen879/a303656/pull/3931):
\[
s_0=3^c+5^d,\qquad s_1=3^e+5^d,\qquad s_2=3^c+5^f.
\]
Write \(A=s_0-s_1\), \(B=s_0-s_2\). Require \(AB(A-B)\ne0\) and all three shifts strictly below \(n\). The third factor imposes distinctness of the two neighboring shifts.

**Theorem.** Suppose each of the four exponents is in a list of at most \(W\) integers for the dyadic interval, with the selector free to choose the tuple and offsets for each \(n\). The number of such targets for which all three residuals are norms is
\[
O\!\left(W^4 X(\log\log X)^3/(\log X)^{3/2}\right).
\]
This bound covers integral triples with every determinant size and every Gaussian gcd. For example, require all four actual powers to be at least \(n\exp(-(\log n)^\alpha)\), where \(0\le\alpha<3/8\). The four exponent lists then have length \(O(1+(\log X)^\alpha)\) by taking logarithms, since every legal power is below \(2X\). The count is \(o(X)\), so on every fixed arithmetic progression the relative fraction of successful targets in \((X,2X]\) tends to zero. The same holds up to \(X\) by summing dyadic intervals. The count concerns a selector requiring three distinct legal norms. It also allows either one or two powers to be fixed, with list sizes multiplied in place of \(W^4\).

## Uniform sieve for one tuple

Discard tuples with any shift above \(2X\), and put \(\Delta=AB(A-B)\) for a remaining tuple. Then \(1\le|\Delta|\ll X^3\). For an inert prime \(p\ge7\) with \(p\nmid\Delta\), the shifts are distinct modulo \(p\). For each shift exactly \(p-1\) classes modulo \(p^2\) have \(v_p(n-s_i)=1\). The three sets are disjoint. Such a valuation forbids a norm since a prime \(p\equiv3\bmod4\) dividing a sum of squares divides both coordinates. Thus a triple must avoid a proportion \(g(p)=3(p-1)/p^2\) of classes modulo \(p^2\).

Here are details of the upper bound. Use the good primes up to \(y=D^\kappa\) with \(D=\lfloor X^{1/16}\rfloor\) and an absolute small positive \(\kappa\). Extend \(g\) multiplicatively to squarefree products of these primes. For such a product \(d\), let \(I_d\) indicate that each prime divisor hits its forbidden class. The CRT gives \(\sum_{X<n\le2X} I_d(n)=Xg(d)+O(d^2)\). Use weights supported on \(d\le D\) with \(\lambda_1=1\). A target avoiding all forbidden classes contributes one to \((\sum_d\lambda_d I_d(n))^2\). The resulting main quadratic form is
\[
Q=\sum_{d,e}\lambda_d\lambda_e g([d,e])=\sum_l y_l^2/h(l),\qquad
y_l=\sum_{l\mid d}g(d)\lambda_d,\quad h(p)=g(p)/(1-g(p)),
\]
where \(h\) is extended multiplicatively and \(h(1)=1\). This follows by expanding \(1/g((d,e))=\sum_{l\mid(d,e)}1/h(l)\). Set \(G=\sum_{l\le D}h(l)\) over the same squarefree support, and choose \(y_l=\mu(l)h(l)/G\). Inversion gives \(\lambda_1=1\), \(Q=1/G\) and \(|\lambda_d|\le h(d)/g(d)\le d\): in the inversion the absolute sum over multiples \(l=dk\) is bounded by \(h(d)G\). Since \([d,e]^2\le D^4\), the total CRT error is \(O(D^8)\).

To bound \(G\), give each squarefree product of good primes up to \(y\) probability proportional to \(h(l)\). Independent inclusion has probability \(g(p)\) at each prime, so \(\mathbb E\log l=\sum g(p)\log p\ll\log y\) by Chebyshev's bound and partial summation. Choose \(\kappa\) small enough for this expectation to be at most \((\log D)/2\). Markov's inequality yields \(G\ge\frac12\prod(1-g(p))^{-1}\). The Mertens estimate for primes \(3\bmod4\) gives \(\sum_{7\le p\le y,\ p\equiv3\bmod4}1/p=\frac12\log\log y+O(1)\). To remove bad primes uniformly, primes dividing \(\Delta\) up to \((\log X)^2\) have reciprocal sum at most \(\log\log\log X+O(1)\) by ordinary Mertens. Larger prime divisors contribute \(O(1/\log X)\) since \(|\Delta|\ll X^3\). Using \(-\log(1-g(p))=3/p+O(p^{-2})\) proves \(G\gg(\log X)^{3/2}/(\log\log X)^3\). Summing \(X/G+O(D^8)\) over the exponent tuples proves the theorem.

## Integral selection and an example outside both offset restrictions

For prescribed offsets \(U,V\), let \(T=\det(U,V)\ne0\), \(F=A-|U|^2\) and \(J=B-|V|^2\). In signed coordinates the only possible base point is
\[
z=(F V_y-J U_y,\ U_x J-V_x F)/(2T).
\]
Require both divisibilities by \(2T\), \(|z|^2=n-s_0\), and all three \(s_i<n\). These conditions are also sufficient by the two projection identities. The counting obstruction is already present at the level of three actual norms, before any offset rule is imposed.

For \(q\ge6\) divisible by 6, take \(n=q^2+35\) and the three points \((q,1),(3,q),(5,-q)\). Their residual shifts are \(34,26,10\), so the signed gaps are \(8,24\) from the powers \((c,d,e,f)=(2,2,0,0)\). All three residuals are strictly positive. The offsets are \(U=(3-q,q-1)\) and \(V=(5-q,-q-1)\). Their coordinate gcds are one since any common coordinate divisors divide 2 and 6 respectively. Any common Gaussian divisor divides \(V-iU=4-4i\), and \(1+i\) does not divide \(U\) because its coordinates have opposite parity. The signed determinant is \(2q^2-8q+2\asymp n\). The matrix with columns \(U,V\) has operator norm \(O(q)\), hence least singular value \(\gg q\). In particular every nonzero integer combination has length \(\gg q\), independently of its coefficients. This example illustrates the complement of the earlier offset restrictions and has growing target gaps. The theorem applies to these same four fixed exponent lists and rules out a progression selector using them even with fully adaptive independent offsets.

A direct replay checked 1,000 triples from the original three points, both oriented Cramer numerators, the determinant, and the Gaussian divisor identity. A separate exact rational check verified the weight normalization and quadratic form for primes 7, 11 and 19, with direct enumeration of the forbidden classes.
