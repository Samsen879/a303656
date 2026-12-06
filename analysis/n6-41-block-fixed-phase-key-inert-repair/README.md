**Two nontrivial exchanges preserve the common-phase keys. One repairs the second control’s sole inert failure, but neither adds a row.** The new integer control has tag **`872489051`** and passes ordinary height, both heads, both Gaussian identities, both exact large rows, and all 42 inert checks.

I held each control’s high-block allocation and its assignment of \(2,956353,5301533\) fixed. I independently reallocated **all 41 nonspecial blocks below index 44**, the complement of the previous 32-block scan. This gives \(3\cdot2^{40}\) low allocations per control. Both controls use the same original low allocation, so their key-preserving exchanges share one meet-in-the-middle computation. The two full keys are `3437747812` and `1868026526`.

### Exact obstruction and shortlist

The shared low-factor address has **863** allocations. For any of them, write \(F\) for its ratio to the original low product. The fixed common-phase key determines \(\Delta k\bmod646\), and the physical coordinate ratio is \(R=F3^{\Delta k}\). The global minus-height interval \([L,H]\) forces \(L/H\le R\le H/L\). This cut leaves four possibilities, independently of the high blocks and of the particular matched plus word. The dyadic head requires \(R^2\equiv1\bmod32\), removing one more.

| Low half codes | Phase change | \(R\bmod32\) | Result |
|---|---:|---:|---|
| `(860207,341996)` | \(-140\) | 17 | Survives |
| `(1218771,608311)` | 0 | 1 | Original |
| `(433422,678056)` | \(-32\) | 25 | Dyadic veto |
| `(1562061,1334889)` | \(-247\) | 31 | Survives |

All three surviving allocations attain exact ordinary height for each of the two controls and pass both exact large rows. **None of the six integer targets has \(U\equiv\pm1\)** at any of the five missing row primes. This closes row improvement for these two fixed keys throughout the 41-block family.

The \(-140\) move on the second control gives phase `5330`, retains plus word `427031480`, and changes \(U\bmod23\) from 20 to 14. Their squares modulo 23 are 9 and 12, while \(3^{20748}\equiv9\bmod23\). The move removes the original \((23,1)\) failure and introduces no inert failure. Its height floor is `10929` on the scale of 10000. An independent integer reconstruction confirmed the row valuations and the \(U\) hash `ad89dd48725d927bb3491a9d02cc05415a70b5a7ceed89387741cc0f76fe9408`.

There is also an enumeration-free small-exchange rule. Write \(F=n/d\) in lowest terms and put \(M=956353\cdot5301533\). In the fixed-key family the two large-prime unit ratios have the same sign, so if \(R=u/v\) in lowest terms then \(M\mid u\mp v\). Both \(u,v\) are odd, hence \(2M\mid u\mp v\). Ordinary height gives \(1/4<R<4\), and the phase changes only the power of 3 on one side. Consequently \(u+v<5\max(n,d)\). If
\[
\max(n,d)\le \lfloor 2M/5\rfloor=2028054795659,
\]
the only possible move is the identity. This rules out, for example, any reallocation restricted to \(5,7,13,19,37,41,73\) with their full frozen multiplicities. Changes of key remain open, as does the unrestricted seventh.



Extract the exact [#2140 N6 archive](https://github.com/Samsen879/a303656/pull/2140), check its internal hashes and run `python3 -B -u /absolute/path/to/verify.py` from `n6` with NumPy. The frozen high blocks and the two native controls come from #2189. The all-inert repair is not an extra row; changes of target key and the unrestricted integer seventh remain open.
