# Highest-order complementary quotient on the literal shallow bridge

This result concerns only the original fixed \(U\) of tag 1694572635,
with \(R>0\), signed \(L<0\), high \(t=gk\), and shallow \(r=1\)
on the frozen bridge. Write \(g=3^{22610}\),
\(N_0=S/g=(3^{69768}+1)/2\), and keep
\(\sigma=26(U-B)\), the genuine ordinary-height trace.

## Exact small low-layer support

Set \(X=3^{23256}\), \(C_2=(X+1)/2\), and
\(D_3=X^2-X+1\). Then \(N_0=C_2D_3\) and their gcd is 1.
For a literal \(k\mid N_0\) write \(k=ch\), with
\(c\mid C_2\) and \(h\mid D_3\).

Recall the intrinsic order gate. Every prime of \(N_0\) is
1 or 17 mod 96: the 2-part of the order of 3 is 16, and
quadratic reciprocity determines the corresponding residue mod 3.
For a prime \(p\) of \(D_3\), \(X\) has order 6
(\(X^3=-1\) and \(X\ne-1\)). Thus the order of 3 at \(p\)
has 3-adic valuation 3, giving \(p=1\bmod27\), hence
\(p=1\bmod864\) by the preceding order gate.
Every divisor of \(D_3\) is therefore 1 mod 864.

The \(r=1\) signed square condition is
\[
 \sigma k^2-(gk^2-13N_0)^2=9\bmod27.
\]
At this genuine \(U\), \(k=8,19\bmod27\), combined with
the divisor order mask, gives \(c=305,289\bmod864\).
If \(0<c<1153\), the only possibilities are 305 and 289.
Exact division by \(C_2\) rejects 305 and retains 289.
The results below apply to this complete small-support
class, across both allocations of the shallow pair \(a,b\).

On the whole bridge, not just the interval excluded below,
\(h\ge\lceil l/289\rceil\), where \(l\) is the exact lower
integer \(k\) endpoint. For the actual receiver,
\(B_*=\gcd(d_{\rm old},D_3)\) has 7,760 bits and is coprime
to \(D_3/B_*\). The component of a true \(h\) in
\(D_3/B_*\) must have size at least
\(\lceil\lceil l/289\rceil/B_*\rceil\), an integer of bit
length 29,606. Thus no high support wholly contained in
the known \(B_*\) can suffice in this class anywhere on
the bridge.

## Work with the exact complementary high factor

For \(c=289\), a true \(h\mid D_3\) has complementary
factor \(z=D_3/h\), and the exact trace equations are
\[
 k=cD_3/z,\qquad d=(C_2/c)z,\qquad t=gcD_3/z.
\]
In particular \(z=1\bmod864\). This takes the reciprocal
of the true highest order component, rather than testing
addresses of a potentially non-divisor \(k\).
If \(T=gcD_3,\ B_0=C_2/c\), the two original squares
take the joint form
\[
 (zL)^2=\sigma z^2-(T-13B_0 z^2)^2,\qquad
 (zM)^2=(\sigma+52A)z^2-(T-13B_0 z^2)^2.
\]

For a chosen positive integer \(q\), put \(v=X-qz\).
Exact divisibility imposes \(v^2-v+1=jz\) with \(j>0\).
For a fixed \(j\), the possible positive integer \(z\)'s
are the integer roots of
\[
 q^2 z^2-\{q(2X-1)+j\}z+D_3=0.
\]
The discriminant is \(j^2+2jq(2X-1)-3q^2\).
The real inequality \(v^2-v+1\le Jz\) gives an exact
closed interval of integer \(z\)'s by the integer square
root of the discriminant at \(J\). For a square
discriminant one can extract at most two candidates
by exact division by \(2q^2\), then impose the real
window, \(z\equiv1\bmod864\), and the joint native
square and axis tests. The verifier exercises the
integer root extraction on positive small divisors too.

Choose \(q\) from the frozen literal shallow
counter-address \(k_\ast\) in the bridge: put
\[
 q_0=\left\lfloor X k_\ast/(cD_3)\right\rfloor,\qquad
 q=\bigl(72\lfloor\lfloor\sqrt{q_0}\rfloor/72\rfloor\bigr)^2 .
\]
The counter retains its exact nonzero residue \(N_0\bmod k_\ast\);
it is only a location selector. This square \(q\) is
zero mod 864. Hence for true \(z=1\bmod864\) one has
\(j=1\bmod864\). Take \(J=54433=1+63\cdot864\).
This is exactly 64 permitted \(j\)'s.
For \(j\) square, the leading term of the discriminant
is \((2\sqrt X\sqrt q\sqrt j)^2\). The actual check
\(4q^2<4\sqrt X\sqrt q-1\), together with \(j<3q\),
places it strictly between the consecutive preceding
square and that leading square: the decrement is
\((3q-j)(q+j)\), positive and at most \(4q^2\).
Two of the 64 values are excluded this way. The other
62 are checked exactly nonsquare by integer square root.
The divisor candidate list is empty.

## Literal ordinary-height interval

For the two certified integer endpoints \(z_l,z_h\)
of the quotient band, take
\[
 [k_l,k_h]=[\lceil cD_3/z_h\rceil,\lfloor cD_3/z_l\rfloor].
\]
Any true pair in this interval with \(c=289\) maps to
the excluded \(z\) interval. Both endpoints are
strictly inside the earlier bridge and strictly beyond
the old \(K+2^{7627}\) interval. The lower bound for
the minimum of \(((3^{34884}-q'k)^2+1)/k\) over all
integer \(q'\) throughout the new interval still
has 37,367 bits in its integer part. This is different
from any old small-quotient region.

Under the original positive-\(R\) clock
\(L=-\sqrt{\sigma-(gk-13N_0/k)^2}\), the inward integer
interval has width of bit length 54,538. The \(z\) and \(k\)
widths have bit lengths 17,680 and 18,700.
The checker reports exact endpoint hashes and, with
--ledger, the literal endpoints. No divisor remains
in this interval among shallow \(r=1,\ c<1153\) points.
The larger low components, other phases, and the rest
of the bridge are not excluded.

The replay reconstructs and verifies both native
seven-row anchors, ordinary height, both original heads,
both signed norm identities and their difference,
all 49 exact valuations, and all 42 inert checks.
The exact old odd control and the shallow support
counter remain in the data. There is no new native point.
