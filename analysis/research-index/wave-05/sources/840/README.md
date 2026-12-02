# Native finite-fibre obstruction to a marginal-only covariance discount

This is a method boundary for the directional short-line contribution on the [#553](https://github.com/Samsen879/a303656/pull/553) Boolean slice. It uses true two-square indicators and the original high and low prime bands, not independent labels or representation multiplicities.

At X=10,152,000 take Q=432·5·7^4. One target fibre contains precisely 10,152,004 and 15,338,164. The high label (3,9) has high prime 49993 at the first point only. Low label (11,1) has low prime 17 at the first point only; low label (7,1) has the same prime at the second point only. A label (c,d) denotes 3^c+5^d. The raw residues have the original mod-16 support; both low labels are strictly smaller than the high label, with both exponents different and an empty small-prime divisibility mask. For the positive joint hit the quotients are genuinely coprime.

Removing the common positive logarithmic weights, each variable has the same Bernoulli(1/2) marginal. Pairing the high variable with the first low label gives covariance 1/4; pairing it with the second gives -1/4. The sharp universal fibrewise inequality Cov(H,L) >= -min(sigma_H sigma_L, E[H] E[L]) therefore has equality in the negative example. In this class of individual native fibres and selected label pairs, even their full marginal distributions cannot yield a uniform strictly smaller multiplicative penalty. This does not exclude cancellation or a better aggregate estimate for the full label sums with a fixed modulus as X tends to infinity.

## Coprimality audit

For the axes u=(n-t)/4, v=(n-s)/4 and selected p|u, q|v, quotient coprimality gcd(u/p,v/q)=1 does not imply raw coprimality. A same-window test has (u,v)=(4027385,4046969), (p,q)=(47381,17), raw gcd 17 and quotient gcd 1. If this discrepancy occurs, every shared raw prime divides one of p,q and divides the fixed nonzero difference v-u. Those primes exceed X^(1/10). Since the difference is O(X), each distinct label pair has O(1) such primes and O(X^(9/10)+1) possible targets. Each axis has total logarithmic prime-divisor weight at most 1. Summing over label pairs and normalizing by log(X) divided by window size and by M_X^2 bounds the discrepancy by O(log(X) X^(-1/10)) on the original slice.

Run `python -I -S check.py`. The script does not deduce an asymptotic covariance sign, net short-line compensation, or an improvement to the existing π/2 or global exception-rate estimates.
