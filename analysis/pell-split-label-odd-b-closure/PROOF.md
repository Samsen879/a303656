# Split Pell labels: all odd b excluded

For the original labels s=3^a+5^b>32 with nonnegative integer a,b, call s split if 15(s−4)(s−32) is a square. No split label has odd b. In the remaining cases with a≥8 and b≥3, even a requires b≡2 mod 60, and odd a requires b≡2 or 22 mod 60.

The [small-slice classification at #3560](https://github.com/Samsen879/a303656/commit/58e6718cf266d75118f9d5afcbb27f0774f75fa9) handles a≤7 or b≤2, with only 34,52,754, all b=2. For the remaining a≥8,b≥3 the [squarefree parity invariant at #3561](https://github.com/Samsen879/a303656/commit/41e92f87753f128104eb7f2ca115d0dc9edd5a41) restricts the label to the table below. The entries are pairs of adjacent s on the parity subsequence, whose recurrence is s_(j+2)=62s_(j+1)−s_j−1080.

| Branch | Allowed exponent a | Adjacent seeds |
|---|---|---|
| b odd | 11+4t | (32,452) |
| b even, a even | 10+4t | (34,754) or (274,15874) |
| b even, a odd | 11+4t | (112,5812) or (52,2032) |

For each modulus form the complete shift cycle, taking the union if needed, then subtract every residue of the indicated power-of-3 progression. The shift update is invertible on ordered pairs, and the powers are enumerated until first repetition, including any transient. A label requires its 5^b residue to belong to this difference set. The replay checks exact periodicity of 5^b for all b≥3, starting from b=3, and gives these necessary masks (restricted to the branch's b parity if the modulus of the exponent mask is even):

| Branch | Shift modulus | Exponent mask |
|---|---:|---|
| odd b | 275 | {4} mod 5 |
| odd b | 61 | {1,7,21,27} mod 30 |
| even b, even a | 275 | {2,4} mod 5 |
| even b, even a | 61 | {0,2,6,10,18,20,26} mod 30 |
| even b, even a | 16 | {2} mod 4 |
| even b, odd a | 275 | {2,3} mod 5 |
| even b, odd a | 63 | {2,4} mod 6 |
| even b, odd a | 16 | {2} mod 4 |
| even b, odd a | 41 | {0,2,6,8,12,16} mod 20 |

For odd b the first two masks are incompatible. For the two even branches intersect them mod 60 to obtain the claimed masks. This is an obstruction, not a sufficiency test. Together with #3561, the first possible unclassified b is 7202 for even a or 7162 for odd a. No upper height is used in closing the odd branch or deriving the residue constraints, and the complete split-label classification and original representation conjecture remain open.

Run `python3 -I -O -B replay.py`.
