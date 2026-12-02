# Bounded packed native exact-order verifier for H91

The code builds ten exact reciprocal coordinate quotients using the construction in #2666, verifies leaf coprimality within each batch, and evaluates the unchanged H91 address once per product. Coprime leaves decode exactly by gcd against the joint result. Every leaf kills the appropriate power of B; the least common multiple condition preserves the squared ordinate throughout the frozen phase. All five product gcds are one. The ten retained exact-order domains are disjoint from each other, from the previously published 24-order batch, and from the 630432 block. There is no prime-height cutoff and no new rational witness.

Sharper packing uses 78961000^25 < 2^656 and the sum of reciprocal degrees, with 2,600,000-bit product and 3,000,000-bit construction budgets. POSIX worker address space is capped at 64 MiB each and at most two workers coexist with the parent. The mixed native test gives gcds (199,1) and separates bare order depth one from the actual ordinate depth two.

Replay: `c++ -std=c++17 -O3 verify.cpp -lgmpxx -lgmp -o verify && ./verify`.

`python3 order_sets.py` verifies that the exact ten sets contain 71 distinct classes and are disjoint from the specified feed-in blocks. Some of the 71 may already have separate proofs elsewhere in the wider historical ledger; overall residual total is not certified by this package.
