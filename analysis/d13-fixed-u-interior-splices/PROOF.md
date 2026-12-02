# Two empty internal fixed-U D=13 height arcs

Use the same frozen \(B=3^{92378}, C=3^{22610}\),
\(A=(B-C)/2, S=(B+C)/2\).
A native integer point has positive \(a,b,d,t\), \(ab=A,\ dt=S\),
original \(3-2i\) Gaussian direction and readings
\[
 L=b-13a,\quad R=t-13d,\quad M=b+13a,\quad N=t+13d.
\]
At the exact ordinary-height trace \(U\),
\[
 \sigma=26(U-B)=L^2+R^2,\qquad
 M^2-L^2=52A,\quad N^2-R^2=52S,\quad M,N>0.
\]

## A four-channel progression covering every native phase

Put \(g=3^{22610}\), \(A_0=A/g\), \(S_0=S/g\).
Both \(A_0,S_0\) are units mod 3. The literal 3-head gives
\(\sigma\equiv1\bmod3\), so exactly one of \(L,R\) is a unit mod 3.
On that axis exactly one original factor is divisible by \(g\) and
the other is a unit. On the other axis both original factors are
divisible by 3. Thus the squared unit reading is \(\sigma\bmod9\).

Let \(\rho\) run over the two roots of \(\rho^2=\sigma\bmod9\).
Every integer point occurs in exactly one of the following channels
for its actual \(g\)-divisible factor:
\[
\begin{array}{c|rrrr}
 x & a&b&d&t\\\hline
 x/g\bmod9
 &A_0/\rho&-13A_0/\rho&S_0/\rho&-13S_0/\rho
\end{array}
\]
For example, if \(a\) is the high factor then \(L\equiv b=\rho\bmod9\)
and \(a/g\equiv A_0/b\bmod9\). If \(b\) is the high factor then
\(L\equiv-13a\bmod9\), giving the other expression. The plus-axis
formulas follow from the same argument with \(R\).
The other axis has no factor divisible by \(g\). Thus this covering
requires no choice of interior depth, dyadic phase, or reciprocal
factor orientation.

## Exact sweep on an interior real interval

Restrict \(L\) to a negative closed integer interval
\([l,h]\subset(-\sqrt{\sigma},0)\), and fix one sign of \(R\).
On this real arc recover \(M=\sqrt{L^2+52A}\),
\(R=\pm\sqrt{\sigma-L^2}\) and \(N=\sqrt{R^2+52S}\).
The exact positive real factors are
\[
 (a,b,d,t)=((M-L)/26,(M+L)/2,(N-R)/26,(N+R)/2).
\]
For either sign, \(R\) is monotone in \(L\) on the arc.
The other coordinate functions are monotone in \(L\) or \(R\)
respectively: \(a,d\) decrease and \(b,t\) increase in their
corresponding signed reading. This follows directly from the positive
root formulas and \(|L|<M, |R|<N\).

Use integer lower and upper square-root brackets at the two endpoints
to enclose each projected factor interval outward. Enumerate its
progressions of period \(9g\). Extra candidates due to outward
rounding are removed exactly. For an \(a\)-candidate \(x\), for
example, the signed reading is \(L=(A-13x^2)/x\); membership is an
integer cross comparison against \(l,h\). For a \(d\)-candidate it
is \(R=(S-13x^2)/x\); enforce its sign and compare its square with
\(\sigma-l^2,\sigma-h^2\) using integer cross products.
The two complementary-factor channels are identical with their
corresponding rational reading. Thus the reported progression
catalogues contain exactly the grid points on each real arc, before
any divisor check.

For each candidate use exact division by its own axis product.
If it divides, the signed difference of that axis is now an integer.
The other difference must be an integer square root by
\(L^2+R^2=\sigma\). Its sign is fixed by the interval.
If it is a square, check the positive sum root, the four exact
integer factors, the original Gaussian integrality and height.
This is an exact decision algorithm for a finite progression
catalogue. The two certified arcs below end earlier, at the
divisibility or complementary square test.

## Two actual closed arcs

Write \(a_1,b_1\) for the native minus factors at tag 1694572635
and \(a_2,b_2\) for those at tag 337744603, from the pinned input.
For target \(U_1\) take center
\[
 L_{c1}=\frac{3877b_2}{3673}-13\frac{3673a_2}{3877}.
\]
For target \(U_2\) take
\[
 L_{c2}=\frac{8209b_1}{7753}-13\frac{7753a_1}{8209}.
\]
Both transfers are exact integer divisor exchanges. The old factors
are reconstructed, each transfer division is checked, and the new
pair's product is exactly \(A\).

The two excluded intervals are
\[
 [L_{c1}-9g,L_{c1}+9g],\qquad
 [L_{c2}-9g,L_{c2}+9g]
\]
at \(U_1,U_2\) respectively, with **both real signs of \(R\)** and
**all native phases** included in each. The two intervals are wholly
inside the ordinary-height locus. Their squared readings have
\(L^2/\sigma\) in
\([0.055134,0.055135)\) and \([0.784391,0.784392)\), respectively.
The replay further proves, in the \(L^2\) coordinate, that every point
of each interval has distance greater than \(\sigma/100\) from all
of \(0,\sigma,L_{\rm old}^2,R_{\rm old}^2,R_{\rm old}^2+52C\).
These are the two balance endpoints, the central jump, and the
lower- and upper-sum reflection landmarks.

| Target tag | Sign of R | Catalogue sizes (a,b,d,t) |
|---|---:|---|
| 1694572635 | - | (1,2,0,0) |
| 1694572635 | + | (1,2,0,1) |
| 337744603 | - | (1,1,1,3) |
| 337744603 | + | (1,1,0,5) |

Only the literal center's factor divides its axis product in each
catalogue. At the first center the complementary radicand
\(\sigma-L_{c1}^2\) has 3-adic valuation 2 and unit part 1 mod 3,
but is 7 mod 11, a nonsquare. At the second center the radicand has
valuation 3 at 3 and is 6 mod 7. Neither sign of the complementary
reading can be an integer. These are exclusions of the complete
specified intervals, not estimates on their populations.

## Reproducibility and scope

The verifier reconstructs the two original seven-row integers.
It verifies ordinary height, both heads, both signed Gaussian
product identities and their difference, all 49 exact valuations,
and all 42 inert tests. It reconstructs and hashes both exact
intervals and all terminal catalogues; the optional flag
--ledger prints exact signed endpoints and terminal records in
hexadecimal so that rejected candidates can be inspected.
The result covers these two intervals at their exact frozen U values.
It yields no new native integer point and leaves other height
intervals open.
