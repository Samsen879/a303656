**An infinite family of primitive residual norms is excluded at every positive pole depth.** The fundamental negative-Pell coefficients are \(1\) and \(13\). The second coefficient distinguishes this family from the doubly near-square construction. An infinite subfamily also passes all six original finite mark projections with the same native cofactor and formal depth.

### A short certificate for the fundamental coefficient

Let \(D>1\) be an odd nonsquare. If \(x^2-Dy^2=-1\) has a positive solution with \(y<4D-3\), that solution is fundamental in \(\mathbb Z[\sqrt D]\). Indeed, if \(\epsilon=u+v\sqrt D\) is the least positive norm-\(-1\) unit greater than \(1\), every such unit is an odd power of \(\epsilon\). To see this, divide by a power of \(\epsilon\) to put the quotient in \([1,\epsilon)\). A nonidentity quotient of norm \(-1\) contradicts minimality directly. A quotient of norm \(+1\) does so after dividing \(\epsilon\) by it. The coefficient of \(\sqrt D\) in \(\epsilon^3\) is
\[
v(3u^2+Dv^2)=v(4Dv^2-3)\ge 4D-3.
\]
The coefficient increases with the positive unit. This test certifies the fundamental coefficient from a single short solution, without factoring \(D\) or computing a continued fraction.

### An infinite family with coefficient \(13\)

Define \(c_j,a_j\) by
\[
c_j+13a_j\sqrt5=(408+182\sqrt5)(9+4\sqrt5)^{70j},
\qquad B_j=a_j^2+1,\qquad j\ge0.
\]
The step is \(1\) modulo \(65\) in \(\mathbb Z[\sqrt5]\), and it preserves parity. Thus \(a_j\) is a positive even integer with \(a_j\equiv14\pmod5\). The \(B_j\) grow strictly, are primitive Gaussian norms, and satisfy \(B_j\equiv2\pmod5\). Taking norms gives
\[
c_j^2-5B_j\,13^2=-1.
\]
The fundamental coefficients for \(D=B_j\) and \(D=5B_j\) are respectively \(1\) and \(13\), by the short certificate. In particular, \(5B_j-1\) cannot be a square.

The pole equation \(1+s^2=5^m B_j\) uses the first Pell equation when \(m\) is even and the second when \(m\) is odd. Here is a self-contained exclusion for both parities.

- **Odd \(m\).** Every negative-Pell solution for \(5B_j\) has its coefficient divisible by \(13\), since every power of \(c_j+13\sqrt{5B_j}\) does. The required coefficient \(5^{(m-1)/2}\) is impossible.
- **Positive even \(m\).** Write \(a=a_j\), \(D=B_j\), and \(\epsilon=a+\sqrt D\). In \(\mathbb F_{25}=\mathbb F_5(\sqrt D)\), the ratio \(\epsilon/\bar\epsilon\) has trace \(4=-1\) and norm \(1\), hence order \(3\). Therefore a coefficient of \(\epsilon^b\) divisible by \(5\) requires \(3\mid b\). The coefficient of \(\epsilon^3\), namely \(4a^2+1\), then divides the coefficient of \(\epsilon^b\) by the difference-of-powers identity. But \(4a^2+1\) cannot be a power of \(5\). It is \(1\bmod16\), so any such power would itself be a square, whereas \(4a^2<4a^2+1<(2a+1)^2\).

Thus the exclusion holds at every positive depth and for every cofactor and height in this chart.

### Native six-mark control

For every \(j\equiv57\pmod{12480}\), take the formal depth \(m=146496\) and native factor \(p=2\cdot5^\nu\). The following pairs \((s,k)\) match \(1+s^2\) to \(5^m B_j\) and pass the literal quotient and normalized target reads at the six marked moduli.

| Modulus | \((s,k)\) | \(1+s^2\bmod\) modulus | \(N\bmod\) modulus |
|---:|---:|---:|---:|
| 64 | \((2,0)\) | 5 | 16 |
| 27 | \((5,0)\) | 26 | 2 |
| 103 | \((26,55)\) | 59 | 0 |
| 127 | \((57,26)\) | 75 | 73 |
| 131 | \((35,119)\) | 47 | 0 |
| 151 | \((15,75)\) | 75 | 0 |

These are simultaneous finite projections, with one common residue pair available by CRT. The Pell proof rules out any integer \(s\) realizing the prescribed norm and depth. This control makes no claim about other residual norms or other charts.


Run `python -I -S check.py`. The same finite marks can hold jointly even though the norm equation excludes this entire parameter family at positive depth. This is not a native ordinary-height witness.
