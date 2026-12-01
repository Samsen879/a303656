**The actual numerator cap admits genuine counterexamples to the single-marker exclusion.** I found one correction passing the exact \(P^2\) row and another passing the exact \(Q^2\) row, where \(P=956353\) and \(Q=5301533\). Both use the fixed-\(d\) middle pair, satisfy \(u<B_{612}\), and have every numerator order divisible by 19. Both retain ordinary height, integral Gaussian coordinates, the original orientation, both heads, and all 42 inert passes.

| \(U\bmod2^{32}\) | Reduced denominator \(v\) | Exact rows | \(U\bmod P^2\) | \(U\bmod Q^2\) |
|---:|---:|---|---:|---:|
| 998199323 | 2029761836802313 | \(P\) | 328989257413 | 15877760961959 |
| 4009021531 | 159823905295313 | \(Q\) | 506990119068 | 17319933360410 |

Both numerators contain the native factor \(68477\) of exact order \(1292=4\cdot17\cdot19\). Its full available order cofactor exceeds \(B_{612}\), so neither point falls within the previous available-cap theorem. Neither point passes both large rows.

### A factorization-free denominator test under the actual cap

Let \(a'=au/v,\ b'=bv/u\), with \(u,v\) in lowest terms. Integrality requires exactly \(u\mid b\) and \(v\mid a\). For \(g=17\) or \(19\), once \(u\mid b\) and the fixed marker support is removed, the common-order condition is equivalent to
\[
\gcd(u,3^{69768/g}-1)=1.
\]
Every prime in \(u\) has order dividing \(69768\), and \(g\) occurs once in \(69768\). This tests the numerator’s order support directly, without computing the available order cofactors.

Put \(K=B_{612}\). For a fixed actual numerator \(u\le K\), ordinary height gives
\[
\left\lceil\frac{au}{H}\right\rceil\le v\le
\left\lfloor\frac{au}{L}\right\rfloor .
\]
In particular \(v\le12223254288402483\). The original orientation fixes \(v/u\bmod13\), the dyadic head permits four residues modulo 32, and the two large base rows give four residues each modulo \(P,Q\). The mod-3 head is constant here. Thus there are 64 CRT words \(t\) for \(v/u\bmod M\), with
\[
M=13\cdot32\cdot P Q=2109176987485984.
\]
The height interval has length less than \(4M\). Each word therefore leaves at most four denominators \(v\equiv tu\bmod M\), or **256 candidates per numerator**, regardless of the size or factorization of its available stock.

For each progression \(v=r+Mk\), the two exact square-level rows are affine tests in \(k\bmod P\) and \(k\bmod Q\). At either marker \(p\), the finite difference of \(U^2\) divided by \(p\) is a unit. The four matched targets give exactly four forbidden values of \(k\bmod p\). The replay checks these tests against the original row evaluator. For the two witness numerators, the joint lists have 98 and 4 base candidates respectively. All pass both square-level tests, but none divides \(a\). Simultaneous large rows for other numerators remain open.


### Independent replay and exact scope

Run `python3 -B verify.py /path/to/stock13.py` using the [pinned stock source](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). Replay checks both distinct actual points and exhausts 98 and 4 joint denominator candidates respectively. This refutes the extrapolation from available cap to actual cap for **individual** rows. It does not refute #2309 as stated, hit both large rows, or add a sixth row.
