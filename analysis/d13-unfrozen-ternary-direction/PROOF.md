# Ternary direction families and a scan-free original phase test

## A single direction in every ternary family

Use the original constants B=3^92378, g=3^22610, A=(B−g)/2, S=(B+g)/2 and the genuine positive integer axes ab=A, dt=S. Both fixed receivers come from #2339 at immutable head 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24, on frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d. Consider the original signed sheet L=b−13a<0<T=t−13d and the ordinary height B<U<=Vmax=floor(sqrt(2B²+25)).

The true slope rho=t/b satisfies a structural bound

    1 < rho < 3.

For the lower inequality use b²<13A and t²>13S. For the upper, the fixed energy is the sum of b²+t² and 169(a²+d²), with total 26U. Their product is at most (13U)² and also equals

    169 (1+rho²)(A²+S²/rho²).

Thus rho>=3 would imply U²>=10A², whereas the exact original constants satisfy 10A²>2B²+25. This comparison requires no floating point and is independent of phase and factor inventory.

Let a ternary direction family be all ratios r0*3^z, where z is any integer and r0 is a positive reduced rational with 3-unit numerator and denominator. At most one family direction belongs to (1,3), since adjacent family ratios differ by a factor of three. A ratio equal to a pure power of three has none. For every other family the unique candidate is selected by exact integer logarithmic comparisons. No exponent interval is scanned. This supplies a structural exclusion of every other signed direction in the same family before any phase or divisor tests.

For a fixed label J, let P be a candidate coefficient k(a/13) and A0=A/13. Its ratio is

    rho=3^tau (FG/J) P/A0.

Consequently specifying only the 3-free core of P specifies the entire ternary direction family, independently of tau. It determines at most one genuine original signed ratio. The argument applies to the ratio family even when the label has not yet been fixed.

## Phase, integer scale and exact clipped reconstruction

Use the actual middle-plus condition 0<tau<22610 and write d=3^(22610−tau) J e and t=3^tau (FG/J) k, with e k=N and v3(N)=0. Both d,t are then divisible by three. At either fixed receiver the head U=2 modulo 3 forces precisely one of a,b to be a unit there. Thus v3(b) is either 22610 or zero. For z=v3(rho),

- If −22610<z<0, tau=22610+z and h=gcd(b,t)=3^tau.
- If 0<z<22610, tau=z and h=1.
- The other z cannot occur in this middle-plus chart.

If the candidate reduced direction is u/v, any actual pair has t=u h and b=v h. The common scale is an exact power of three since it divides gcd(A,S)=3^22610. The formulas above recover it directly from z. Thus the decoded middle phase, b and t are determined without guessing a phase.

All authentic fixed-energy axes have L²+T²=R=26(U−B). Put W=floor(sqrt(R−1)). Given the strict signs, both unknown roots lie in the outer signed cuts −W<=L<=−1 and 1<=T<=W. Convert them to integer b and t windows using their increasing inverses

    b=(L+sqrt(L²+52A))/2,
    t=(T+sqrt(T²+52S))/2.

The lower and upper roundings are exact. The replay verifies the original expressions on the adjacent exterior integers. Any additional authenticated signed cuts can be intersected with these windows. Check the recovered a=A/b and d=S/t by literal division, the signed Gaussian direction by its two numerators modulo 26, and the raw fixed-energy equality. Then test the two authentic label factorizations. They read e and k by exact division and check e k=N. At most one label can pass because F,G,N have disjoint support and F,G>1. Each gate is an independent exact test of the recovered pair and their conjunction is necessary and sufficient for this middle-plus family. No phase or factor allocation sweep is needed. The two original phase-labelled anchors are recovered from their unlabelled direction cores as follows.

| Fixed receiver tag | v3(rho) | Recovered phase tau | Common scale exponent |
| --- | ---: | ---: | ---: |
| 1694572635 | −19486 | 3124 | 3124 |
| 337744603 | 1431 | 1431 | 0 |

For a literal distinct control, advance each anchor phase by 39 with d'=d/3^39, t'=3^39 t and the same actual e,k and a,b. These are exact positive stock allocations with signed Gaussian integrality, both original norm identities and both heads at their own energies. Their exact coefficient P is unchanged. Their ratios and common scales have the same residues as the anchors modulo 169 since 3^39=1 modulo 169. They lie in the same ternary direction families. Their t values exceed the original fixed-U signed endpoint and their ratio exceeds 3. Thus the real cut removes a direction family member even when the projected 13-adic address, orientation and authentic phase quotient are retained.

## Exact real interval test and a native limit

For a given rational direction u/v and original integer endpoint windows, a positive real scale h is possible only in

    [max(b0/v,t0/u), min(b1/v,t1/u)].

To test exact fixed energy over this continuous interval, put w=h² and clear denominators. The condition is a zero of

    u²v²(u²+v²) w² − 26U u²v² w + 169[(Au)²+(Sv)²].

This gives an exact, order-independent interval test using rational arithmetic. On the squared interval the polynomial is convex. Its minimum is its value at the vertex clipped to the interval and its maximum is at an endpoint. A zero exists exactly when the minimum is nonpositive and the maximum is nonnegative. There is no endpoint sorting by approximate roots and no test of individual allocations. Strict signs positive, negative, positive at the left end, vertex and right end give two distinct interior real scales.

The replay uses a distinct actual in-height, all-inert stock point at own receiver tag 3392730843 as a countercontrol for fixed receiver 337744603. It holds the second anchor's minus axis fixed and moves actual compact plus indices 6,7,8,9,10,14,22,24 out of e and indices 3,1,11,12,13,26 into e, in zero-based numbering. The transfer is exact and retains the real phase, orientation, both Gaussian products and literal e k=N. At the target U its rational ratio has polynomial signs positive, negative, positive. Both real roots are interior to the actual signed endpoint windows. However only one integral common scale can satisfy the true phase and products. At that scale the fixed-energy polynomial is nonzero. The countercontrol therefore preserves genuine stock and gives a rational direction that cannot be eliminated by the real endpoint and exact-real-energy tests alone. Its own U is not the fixed target.

## Offline replay

All five inputs are pinned in sources.json. The verifier reconstructs the exact controls from their named factors and does not scan a phase menu, a residue panel or an allocation chart.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES PHASE STOCK RETURN_REPLAY CLIPPED_REPLAY | cmp - receipt.json
~~~

The uniqueness claim is per ternary direction family in the genuine middle-plus signed sheet. It leaves distinct 3-free direction families open.
