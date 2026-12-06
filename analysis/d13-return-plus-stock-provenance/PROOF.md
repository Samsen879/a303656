# Signed-provenance transfer to the other D=13 receiver

## A distinct original chart

Use frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d and the second exact axis from #2339 at 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24. The complete receiver U_* is reconstructed by the pinned anchor code and has tag 337744603. Both heads, all 49 marked valuation cells and all 42 inert reads are checked. This is the existing second P6 witness.

Write B=3^92378, g=3^22610, A=(B−g)/2, S=(B+g)/2, F=f34=Phi_15504(3) and G=f36=Phi_139536(3)/5302369. The literal quotient is N=S/(gFG). The chart keeps the published integer a and b=A/a fixed. It lets the actual plus allocations vary at J=F, tau=1431,

    d=c e,  t=h k,  c=3^21179 F,  h=3^1431 G,
    e k=N.

The original anchor has v3(a)=22610, v3(d)=21179 and v3(t)=1431. The signed roots are L=b−13a, M=b+13a, T=t−13d, V=t+13d. Keep the native positive T direction, with L<0 and V>T. All original cuts and trace checks below use this same signed chart.

The movable stock is every actual entry 1 through 26 in the pinned compact plus stock, in its original zero-based numbering. Entry 3 equals 577 and is treated separately. The other 25 entries are pairwise coprime, odd units modulo 13×577, and each is held wholly by exactly one anchor side. All complementary factors are frozen. The actual e-core C satisfies C times the product of the full movable inventory divides N. This authenticates all 2^26 allowed allocations, including both 577 directions. It does not treat unknown factors outside the declared inventory as movable.

## Invert the physical plus axis before reconstruction

The energy in the original orientation is

    U' = B + (L^2 + T^2)/26.

For fixed L<0, the strict ordinary lower height is automatic for any feasible integer U'. The full inclusive upper height and the native positive direction give exactly

    1 <= T <= T_max = floor(sqrt(26(V_max−B)−L^2)),
    V_max = floor(sqrt(2 B^2+25)).

The remaining condition depends on the plus axis. Since T(e)=S/(ce)−13ce is decreasing for positive e, and T(t)=t−13S/t is increasing, the inverse endpoints are

    e(T) = (sqrt(T^2+52S)−T)/(26c),
    t(T) = (sqrt(T^2+52S)+T)/2.

Consequently the integer e window is [ceil(e(T_max)),floor(e(1))], and the integer t window is [ceil(t(1)),floor(t(T_max))]. These are oriented inverses of the same physical interval when d t=S. The checker re-establishes both endpoints of both windows, including both nearby rejected integers, using direct signs of S−13 c^2 e^2−Tce and t^2−13S−Tt. It verifies both windows on every reconstructed candidate. This transfers the prior graph kernel from a signed L inverse on the minus axis to a decreasing signed T inverse on the plus axis.

For the exact receiver, fixing L also fixes T^2. On the positive sheet monotonicity gives at most one d; the published d attains it. On the other energy sheet the sole rational reflection is (d',t')=(t/13,13d). At the real source t=1 modulo 13, so it is nonintegral. This signed adverse illustrates why an opposing energy sheet cannot be turned into another literal plus pair. This exact fixed-minus uniqueness argument does not depend on the 26-owner chart. The reconstruction counts below refer to the broader geometric-height gate before it.

## Both allocations of the nonunit marker

Write p=577 and N=p N0 where p occurs exactly once. The constants c,h and the e-core C are p-units. Let i=0 or 1 indicate whether p stays in k or moves to e. For a product X of the selected actual unit owners,

    e=C p^i X,  k=N/e.

Modulo 13 the original coordinate condition reduces to t=5b, because the evenness part is preserved by exchanging odd stock. As all plus divisors are units at 13, this is equivalent to e=e_* and hence to one normalized X address for each i.

For the fixed-U necessary trace at 577,

    169 d^2 + t^2 = 169 d_*^2 mod p,

since at the anchor e_* is a p-unit and t_* is zero. When i=0, t is zero and X=±e_*/C mod p. When i=1, d is zero, t=h N0/(C X) mod p, and X=±h N0/(13 d_* C) mod p. These are distinct uses of a unit inverse. More generally, whenever v_p(N)=1 and p does not divide 13 c h, solve the trace for whichever coordinate remains a unit on the branch. The branch with a unit reciprocal needs the inverse address. A zero trace cannot be met in that regime. The verifier independently reads the trace and direction for all unit CRT residues and compares with the two formulas. The two native target sets are disjoint. Using the first formula in the second branch would miss genuine chart stock.

The product cut for the lazy signed-provenance graph is [ceil(e_min/(C p^i)),floor(e_max/(C p^i))]. The two 25-unit-owner halves use key degree zero and multiplicative residue modulo 13×577. Each graph box has attained extrema and an exact assignment count. It is retired only by an exact strict inequality, or handled by recursive owner splitting. The certificate stream records cells, disjoint frontier leaves and bounds under their authentic CRT keys. Its digest is canonical. Omitting a terminal subtree in either p-allocation branch must fail verification.

## Exact native result and costs

| Real 577 owner | CRT-compatible assignments | Below the product cut | Above the product cut | Reconstructed plus pairs |
| --- | ---: | ---: | ---: | ---: |
| k | 9,685 | 8,483 | 1,192 | 10 |
| e | 9,761 | 8,443 | 1,299 | 19 |
| Total | 19,446 | 16,926 | 2,491 | 29 |

The graph queries 9,586 compatible root cells and visits 13,924 boxes. These counts, and the reduction from 19,446 potential whole plus reconstructions to 29, are for this chart. They exclude the setup cost and make no asymptotic or wall-time speedup claim. The optional audit builds exact scalar half supports independently and compares the three-way mass cut and each surviving signed stock word for all 19,446 matched assignments. Those are actual stock assignments. No ambient congruence integers contribute to any ledger count.

All 29 emitted pairs are reconstructed as original integers and pass the ordinary height, both heads, both signed Gaussian products at their respective energies, literal e k=N, and both physical endpoint windows. Each pays the two original fixed-U corner-sum equations explicitly. Exactly one returns the fixed receiver, the existing second #2339 seven-row anchor. Other geometric hits are not fixed-U witnesses. The receipt records their exact rows and all-inert flags separately. Six physical choices with 577 newly in e pass all 42 inert checks at their own receivers, so the wrong fixed-owner gate would discard real height-compatible native axes. Nothing here exhausts arbitrary simultaneous changes of the two axes.

## Offline replay

Materialize the four files in sources.json. AXES is the literal second-witness source file of #2339; the original phase checker and compact stock are independently pinned. LAZY_REPLAY is the signed-provenance decision code from the previous package. Both paths below regenerate the same receipt. The audit path compares every exact compatible signed word.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py --audit AXES PHASE COMPACT_STOCK LAZY_REPLAY | cmp - receipt.json
~~~

Published signed-provenance dependency: [#3627](https://github.com/Samsen879/a303656/blob/b1be82df3e37e8655ea8526294af8b499e71e541/analysis/d13-lazy-signed-stock-certificates/replay.py).
