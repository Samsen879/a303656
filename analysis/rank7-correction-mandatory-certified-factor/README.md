# Remove the mandatory 350-bit content in the original two-anchor line

For the same two literal anchors and \(M=C-u^2\), the exact factorization of \(d=(z-u)/1908\) is
\[
d=-48907\cdot832586633597\cdot R,
\]
where
```text
R = 2212432556179128563088941501789983989580482623018744416441971729683293805632597653206646087120975900720743
```
All three primes occur once and are coprime to \(CM\).

| Prime of \(|d|\) | \((M/p)\) | Consequence |
|---:|---:|---|
| \(48907\) | \(+1\) | The local line admits unit \(V\). |
| \(832586633597\) | \(+1\) | The local line admits unit \(V\). |
| \(R\) | \(-1\) | Every integer point has \(v_R(V)=1\) and \(R\mid B\). |

For the last row, \(V\) a unit would require \(B^2\equiv MV^2\bmod R\), impossible. If \(R^2\mid V\), then \(X=uV+\delta\), with \(\delta=z-u\), has \(v_R(X)=1\). Dividing \(X^2+B^2=CV^2\) by \(R^2\) would make a nonzero negative square a square modulo \(R\). That is impossible because \(R\equiv3\bmod4\). Thus the valuation is exactly one. At the two split primes, \(V=1\) gives a unit square modulo the prime and hence a local lift. This distinguishes mandatory inert content from the literal split factors.

Division by \(R\) is **reversible**. Divide \(X,V,B,\delta\) by \(R\) to get the same line with gap
\[
\delta/R=-77692452045638737932.
\]
In the normalized Pell test, replace \(d\) by \(-40719314489328479\). The norm is then \(C(48907\cdot832586633597)^2\). Since \(R\) is coprime to the trace modulus \(M/53\), the trace condition scales by the same division.

Run `python3 -I -S -B verify.py`. It proves both smaller factors by trial division and the 350-bit factor via a portable 11-step certificate. Each ECPP elliptic calculation uses invertible affine denominators, giving a point of certified prime order modulo any prime divisor of the putative composite. The checked bound on that order exceeds Hasse's bound for any divisor at most the square root. Last-node Pocklington uses a independently trial-verified prime factor. This factors the correction coefficient, not C, and does not decide C.
