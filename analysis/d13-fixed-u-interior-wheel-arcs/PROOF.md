# Exact wheel gaps on two new native D=13 height arcs

Use the same frozen \(B=3^{92378}, C=3^{22610}\),
\(A=(B-C)/2, S=(B+C)/2\), and \(g=3^{22610}\).
At the promised ordinary-height \(U\), write \(\sigma=26(U-B)\)
and use the native signed readings
\[
 L=b-13a,\quad R=t-13d,\quad M=b+13a,\quad N=t+13d,
 \qquad ab=A,\quad dt=S.
\]
Then \(L^2+R^2=\sigma,\ M^2-L^2=52A,\ N^2-R^2=52S\).
As in the preceding interior-splice proof, the 3-head implies that
exactly one of the four factors has the form \(x=gk\);
the other factor of its own axis is \((A/g)/k\) or \((S/g)/k\).

## A reusable wheel with both complementary square tests

Let \(\mathcal Q=(81,11,23,29,31)\). These moduli are pairwise coprime
and both stripped products \(A/g,S/g\) are units in each.
This is checked with the literal integer products.
For each factor channel \(a,b,d,t\), enumerate \(k\bmod q\) for
every \(q\in\mathcal Q\). Discard nonunits, since a literal divisor
of the stripped product must be a unit. Compute the other factor
as the stripped product times \(k^{-1}\bmod q\).
For the \(a,b\) channels this gives their signed \(L\bmod q\);
retain the \(k\)-address if both
\[
 \sigma-L^2,\quad \sigma-L^2+52S
\]
are squares modulo \(q\), with zero allowed. Use the analogous
\(R\) reading and \(52A\) for \(d,t\).
The first test is necessary for the opposite lower corner, the
second for the opposite positive sum. Both use the same
\(k\)-address from the original factor; separate marginal
populations would give an invalid count.

The retained residue sets combine by CRT to an exact periodic wheel
of period \(P=18,423,207\) in \(k\). Every native integer pair
contributes a hit in one wheel under its true factor.
The stored cardinalities are the products of the local
cardinalities; the checker verifies that all residues are distinct
and satisfy every local set. The original genuine seven-row points
are positive wheel controls. Here the target is 1694572635, and
the \(a,b,d,t\) wheels contain respectively
36,864, 36,864, 25,600, 25,600 classes.

## Exact predecessor and successor instead of a width scan

Fix a real center \(L_c<0\) and one sign of \(R\).
Each factor is a strictly monotone continuous function of \(L\)
on \((-\sqrt{\sigma},0)\) with that sign. This follows from
\(a=(M-L)/26,\ b=(M+L)/2\) and
\(d=(N-R)/26,\ t=(N+R)/2\), together with
\(R=\pm\sqrt{\sigma-L^2}\).
The two chosen centers have literal integral \(a,b\).
The \(d,t\) floors are obtained from integer square-root brackets,
then identified exactly by inverting the signed rational \(R\)
reading and comparing with the square \(\sigma-L_c^2\).
The latter radicand is nonsquare at these centers, so the two
positive factors are irrational and cannot coincide with an event.

For each factor channel and each sign, use division by \(g\),
division by \(P\), and binary search in the sorted residues to find
the nearest predecessor and successor. This costs logarithmically
many residue comparisons per query, independently of the eventual
width in units of \(g\).
Pull a grid event \(x=gk\) back to its exact clock:
\[
 L=(A-13x^2)/x\ \text{or}\ (x^2-13A)/x
\]
for \(a,b\); for \(d,t\) compute
\(R=(S-13x^2)/x\) or \((x^2-13S)/x\), then take the known
negative root \(L=-\sqrt{\sigma-R^2}\).
The checker certifies that all used events lie in the real chart,
that each is on the proper side, and that the chosen centers
themselves are off the wheel.

For each predecessor clock \(l\) and successor clock \(h\),
the integer endpoint choices \(\lfloor l\rfloor+1\) and
\(\lceil h\rceil-1\) lie strictly inside the event gap.
Intersect the eight intervals, one per channel and sign.
This gives the maximal closed interval with integer endpoints
around the center containing no real wheel event.
A returned boundary event certifies maximality for this property:
extending that endpoint by one integer would include it.

There is an exact second certificate. Test the immediate events
by actual integer divisibility \(x\mid A\) or \(x\mid S\).
If they fail, remove those individual events and recompute the
brackets with the next modular neighbors on each side.
No other modular events can lie between first and second, by the
periodic predecessor or successor calculation. Each new interval
therefore excludes every literal integer solution throughout,
including at those removed events. At the two specified centers
all first events fail, with 12 distinct factor keys per center
after the duplication on the two signs.

## Two new genuine centers at one exact U

Use target tag 1694572635. Let \(a_2,b_2\) be the real original
negative-axis factors of the other verified seven-row point
337744603. Use each of the following actual reciprocal exchanges:
\[
 (a_c,b_c)=(a_2 n/d,b_2 d/n),\qquad
 (n,d)=(30091,28729)\ \text{or}\ (30091,27361).
\]
The exact integer divisions and product \(a_cb_c=A\) are checked.
For each pair take the clock center \(L_c=b_c-13a_c\).
The frozen complementary radicand fails at 3 in each case:
the first has valuation 2 and nonsquare unit part 2, and
the second has valuation 3. Both therefore pass the earlier
mod-9 square condition and are removed by the new mod-81 test.

The two certified intervals are distinct and entirely between the
signed negative-axis readings of the two actual prior seven-row
points. They are real arcs at the *one* target \(U\), with both
signs of \(R\) and all original phases. The verifier checks that
each interval lies over a hundredth of \(\sigma\) away, in \(L^2\),
from the balance endpoints, central jump and both reflection landmarks.
The recorded location intervals for \(L^2/\sigma\) and the widths
in units of \(g\) are:

| Reciprocal exchange | \(L^2/\sigma\) enclosure | Floor of wheel-gap width divided by \(g\) | Floor of certified width divided by \(g\) |
|---|---|---:|---:|
| 30091/28729 | [0.156539,0.156540) | 644 | 3334 |
| 30091/27361 | [0.225788,0.225789) | 2204 | 3174 |

The exact integer endpoints, all first and second events, and all
failed divisor remainders are reconstructible and available in
hexadecimal with --ledger.

## An exact control in the uncovered bridge

The two certified intervals are disjoint. On the positive-\(R\)
\(t\)-channel alone, the exact periodic prefix difference for the
strictly intervening integer-clock interval has a 37,359-bit
number of real wheel events. Counting uses the monotone \(t\)
endpoint floors and the exact prefix count of residue classes,
with no scan of the intervening clocks.
Both endpoint radicands are checked nonsquare, so neither
algebraic endpoint factor equals an integer wheel event.

A literal event strictly in the bridge has
\[
 (k\bmod81,\,k\bmod11,\,k\bmod23,\,k\bmod29,\,k\bmod31)
 =(73,3,11,28,22).
\]
It meets all five joint wheel tests in that channel, and its
whole enclosing unit clock interval is inside the bridge.
The exact nonzero remainder of \(S\) on division by \(gk\)
rejects that event as an integer solution. This is a strict
counterexample to fusing the intervals by claiming the wheel
has no events between them. It does not rule out other exact
methods for the bridge or establish that it contains a native
point. The bridge remains undecided.

The script reconstructs the two genuine prior seven-row integers
with ordinary height, both heads, original signed norm identities
and their difference, all 49 exact valuations, and all 42 inert tests.
The two new results are interval exclusions and supply no new native
pair.
