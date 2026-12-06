# A shift-6 mark aligned with 283 on the high-3 cylinder

Put \(B=1468363815=27\cdot5\cdot23^2\cdot29\cdot709\). Use the original
\(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(R_s(j)=70u_j^2+4-s\).
Here \(k\) is the full matrix order at an actual modulus.
On \(B\mid k\), avoiding the intrinsic predecessor divisors
\(423,1551,4717\) is equivalent to \(47\nmid k\) and \(53\cdot89\nmid k\).
The retained shift-10 witness is 283 at \(j=42\bmod141\).
Its other phase \(98\bmod141\) fails modulo 3.
At shift 2, use 211 at \(56\bmod106\) when \(53\nmid k\)
or 179 at \(32\bmod89\) when \(89\nmid k\).
[Verified predecessor #3696](https://github.com/Samsen879/a303656/blob/7a3f365bb297fb8ad9c03108fdb97094d20e3641/analysis/jr3-29-divisible-smooth81-uniform-repair/PROOF.md)

## Exact 47 phase and native witnesses

Write \(\lambda=4+\sqrt{15}\), \(g=\lambda^2\), \(Y=\lambda^{2j+1}\).
The identity \(R_s=18-s+7(Y+Y^{-1})\) gives the shift-6 roots
\(\beta^{\pm1}\) where \(\beta=(-6+\sqrt{-13})/7\).
At a scalar root \(a\bmod h\), \(h=\operatorname{ord}_p(g)\), the
two marked orders are \(m=h/\gcd(h,a)\) and \(m'=h/\gcd(h,a+1)\).
Pairing with 283 requires \(a=42\bmod47\) if \(47\mid h\).
This is exactly the power test \((g^a)^{h/47}=g^{42h/47}\).
In particular both marked orders must have the full 47-part of \(h\),
since 42 and 43 are units modulo 47. If \(v_{47}(m)<v_{47}(h)\),
the two addresses are \(0,-1\bmod47\) and both fail. This exclusion
holds at every conductor and even if the candidate has odd terminal depth.

A native example of the exclusion is \(p=36830692343\), with
\(h=18415346172=4\cdot3\cdot47^2\cdot199\cdot3491\) and \(a=9403581024\).
Its order-47 mark has exact original depth one at the zero prime digit,
with unit \(23408662017\). The reflected address is \(9011765147\).
The literal control below gives a full return with an exact shift-6
valuation even though the 283 phase cannot be joined.

The following table gives the new usable orientations. The unit
is \(R_6(j)/p\bmod p\) at \(j=a\bmod h,\ j=0\bmod p\).

| \(p\) | Exact \(h\) | \(a\) | \(m\) | Unit |
|---:|---:|---:|---:|---:|
| 8723387 | \(3\cdot47\cdot15467\) | 1881405 | \(47\cdot15467\) | 8276120 |
| 623239367 | \(4\cdot3\cdot19\cdot1366753\) | 32802072 | 19 | 397590481 |
| 58963 | \(3\cdot31\cdot317\) | 2853 | 31 | 49542 |
| 4451 | \(25\cdot89\) | 400 | 89 | 3097 |

At 8723387 the address is \(42\bmod47\) and \(0\bmod3\).
Thus the witness pays the entire scalar 3-clock at arbitrarily large
\(v_3(k)\), while matching the exact 47 phase. The first three rows
pair with either retained shift-2 route and with 283. For each row the
only unpaid full-return primes are those in \(m\), and the reflected
phase fails modulo 3. The last row pairs with 211. Both of its
addresses are \(44\bmod89\), whereas 179 requires 32 or 56.
The reflected 4451 address is also incompatible with \(5\mid k\).
The retained units for 211, 179, and 283 at the displayed phases
and zero witness digits are 92, 37, and 122. Each selected scalar period
\(h\) has \(g^{hp}=1\bmod p^2\). The digit primes are distinct and divide none of the three scalar
periods in any of the proposed triples. The zero digits can be imposed
by CRT, including when \(k\) contains arbitrary powers of these primes.

Consequently, on the specified cylinder outside the intrinsic
divisors, the augmented panel succeeds exactly when
\[
 19\cdot31\cdot15467\nmid k
 \quad\text{or}\quad (53\nmid k\ \text{and}\ 89\nmid k).
\]
Writing \(Q=19\cdot31\cdot15467=9110063\), the minimized basis for
the full augmented panel is
\[
 \{423,\ 1551,\ 4717,\ 708975003663228285,\ 1190542930679760705\}
   =\{423,\ 1551,\ 4717,\ BQ\cdot53,\ BQ\cdot89\}.
\]
Outside the intrinsic failures the predecessor fails only on \(B\mid k\),
so the displayed criterion gives the complete replacement.
The five entries are incomparable divisibility generators.

## Criterion for uniform coverage by a finite menu

On the even arm where \(89\mid k\) and \(53\nmid k\), a finite
shift-6 menu works uniformly with the retained shifts exactly if
it has an actual mark supported on \(S=\{47,53\}\), satisfying
the scalar locks at 211 and 283 and having odd terminal depth.
On the even arm where \(53\mid k\) and \(89\nmid k\), the
corresponding criterion uses \(S=\{47,89\}\) and either phase of 179.
Covering both arms suffices for all orders in the cylinder outside
the intrinsic divisors. Indeed, an order with both 53 and 89 absent,
or an odd order in one arm, divides an even order in a covered arm.

For necessity, the congruence \(h/\gcd(h,a)=m\) shows that an
unpaid prime outside \(S\) can be forced into \(k\) to its full
scalar exponent. For each finite list, take their lcm together
with the original arm divisors. If a smooth surviving mark has
even terminal depth \(\tau=v_p(\eta^m-1)\), force \(p^\tau\mid k\),
where \(\eta\) is the selected ratio \(\beta^{\pm1}/\lambda\).
The terminal depth is finite. If the ratio were a root of unity,
then the two roots would be algebraic integers with nonintegral
rational trace \(-12/7\). For an actual scalar root,
\[
 v_p(R_6(j))=v_p(g^{mj}-\eta^m),\qquad
 v_p(g^{mj}-1)=v_p(g^h-1)+v_p(j).
\]
The first identity uses the simple root and \(p\nmid m\).
The second is odd-prime lifting since \(h\mid mj\) and \(p\nmid hm\).
Thus \(p^\tau\mid j\) freezes the original valuation at \(\tau\).
These exponents may all be imposed while retaining the arm.
The only inert prime among the excluded clocks \(47,53,89\)
is 47, where the opposite Frobenius signs of 15 and \(-13\)
preclude a root. The bad primes 3, 7 and 11 give no root by direct
reduction of \(70u^2-2\). A prime shared with a retained witness
cannot divide both residuals, whose difference has absolute value 4.
The saturated even order \(K\) is realized at \(y_{K/2}\)
by the full-order lemma below.

For sufficiency, a smooth phase already pays every return prime
outside \(S\). Impose the two retained zero digits and
\(j=0\bmod p^\tau\). These digits are compatible because their
primes are outside \(S\), \(p\nmid h\), and an eligible \(p\)
does not divide the retained scalar periods. The identities
give the exact odd depth at shift 6. This criterion is structural.
The two failures above are specific to the augmented finite panel.

## Literal full orders and residuals

Let \(\lambda^d=x_d+y_d\sqrt{15}\) and \(D_0=\{27,5,529,29,709\}\).
For \(d\ge2\), the full order modulo \(y_d\) is \(2d\).
The norm identity gives a return at \(2d\). A proper order is at
most \(d\). At a smaller exponent \(v\) the two off-diagonal entries
require \(y_d\mid y_v\), impossible by strict increase.
At \(d\), \(3y_d<x_d-1<4y_d\) excludes identity.
These inequalities follow from \(x_d^2=15y_d^2+1\) and \(y_d>1\).
Thus at \(M=\operatorname{lcm}(y_d:d\in D_0\cup E)\) the actual
full order is the lcm of the \(2d\).

| Extra \(E\) | Exact \(k\) | Literal \(j\) | Witnesses at shifts \(2,6,10\) | Residuals modulo their squares |
|---|---:|---:|---|---|
| \(19,31,89\) | 153946199092230 | 716863347175685303163047689563390 | 211, 8723387, 283 | 19412, 72195797618440, 34526 |
| \(19,31,53\) | 91675826425710 | 2077849654101735953467893250780260 | 179, 8723387, 283 | 6623, 72195797618440, 34526 |
| \(19,31,15467\) | 26753773723140690 | 6242862810056509400733376178850 | 211, 4451, 283 | 19412, 13784747, 34526 |
| \(89\) | 261368759070 | 106775760469311208666815633609693300 | 211, 36830692343 (shifts 2 and 6) | 19412, 862157228909396835831 |

Every listed residual has exact depth one. The first two rows
force the two distinct shift-2 routes. The last row illustrates
the structural 47 obstruction. The two remaining basis terms
are also realized by the native lcm construction, by adjoining
the three factors of \(Q\) and 53 or 89 to \(D_0\).

Run `python3 -I -B -O replay.py`. The verifier uses the already
verified predecessor basis and checks the new witnesses, native
orders, literal residues and minimized replacement. The
unrestricted A303656 conjecture remains open.
