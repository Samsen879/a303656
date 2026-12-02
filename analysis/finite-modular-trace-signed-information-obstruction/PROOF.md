# Finite-information obstruction for signed pure Frobenius lattices

### The finite-information obstruction

Take even \(s\), \(q=1009^s\), and \(a=2^e\) with \(a^2<4q\). Put
\[
A=\begin{pmatrix}0&-q\\1&a\end{pmatrix},
\qquad G=I-\frac aq A.
\]
Then \(G\equiv I\bmod2^e\), \(\det G=1\), and \(\operatorname{tr}G=2-a^2/q\in(-2,2)\). Let \(C_s(V)\) cyclically rotate \(s\) two-dimensional blocks with \(V\) at the wrap. The two controls are \(C_s(I)\) and \(C_s(G)\), each doubled by its inverse-transpose dual. This gives semisimple rank-\(4s\) lattices preserving the same perfect symmetric form. Their normalized eigenvalues have absolute value one, and multiplying them by \(1009\) gives algebraic integers.

Their determinant polynomials are
\[
(1-2T^s+T^{2s})^2,\qquad
(1-(2-a^2/q)T^s+T^{2s})^2.
\]
For either prescribed sign the control values are \(0\) and \(a^4/q^2\). The rotation makes the first \(s-1\) traces zero in both. At multiples of \(s\), the \(SL_2\) trace recurrence gives agreement modulo \(2^{2e+v_2(2s)}\), with the first difference attaining that valuation at \(s\). Agreement of the full operators modulo \(2^e\) gives equality of the modular invariant and coinvariant modules over **every** finite-field extension through that depth. This last assertion uses the operators directly.

At \(s=8,e=39\), block elimination gives four free signed coinvariant directions in the first control and four Smith exponents equal to \(39\) in the second. Attaching the same \(T=O/2^{37}\) with Frobenius \(1\) in geometric degree 147 gives these identical arithmetic readings at depth \(39\):

| Sign | \(h_{146}\) | \(h_{148}\) | Corrected difference |
|---|---:|---:|---:|
| \(+1\) | 193 | 37 | 156 |
| \(-1\) | 157 | 1 | 156 |

More generally, the construction fits into any even determinant-one rank \(d\ge4s\) by common root-free padding. Thus coarse rank and Weil constraints, a bounded exact trace prefix, and the bounded-depth modular complex can all agree while the signed evaluations differ. This is a lower bound for that information interface. The controls are separate from the native complementary complex. On the latter, an actual corrected difference below \(m\) at depth \(37+m\) would still certify nonvanishing. The native signed question remains open. This standalone package does not use a native dimension formula or claim realizability by the actual geometric family.
