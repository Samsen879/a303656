# Strict two-axis G1 and F through 21 billion

For every \(3\le n\le21{,}000{,}000{,}000\), either a positive actual residual is P1, or a strict two-axis partner exists. The sharp uniform finite gcd caps are **894 for G1** and **7858 for F**.

P1 means a square times a power of 2, a power of 5 and at most one other split prime. The source is a true two-square norm. The other positive residual at the same target must change both actual exponents and satisfy \(1<h=\gcd(r,R)<\min(r,R)\). G1 requires \(h\) to capture all but at most one of the source's odd-valuation split primes other than 5; \(h\) and \(r/h\) need not separately be norms. F requires both \(h,r/h\) P1. The target 2 is immediate outside this positive-residual census.

The exact hole counts are **2387 + 13 + 83 = 2483**, via fresh 20b and interval scans, and independently a compressed direct split-prime atom census over the whole range. For the interval computation a small-prime parity sieve classifies the required positive residuals. A row with no small odd factor has at most one large odd factor and its class modulo 4 decides whether that factor is admissible. The \(p s^2\) cases with a small admissible odd prime are explicitly inserted. Every actual weight is applied to the bitmap. During partner verification, coincident numeric weights stay distinct until the exponent-axis test.

## Replay

Run from this folder; keep assertions enabled. The first scan is memory-intensive, around 4.5 GB of main buffers. It need not be run concurrently with the two new segments.

    g++ -O3 -std=c++17 parity_block_20b.cpp -o parity
    ./parity 20000000000 old20b
    g++ -O3 -std=c++20 interval_p1.cpp -o interval
    ./interval 20000000001 20100000000 first
    ./interval 20100000001 21000000000 second
    cat old20b_holes.txt first_holes.txt second_holes.txt > all_holes.txt
    cmp all_holes.txt combined_21b_P1_holes.txt
    sha256sum all_holes.txt
    python verify_combined_21b.py
    python verify_sharp_double_axis.py

Combined SHA-256: 333481398bf63d8623b05cf61a149dec5fe67e3ae4d9833866e3e4082fd6a837. The two compressed positive-certificate families are verified by exact powers, primality tests, gcd and literal square identities. Certifying the listed holes alone would not establish completeness of the census.

The sharp target \(3379129346\) has no P1 and 15 norm-source labels among 280 actual labels, verified by direct square-pointer search. It has two directed G1 edges, at gcd 894 for \((11,11)\to(1,13)\) and gcd 7858 for \((6,2)\to(11,9)\). Only the latter passes F, since \(v_3(894)=1\). This extends the verified F bound in [#160](https://github.com/Samsen879/a303656/pull/160); no all-integer claim is made.
