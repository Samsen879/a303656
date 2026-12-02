# A high-quotient divisor exclusion inside the literal D=13 bridge

Retain the original frozen dimensions
\(B=3^{92378}, C=3^{22610}, A=(B-C)/2, S=(B+C)/2\).
Write \(g=3^{22610}, N_0=S/g=(3^{69768}+1)/2\) and \(H=3^{34884}\).
This certificate concerns the positive-\(R\), high-\(t\) channel,
so \(t=gk\). Every literal native solution of this channel requires
\(k\mid N_0\) and \(d=N_0/k\).

Use \(U\) at real seven-row tag 1694572635. The center \(K\) is the
odd transported wheel control from the preceding quotient proof:
\(K=k_{\rm old}+985P\), \(P=81\cdot11\cdot23\cdot29\cdot31\).
It is read from the actual frozen bridge receipt, with the original
\(t\)-address and exact \(S\bmod t\) checked by their hashes.
The transported \(t=gK\) and its local complement match the genuine
target's positive factors modulo \(256\cdot13\). Its exact remainder
in \(N_0/K\) is nonzero. This is the actual large-quotient control,
not a point selected near a small-quotient center.

## A degree-three exclusion, independent of the search procedure

Set \(X=2^{5500}\) and write \(k=K+x\).
The included primitive-root test uses a literal integer cubic
\(F\) with these exact properties:
\[
 F(-K)\equiv0\bmod N_0,\qquad
 \sum_{i=0}^3 |F_i|X^i < K-X .
\]
If \(k=K+x\mid N_0\), polynomial substitution gives
\(F(x)\equiv F(-K)\equiv0\bmod k\).
For \(|x|\le X\) its absolute value is less than \(k\),
so in fact \(F(x)=0\) in \(\mathbb Z\).
Divide out the coefficient content, which preserves the integer
zero set. Its reduction mod 13 is
\[
   9x^3+7x^2+12 .
\]
The verifier evaluates all 13 residues. None is a root. Thus the
interval \([K-X,K+X]\) has no positive integer divisor of \(N_0\).

The polynomial was found by exact fixed-dimensional integer
lattice reduction, using the coefficient-scaled basis of
\(N_0,(K+x),x(K+x),x^2(K+x)\). The checker does not run or trust
the reducer. It verifies the displayed modular relation by Horner
evaluation at \(-K\), the strict coefficient inequality and the
terminal complete residue control. The terminal check is on a
forced cubic, not a new wheel restriction on \(k\).

## Ordinary height and the large-quotient region

To stay inside the old bridge, use the one-sided interval
\([K,K+X]\). In the real positive-\(R\) component the exact
ordinary-height clock is
\[
 R(k)=gk-13N_0/k,\qquad L(k)=-\sqrt{\sigma-R(k)^2},\quad
 \sigma=26(U-B).
\]
Both readings are increasing on the certified arc. Exact signed
integer square-root bounds put the rounded-inward \(L\) interval
strictly inside the literal frozen bridge, with \(R>0\) and
\(\sigma-R^2>0\). Its width has 41,338 binary digits. It has no
native integer point in this channel. The other three channels
and the rest of the bridge are outside this assertion.

The certificate also checks that the nearest integer \(q\) to
\(H/k\) is constant across the entire interval. For all integers
\(q'\), one consequently has
\[
 \frac{(H-q'k)^2+1}{k}
 \ \ge\
 \frac{(|H-qK|-qX)^2+1}{K+X}.
\]
The floor of the right side has 37,371 binary digits. The entire
exclusion therefore lies in the non-small-quotient region with
the actual old obstruction.

For a literal divisor the original two squared readings would
also satisfy
\[
 \begin{aligned}
 k^2 L^2&=(\sigma+26gN_0)k^2-g^2k^4-169N_0^2,\\
 k^2 M^2&=(\sigma+52A+26gN_0)k^2-g^2k^4-169N_0^2.
 \end{aligned}
\]
These follow directly by substituting \(R(k)\) into the original
squares. There are no divisor candidates left on the certified
interval to pass to those equations.

## A factor-free larger finite cap

The same geometry and high-quotient control hold on the wider
one-sided interval \(0\le x\le2^{7627}\). There are **at most four**
actual divisors there, by the following constructive bound on the
number of zeros, which does not require an LLL run.

For a radius \(Y<K-1\) and dimension \(n\) consider polynomials of
degree at most \(n-1\) with integer coefficients in
\[
 0\le c_i\le \left\lfloor\frac{K-Y-1}{nY^i}\right\rfloor.
\]
If the product of the coefficient counts exceeds \(N_0\), two
different polynomials have the same value at \(-K\) modulo
\(N_0\). Their nonzero difference satisfies the same divisibility
and strict size argument as the cubic and vanishes at every
candidate divisor offset. A nonzero polynomial of degree at most
\(n-1\) has at most that many distinct roots.

For \(n=5,\ Y=2^{7627}\), the verifier computes this coefficient
product and checks that its quotient by \(N_0\) floors to 717.
It first fails to exceed \(N_0\) at \(Y=2^{7628}\) within this
specific coefficient-box construction. The wider rounded-inward
ordinary-height interval has width of bit length 43,465. The bound
does not identify its possible remaining candidates.

Both original seven-row points are revalidated with their
ordinary height, both heads, two signed norm identities and
their difference, all 49 exact valuations and all 42 inert
checks. The new certificates assert an exclusion and a finite
cap in one specified channel, with no new literal witness.
