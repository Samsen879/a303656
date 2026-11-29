# Strictly different finite minima with the same 883 panel and mod 8

Use the actual 3/5 exponent phase \(c=5+18u,\ d=200+9v,\ u,v\ge0\). Let \(h(N)\) be the first positive residual representable as a sum of two integer squares when offsets are sorted by their actual integer value in this phase. For \(N_0=3^{540}+5^{270}+7986363\) and the exact earlier frozen target \(T\) in the certificate, both positive phase domains consist of the same 570 offsets. The targets are distinct, have the same residue \(5\bmod8\), and have identical complete valuations at every one of the 78 inert primes through 883 for every one of those offsets: 44,460 entries.

Nevertheless,
\[
h(N_0)\in\{7,19\},\qquad h(T)\in\{27,108,112\},\qquad h(N_0)\le19<27\le h(T)\le112.
\]
Both minima are finite. The original rank 7 remains unresolved, as do ranks 27 and 108 of \(T\). The finite separation does not identify the minimum outside this specific exponent phase, nor the minimum for any previously unspecified target.

## Exact tests

The original prefix lifts the rank-14 exclusion in [#155](https://github.com/Samsen879/a303656/pull/155) and retains the literal primitive rank-19 identity. The same frozen target \(T\) now has actual primitive identities at ranks 112 and 157; the earlier one is at \((203,245)\). Its full set has 543 excluded, two certified norms, and 25 unresolved. Six new negative certificates use a divisor \(q\equiv3\bmod4\) coprime to the complementary divisor; \(q\) need not itself be prime. Square-coordinate equalities verify the positives directly. At 887 the models already differ, and their mod-16 classes differ as well; do not strengthen the panel claim.

Run **python verify_r6_p2.py** for a self-contained quick check of the complete panel, prefix exclusions and rank-112 positive. Then run **python verify_all_570.py** for an independently implemented complete fixed-\(T\) 570-row classification using the two adjacent JSON files, which include the exact historical frozen input and its new certificates. The root replay passed both. Neither test is an attempted solution of rank 7 using probabilistic data or factor search.
