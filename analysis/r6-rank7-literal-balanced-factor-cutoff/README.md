# Exact near-balanced factor cutoff for the original 832-bit C

**Literal \(C\) has no near-balanced factorization at any of the 18 divisor scales of its denominator.** Specifically, with \(J=441\cdot39929\), every positive factorization \(C=fg\) and every \(d\mid J\) satisfy
\[
\boxed{\left|df-\frac Jd\,g\right|>2\cdot5^{100}.}
\]
This is an exact factor bound on the original integer. It leaves the two-square status of \(C\) **UNKNOWN**.

Set \(N=JC\) and \(H=5^{100}\). The cutoff uses a literal exponent term: adding \(H^2\) cancels the native subtraction \(5^{200}\). If \(N=uv\) with \(|u-v|\le2H\), then the odd factors give integers \(m=(u+v)/2\) and \(h=(u-v)/2\), with \(m^2-N=h^2\). Thus all such factorizations are captured by
\[
\lceil\sqrt N\rceil\le m\le
\left\lfloor\sqrt{3^{540}+5^{270}-3^{113}+7986363}\right\rfloor .
\]

The interval contains **46,798,517,680** integers. An exact CRT sieve reduces it to 53,523,253 candidates and then to **72** after the remaining modular tests. None of the 72 differences is an integer square. The modular tests only compress the interval. The final square checks exclude actual factors of any prime support within it.


Run `python3 -I -B verify.py`. The root independently reran all exact CRT matches and the final 72 unsigned integer-square tests. All 18 denominator scales are covered because each would yield positive integer factors of the same numerator, not because of any assumption about the actual factorization. No two-square decision, prime factor, or bound outside the stated factor separation is asserted. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
