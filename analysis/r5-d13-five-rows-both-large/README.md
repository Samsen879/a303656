**Found a genuine five-row point from seed \(2613388187\).** It retains the exact rows \(73,29,P,Q\), where \(P=956353\) and \(Q=5301533\), and adds **53**. The new tag is \(U\bmod2^{32}=2725315867\). It passes ordinary height, the original orientation, both heads, the integer Gaussian identities, and all 42 inert checks.

| Exact row | \(U\bmod p^2\) |
|---:|---:|
| 73 | 1753 |
| 29 | 318 |
| 53 | 54 |
| 956353 | 283722200864 |
| 5301533 | 1181849545559 |

The exact rows at 1181 and 5501 fail. The head and orientation residues are \((U\bmod64,U\bmod3,b'\bmod13)=(27,2,3)\). The scaled height ratio \(\left\lfloor10^4(U^2+25)/(B^2+25)\right\rfloor\) is \(13487\).

The bounded search paired genuine cofactors on opposite sides of the four-row seed by size, alongside individual prime transfers. It matched an intermediate squared \(P\) address first, then the remaining large and small base addresses, orientation, and dyadic head. The witness uses three cofactor exchanges, with orders \(51\to72\), \(3672\to2584\), and \(153\to342\), where the first order is on the seed’s \(a\) side and the second is on its \(b\) side. Exact height, square-level rows and inert tests followed the match.

The reduced numerator relative to the original middle pair has **2486 bits**, while \(B_{612}\) has 305. This is an uncapped five-row point. The capped five-row search remains open.


### Independent replay and scope

Run `python3 -B verify.py /path/to/stock13.py` with [the pinned original stock](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). A separate reconstruction builds both literal Gaussian products and proves the exact representations at exponents 184756 and 45220, then verifies all 49 marked reads, all 42 inert tests, orientation, heads and ordinary height. The exact five-row set includes both large markers. This improves which rows coexist, not the maximum count; neither sixth row is claimed.
