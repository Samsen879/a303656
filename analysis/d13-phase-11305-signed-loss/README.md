# R7-02 the shared square difference in the 11305 phase

Fixed receiver U has tag 1694572635. The original main is
21ca85cc4eb2058ea165ceedabeb60425532a54d. The upstream R7-02 archive
is d165db3a1449c8cb004e291588f171a4cd290e95fd4ae90c8a4d4b531e49e6b1
(SHA-256), with the actual split I_45220 calculation at 3 in its
HEIGHTLB_CONTRACT proof. The exact fixtures and four predecessor
programs or receipts are pinned by replay.py.

**Result.** Suppose a prime power m=ell^j>1, ell>=37, divides the
saturation index of either actual known rational line E2 or E4,
and m=sigma mod 11305 with sigma in {+1,-1}. Then a hidden rational
division point must lose factors in **all three** of the good
ordinate products W_g,T_g,V_g from the signed retention theorem.
In particular the two-loss branches that keep T_g or V_g intact
are algebraically impossible in this class. This is a necessary
statement about a division point, and leaves the three-loss branch
open. The prior prime cutoff is copied unchanged. There is no
ambient-rank or integer-bridge classification in this package.

## Original roots and the common difference

Put a=52S, b_i=beta for E2 and b_i=beta+alpha for E4.
The model is y²=x(x-a)(x+b_i). Its actual anchor P_i is
(-T²,L T V) or (-T²,M T V), respectively. Put W=|L| or M.
Thus T²+W²=b_i and V²-T²=a. The known torsion is killed by two,
so a hypothetical rational division can be taken in exact form
[m]R=P_i. By formal integrality at infinity, R is integral on
every integral model on which the anchor is integral.
Odd multiplication preserves the actual Kummer class, so
x(R)=-r_T², x(R)-a=-r_V², and x(R)+b_i=r_W² for integers r_T,r_V,r_W.
Consequently

    Delta = r_T²-T² = r_V²-V² = -(r_W²-W²),
    0 < |Delta| < b_i.

The nonzero statement follows from the non-torsion anchor:
equality of x-coordinates would force R=+P_i or -P_i.
A retained ordinate factor divides its corresponding hidden root,
so its square divides Delta. The pinned good factors are
T_g=T/(116*17*3^3124) and V_g=V/(38*17*3^3124).
The other good factor is L_g=|L|/2 on E2 and M_g=M/34 on E4.

## The bad place 3 and the smaller component divisor

Here v3(a)=22610 and b_i=1 mod 3. The invariant
c4=16(a²+a b_i+b_i²) is a unit, and the reduced equation has split
node y²=x²(x+1). Thus the model is minimal split I_45220, its
component quotient E/E_0 is cyclic of order 45220, and E_0/E_1
has order two. These are the actual previously certified local
group facts for these models. The extra claim here concerns the
named anchor class, not the exponent of the whole group.

Let B=(-b_i,0), a smooth two-torsion point at 3. For P_i+B the
three differences x, x-a and x+b_i are

    b_i V²/W²,       (a+b_i) T²/W²,       b_i(a+b_i)/W².

All are local squares. The first two have valuation 6248 and the
third is a unit. Use the elementary split-cubic halving formula:
given roots r1,r2,r3 of those three differences whose product is
minus the ordinate, one half Q has x(Q)=(r1+r2)(r1+r3).
Choose r1 and r2 with equal leading unit after removing 3^3124;
the sign of r3 is free to give the required product.
Then v3(x(Q))=3124. At Q, x and x-a have the same unit character
and even valuation, and x+b_i is a square unit. If their character
is nonsquare, translation by B flips both first characters and
preserves the third. Thus Q or Q+B is twice a point over Q_3.
Since B lies in E_0, the component class of P_i is divisible by
four in the cyclic component quotient. Its order divides
45220/4=11305. Its image in E/E_1 has order dividing C=22610.

For a hypothetical [m]R=P_i, multiplication by m is an
automorphism on the finite E/E_1 (order 90440), since ell>=37.
Thus [C]R is formal. If m=sigma mod 11305, then m-sigma is
a multiple of C because m is odd. The point Q'=P_i-[sigma]R
is therefore formal, nonzero. Let lambda_i=v3(z([C]P_i))>=1.
Formal multiplication by the 3-unit m preserves the depth of
[C]R, so exactly
v3(z(Q'))=lambda_i+v3(m-sigma). This uses the usual p-adic
parameter z=-x/y, with each multiplication by 3 increasing
positive formal depth by one.

It follows that x(R) has the same valuation 6248 as x(P_i).
Indeed, if they differed, the smaller depth s is less than
v3(a); the corresponding ordinate has valuation s and the
other ordinate has larger valuation. The secant formula for
P_i-[sigma]R would then give integral x, contradicting Q'
being nonzero formal. In particular y(R) also has depth 6248.

For an integral point (x,y) with v_p(x)=v_p(y)=s>0 and
v_p(d)>=s on y²=x³+c x²+d x, addition of a formal point Q
of parameter z and depth k>=1 satisfies

    x((x,y)+Q)-x = 2 y z mod p^(s+2k).

To see this, put A=1/x(Q), so v_p(A)=2k and
z^(-2) A=1+c A+d A². Substitute y(Q)=-x(Q)/z in the
secant formula. The exact difference is

    d A + (1+c A+d A²)
          *[2(x+zy)+A((zy)²-x²)]/(1-Ax)² - 2x.

The terms beyond 2 y z have valuation at least s+2k.
At p=3 the leading coefficient 2 is a unit.
Apply the formula to [sigma]R and Q' to obtain exactly

    v3(Delta) = 6248 + lambda_i + v3(m-sigma) >= 6249.

No numerical value of lambda_i is presumed.

## The simultaneous 2,17,19 factors

The actual integral scales h=2 for E2 and h=34 for E4 give
integral models by x=h² X, y=h³ Y. The anchors in these models
are integral, so the hypothetical roots r_T,r_V,r_W are divisible
by h. On both scaled models a/h²=5 mod 8. The equation
(r_V/h)²-(r_T/h)²=a/h² forces r_T/h=2 mod 4, up to sign.
The anchor has the same square residue 4 mod 32 after scaling.
Thus 2^7 divides Delta on both lines, and 17² divides Delta
on E4 from the integral scale. At 17 on E2 the original model
is minimal nodal (a has valuation two and b_i is a unit).
P2 reduces to the node and is outside E_0. Because E_0 is a
subgroup, R is also outside it. The integral R therefore
reduces to the same node x=0. Since x(R)=-r_T², also
17² divides Delta on E2. The shared factor here is

    C_0=2^7*17²=36992.

For the good place p=19, V has valuation one and P_i reduces to
(a,0). Hasse and full rational two-torsion give an order less
than 4 ell. Hence the reduction of R is also (a,0). Write R_0
and P_0 for R and P_i translated by this point, so P_0=[m]R_0
and both formal parameters have valuation one.

There is an exact difference valuation on this branch.
The torsion-translation formula expresses x((a,0)+Q)-a
as the good unit a(a+b_i) times 1/(x(Q)-a).
The latter is f(z(Q)²), with f(w)=w+O(w²) and integral
coefficients, so differences have the same valuation as
differences of the z² values. In the integral formal group
F(u,-v)=(u-v) times a unit on pZ_p, and F(u,v)=(u+v)
times a unit since inversion is odd. Thus the two parameter
sum and difference depths are exactly
1+v_p(m+1) and 1+v_p(m-1). In particular

    v19(Delta)=2+v19(m²-1).

It is at least three for the class m=sigma mod 11305, which
includes m=sigma mod 19.

## The two forbidden loss configurations

The good simple factor 101 of T_g survives on both lines for any
potential ell>=37. At ell=101 it already supplies the exact
depth-one negative control; otherwise the Hasse bound at 101
makes the reduction order prime to ell. The factor 19 of V
also survives. They are disjoint from the V_g packet and from
the factors 2,3,17 as used below.

If V_g were retained in full, Delta would be divisible by
C_0 (19*101*V_g)² times 3^v3(Delta). The least 3-exponents
making this reach b_i are 6236 on E2 and 6237 on E4.
Even without the phase assumption, V retention therefore
requires v3(r_T)<=3117 or 3118 respectively. Otherwise
v3(Delta) would already be too large. In the phase above,
v3(Delta)>=6249 forbids V retention on both lines.

If T_g were retained in full, in the phase above Delta would be
divisible by C_0*19³*T_g² times 3^v3(Delta). The least 3-exponents
making this reach b_i are 6248 on E2 and 6249 on E4. Thus T
retention is also impossible. The earlier signed determinant
theorem requires an omission from W_g independently. This
gives all three mandatory losses. In its large-prime range,
where at most one simple good prime can be omitted from each
packet, there must now be exactly one in each. No new
numeric upper cutoff or primality search is used.

## Signed controls and replay

The original smooth torsion translate at 3 has exact x difference
depth 6248. The actual anchor plus the local point of parameter
z=3 has depth 6249, checked by a tiny exact Hensel/affine residue
at the actual coefficients. This is a local positive control,
without a rational or integer-axis claim about the translate.

The genuine f34 and f36 stock controls retain the original signed
roots, stock and phase, e*k=N, k=N/e and both closed physical cuts.
For each, the T and V square differences are exactly equal.
Their valuation vectors at (2,3,17,19) are (7,6248,0,0) and
(8,6248,0,0). Both original other radicands remain nonsquares.
Thus the true physical stock and cuts do not supply the extra
division constraints at 17 and 19, or the formal gain at 3.

With the pinned sibling directories in the same parent:

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py .. | cmp receipt.json -

This is an arithmetic replay without a numerical sweep, a new
prime cutoff, ambient rank assumption, or a remote write.

Pinned replay inputs: download the named files from these immutable
directories into the sibling staging names shown. For #3407 also
preserve the `fixed_inputs` subdirectory. The verifier hashes every
file before use.

- #3407: [a303656-r7-02-synchronized-pr-candidate](https://github.com/Samsen879/a303656/tree/e8f36f9ef2ee2b217f0cf92c0d47e15aea6cd0e2/analysis/r7-02-synchronized-integral-chamber)
- #3412: [a303656-r7-02-odd-index-bound](https://github.com/Samsen879/a303656/tree/086fe10c84594bcff53a1f1a035a562a93330561/analysis/r7-02-synchronized-rational-span-odd-index)
- #3417: [a303656-r7-02-native-odd-local-obstruction](https://github.com/Samsen879/a303656/tree/6f40823e2825a351fc315c12694af94c4d5cd5de/analysis/r7-02-native-odd-local-obstruction)
- #3423: [a303656-r7-02-signed-retention-prime-cutoff](https://github.com/Samsen879/a303656/tree/75576aba92b2df84aaddddbdee6887524b483d38/analysis/d13-signed-retention-prime-cutoff)
