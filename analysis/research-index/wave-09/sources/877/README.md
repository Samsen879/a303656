The two native roundings reduce to **one mixed-radix block per cofactor**, plus one exact comparison in a single boundary class. The block has only 44 or 45 base-five digits of output, but it starts at the native scale \(5^\nu\). I did not recover either block. I proved that adding more terms to the natural geometric expansion can never certify the rounding by denominator spacing alone.

### Exact modular rounding

Keep the original \(C,K,U,W,G,\nu\) and put
\[
g=5^\nu,\quad D=5^{32}+Gr^2,\quad
N=3^K(3^U-1),\quad J=5^{U+W}-5^U,\quad
E=3^C-3^{K+U}-5^U.
\]
For \(r=46,104\), the quantity whose floor gives half the candidate slope is exactly
\[
x=\frac12+\frac{rg(N-J)}{2(Dg^2+E)}.
\]
Its leading approximation \(x_0=\tfrac12+rN/(2Dg)\) lies strictly above it. The native inequalities give
\[
0<2D(x_0-x)
< r5^{16}\left((9/10)^C+5^{-C/4}\right)
<2^{50-C/10}<1.
\]
This follows by expanding the difference once, bounding \(N,E<3^C\), and using \(Dg^2>5^C\) and \(4(U+W)<C\).

For any desired modulus \(m\), define
\[
a=\left\lfloor\frac{rN\bmod(2Dmg)}{g}\right\rfloor,\qquad
(q,b)=\operatorname{divmod}(a+D,2D).
\]
Then \(q\equiv\lfloor x_0\rfloor\bmod m\). If \(b\ne0\), the leading floor is at least \(1/(2D)\) below \(x_0\), so **\(\lfloor x\rfloor\equiv q\bmod m\)**. If \(b=0\), write \(v=rN\bmod g\). Decrement \(q\) exactly when
\[
\boxed{v(Dg^2+E)<r(NE+JDg^2).}
\]
Equality gives no decrement. The comparison is unnecessary whenever \(v/g\ge2^{50-C/10}\).

For a first native veto, take \(m=25\cdot103\cdot131\cdot151=50{,}936{,}075\). Accept a floor residue \(q\) only if \(s=2q\bmod m\) passes exact depth one modulo \(25\) and the three zero marks:

| \(r\) | Allowed \(s\bmod103\) | Allowed \(s\bmod131\) | Allowed \(s\bmod151\) | Allowed \(q\bmod m\) | Digits to store \(a\) in base five |
|---:|---|---|---|---:|---:|
| 46 | 27, 76 | 36, 95 | 16, 135 | 64 | 44 |
| 104 | 2, 4, 99, 101 | 9, 122 | 17, 44, 107, 134 | 256 | 45 |

In the boundary class \(b=0\), **at most one** of \(q,q-1\) can pass. For \(r=46\) this follows already at \(103\), and for \(r=104\) at \(131\), since the listed slope set has no two entries differing by \(2\) modulo that prime. Thus a recovered block can often veto the slope without examining the correction. A passing residue would still require the same exact slope, quotient, other three marks, depth-one lift, and ordinary-height test.

### Why more geometric terms do not close the gap

Consider the natural truncation with the exact numerator
\[
x_j=\frac12+\frac{r(N-J)}{2Dg}
       \sum_{i=0}^{j}\left(-\frac{E}{Dg^2}\right)^i.
\]
The native residues give \(v_5(E)=4\) and \(5\nmid rD(N-J)\). The summands have strictly decreasing \(5\)-adic valuations, so the **reduced** denominator of \(x_j\) is divisible by \(5^{(2j+1)\nu-4j}\). If that denominator is \(d_j\), the exact geometric remainder gives
\[
d_j|x-x_j|
\ \ge\
\frac{r(N-J)E}{2D(Dg^2+E)}
\left(\frac{E}{625D}\right)^j
>1
\qquad(j\ge0).
\]
For the final inequality, \(E>3^C/2\), \(N-J>3^{K+U}/2\), \(K+U>4C/5\), \(Dg^2+E<4\cdot5^C\), and \(D<2^{78}\). The replay verifies the exponent inequalities behind these bounds. Thus the error exceeds even the reciprocal of the reduced denominator at every order. This rules out a spacing-only certificate from these truncations. It leaves open a bound on the distance to an integer for the **actual** truncation residue.

The direct way to obtain \(a\) is modular exponentiation modulo \(2Dmg\). It avoids forming the full power \(3^K\), but the modulus alone has over \(2\cdot10^{22}\) bits. The small output size therefore does not make this implementation feasible. The missing computation is extraction of the actual mixed-radix block, or a proof that its value avoids the finite allowed set.

### Standalone replay

This regenerates the native veto tables without giant powers and checks both outcomes of the exact boundary comparison.


Run `python -I -S check.py`. Neither native block was extracted or evaluated; there is no new native veto. The result identifies the exact finite predicate, exceptional comparison and the lower bound on reciprocal-spacing truncation error.
