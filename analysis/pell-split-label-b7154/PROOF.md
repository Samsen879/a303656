# Split labels: a uniform squarefree invariant and a complete b≤7154 slice

For integers a,b≥0, s=3^a+5^b>32, the square test 15(s−4)(s−32) square holds in the union b≤7154 or a≤7 exactly for (a,b)=(2,2),(3,2),(6,2). There is no bound on a in the first slice. Use the [three seeds and exact 10^10000 height check](https://github.com/Samsen879/a303656/commit/c3bef98c92001be945ee1c1ab7df1cb5714771d7), [modular gates](https://github.com/Samsen879/a303656/commit/daa1ac524b6d45545eb3ee2b945322316003e7c7), and [small-slice theorem](https://github.com/Samsen879/a303656/commit/58e6718cf266d75118f9d5afcbb27f0774f75fa9).

## Squarefree factors by parity

In seed order (14,0),(16,2),(34,8) for x=s−18, the ordered pairs (d,e) with s−4=d u² and s−32=e v² are respectively
(7,105)/(70,42), (30,2)/(3,5), and (3,5)/(30,2), where each slash separates even and odd indices. At s=32 use v=0 and then discard that shift. Check the first two states of each seed. For a two-step Pell update x'=31x+120z, set A=√(x+14), B=√(x−14). Since AB=√15 z and z≥0, the new square roots are 4A+√15 B and √15 A+4B. If A=√d u and B=√e v, and f=gcd(d,e), then de=15f² and the update is (4u+(e/f)v,(d/f)u+4v), with integer coefficients. Thus the squarefree factors persist at each parity.

The mod-72 and mod-5 gates give: odd b implies the first seed and a≡3 mod 4; even b goes to the second or third seed, with a≡2 or 3 mod 4. If a≡3 then s≡2 mod 5, so 5 does not divide s−4 and d is prime to 5. If a≡2 then s≡4 mod 5, so e is prime to 5. Comparing the pairs, only (7,105) occurs when b is odd, only (30,2) when both exponents are even, and only (3,5) when b is even and a is odd.

## Complete scalar cycles for two branches

For a≥8, odd b requires 3^a=3^(11+4t); even b/even a requires 3^a=3^(10+4t), t≥0. The corresponding two-step shift sequences start at (32,452) and at either (34,754) or (274,15874). In each case the recurrence is s_(j+2)=62s_(j+1)−s_j−1080. Each ordered state has a complete cycle modulo every test modulus because the update has invertible linear part. Multiplication by 81 generates the complete power tail, stopping at the first repeated scalar state and retaining any initial transient. Thus one modulus suffices to exclude a whole a progression if the two residue sets miss after adding 5^b. The replay verifies this exclusion for each of the 7,152 values of b from 3 through 7154 in the relevant parity branch (using the union of both seed residue sets in the even case). CRT sufficiency is not assumed.

## Height reduction for the remaining branch

When b is even and a is odd, d=3 gives s−4=3w². Write U=3^((a−1)/2) and V=5^b. Then w²−U²=(V−4)/3>0. The next square forces 2U+1≤(V−4)/3, so U≤(V−7)/6. Consequently s=3U²+V≤(V²−2V+49)/12 < V²/12 for V≥25. For b≤7154 the literal integer inequality 5^14308 < 12·10^10000 puts this entire branch under the verified height limit. The linked small-slice theorem handles a≤7 or b≤2, and the linked height computation includes and verifies all three surviving labels.

Unknown labels must now have a≥8 and b≥7155; the general intersection is not classified. Run `python3 -I -O -B replay.py`.
