# Joint failure of the four designated shifts on one native return

Freeze the repository base at 21ca85cc4eb2058ea165ceedabeb60425532a54d.
Write \((u_j,v_j)^t=T^j(1,1)^t\), \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\), and \(n_j=70u_j^2+4=42v_j^2+32\) on nonnegative indices.

**Theorem.** Let \(M\ge1\), \(k=\operatorname{ord}_M(T)\), and assume \(\gcd(k,29\cdot53\cdot239)=1\). There is an infinite progression of ordinary nonnegative indices on which \(T^j\equiv I\bmod M\) and each of \(n_j-2,n_j-6,n_j-10,n_j-34\) has a finite odd valuation at a prime \(3\bmod4\). The first three valuations are exactly one at \(211,479,59\), respectively. The modulus condition includes every \(M=2^a3^b5^c\) with \(a,b,c\ge0\). It does not assert full JR4 for arbitrary moduli.

## Shift 10: complete base roots and exact lift

In the exact trace formula \(n_j-10=8+7(Y+Y^{-1})\), \(Y=(4+\sqrt{15})^{2j+1}\). At 59 reduce \(\sqrt{15}\) to 29. The element 33 has order 58; the two distinct roots of \(7Y^2+8Y+7\) are 18 and 23, which give precisely \(j\equiv11,17\bmod29\). The complete matrix read is
\[
T^{29}\equiv-I+59\begin{pmatrix}0&24\\40&0\end{pmatrix}\pmod{59^2}.
\]
Thus \(T^{3422}\equiv I\bmod59^2\); in the quadratic residual the global signs cancel. At \(j=a+29t\) the exact units to first lift are:

| \(a\) | \((n_j-10)/59\bmod59\) | excluded \(j\bmod59\) |
|---:|---:|---:|
| 11 | \(44+15t\) | 40 |
| 17 | \(29+44t\) | 18 |

On a progression \(e+D\mathbb Z_{\ge0}\) with \(29\nmid D\), both base classes are reachable in its first 29 indices. If \(59\mid D\), at least one class avoids the fixed excluded digit. Otherwise the first hit of either class and the point \(29D\) later cannot both be excluded. Hence an exact valuation one is attainable by \(e+57D\), and is retained by taking the step \(\operatorname{lcm}(D,3422)\). This is a new application of the two-root method, not an inference from independent hits.

## Compose on nested progressions, not on separate indices

1. Start with the complete return \(k\mathbb Z_{\ge0}\). By [the fixed shift-2 certificate](https://github.com/Samsen879/a303656/blob/fb4926999395df92fc1ebf6646d0a8d12ec1a91e/analysis/jr3-shift2-signed-trace-and-joint-26/PROOF.md), choose \(j\equiv56\bmod106\) and \(j\equiv0\bmod211\). The shared modulus with \(k\) divides \(2\cdot211\), compatible with the even shift-2 address, since \(53\nmid k\). This yields \(v_{211}=1\) on a subprogression with period \(\operatorname{lcm}(k,22366)\).
2. Apply [the fixed two-root shift-6 theorem](https://github.com/Samsen879/a303656/blob/02d0e9ebe002dbcf87b0a8b276990dae519ba23f/analysis/jr3-shift6-479-two-root-certificate/PROOF.md) within that subprogression, whose step is not divisible by 239. Refine the step by \(\operatorname{lcm}(\cdot,114481)\). Both prior conditions now hold on a single full-return progression, still of step not divisible by 29.
3. Apply the shift-10 result above, then refine the step by \(\operatorname{lcm}(\cdot,3422)\). The three exact odd valuations coexist. Now [fresh LR34](https://github.com/Samsen879/a303656/blob/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md) on this very progression chooses a shift-34 inert prime outside \(211,479,59\), with finite odd depth. Lock that depth by also taking the complete matrix period modulo the prime power one level higher. This yields an infinite progression with all four obstructions.

The complete orders modulo 2, 3, 5 are 2, 3, 10. Their lifts to prime powers multiply the orders only by powers of the base prime, so the hypothesis holds for every \(2/3/5\)-smooth modulus. If \(M=2^a5^c\), the fixed shift-34 address \(j=58\bmod3486\) from #3536 (valuation one at 83) can also replace fresh LR34: the period so far shares with 3486 only a factor 2, and the shift-2 condition makes the address even. This optional alternative is not needed for the theorem.

All residuals here are positive since \(n_j\ge74\). A positive control checks \(M=20\) and exact unit digits \(92,333,44,52\) at primes \(211,479,59,83\) at one return. An adverse control retains the same lower conditions at \(M=60\) and the digit 40 modulo 59: the first shift-10 root freezes at depth two while the second still has exact depth one. A finite check supports the constants; the preceding CRT and fresh-prime arguments supply the unbounded quantifier. Nothing here implies failure of the entire original menu.

## Replay

Run `python3 -I -B replay.py | cmp - REPLAY.txt` using Python's standard library. Do not use `-O`, which would drop finite check assertions.
