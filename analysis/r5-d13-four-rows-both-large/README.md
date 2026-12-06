**Found a genuine four-row point by exchanging factors from seed \(3790546779\).** It preserves both exact large rows \(P=956353\) and \(Q=5301533\), and adds **29 and 73**. The new tag is \(U\bmod2^{32}=2613388187\). It passes ordinary height, both heads, the original \(3-2i\) orientation, the integer Gaussian identities, and all 42 inert checks.

| Exact row | \(U\bmod p^2\) |
|---:|---:|
| 73 | 658 |
| 29 | 608 |
| 956353 | 752335170862 |
| 5301533 | 7737603318100 |

The other three rows fail. The heads are \(U\bmod64=27\) and \(U\bmod3=2\), with \(b'\bmod13=3\). The scaled height ratio \(\lfloor10^4(U^2+25)/(B^2+25)\rfloor\) is \(15604\).

The exchange is primitive: its numerator divides the seed’s \(b\), its denominator divides the seed’s \(a\), and they are coprime. Its reduced numerator **relative to the original middle pair exceeds \(B_{612}\)**. This establishes a four-row point in the fixed-\(d\) integer family and leaves the corresponding capped search open.

I found it by grouping genuine signed prime transfers into four banks and restricting each partial exchange to a bounded real ratio. The join matched the squared \(P\) address first, then \(Q\), orientation, and the dyadic head. Exact height and all original row tests were applied after the join.


### Independent replay and scope

Run `python3 -B verify.py /path/to/stock13.py` with [the pinned native stock](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). Independent replay verifies exact two original representations, all 49 marked reads and 42 inert tests. The changed numerator relative to the middle source is above the prior B612 cap. Exactly four rows, so no sixth/seventh or pointwise conjecture follows.
