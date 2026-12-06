# A shared residue for the plus energy from two typed primitive norms

## Both reciprocal equations yield the same rational amount

Keep the original B=3^92378, g=3^22610, A=(B−g)/2, S=(B+g)/2, positive literal a b=A and d t=S, and a fixed receiver U. Put K=26U and D=Bg. Write m_+,m_- for the primitive sums of squares of (b,t) and (a,d), respectively. The preceding primitive norm theorem gives their coprimality, their product bound, and the two exact reciprocal conditions

    K b²+169D = 0 mod m_+,
    K a²+D = 0 mod m_-.

Since b²+t² is zero modulo m_+ and a²+d² is zero modulo m_-, these conditions become

    K t²=169D mod m_+,
    K d²=D mod m_-.

The native orientation has m_-=a_0²+d_0² a unit at 13. Also m_+ is divisible by 13. For a genuine solution with U a 13-unit, its 13-valuation is exactly one. The first congruence has the difference of terms of valuations one and two, as t is a 13-unit. Accordingly put n_+=m_+/13, n_-=m_- and Q=n_+ n_-. The factor 13 is removed only for inversion. The verifier checks both original conditions at the full unmodified moduli before accepting a reconstructed pair.

All prime factors of Q avoid 3 and 13, and any solution requires gcd(K,Q)=1. This follows from the two equations, using that t is a unit at n_+ and d is a unit at n_-. The opposite coordinate need not be a unit. To project the equations, invert the **known unit half** in each component and use the literal product d² t²=S². In the first component

    t²=169D/K,  d²=KS²/(169D)  mod n_+.

In the second component

    d²=D/K,     t²=KS²/D       mod n_-.

As a result both residue checks predict the same plus energy H=t²+169d²:

    H = KS²/D + 169D/K  mod Q.

This is one reduction of a fixed rational number at the target U. It uses no direction-specific rational numerator and no separate CRT assembly of factor roots. All inverses used in this equation exist modulo Q. The result is invariant under processing the two components in either order.

A useful equivalent common dividend for a **fixed** plus pair d,t is

    Phi = K²S²−KD H+169D²
        = (K t²−169D)(K d²−D).

Every authentic normalized product modulus Q must divide this exact integer. It can be cached across all direction families sharing that plus pair. The test is a necessary product test, with typed confirmation described below.

## Clipped reconstruction before any direction or phase sweep

For actual primitive norm inputs, m_+m_-≥(B/g)² by the literal product and Cauchy inequality. Hence Q≥(B/g)²/13>26 Vmax for the native constants, where Vmax=floor(sqrt(2B²+25)). The least nonnegative residue of the shared rational amount is the only possible integer plus energy in the entire physical range. It is rejected immediately if it misses the exact clipped interval.

The replay uses the original #2217 sheet L=b−13a>0>T=t−13d. The integer directed b and t boxes come from the signed fixed-energy endpoints. On these sheets H_+(t)=t²+169S²/t² decreases, and H_-(b)=b²+169A²/b² increases. Thus for endpoint boxes [b0,b1],[t0,t1], the integer plus-energy clipping is the intersection of the exact directed intervals

    [ceil H_+(t1), floor H_+(t0)],
    [ceil(K−H_-(b1)), floor(K−H_-(b0))],
    [26S+1, K−26A−1].

Each endpoint is evaluated as a rational number before rounding. The original b and t windows and their two exterior seams are verified separately.

If the unique residue is in that interval, take the four signed square roots from

    L²=K−H−26A,  M²=K−H+26A,
    T²=H−26S,    V²=H+26S.

Use L>0>T, M,V positive, and reconstruct b=(M+L)/2, a=(M−L)/26, t=(V+T)/2, d=(V−T)/26. Pay the exact integer square tests, divisions, both endpoint cuts, Gaussian orientation, original products a b=A and d t=S, and the original label G and phase with literal e k=N. Finally recompute the ordered primitive moduli of these actual axes and check both full original congruences. Only that whole chain accepts.

Thus, given an ordered primitive norm pair and target U on this sheet, the method either rejects or recovers one literal axis pair. It requires no root search over slope families. A common energy hit alone is a necessary gate. In particular the shared residue depends on the product Q and does not retain which modulus belonged to which direction.

## Literal #2217 and typed limits

Use the immutable #2217 axis certificate at 1d86172c73d27378b2fe492e37253ed31b9d05ba. The frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The genuine source receiver is 3605247835 on the G phase tau=22597 with label factors d=3^13 G e, t=3^22597 F k. The replay reconstructs all four source axes from the single shared residue at the actual ordered norms, and confirms the original five rows, both heads, both Gaussian products, ordinary height and the 42 inert tests. It uses the existing true row profile and does not claim an additional marked row.

- Swapping the two normalized moduli produces the deliberately mis-typed pair (13m_-,m_+/13). It gives the identical candidate energy and even returns the genuine integer axes at that energy, but both original typed congruences fail on those input moduli. This native tamper shows why the shared product must not replace both typed gates.
- The exact minus exchanges (19,103,3079) to (647,12853), and (409,61561,49637281) to (10512289,129349873), keep the original plus axes and literal e k=N. Their own ordinary-height receivers are 2459397019 and 2408154075. Their ordered norm pairs do not divide the shared fixed-plus dividend and produce energy residues outside the exact clipped interval for the fixed #2217 U. This rejects both without attempting any signed square roots. Both controls retain exact factor products, original orientation, both heads, both Gaussian norms and all inert tests at their own receivers.
- The second exchange has 97 dividing t and m_-, while d is a unit modulo m_-. At its own receiver the method reconstructs the true axes. A different unit d-address obtained by adding a multiple of m_-/97 has the same projected product d²t² modulo m_-, but its original Kd²=D congruence fails. This exact modular adverse uses the genuine native nonunit, and the altered address is not claimed as literal stock. Reading the shared energy from the known unit coordinate on each side avoids assuming t invertible modulo m_-.

No phase window or prime panel is scanned. The test works across any supplied candidate direction pairs satisfying the stated native prerequisites, keeps the original signed and literal checks, and does not claim a full search over those pairs.

## Offline replay

The standard-library replay uses just the immutable #2217 source pinned in sources.json. It authenticates that file before running it.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py LITERAL_2217.py | cmp - receipt.json
~~~
