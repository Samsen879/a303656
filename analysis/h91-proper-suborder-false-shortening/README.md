# Factorization-free exact-order and false shortening diagnostic

On the frozen order-99 operand, shortening the exponent modulo \(9\) gives a false pass if the test asks only whether *some* prime preserves the value. The preserving primes are exactly the proper order-9 block
\[
D=164103042002881528216333.
\]
The literal polynomial root is at \(199\), which has exact order \(99\). **The two passes have disjoint support.** At \(199\), the original orientation gives \(z=56\). Shortening changes it to \(16\), where the polynomial is \(113\bmod199\).

### Factorization-free diagnostic

Let \(b^m=1\bmod R\), let \(a\) be a unit, and write \(X=ab^{2n}\), \(Y=ab^{2r}\). Set \(g=\gcd(m,2(n-r))\). Then
\[
\gcd(R,X-Y)=\gcd(R,b^g-1).
\]
For each divisor \(d\mid R\), the order of \(b\bmod d\) divides \(m\). It divides \(2(n-r)\) exactly when it divides \(g\). This proves the gcd identity at full prime-power depth. If \(g<m\), every agreeing prime has proper suborder. The common support of exponent agreement and a polynomial root is the single gcd \(\gcd(R,b^g-1,F(X))\). To require exact order \(m\), replace \(R\) in that gcd by the exact-order part \(E\).

For the literal \(n\), \(n\bmod99=16\) and \(n\bmod9=7\), so \(g=9\). The three gcds on the old operand are \(D\) for value agreement, \(199\) for the original root, and \(1\) for their intersection. The shortened root gcd is also \(1\). The previous shortening modulo \(33\) is a positive comparison. There \(n\bmod33=16\), \(g=99\), and the entire operand preserves the literal value.

A polynomial check can also lose information about the value itself. For the H91 reciprocal quartic \(F\), put \(T(X)=X+X^{-1}\). For units \(X,Y\),
\[
X^{-2}F(X)-Y^{-2}F(Y)
=\frac{(X-Y)(XY-1)}{XY}\bigl(T(X)+T(Y)+356\bigr).
\]
Thus identical normalized polynomial values can come from equality, inversion, or the other trace root. At prime powers the valuations of these factors add. For the actual shortening modulo \(9\), the last two factors are units on the entire operand. Even the normalized polynomial values agree only on \(D\).

A small synthetic control shows both directions of polynomial error. Take \(R=7\cdot19\), \(b=23\), \(m=9\), \(n=3\), \(r=0\), and \(a=1\). The exact-order part is \(19\) and agreement is confined to \(7\). For \(F_-(X)=(X-1)^2\), the literal root gcd is \(7\), entirely on the proper suborder, while the shortened root gcd is all of \(R\). For \(F_+(X)=X^2+X+1\), the literal root gcd is \(19\) and the shortened root gcd is \(1\).


Run `python3 -IB check.py` and `python3 -IB diagnostic.py`. All native uses are earlier audited small orders; this is not a new order closure.
