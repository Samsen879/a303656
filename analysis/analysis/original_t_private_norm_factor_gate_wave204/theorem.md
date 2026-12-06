**An exact factor-isolation test rules out two infinite families of rational parameters in the original degree-seven chart.** Every member passes the full Kummer words at \(29,37\), has an actual local ordinate at \(11\), and has square total norm over \(\mathbb Q_2\). The obstruction comes from a factor of the rational norm whose prime valuations cannot cancel against the other factors. **The original genus-16 \(T\) remains UNKNOWN.**

### Isolating the linear norm factor

Write \(k=a/b\) in lowest terms, \(b>0\), and put \(w=t^7\), where \(t=5^{10}\). For the algebra \(X^7=k\), the norm of the ordinate square candidate, multiplied by the square \(b^{34}\), is
\[
L\,M\,R,\qquad
L=wb-a,\quad
M=A^7b^{27}+a^{20}(a-b)^7,\quad
R=b^6\operatorname{Res}_X\!\left(X^7-a/b,J(X-t)\right).
\]
Here \(A=3^{540}-3^{113}+7986363\). All three factors are integers. Define the fixed integer \(\Delta=|M(w,1)R(w,1)|\). Since \(a\equiv wb\pmod L\) and \(b\) is invertible modulo \(L\), homogeneity gives the exact identity
\[
\gcd(L,MR)=\gcd(L,\Delta).
\]
Consequently, if \(D=\gcd(L,\Delta^\infty)\) is the full part of \(L>0\) supported on primes dividing \(\Delta\), then **\(L/D\) must be an integer square**. Computing \(D\) requires only gcds, with no factorization of the 7,975-bit \(\Delta\). [Resultant arithmetic](https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html#polresultant)

### Two infinite exclusions and a control

Set \(b_0=(29\cdot37)^2\). For either fixed numerator below, take
\[
b=b_0+j\bigl(128a(29\cdot37)^3\,21^2\Delta\bigr),\qquad j\ge0.
\]

| Numerator \(a\) | Shared block \(D\) | Private factor \(L/D\bmod8\) | Total norm \(LMR\bmod128\) |
|---:|---:|---:|---:|
| \(22\) | \(21\) | \(7\) | \(16\) |
| \(374\) | \(1\) | \(3\) | \(16\) |

The progression preserves the gcd with \(\Delta\), the exact valuations at the shared primes \(3,7\), and both displayed residues. It also preserves coprimality and \(v_{29}(k)=v_{37}(k)=-2\), \(v_{11}(k)=1\). Hence these are genuine degree-seven algebras, and the earlier local results apply at \(11,29,37\). The total norm is square over \(\mathbb Q_2\), while the private factor cannot be square over \(\mathbb Q\).

The same literal chart supplies a passing control for the private-factor test. With \(u=5^{35}(29\cdot37)\), \(a=22u-121\), and \(b=b_0\), the linear factor is exactly \((u-11)^2\). Its private part is square, but the full norm is still nonsquare. The test therefore gives a one-sided exclusion. It leaves parameters outside these progressions open.

### Compact inline replay

This uses the previously handed-off `rank7_theta_trace_corestriction.py` for the exact curve coefficients. No PARI or factorization is needed.

Run `python3 -B private_norm.py`. Exact native gcd and passing/failing norm controls passed. Independent review pending. Local-word inputs from #1949/#1952.
