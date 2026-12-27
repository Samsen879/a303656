# CORE-X90 — Pointwise obstruction at actual parity-row edges

Source baseline: wave4/integration at 9ac8dbc45a6cbd78d17d94addbd9584a1a9d4296. P39's leakage description is supplied in the task. No P39 score formula is assumed here. See [X87](CORE-X87-rectangle-parity.md) for private witnesses in prescribed rectangles.

## A complete edge counterexample

For each odd c and each parity e of d, take the greatest d of parity e with R=n-3^c-5^d>0, whenever such a d exists. The proposed edge principle that some such R is a norm at every n≡1 (mod 84) fails at n=6301. Exactly c=1,3,5,7 occur, and the maximum d is 4 or 5 according to parity. Each row can be checked by 3^c+5^d<n<3^c+5^(d+2).

| c | d | R | Factorization |
|---:|---:|---:|---|
| 1 | 4 | 5673 | 3·31·61 |
| 1 | 5 | 3173 | 19·167 |
| 3 | 4 | 5649 | 3·7·269 |
| 3 | 5 | 3149 | 47·67 |
| 5 | 4 | 5433 | 3·1811 |
| 5 | 5 | 2933 | 7·419 |
| 7 | 4 | 3489 | 3·1163 |
| 7 | 5 | 989 | 23·43 |

Every edge has an exact valuation 1 at an inert prime. Prime 3 occurs to valuation 1 at all four even-column edges. Prime 7 occurs to valuation 1 at (3,4) and (5,5). The interior cell (1,2) has R=6273=33²+72². The same residual occurs at (3,0). All shifts are even, so zero is impossible across the entire menu.

One check enumerated actual rows and tested sums of squares directly. A second generated edges by multiplying the column power by 25 and used independent trial division for complete factorizations.

## What the cofactor cutoff and sharing actually imply

Here R≡1 (mod 4), so its odd inert support has even cardinality. If R survives all odd-valuation inert tests through a real cutoff B≥1, any remaining failure needs two distinct inert primes above B. Thus R≤B² suffices for a norm under that screening premise. More precisely let D be the product of the screened primes with odd valuation. If D>1 the residual is already blocked. For D=1 the same criterion can use the squarefree kernel of R in place of R. In particular R=989 survives through 22, and its exact odd inert pair is 23 and 43.

For two edges X,Y at distinct shifts with Δ=X−Y, one has min(v_p(X),v_p(Y))=v_p(gcd(X,Δ)). If the valuations differ, their minimum equals v_p(Δ). With g=gcd(X,Y), the parity vector of XY is that of (X/g)(Y/g), whose two factors are coprime. This removes shared parity in a product and coexists with simultaneous odd valuations at both edges, as the exact table shows.

## Any fixed finite set of rows can have private witnesses at its actual edges

Fix a nonempty finite set C of positive odd exponents and a bound B. There are infinitely many targets in 1 mod 84 such that both true parity edges in each row c∈C have distinct assigned inert primes above B, each with valuation exactly 1 at its own edge and valuation 0 at all other designated edges.

Use the distinct offsets s=3^c for the odd edge and s=3^c−4 for the even edge. Distinctness follows since the differences of the odd powers of 3 are multiples of 24. Choose a distinct p_s≡3 (mod 4) above max(B,7) avoiding every nonzero offset difference. Infinitely many such primes exist by the elementary 4k−1 argument. By CRT choose K>max 3^c with K≡−4 (mod 84) and K≡s+p_s (mod p_s²). Let L be the least common multiple of the orders of 5 modulo 84 and all p_s². For D=1+tL and t sufficiently large, D is odd and n=5^D+K≡1 (mod 84). Since 0<K−3^c<4·5^D, the greatest legal d is D and the opposite-parity edge is D−1. Their positive residuals are K−3^c and 4·5^(D−1)+K−3^c. Modulo every chosen p_s² they are K minus the corresponding offset. The congruences give exact valuation 1 and the exclusions give privacy across all designated edges.

For C={1,3}, take offsets (3,−1,27,23), primes (11,19,23,31), K=907934047100 and L=13411530. Direct modular checks give the claimed digits, privacy and order divisibilities. For t≥1 the height inequality follows already from 4·5^18>K.

This family controls a preassigned finite set of actual rows. The number of legal rows grows with the target, so it gives no growing-menu coverage guarantee. The finite example refutes the universal edge selector even with complete overlap data. These results do not imply failure of an edge-assisted estimate that also uses interior residuals. No general score bound or settlement is obtained.
