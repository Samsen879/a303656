# CORE-X100 — Transfer the odd row by fixed phase restrictions

A303656 remains unresolved. This note uses the P42 fourteen-chain theorem and its fixed-parameter P41 geometry. Fix the cutoff parameter and take the auxiliary primes 11, 23, 43 for the concrete choice η = 3^(-7). The construction below also works with P42's alternative auxiliary primes of orders 2·3^j for other fixed patch counts.

## Two whole odd branches at the same target

Write B = n−3^C. The original chains impose B = 5^α modulo p^(e+1), where e = v_p(5^ord_p(5)−1) is odd. A fixed finite set of digits at p ≠ 3 transfers to n−3 by taking C ≡ 1 modulo the lcm of the corresponding orders of 3 modulo p^(e+1), together with 6 and 342. This leaves the digit at 3 unchanged. The P41 recurrence with this fixed phase period still allows K ≡ 4 mod 6 and bounds n by a constant times the combined CRT modulus. This uses density of an irrational rotation on the fixed progression of C and the bounded waiting time for any fixed open interval.

For the 7 seed, α = −5, ord_7(5) = 6 and e = 1. For d ≡ 1 mod 6 the transferred 7 digit gives exact v7 = 1 unless 7 divides d+5. In the exceptional case d ≡ −5 mod 42. The prime 127 has order 42 and starting valuation 1, as verified by trial division and 5^42 ≡ 15495 mod 127². Start a new chain at 127 with row digit n−3 = 5^(-5). The root has a composite order distinct from every other seed order and every child order (the auxiliary prime 43 also has order 42 but is a different prime). Successors have order equal to their unique prime predecessor, so this chain stays disjoint. The first-missing-prime test covers the entire actual exceptional progression once K+5 is less than its chain product.

For the 19 seed, α = −4, order 9 and e = 1. For d ≡ 5 mod 9 the transferred digit gives exact v19 = 1 unless 19 divides d+4. The existing P42 chain rooted at 6271 (order 19, valuation 1, center −4) covers that entire exceptional progression at the existing height gate. This reasoning applies to both parities. In particular it covers the full odd class d ≡ 5 mod 18.

In both cases a first missing chain prime p gives the starting odd valuation by LTE since no extra factor p divides the positive difference d−α. Greedy extension of the fifteen chains gives log_5 M = o(m), where M is the full CRT modulus and m the smallest chain product. To see this, write the product just before a chain's latest extension as A·a with a its then last prime. That product was at most the current minimum m. The appended modulus has base-5 logarithm at most 2a, since its prime power divides (5^a−1)^2. The moduli up through that newest prime cost at most a constant plus 4a by geometric prime growth. Summing the bounds 4m/A and using A → ∞ for every chain gives the assertion. Every chain grows indefinitely since extending a least product eventually raises it beyond any fixed bound. The fixed phase waiting constant gives K ≤ log_5 M + O(1), so K+124 < m eventually. All P42 claims thus persist at the same n. The odd classes d ≡ 1 mod 6 and d ≡ 5 mod 18 cover four of the nine odd classes modulo 18.

## Arbitrarily small exceptional density and growing initial segments

The seven inherited root classes partition odd d. Here the first inherited odd-branch witness in the 3 chain is 31, with order 3.

| First witness | Center | Odd residues mod 54 |
|---|---:|---|
| 31 | −6 | 3, 9, 15, 21, 27, 33, 39, 45, 51 |
| 7 | −5 | 1, 7, 13, 19, 25, 31, 37, 43, 49 |
| 19 | −4 | 5, 23, 41 |
| 5167 | −7 | 11, 29, 47 |
| 271 | −10 | 17 |
| 4159 | −19 | 35 |
| 31051 | −1 | 53 |

For each of the five branches other than 7 and 19, fix a finite prefix starting at the indicated witness. Let h be that witness's order, α its center and P the product of the prefix primes. Transfer the selected digits with the fixed phase restriction above and then resume greedy growth of all fifteen chains to the required actual height. Within the branch, a first missing prefix prime gives an exact odd valuation. If all prefix primes divide d−α, the certificate is silent. Thus the remaining entries are contained in the five progressions defined by d odd, d ≡ α mod h, and d ≡ α mod P. These progressions are nonempty since the original branch has odd members and P is odd. Each has period lcm(2,h,P) and contains at most (K+1)/P+1 of the actual entries. Other witnesses may reject entries within these progressions.

The products can be fixed as large as desired before the phase. For each integer j choose the five products greater than j+19 and with reciprocal sum less than 1/j. Then choose a target beyond all previous ones at a sufficiently late greedy stage for that fixed phase. Every d ≤ j is covered, and at most (K+1)/j+5 row entries lack a designated witness. This gives a single unbounded sequence with both a growing complete initial segment and exceptional proportion tending to zero. It uses fixed phase waiting separately at each j and requires no uniform bound as the phase period grows. Zero is excluded globally because n is odd and every shift is even. Other high-residual rows remain open.

## Physical obstruction for copying exactly the first two odd witnesses of the 3 chain

Consider the implementation that transfers both full digits at 31 and q = 625552508473588471 and relies on exactly those two coherent witnesses for the odd 31 branch. P42 gives q with starting valuation 1. Full transfer forces 3^(C−1) = 1 mod q². Direct modular exponentiation gives 3^(q−1) mod q² = 251189047307385956695322442980529375, different from 1. Therefore the order modulo q² is q times the order modulo q, and checking 3^i mod q for 1 ≤ i ≤ 200 shows that the latter order exceeds 200. For C > 1, this forces C > 200q. In the P41 geometry 5^(K+1) > n > 3^C > 5^(100q), so K ≥ 100q. The odd exponent d = 93q−6 is consequently physical. Its difference from center −6 is 3·31·q. The centered power differences have valuation exactly 2 at both primes by LTE. The transferred square-modulus digits only imply that the actual residual is divisible by each prime square. Neither digit certifies its valuation parity there. Thus the two-witness first-missing-prime certificate fails at an actual exponent. This does not assert that another prime cannot reject the residual, nor does it impose a bound on deeper or adaptive copies.

## Exact checks

The seven root classes were partitioned independently by modular enumeration modulo 54. Trial division and modular exponentiation checked the new root 127, its order and valuation, and separately checked the existing seed arithmetic at 7, 19 and 6271. The full-digit obstruction uses only the explicit q² residue and the 200 small modular powers, without requiring a factorization of q−1. No target search was performed.
