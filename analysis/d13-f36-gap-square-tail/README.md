# Exact stock batch for the square-gap f36 tail

## Scope and result

Freeze original main 21ca85cc4eb2058ea165ceedabeb60425532a54d,
receiver 1694572635 and the native f36 phase tau=19486.
Keep both original directed physical cuts, k=N/e, both
original square conditions and the two signed known-line
divisions on one common point. With the normalized signed
gap h of #3508, the exact scope here is

    v17(Delta)=4, v19(Delta)>=5, v3(Delta)>=7825,
    h mod17 a nonzero square, and h a 19-unit.

This is the complementary tail left open by #3530.
All 12,987 projected addresses are excluded by one
multiplicity-safe common-stock gcd. The non-square gap
tail already certified by #3530 is not evaluated here.
Neither the other 19-adic depths nor any other stock phase
is covered by this computation.

## Recovering the whole original projection

Use the original positive coefficients from #3524

    S=H*J*N, K=13*J*N, ks=t_*/H,
    t'=J*k, d'=H*e, z=13*e,
    V'=H*z+K/z, T'=K/z-H*z.

From the depth at 17 in this common-point branch,
v17(T')=v17(V')=1. Thus t',d' are 17-multiples and
v17(S)=2 forces v17(e)=v17(k)=1. Use x=e/17 and
the inclusive integer bounds

    a=ceil(J*N/(17*t1)), b=floor(J*N/(17*t0)).

Here t0,t1 come from the two original signed L endpoints.
Both original ternary signs are included:

    221*x = +ks or -ks mod 3^1577.

Indeed the exact original difference factors as

    z²*ks²*Delta = (z²-ks²)*(H²*z²*ks²-K²).

The second factor has 3-depth 6248 on these units, so
the required ternary depth gives the two displayed
coefficient signs.

At 17, the signed gap equation reads

    Delta/17^4 = (70/10)*19^(v+2)*h mod17, v=v19(Delta).

The powers of 19 are exactly the unit squares modulo 17
and 70/10=7 is a nonsquare there. The full projected
unit set for Delta/17^4 is therefore {3,5,6,7,10,11,12,14}
throughout this square-gap tail. This is a statement about
the necessary projection. It requires no choice of an
actual hidden depth, multiplier or integer axis.

To construct the 17-adic addresses directly, set
xi=z/17, kappa=ks/17 and K1=K/17². The scaled function is

    f(xi)=H*xi+K1/xi,      Delta/17²=f(xi)²-(V_*/17)².

The zero classes modulo 17³ are the four lifts
±kappa and ±K1/(H*kappa). They are distinct modulo 17
because T_*/17 and V_*/17 are units. At any root r,
2*f(r)*f'(r) is a unit. For each of the eight required
digits u, the four desired roots are therefore

    xi = r + 17²*u/(2*f(r)*f'(r)) mod17³.

This is the unique last-digit lift in each chart. Dividing
xi by 13 yields 32 classes of x modulo 17³.

At 19 require Delta=0 mod19^5. The four linear factors
of the difference are rooted at ±ks and ±K/(H*ks).
They form two pairs with the same residue within each pair
modulo 19, and distance of exact valuation one, since
V_*/H=ks+K/(H*ks) has valuation one and T_* is a unit.
Within either pair, if the total depth is at least five
then one linear factor has valuation one and the other has
valuation at least four. Thus the four classes of z modulo
19^4 at those roots are necessary and sufficient for the
projected 19 side. Divide their addresses by 221 to obtain
the four x classes in the original variable.

CRT gives 32*4*2=256 disjoint classes. The independent
reference uses the #3530 representative h=2449 and all eight
tail depth residues, lifts the two normalized square roots
with their signs, joins by a three-term CRT projector, and
clips downward from b. Both complete sorted address streams
agree, including the unit owner tags and endpoints. The cold
replay authenticates both original receiver anchors and
checks their original heights, two Gaussian norms, heads,
49 valuations and 42 inert conditions through the pinned
phase routine.

## One multiplicity-safe gcd

For any positive stock C and finite nonempty list X, put

    P=product(X) mod C,    D=gcd(C,P).

For each individual x in X, gcd(C,x)=gcd(D,x) because x
divides the complete product. In particular x divides C if
and only if x divides D. Multiplicities and partial overlaps
need no pairwise-coprimality premise. If D<min(X), the one
common gcd certifies no divisor in the full list. The same
identity allows refinement by sublists when a single gcd is
too large.

Here take C=N/17 because e=17*x. One product uses a scalar
modular fold on the sorted primary stream. The other uses
one exact integer product per signed CRT class in the
independent descending enumeration and combines the reduced
products in that order. The numerical products modulo C
agree. The gcd in hexadecimal is

    7b1596a390305acfb61

with 75 bits. It is strictly below the actual lower endpoint
a, whereas the least projected x has 2540 bits. Hence no
actual e divides N anywhere in the declared complement.
A nonunit gcd is consistent with this exclusion.

## Controls and shortest replay

The #3530 address h=2449, v=5 is recovered with the identical
literal address and nonzero N mod e digests. Its rational
axis has both directed real cuts and a positive T', V',
but k=N/e is nonintegral. An independent omission drops the
actual first address, leaving 12,986 terms. The incomplete
fold still has small gcd and is explicitly rejected for
complete coverage.

The stock-positive control is the actual lower f36 plus
axis from #3494. It has e*k=N, both directed cuts, positive
T',V', real stock and v17(Delta)=3. It is outside the target
and both complementary original radicands are nonsquares.
Injecting its x into the same product makes the gcd divisible
by that x, so the exclusion threshold correctly fails.

Fetch the immutable inputs and hashes in sources.json.
Put axes.json and bridge_case.json under INPUTS. Run

    python3 -I -B replay.py INPUTS PHASE.py STOCK.py STOCK_RECEIPT.json TRANSFER_RECEIPT.json OUTSIDE17.py | cmp - receipt.json

This uses only Python's standard library. No prior stock
product or non-square address traversal is rerun.
