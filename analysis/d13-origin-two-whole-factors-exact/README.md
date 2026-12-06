# D=13 exact two-whole-factor exclusion

Run `python3 -B verify_two_factor.py` in the extracted directory using Python 3.10 or later. No external dependencies. Check `SHA256SUMS` for file identity. The four frozen input files are copied byte-for-byte from D13_42623835_two_axis_exclusion.zip, SHA-256 b61f432c8abbf768a9a187a3f61e3c1db0567541d29562fe7aa42e73bf3cd4df; their SHA-256 hashes are independently asserted by the script. The origin is frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Exact scope

Start at the three-row control 42623835. Keep valuations at 2, 13, 73, 956353, and 5301533 individually equal to 1 on the minus divisor. Change the exponents at exactly two distinct indices of the 168 pairwise-coprime nonpivot whole factors, allowing every nonzero capacity-compatible delta. Allow every interior minus phase 1 through 22609. Test the full authenticated stock of 37 plus factors at both endpoint phases 0 and 22610. There are 206158430208 3-free plus words at each endpoint. Output is empty even if the original plus divisor is allowed, since there is no modular match anywhere inside the outward height screen. Composite whole factors are kept intact.

## Proof of coverage

Let b=A/a and t=S/d be the exact complements. If the minus phase is interior, a and b are both multiples of 3. The 3-head then requires exactly one of d,t to be a unit so the plus phase is an endpoint. The plus trace 169d^2+t^2 is 26 mod 128 for every odd d dividing the given S. Thus the 64-head can already be checked on the minus side. The actual Gaussian orientation requires d=-2S/(3b) mod 13.

The ordinary upper height is the exact budget (13a-b)^2+(13d-t)^2 <= H, with H=26*(isqrt(2B^2+25)-B). Each move has an exact independent minus interval. One bit-length bracket enumerates every potential exponent of 3 before the exact comparison. The remaining budget gives the exact plus interval [L,R]. For a marked prime p, solve the quadratic in z=d^2 arising from the two trace signs. For each raw root of d, compute which of the p possible lift digits satisfy the four valuation-one cells modulo p^2; the other three cells are already nonzero modulo p. For a derivative-zero root the square-depth conditions are constant over the lift digit. A missing raw root in any of the three rows excludes that minus choice for arbitrary plus divisors.

The remaining hard-prime root sets and signed orientation give required residues of d mod 13*956353*5301533. A split of the plus stock into 19 and 18 factors gives 786432 and 262144 half-addresses. To bound the half-product heights, if a positive integer N has leading chunk c=N>>s, use c*2^s <= N < (c+1)*2^s. The floor/ceiling of 256 times the binary logs of these bounding endpoints are evaluated with integer power bit lengths only (the exact endpoint is used when s=0). Add the enclosures across factors and scale the plus interval by its endpoint power of 3. Sorted right lower bounds, maximal left upper bound and the right width cap provide outer safe search indices. The pointwise right upper bound then gives a second cut. The CRT join covers every physically possible pair after these outward cuts, with no need to materialize the full plus products. If a match occurs, the direct branch tests exact height, all seven valuation patterns, both heads, both signed original Gaussian identities and all 42 inert tests.

## Receipts

| Move type | Body changes | Minus height | 64-head | Three local square-depth tests |
|---|---:|---:|---:|---:|
| Add one / remove one | 7120 | 6025 | 1456 | 624 |
| Add both | 3159 | 3504 | 920 | 383 |
| Remove both | 3916 | 747 | 179 | 79 |

The 1086 surviving minus choices account for 2172 endpoint phase cells. The outward height bounds reduce 15988686848 raw lookups to 55035648. No P/Q/orientation address matches inside these bounds. The two original physical seven-row controls and origin 42623835 are directly checked, as is the changed-plus singleton 3486667867 with precise original P/Q rows, both heads, both signed norms and all 42 inert tests. Its height and row 5501 fail, as before.
