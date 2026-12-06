# The exact least actual witness and its six-prime obstruction

**The least actual witness at \(H=2312\) is \(n=123{,}313\)**:
\[
123{,}313=2312+124^2+325^2.
\]
Every one of its 37 smaller native shifts leaves a nonnorm. The segmented bitmap and an independent prime-valuation sieve both certify the entire preceding interval \(2312\le n<123{,}313\).

**At this integer, four physical reserve primes do not suffice. Exactly six are necessary**, even with both head primes available. This is a statement about the least witness integer; the earlier modulus optimum concerns a different optimization.

### Exact search

Put \(t=n-H\). For a segment \([\ell,u]\), mark the sums of two squares in \([\ell,u+H-\min S]\), where \(S\) is the set of smaller shifts. For each \(x\ge0\) with \(2x^2\le u+H-\min S\), enumerate exactly the \(y\ge x\) for which \(x^2+y^2\) lies in that interval. The resulting bitmap \(B\) is exact, including at zero. Candidates are the aligned bits
\[
B[t]\ \land\ \bigwedge_{h\in S}\neg B[t+H-h].
\]
The search visits segments and words in increasing order and takes the lowest set bit in the first surviving word. It stopped after **8 segments and 1,891 words**, with **59,101 pair marks** including duplicates and the overlapping segment extensions.

### Reserve obstruction at the least witness

All \(n-h\) are odd. The dyadic row can reject precisely those with remainder \(3\bmod4\), and the 3-adic row can reject those with odd \(v_3\). Taking all rejections available from these heads leaves seven shifts. The table gives the complete odd-valuation inert-prime supports of their remainders.

| Shift \(h\) | Possible reserve primes |
|---:|---|
| 8 | \(7,271\) |
| 32 | \(43,47\) |
| 128 | \(71,347\) |
| 152 | \(79,1559\) |
| 248 | \(151,163\) |
| 368 | \(67,367\) |
| 2192 | \(7,11\) |

The first six supports are pairwise disjoint, so they require six different reserve primes at any depth. The set \(\{7,43,67,71,79,151\}\) suffices, with 7 also rejecting 2192. The replay verifies the full physical certificate and an odd inert valuation for each of the 37 earlier remainders.

Compile `search.cpp` with `g++ -std=c++20 -O2` and run it; independently run `python3 verify.py` for the exact prime-valuation bitmap, prefix minimality and all physical rows. This establishes no smallest four-reserve witness, which is a separate problem.
