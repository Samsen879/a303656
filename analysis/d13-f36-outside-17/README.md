# The outside ternary contribution at 17 on native f36

This increment uses the original D13 receiver 1694572635 and the
f36 phase tau=19486. It concerns a common original signed point
with the E4 division hypothesis in the inherited large-prime
11305 phase. The E2 cofactor conditions remain separate.
The factor-allocation result uses the prime 17, outside the
fixed retained good-prime owner list.

## Exact minimum and depth from the scaled E4 model

On the native anchor, T_*, V_* and M_* have 17-valuation one.
Divide the E4 abscissa by 17² and ordinate by 17³. The exact
scaled model has good reduction at 17. Its reduction is

    y²=x(x-9)(x+1) mod 17,

with 24 points. The original anchor reduces to (1,16) of
order six. The checker independently adds the anchor through
its full six-point orbit. On the scaled model its third
multiple is (0,272) modulo 289. The numerator of the doubling
slope at that point is a unit, and its ordinate has valuation
one. Consequently the formal parameter of [6]P has depth one.

Write m=ell^j for the hypothesized odd multiplier and
epsilon in {+1,-1} for m mod 6. Since ell>=37, the multiplier
is a unit at 17 and coprime to the scaled reduction order.
A division point reducing to infinity would have a multiple
reducing to infinity, contradicting the anchor. Thus its
scaled reduction is epsilon*P. The scaled ordinate here
is a unit, and the abscissa displacement by a nonzero
formal point Q has leading term 2*y*z(Q) with unit
coefficient and integral higher terms. Apply this at
[epsilon]R with Q=[m-epsilon]R. Formal multiplication by
[m] preserves depth, so [6]R has the same depth one as
[6]P. The formal logarithm preserves valuation on 17*Z_17,
so multiplying a formal point by an integer adds that
integer's 17-valuation to its depth. The exact original
valuation is therefore

    v17(Delta)=3+v17(m-epsilon).

In particular the putative depth-two contribution is
unavailable to this E4 division. At depth three, the
inherited phase m=sigma mod 11305 requires sigma=-epsilon
because 17 divides 11305. An even j gives epsilon=+1 and
sigma=+1, the latter because -1 is nonsquare modulo 19.
It consequently requires v17(Delta)>=4.

## Compulsory allocation and its surplus

Let s17=v17(Delta)-2. The original stock has v17(S)=2
and T'=t'-13d' divisible by 17. Thus v17(t')=v17(d')=1.
Equivalently e,k each retain one copy of 17. In the
primitive plus rectangle this makes the reduced numerator
and denominator 17-units and leaves a factor 17 in each
of the two complementary coefficients. Hence both high
plus factors B_-,B_+ carry one compulsory 17.

After removing those two copies, the entire surplus s17
occupies one plus slot. The low pair is coprime at 17.
The high pair divided by 17 is also coprime there. In the
signed low-high determinant from #3479, divide the high
factor and its complementary coefficient by 17. The
owner on the right becomes T_*/(17*3^3124) or
V_*/(17*3^3124), both units. So no primitive low slot
can share further 17-content with a divided high slot.

For the minus rectangle 17 is an exceptional E4 W owner:
v17(M_*)=1, v17(L_*)=0, and q_s and a0 are units. At a
common point M' is divisible by 17 and q= kappa*q_s mod 17
for a unique kappa in {+1,-1}. Exactly one minus low
factor carries 17. Exactly one high factor carries 17,
with the matching E4 owner sign. Their cross gcd has
exactly one copy because the anchor owner is 2*M_*.
The entire surplus s17 thus goes into just one of those
two minus slots.

Let b_z,b_q be 1 when the surplus goes to the high group
on the plus or minus side respectively and 0 otherwise.
For the crossing products U,V of the preceding ternary
test, the exact parity at 17 is

    v17(U*V) = 1+s17*(b_z+b_q) mod 2.

Indeed the plus high exponent is 2+s17*b_z and the
minus high exponent is 1+s17*b_q. Conservation subtracts
these exponents, which is the same as adding modulo two.
Thus 17 necessarily supplies an odd contribution at
every even v17(Delta). At an odd v17(Delta) it does so
exactly when the surplus groups agree. This constrains
the outside 2-mod-3 contribution without factoring a
remaining W/T/V stock.

## Directed reduction identifies the depth-three chart

Write z=13e on G, ks for the anchor coefficient and
J'=K*N/17² with K=13*3^16362*F. After division by 17
the anchor's two plus components are
X=G*(ks/17) and Y=J'/(ks/17). Its signed T,V are X-Y,X+Y.
The G stock has the opposite difference orientation,
namely Y'-X', Y'+X'. The mod-17 roots of the reduced
product are the two classes ±1 for z/ks on the low
surplus and the two classes ±9 on the high surplus.
In the first case (X',Y') agrees with ±(X,Y); in the
second it agrees with ±(Y,X). Hence the directed
T*V sign relative to the anchor is -1 for low and
+1 for high, independent of the internal sign.

For the minus root set f(q)=(g*q+a0/q)/2. The physical
M' equals sign(q)*f(q), since M'>|L'| and the auxiliary
q sign is the normalization sign on M'. Exactly,

    f(q)-kappa*M_* =
      (q-kappa*q_s)*(g-a0/(kappa*q*q_s))/2.

The second factor is a unit at 17 because
a0/q_s²=-g mod 17. The corresponding plus-sign
difference identifies the opposite high slot. Thus the
sign of M'/17 relative to M_*/17 modulo 17 is
sign(q)*kappa for low minus surplus and its negative
for high. The common E4 reduction sign satisfies

    epsilon = -sign(q)*kappa*(-1)^(b_z+b_q).

At depth three, where epsilon=-sigma, 17 supplies an
odd crossing precisely when sigma*sign(q)*kappa=+1.
This is a conditional allocation rule at a literal
common point and does not assert an actual common point.

## Exact native local controls and replay

The two displayed plus exchanges in the receipt use
positive integer original f36 stock at tau=19486, both
physical cuts, T,V positive, and literal e*k=N, k=N/e.
Their surplus goes respectively low and high. Separately,
the two minus exchanges use q_s multiplied by
92959957/67319299 and 360779795/262499429. Both have
the exact original integer minus quotient, signed L,M
and the directed real plus cut. Their surplus also goes
respectively low and high.

All four exact differences are 39304 modulo 17^4 and
have valuation three. Each of the four resulting local
pairs satisfies the scaled E4 equation modulo 17² using
its directed roots. The check gives:

| Plus surplus | Minus surplus | v17(U*V) parity | epsilon mod 6 | sigma required at depth three |
|---|---|---:|---:|---:|
| low | low | 1 | -1 | +1 |
| low | high | 0 | +1 | -1 |
| high | low | 0 | +1 | -1 |
| high | high | 1 | -1 | +1 |

These pairs realize both local answers with genuine
source pieces. The exact plus differences have ternary
depths 6249,6250 and the minus differences depths 3,1.
Thus none of these local pairs is a common original
point. Other owner and branch gates remain separate.

The checker first runs the pinned primitive rectangle
replay to preserve complete anchor, cut and earlier
actual stock controls. It then checks only the four
fixed exchanges and exact small reduction arithmetic.
Use the five original inputs and two immutable sources
listed in sources.json:

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs /path/to/phase.py /path/to/rectangle.py | cmp receipt.json -

This is a source-only exact certificate. No GitHub
write or global genus-two conclusion is included.
