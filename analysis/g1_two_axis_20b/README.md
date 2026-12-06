# The strict two-axis G1 rule through 20 billion

Call a positive integer P1 if it has the form \(2^a5^b s^2 q\), where \(a,b\ge0\), \(s\ge1\) and \(q\) is one or a prime congruent to 1 modulo 4 other than 5. Equivalently, after removing all powers of 2 and 5 its squarefree kernel is one or a single split prime. Every P1 value is a sum of two squares.

For every integer \(3\le n\le20{,}000{,}000{,}000\) the following finite rule succeeds:

1. One positive residual \(r=n-3^c-5^d\) is P1; or
2. Two positive residuals \(r=n-3^c-5^d\) and \(R=n-3^C-5^D\) have \(c\ne C\) and \(d\ne D\), and \(h=\gcd(r,R)\) satisfies \(1<h<\min(r,R)\), \(h\le7858\), and **both** \(h\) and \(r/h\) are P1.

All exponents are nonnegative. The original target \(n=2\) has the separate trivial representation with zero for both square terms and zero for both exponents. The finite certificate does not extrapolate the rule or conjecture to larger integers.

## Completeness and independently checked witnesses

The first C++ engine generates P1 atoms from segmented split-prime and square loops, then shifts the atom bitmap by all 329 distinct actual weights. A second engine counts odd valuations at primes up to \(\sqrt N\) after stripping 2 and 5, using only the four admissible classes modulo 20. A zero small-prime count leaves at most one large factor, which has to be split by the class modulo 4. A nonzero count is accepted only via the explicit \(p s^2\) split-prime lists. The second engine uses independent target blocks to apply the weights. Both fresh runs found 1,425,392,373 P1 atoms and the exact same 2,387 uncovered targets. The list begins at 244976, ends at 19974376228, and has SHA-256 953530f2a7dda388308ccb61e003b314f4d7aeefdb4e490c4e4a90b05c1f58d8.

In the first engine's standard G1 witness list, 2,061 rows already change both axes. Of the 326 other choices, 325 admit two-axis alternatives under the original cap \(h\le1098\). The old cap leaves exactly one strict failure in this finite range: \(n=3379129346\). Its valid two-axis labels \((6,2),(11,9)\) give \(r=3379128592,\ R=3376999074\). The proper gcd is \(7858=17^2+87^2=2\cdot3929\); its first quotient is \(430024=2^3\cdot7^2\cdot1097\). The two split primes are checked by trial division. This cap is **optimal** for the entire certified range under the stated rule. At this target there are 280 actual labels and 34,572 strict proper-gcd pairs with h at most 7858. The exact search finds 8,775 with h not a sum of two squares and 25,796 more for which neither quotient is P1. The documented pair is the only survivor. This lower bound still holds if h is allowed to be any sum of two squares rather than P1.

The strict search retests all actual label pairs for the single-axis cases, without deduplicating equal weights when label identity matters. A separate verifier checks every strict row for both-axis change, exact residuals and gcd, properness, the cap, P1 witness structure, and actual square coordinates formed by multiplying Gaussian factors. It then compares the ordered targets to the second-engine list.

## Replay

From a disposable directory, use the source paths in this folder:

    g++ -O3 -std=c++20 scan.cpp -o scan
    ./scan 20000000000 primary 1098 1
    g++ -O3 -std=c++17 parity_block_20b.cpp -o parity
    ./parity 20000000000 independent
    cmp primary_p1_misses.txt independent_holes.txt
    sha256sum independent_holes.txt
    python check_strict.py primary_gcd_certificates.csv strict_witnesses.csv
    python verify_strict.py strict_witnesses.csv --misses independent_holes.txt --bound 20000000000 --output-prefix strict

Keep assertions enabled and run the scans sequentially. On the root rerun the scans took about 133 and 172 seconds, respectively; the second counter and primitive flag buffers alone require 4.5 GB. The verifier independently checked exactly 2387 strict rows, with largest selected gcd 7858.
