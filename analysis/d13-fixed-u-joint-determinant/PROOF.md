# A joint determinant across addresses at fixed D=13 U

This theorem uses the native \(3-2i\) direction, positive integer
\(a,b,d,t\) with \(ab=A,dt=S\), and ordinary height
\(B<U\le V=\lfloor\sqrt{2B^2+25}\rfloor\). Here
\(B=3^{92378}, C=3^{22610}, A=(B-C)/2, S=(B+C)/2\).
The transformed Gaussian corners are
\[
 L+iR=(b-13a)+i(t-13d),\qquad
 M+iN=(b+13a)+i(t+13d).
\]
The common circle parameter satisfies
\[
 L^2+R^2=\sigma=26(U-B),\quad M^2-L^2=\alpha=52A,\quad
 N^2-R^2=\beta=52S,\quad M,N>0.
\]
All four readings are even because they come from multiplying integral
Gaussian corners by \(6+4i\). Since \(V<3B/2\) and \(B>2C\),
one has \(0<\sigma\le\min(\alpha,\beta)\).

## Integer determinant and its cross-address divisor

For five observations at the same \(U\), let \(D\) be the determinant of
the five rows \((1,L,R,M,N)\). Set
\[
 e(U)=7+v_{13}(U-B)+v_{13}(U+B)+v_{13}(U-C)+v_{13}(U+C).
\]
Then
\[
 D\equiv0\pmod{16\cdot 13^{e(U)}}.
\]
This holds regardless of the five points' Gaussian allocation or
13-adic address, and regardless of their real signs.

For the 13-part let \(p=13\), choose \(i\in\mathbb Z_p\) with
\(i^2=-1,\ i\equiv5\bmod p\). Since \(S\) is a unit, \(t\) is a unit.
Native integrality gives \(3L+2R=0\bmod p\), and the real-linear axis
relations give \(R\equiv t\) and \(L\equiv b\). It follows that \(L\)
is a unit and \(R\equiv5L,\ M\equiv L,\ N\equiv R\bmod p\).
In the norm roots take the square root congruent to 1 mod \(p\).
All four columns \(L,M,R/i,N/i\) can then be written as values of
\[
 F(d,L)=L\sqrt{1+d/L^2},\qquad
 d\in(d_0,d_1,d_2,d_3)=(0,\alpha,-\sigma,-(\sigma+\beta)).
\]
This column normalization preserves \(D\): one swap and the two factors
\(i^{-1}\) have product 1. Each \(d_j\) lies in \(p\mathbb Z_p\).
The coefficients \(\binom{1/2}{m}\) are p-adic integers. For \(m\ge1\)
they are signed Catalan integers divided by \(2^{2m-1}\).
Taking Newton divided differences in the \(d\) arguments extracts the
Vandermonde factor \(\prod_{i<j}(d_j-d_i)\) from the determinant.
The divided differences are p-adic integral, as the divided
differences of each monomial are integer polynomials in the nodes
and the series converges. The six differences are, up to sign,
\[
 \alpha,\ \beta,\ 26(U-B),\ 26(U+C),\ 26(U-C),\ 26(U+B).
\]
Since \(v_p(A)=1,\ v_p(S)=0\), their valuations sum to \(e(U)\).
In fact the quotient by the signed Vandermonde reduces mod \(p\) to
\[
 -\frac1{256}\det(1,L,L^{-1},L^{-3},L^{-5}) .
\]
Indeed the first four divided-difference columns reduce to
\(L,\tfrac12 L^{-1},-\tfrac18 L^{-3},\tfrac1{16}L^{-5}\).
This digit does not require all the observations to share any address.
Finally the four even columns give the independent factor 16.

## Nonzero real determinant and the five-point gap

Fix the real signs of \(L,R\), and choose the half with either
\(|L|\le |R|\) or \(|R|\le |L|\). Use the smaller coordinate magnitude
\(s\) as clock. Distinct native axis pairs on this chart have distinct
clocks, since the four readings are determined by the squares and
the signs. Zero and tied magnitudes may be included in both neighboring
charts, which is harmless for an upper count.

First, five distinct clocks give \(D\ne0\). With \(x=L^2\), the four
coordinate functions up to fixed signs are square roots of the distances
to the distinct shifts \(0,\sigma,-\alpha,\sigma+\beta\).
On the open interval \(0<x<\sigma\), the derivatives of orders
\(j=1,\ldots,m\) of \(g_i(x)=|x-u_i|^{1/2}\) are
\((\tfrac12)_j g_i(x)/(x-u_i)^j\), with a falling factorial.
The Wronskian of any initial list \(1,g_1,\ldots,g_m\) is nonzero:
after removing the constant column its remaining determinant is
a Vandermonde in the distinct \(1/(x-u_i)\) times nonzero factors.
The complete sequence of nonvanishing Wronskians gives the zero bound
\(m\) for a nonzero linear combination of \(m+1\) functions.
For clarity, this follows inductively by dividing by the nonvanishing
first function and differentiating, using
\[
 W((f_2/f_1)',\ldots,(f_n/f_1)')=W(f_1,\ldots,f_n)/f_1^n
\]
and Rolle's theorem. In the starting list whose first function is 1,
Rolle also applies to zeros at the closed endpoints, since all original
functions are continuous there and the derivative's resulting zeros
are interior. This proves nonvanishing of the five-observation
determinant on either chart, including its endpoints.

For an upper bound let \(P=\sqrt{\sigma}\) and use \(s/P\) to normalize
the chart to \([0,1/\sqrt2]\). Up to signs and permutation its actual
coordinate columns are \(s\) and \(P f(s/P)\) with the three functions
\[
 \sqrt{1-x^2},\qquad \sqrt{\alpha/\sigma+x^2},\qquad
 \sqrt{1+\beta/\sigma-x^2},
\]
interchanging \(\alpha,\beta\) for the other half. All are of the form
\(f(x)=\sqrt{c+\varepsilon x^2}\), \(c\ge1,\ \varepsilon=\pm1\).
Put \(w=c+\varepsilon x^2\). On this interval
\(w\ge1/2,\ c/w\le2,\ x^2/w\le1\).
Their derivative bounds of orders 2, 3, 4 are
\[
 |f''|\le2\sqrt2<3,\quad |f'''|\le12,\quad
 |f''''|\le72\sqrt2<102.
\]
These follow by differentiating \(f''=\varepsilon c w^{-3/2}\).
Newton divided differences in the actual clocks \(s_i\) extract
\(\prod_{i<j}(s_j-s_i)\) from the five-row determinant. The first two
columns \(1,s\) leave a three-by-three matrix with row orders 2, 3, 4.
Each row order \(j\) is bounded entrywise by
\(P^{1-j}\sup|f^{(j)}|/j!\) by the real divided-difference mean-value
formula. If \(h=\max(s_i)-\min(s_i)\), expansion of the remaining
determinant yields
\[
 |D|<80 h^{10}/\sigma^3.
\]
Consequently five distinct native pairs on one real chart must span
\(5h^{10}>13^{e(U)}\sigma^3\).

Equivalently define the integer
\[
 H=\left\lfloor(13^{e(U)}\sigma^3/5)^{1/10}\right\rfloor+1.
\]
A certified projected width \(W\) in a real height box on the chart
contains at most \(4(\lfloor W/H\rfloor+1)\) pairs, by splitting the
sorted clocks into four subsequences. In particular a width below
\(H\) contains at most four across *all* the local stock and address
blocks in that chart. For the whole real domain use
\(32(\lfloor\lfloor\sqrt{\sigma/2}\rfloor/H\rfloor+1)\), by adding
the eight bounds. This is \(O(\sigma^{1/5})\), compared in the same
scale with the one-circle \(O(\sigma^{1/3})\) bound. It does not
supply uniqueness or exhaust the integer pairs.

## Frozen controls

The verifier reconstructs both original seven-row axes and checks
ordinary height and both heads, the two signed Gaussian product
identities and their difference, all 49 exact valuations, and all
42 inert tests. The values of \(e(U)\) are 9 at tag 1694572635 and
7 at 337744603. Each whole-domain count bound has 8,816 decimal
digits, with exact integer hashes emitted by the verifier.
The real determinant is independently enclosed with exact rational
bounds at five specified normalized clocks in each chart.
Five chosen local distinct base addresses give a nonzero
Vandermonde quotient digit 6 at both frozen \(U\)'s. This checks the
cross-address divisor against exact local squares and certifies that
its 13-valuation cannot be increased using just those native local
equations. These real and local determinant controls are separate
from the two actual integer fixtures. The remaining wide-box
integer locus is undetermined.
