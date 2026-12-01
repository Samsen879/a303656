**I found three literal five-row integers at the same fixed \(d\) and \(v_3(a)=0\).** All three have \(956353\mid b\) and \(5301533\mid a\), the reverse of the preceding nine panels. They pass the original \(3-2i\) Gaussian identities, both heads, ordinary height, and all 42 inert checks. They pass exactly \(73,1181,29,5501,53\). A sixth row remains open.

| \(U\bmod 2^{32}\) | Placement of \(73\) | \(\lfloor10^4(25+U^2)/(25+B^2)\rfloor\) | \(U\bmod13^4\) |
|---:|---|---:|---:|
| `3368738971` | \(b\) | 17,502 | 19,040 |
| `3247669595` | \(b\) | 14,070 | 16,133 |
| `993846107` | \(a\) | 15,458 | 8,609 |

All have \(v_2(a)=3\) and split the old whole factor \(\Phi_{323}(3)\), with \(\gcd(a,\Phi_{323}(3))=\Phi_{323}(3)/647\). The replay below verifies all three directly from cyclotomic products, without a factor-stock file.

### Exact trace-neighborhood exclusions

For fixed \(d\) and the original orientation, the 13-adic trace identity gives
\[
U\equiv U_*\pmod {13^4}
\quad\Longleftrightarrow\quad
a/a_*\equiv1\pmod {13^5}.
\]
Thus a trace neighborhood adds **four CRT digits without increasing the number of addresses**. After extracting forced transfer factors \(a/a_*=gx/(ft)\), the joined residue is \(x/t\equiv f/g\bmod13^5\). At the same lattice radius this raises the denominator ceiling by approximately \(169\) within that neighborhood.

I exhausted the following five panels at \(v_3(a)=0,\ v_2(a)=3,\ 73\mid b\). The first three keep rows \(73,1181,29,53\) and seek both large rows. The last two keep all five small rows and seek the indicated sixth.

| Trace center | Large rows sought | \(P,Q\) placements | Reduced denominator ceiling | Reduced CRT joins |
|---|---|---|---:|---:|
| `1878567579` | Both | Both in \(b\) | 1,566,243,633,292,534,647 | 1,296,655 |
| `1878567579` | Both | Both in \(a\) | 3,687,660,580,247,868,606 | 1,298,705 |
| `1878567579` | Both | \(P\) in \(b\), \(Q\) in \(a\) | 3,606,285,063,802,497,597,468 | 1,296,677 |
| `3368738971` | \(P\) | Both in \(a\) | 36,744,265,937,428,038 | 1,152,330 |
| `3368738971` | \(Q\) | Both in \(b\) | 203,691,459,563,624,184 | 1,151,137 |

**No joined denominator divides its reference factor in any of the five panels.** These are exclusions in the specified trace classes \(1751\) and \(19040\bmod13^4\), respectively. The joins use the exact \(29^2\) row and necessary base conditions for the remaining required rows. Unrestricted traces, larger denominators, and other placements remain open.


### Independent replay

The three witnesses and all five stated exclusion boxes were independently rerun with matching counts and ordered join digests. The original stock enumeration is not required to verify the witnesses and is not included in this certificate. Run:

```sh
python3 -I -B trace13.py exchange13.py proof 0 0 0
python3 -I -B trace13.py exchange13.py four 0 0 3  # 49631ebabad21d077a4680c63cb08c771ebe3f0e7cda6b8db4d64117e0813a89
python3 -I -B trace13.py exchange13.py four 1 1 3  # b163d0df0f0fa9dced324866ef8a9b18987fa40ccc77e310a7f58fe118825a0e
python3 -I -B trace13.py exchange13.py four 0 1 3  # 54d992a5da27ced5d0ff9cb5b6db1c0a86445bcb2de5e2bc2d7de80281af3d10
python3 -I -B trace13.py exchange13.py 956353 1 1 2  # 6abdba1177ce8c11e32f3b53e7ed2617313508beebe5256b375940373d778cbb
python3 -I -B trace13.py exchange13.py 5301533 0 0 2  # c7364c302a970a0f8178fde5b16b800018e6bb56f41703a9a10277ae70a6063d
```

The exact finite exclusions are local to the two trace classes. The three positives have five rows, not six.
