# Exact signed linear prefix terms for the class-8 comparator

Use the frozen positive score, the original labels
\((c,d)\) of shifts \(3^c+5^d\), and the actual class
\(8\bmod60\) of the
[pinned signed-parity proof](sources/SIGNED_PARITY_PROOF.md).
The literal cuts are \((L,U]=(0,\lfloor X\rfloor]\)
and \((\lfloor X\rfloor,\lfloor2X\rfloor]\).
Each retains \(W=U-L\), the original eligible label
count \(N\), and its own \(B=\lfloor\log_2 U\rfloor\).
Both labels of shift 28 keep their original tags,
and genuine preperiods keep their actual marks.
Only the linear raw-rectangle \(r=1\) cost of the
mixed signed prefix is refined.

## 1. Exact signed conditional means with source-target symmetry

Write \(S_D(x,y)=1-v_xv_y\) for the mixed signed score.
At the prefix divisor \(r=1\) every shift pair passes the
collision test, but its physical local kernel still depends
on the true marks. In the divisor-\(1\) term write
\[
 F(c,d,c',d')=S_D(x(c,d),x(c',d'))\,
    K_{0,0,0}(3^c+5^d,3^{c'}+5^{d'}).
\]
Here the mark arguments are taken modulo 120, with the
kernel scaled as in the pinned prefix.
The scalar divisor weight \(a_1=1/16\) sits outside \(F\).
This is a distinguished term of the original prefix,
with no additional optional divisor or modulus panel.

At modulus 120 the base-3 axis has genuine head \(c=0\)
and complete cycle \(c=1,2,3,4\). The base-5 axis has head
\(d=0\) and cycle \(d=1,2\).
Let the corresponding complete-cycle laws be \(\nu_3,\nu_5\).
The fifteen marked source records with
\(0\le c\le4,\ 0\le d\le2\) give the full finite
head-and-cycle data. The \(r=1\) kernel is symmetric under
interchanging the two endpoints. The exact checker
checks this on the entire marked grid.

Define the signed conditional rows
\[
 G_3(c)=\mathbb E_{d,c',d'\sim\nu_5,\nu_3,\nu_5}
                       F(c,d,c',d'),\qquad
 G_5(d)=\mathbb E_{c,c',d'\sim\nu_3,\nu_3,\nu_5}
                       F(c,d,c',d').
\]
Their cycle means agree with the \(r=1\)
complete-rectangle contraction. In expanding
\(\mu_3\otimes\mu_5\otimes\mu_3\otimes\mu_5\)
as complete cycles plus signed deviations, symmetry pairs
the two \(3\)-axis linear terms and pairs the two
\(5\)-axis linear terms. Therefore each conditional row
is priced exactly twice.

For a row \(G\) with head \(G_0\), period \(p\),
and cycle mean \(\overline G\), its actual empirical
axis length is \(n\). Put \(j=(n-1)\bmod p\).
Complete cycles cancel exactly. Its directed loss is
\[
 \overline G-\mathbb E_{\mu}G
 =\frac{(j+1)\overline G-G_0-\sum_{i=1}^{j}G_i}{n}.
\]
Take the maximum of zero and these \(p\) signed numerators
in their actual order. Denote the two maxima by \(D_3,D_5\).
The resulting total \(r=1\) linear surcharge is
\[
 \frac{2a_1}{B}\left(\frac53D_3+\frac52D_5\right)
\]
by \(C+1\ge3B/5,\ D+1\ge2B/5\) for the original two
axis lengths. This formula keeps the signed head and
the signed remainder in the same numerator. An
independent absolute-value budget for each loses that
cancellation.

The old \(r=1\) contribution to the coefficient of \(1/B\)
was
\[
 2(S_++S_-)a_1(20/3+15/2).
\]
Indeed the projected period modulo 1 is 1, and the
two undirected clock charges at modulus 120 are
\(20/3\) and \(15/2\). The replay verifies the exact
identity with the pinned split coefficient.
All \(r>1\) linear costs and every degree-two,
degree-three and degree-four cost remain as in
the projected-prefix proof.

## 2. Preserve signed physical availability and repeats

This improvement takes place on the raw rectangle
before the pinned signed endpoint restriction.
The physical multiplier for unequal eligible
shifts \(s,t\) still uses
\[
 ((U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+)/W .
\]
The positive deletion and availability costs and
negative normalization cost of the pinned signed
restriction are carried. Equal numerical shifts
retain their original two-order physical repeat
terms, with both distinct tags at 28.
The first moments and their coupled ratio,
the unweighted second cap, and all three parity
order bounds are also carried.

The native controls evaluate the exact signed
axis means on the raw rectangles at
\(X=723/4\), using literal cuts
\((0,180]\) and \((180,361]\).
They check each genuine head and all remainders
of both cycles, as well as the exact physical
right endpoint singleton and the zero length
above it. A mark-alias negative control uses
shift 6 of tag 86. At \(r=1\) its unscaled
kernel against shift 8 is 18. Using the
eventual mark 86 would make it zero.
A separate signed remainder control uses head
0 and cycle \((1,4)\). Its largest loss
numerator is 4, whereas reversing the two
cycle states gives \(5/2\), so the ordered
prefix of the cycle matters.

## 3. Lower block and uniform support tradeoffs

Use the same direct weighted support and both
comparison order improvements from the signed-parity
proof. In the newly reached range use its coarse
unfiltered typed harmonic support charge.
The earlier fine support certificates at
\(B\ge116355\) and \(B\ge182299\) also remain
valid on the corresponding half-lines.

The extension to \(q=15\) uses
\(2^{15}\le B<2^{16}\).
The inherited short Rankin split is valid there,
and all elementary label and phase estimates still
hold at \(B\ge40\).
In the inherited unequal-shift analytic bound
\(B+9<2^{17}\) and
\(\lceil(B+1)^{1/4}\rceil\le16\).
Its first positive exponent contribution is at most
\(54+5\cdot17+104\cdot16=1803\).
Together with \(-B/16\le-2048\), the term is at most
\(2^{-245}\).
The other exponent is at most \(53+17-B/6\),
and the sum is below the carried \(2^{-80}\).
The first and repeat lattice errors still
satisfy their pinned caps. The first geometry and
repeat formulas themselves need no new constants.

The actual finite comparator remains
\[
 D_{\rm lo}-Z_{\rm hi}\max(0,1-r_*^2)>0 ,
\]
with the pinned lower \(r_*\) for \(m_v/m_0\).
Its exact gain over the signed-parity proof is
the \(r=1\) linear coefficient difference divided
by \(B\). The new coefficient on the whole raw
linear charge is nonnegative since the unchanged
divisor contributions and the replacement are
nonnegative. Thus the comparison improves
monotonically within the new block.
The \(q=16\) floor is checked and the previous
positive higher ranges remain valid.
No new coarse cutoff is imposed on the pinned
later blocks.

Each cut selects its own literal upper endpoint.
The first joint half-line at \(X=2^{B_*}\) is
established by the exact adjacent comparison at
\(B=B_*-1,B_*\). Immediately below that real
threshold the initial cut still has \(B=B_*-1\).
The failed comparison there is an envelope check.
The weighted support floor on the earlier range
is the minimum of the new passing point in \(q=15\),
the checked \(q=16\) floor, and the pinned later
support floor. The separate later support
guarantees retain their original scales.

## 4. Exact results and support tradeoff

The pinned \(r=1\) contribution to the raw linear
coefficient was between \(3.042346807379643983\)
and \(3.042346807379643984\).
The exact signed replacement lies in
\([0.003073833065259040,0.003073833065259041]\).
The new whole mixed raw linear coefficient is in
\([2.418249686407224715,2.418249686407224716]\).
The replay records each signed head and cycle
conditional.

At \(B=55669\) the old comparison has margin
\([-0.000054595285201107,-0.000054595285201106]\).
After the replacement the adjacent comparisons are

| \(B\) | Directed finite comparison margin |
|---:|---:|
| 55668 | \([-7.80890520,-7.80890519]\,10^{-10}\) |
| 55669 | \([1.44469166,1.44469167]\,10^{-10}\) |
| 65536 | \([7.686291917236,7.686291917237]\,10^{-6}\) |

The old adjacent comparison \(116354/116355\)
replays when the old linear surcharge is restored.
The new first joint half-line is
\(X\ge2^{55669}\) for this directed ledger.

Both original integer cuts satisfy the strict
finite weighted comparison throughout that half-line.
The separate within-class support guarantees are

| Lower endpoint for real \(X\) | Guaranteed support within \(8\bmod60\) |
|---:|---:|
| \(2^{55669}\) | more than **89.08913625%** |
| \(2^{116355}\) | more than **89.51562092%** |
| \(2^{182299}\) | more than **89.74272762%** |

The first support floor has exact directed bracket
\([0.890891362531438091,0.890891362531438092]\).
At the \(q=16\) floor the support certificate is
already above \(0.892192143116286653\).
The lower numerical guarantee at the earlier
start is from the coarse harmonic support ledger
evaluated at smaller \(B\).
The later stronger support bounds are the pinned
ones with their literal physical cuts and frozen
weights. No statement is made about other classes
or the true earliest support onset.

