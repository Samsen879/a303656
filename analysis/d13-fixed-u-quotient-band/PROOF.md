# A quotient certificate from the literal D=13 positive-channel bridge

Keep the frozen \(B=3^{92378}, C=3^{22610}\), \(A=(B-C)/2\),
\(S=(B+C)/2\). Only the positive-\(R\), high-\(t\) channel is
considered in the new exclusion. Write
\[
 g=3^{22610},\quad H=3^{34884},\quad S_0=S/g=(H^2+1)/2,\quad t=gk.
\]
Here \(S_0\) is odd. A true channel coordinate has \(k\mid S_0\),
\(d=S_0/k\), and \(R=t-13d>0\).
At the exact ordinary-height trace \(U\), use
\(\sigma=26(U-B)=L^2+R^2\) and the two signed square differences
\(M^2-L^2=52A\), \(N^2-R^2=52S\).

## Preserve the integer remainder, including even controls

For any integer \(q\) put \(v=H-qk\).
Write \(d=\lfloor S_0/k\rfloor\), \(r=S_0\bmod k\), so that
\(S\bmod t=g r\). The exact parameter relation is
\[
 v^2+1=jk+2r,\qquad
 2d=2qH-q^2k+j.
\]
For example the following computes the literal remainder without
discarding its parity:
\[
 2r=(v^2+1+((q^2k)\bmod2)\,k)\bmod 2k.
\]
The cross term \(2qkv\) vanishes modulo \(2k\). This identity applies
also to the even \(k\) in the previous wheel control.

For fixed \(q,j,r\), the exact reconstruction equation is
\[
 q^2 k^2-(2Hq+j)k+H^2+1-2r=0.
\]
When \(q\ne0\) there are at most two candidate \(k\)'s.
Use the discriminant
\(D=j^2+4Hqj-4q^2+8q^2r\). A square \(D\) is followed by the
literal divisibility of \(2Hq+j\pm\sqrt D\) by \(2q^2\),
\(k>r\ge0\), and parity \(q^2k+j\equiv0\bmod2\).
These conditions give back the exact Euclidean remainder \(r\).
For \(r=0\) the reconstructed quotient is the actual \(d\), and
the original height square test is now a linear reading in \(k,j\):
\[
 2R=(2g+13q^2)k-26qH-13j,\qquad
 4L^2=4\sigma-(2R)^2.
\]
In the negative-\(L\) real branch use the negative root, test the
positive sum \(M=\sqrt{L^2+52A}\), and recover the exact positive
\(a,b\) and native Gaussian coordinates. For \(r\ne0\) the linear
formula gives \(2(t-13\lfloor S/t\rfloor)\). The real chart
reading is lower by \(26r/k\) in the doubled coordinate.

## A complete small-quotient interval

For positive \(q,J\) the condition
\[
 (H-qk)^2+1\le Jk
\]
is a single explicit integer interval \([k_0,k_1]\).
If \(D_J=J^2+4HqJ-4q^2\ge0\), its endpoints are the ceiling and
floor of \((2Hq+J\mp\lfloor\sqrt{D_J}\rfloor)/(2q^2)\),
intersected with \(k>0\). The floor square root is exact here
because \(2q^2k-(2Hq+J)\) is integral.
For true divisors on this interval it suffices to enumerate
\(j=1,\dots,J\) at \(r=0\), regardless of the interval width.

There is also a uniform square-gap test. If \(H=T^2\), \(qj\)
is a square and \(0<4q^2-j^2<4T\sqrt{qj}-1\), then \(D\) at
\(r=0\) lies strictly between the squares immediately below
and at \(4Hqj\). For the actual square \(q\) below,
the exact inequality \(4q^2<4T\sqrt q-1\) holds.
Consequently **every square \(j\) with \(0<j<2q\)** is excluded
in that \(q\) branch by one inequality.

Use target 1694572635 and its prior positive-\(R\) \(t\)-wheel
counterexample \(k_{\rm old}\). It is even, as the earlier wheel
did not impose the dyadic factor condition. Both its literal
\(t\) and \(S\bmod t\) reproduce the previous hashes.
To make an odd counterexample preserving the prior wheel, set
\(k'=k_{\rm old}+985P\), with \(P=81\cdot11\cdot23\cdot29\cdot31\).
The multiplier 985 is obtained by CRT, matching the target's
actual \(t,d\) residues modulo \(256\cdot13\).
This is an exact match of these projected residues, and
the real clock stays inside the previous bridge.

For the new certificate choose
\[
 q=\left\lfloor\sqrt{\lfloor H/k'\rfloor}\right\rfloor^2,\qquad J=64.
\]
On the resulting interval there are no integer divisor roots:
the eight square \(j\)'s follow from the uniform square gap,
and the other 56 discriminants are checked exactly nonsquare.
The \(k\)-width has 776 binary digits. Under the increasing
positive-\(R\) real clock \(L=-\sqrt{\sigma-(gk-13S_0/k)^2}\),
rounding both endpoints inward gives an integer \(L\)-interval
strictly inside the prior bridge. Its width has 36,613 binary
digits. This excludes every native integer pair in that
interval **on this specified \(t\)-channel**.
It does not exclude the other three original phase channels.

## The obstruction to enlarging the certificate to the bridge

For fixed \(k\), the minimum of \((H-qk)^2+1\) over all integer
\(q\) is at a nearest integer to \(H/k\).
At each of \(k_{\rm old}\) and the transported odd \(k'\) the
floor of this minimum divided by \(k\) has **37,371 binary
digits**. Thus neither wheel event belongs to any \(J=64\)
quotient band, regardless of which integer \(q\) is tried.
The transported event is rejected by its own exact nonzero
\(S\bmod t\), not by its parity or the old wheel.
This is a barrier to covering the whole bridge using only
these small-quotient bands, not an assertion that the
uncovered bridge contains an integer solution.

The verifier reconstructs both original seven-row anchors and
checks ordinary height, both heads, the signed Gaussian product
identities and their difference, all 49 exact valuations and
all 42 inert conditions. Small independent controls compare
the quotient parameterization with direct Euclidean division,
including even nondivisors and positive divisor roots.
The target and two transported events use the original wheel
tests. The certificate makes no new physical-witness claim.
